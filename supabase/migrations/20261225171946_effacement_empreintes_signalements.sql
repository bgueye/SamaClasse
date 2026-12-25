-- « Signaler une erreur » (D38) : effacer vraiment les empreintes en une heure.
--
-- Problème : la page de confidentialité promet que l'empreinte de l'adresse IP
-- est « gardée une heure, puis effacée ». Or le ménage n'est fait que par
-- `signaler_erreur`, donc au signalement suivant : sans nouveau signalement,
-- une empreinte reste des semaines.
--
-- Solution : une tâche planifiée (extension pg_cron, module Cron de Supabase)
-- toutes les 5 minutes. Seuil de 55 minutes et non 60 : avec un passage toutes
-- les 5 minutes, aucune empreinte ne dépasse une heure en marche normale.
-- Conséquence acceptée : la limite de 5 envois se remet à zéro au bout de
-- 55 à 60 minutes au lieu de 60.
--
-- Effet sur la sécurité :
-- * aucune règle RLS ni aucun droit de l'application ne change ;
--   `envois_signalements` reste fermée à `anon` et `authenticated` ;
-- * aucune fonction nouvelle : les tâches contiennent directement leur requête
--   et s'exécutent avec le rôle qui applique la migration (`postgres`) ;
-- * le schéma `cron` n'est pas ouvert aux rôles de l'application (à contrôler
--   après l'application, voir en bas).
-- `signaler_erreur` ne change pas : son propre ménage reste un filet de secours.

create extension if not exists pg_cron with schema pg_catalog;

grant usage on schema cron to postgres;
grant all privileges on all tables in schema cron to postgres;

-- Même nom = la tâche est remplacée, pas doublée.
select cron.schedule(
  'effacer-empreintes-signalements',
  '*/5 * * * *',
  $$ delete from public.envois_signalements where depuis < now() - interval '55 minutes' $$
);

-- pg_cron ne nettoie jamais son journal (288 lignes par jour ici) : 7 jours suffisent.
select cron.schedule(
  'nettoyer-journal-cron',
  '15 3 * * *',
  $$ delete from cron.job_run_details where end_time < now() - interval '7 days' $$
);

-- Effacer tout de suite les empreintes déjà trop vieilles.
delete from public.envois_signalements where depuis < now() - interval '1 hour';

-- Contrôles après l'application (à lancer à part) :
--   select jobname, schedule, active from cron.job;
--   select status, return_message, start_time from cron.job_run_details
--     order by start_time desc limit 5;             -- après 5 à 10 minutes
--   select has_schema_privilege('anon', 'cron', 'usage'),
--          has_schema_privilege('authenticated', 'cron', 'usage');   -- faux, faux
--   puis les conseillers de sécurité Supabase.
--
-- Retour en arrière :
--   select cron.unschedule('effacer-empreintes-signalements');
--   select cron.unschedule('nettoyer-journal-cron');
