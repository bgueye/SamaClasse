-- Code d'accès à l'espace enseignant (D50).
--
-- Demande de Bocar (27/12/2026) : un élève ne doit pas pouvoir créer un
-- profil enseignant (ses lectures ne compteraient plus dans le suivi de ses
-- parents). L'enseignant saisit un code donné par SamaClasse, une seule fois
-- par appareil.
--
-- Effet sur la sécurité :
-- * deux tables sans aucune règle RLS ni aucun droit pour `anon` et
--   `authenticated` : l'application ne peut ni lire le code, ni les essais ;
-- * le code n'est jamais gardé en clair (bcrypt) ;
-- * une seule fonction ouverte à l'application, `verifier_code_enseignant`,
--   qui répond oui ou non. 10 essais ratés par heure et par adresse IP.
--   Toujours par adresse IP, même avec une session : une session anonyme se
--   recrée à volonté. 10 et non 5, car beaucoup de téléphones partagent la
--   même adresse (opérateurs mobiles, wifi d'une école). Le code a 32^8
--   valeurs possibles : le deviner est hors de portée ;
-- * on ne garde que l'empreinte SHA-256 de l'adresse IP, une heure au plus
--   (même tâche planifiée que les signalements, D46) ;
-- * `changer_code_enseignant` n'est ouverte qu'au propriétaire de la base
--   (éditeur SQL de Supabase) ;
-- * aucune règle RLS existante ne change.
--
-- Limite : le profil enseignant reste sur l'appareil et ne donne accès à
-- aucune donnée de la base. Ce code écarte les élèves, il ne protège pas un
-- secret.

create table public.code_enseignant (
  -- Une seule ligne : un seul code en cours.
  id boolean primary key default true check (id),
  empreinte text not null,
  modifie_le timestamptz not null default now()
);

comment on table public.code_enseignant is
  'Code d''accès en cours de l''espace enseignant (empreinte bcrypt). Changé par changer_code_enseignant().';

create table public.essais_enseignant (
  -- Empreinte SHA-256 de « ip:<adresse> ».
  cle bytea primary key,
  nombre smallint not null default 0,
  depuis timestamptz not null default now()
);

comment on table public.essais_enseignant is
  'Codes enseignant refusés par adresse IP sur l''heure en cours (empreinte seulement, effacée après une heure).';

alter table public.code_enseignant enable row level security;
alter table public.essais_enseignant enable row level security;
revoke all on public.code_enseignant from anon, authenticated;
revoke all on public.essais_enseignant from anon, authenticated;

-- ---------------------------------------------------------------------------
-- Vérifier un code (tout le monde)
-- ---------------------------------------------------------------------------

-- Un mauvais code renvoie faux SANS lever d'erreur : une erreur annulerait la
-- transaction, et l'essai raté ne serait pas compté.
create function public.verifier_code_enseignant(p_code text)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_entetes jsonb := coalesce(nullif(current_setting('request.headers', true), ''), '{}')::jsonb;
  -- « abcd-efgh » et « ABCD EFGH » sont le même code.
  v_code text := upper(regexp_replace(left(coalesce(p_code, ''), 40), '[^A-Za-z0-9]', '', 'g'));
  v_empreinte text;
  v_cle bytea;
  v_nombre smallint;
begin
  -- Téléphone d'enfant lié à un parent (D32) : jamais d'espace enseignant.
  if coalesce(((select auth.jwt()) ->> 'is_anonymous')::boolean, false) then
    raise exception 'Ce téléphone est celui d''un élève.' using errcode = '42501';
  end if;

  select c.empreinte into v_empreinte from public.code_enseignant c;
  if v_empreinte is null then
    raise exception 'L''espace enseignant n''est pas encore ouvert.' using errcode = 'P0002';
  end if;

  v_cle := extensions.digest('ip:' || coalesce(
    nullif(btrim(v_entetes ->> 'cf-connecting-ip'), ''),
    nullif(btrim(split_part(v_entetes ->> 'x-forwarded-for', ',', 1)), ''),
    'inconnue'
  ), 'sha256');

  -- Ménage : filet de secours de la tâche planifiée.
  delete from public.essais_enseignant e where e.depuis < now() - interval '1 hour';

  -- La ligne est verrouillée : des essais simultanés sont comptés un par un.
  insert into public.essais_enseignant (cle) values (v_cle) on conflict (cle) do nothing;
  select e.nombre into v_nombre from public.essais_enseignant e where e.cle = v_cle for update;
  if v_nombre >= 10 then
    raise exception 'Trop d''essais. Réessayez dans une heure.' using errcode = 'P0001';
  end if;

  if extensions.crypt(v_code, v_empreinte) = v_empreinte then
    -- Rien à retenir d'un enseignant accepté, sauf si des essais ont raté.
    delete from public.essais_enseignant e where e.cle = v_cle and e.nombre = 0;
    return true;
  end if;
  update public.essais_enseignant set nombre = nombre + 1 where cle = v_cle;
  return false;
end;
$$;

revoke execute on function public.verifier_code_enseignant(text) from public;
grant execute on function public.verifier_code_enseignant(text) to anon, authenticated;

-- ---------------------------------------------------------------------------
-- Changer le code (propriétaire de la base seulement)
-- ---------------------------------------------------------------------------

-- Dans l'éditeur SQL de Supabase : select public.changer_code_enseignant();
-- Le nouveau code ne s'affiche qu'une fois. L'ancien ne marche plus ; les
-- enseignants déjà inscrits gardent leur accès.
create function public.changer_code_enseignant()
returns text
language plpgsql
set search_path = ''
as $$
declare
  -- 32 signes, sans I, O, 0 ni 1 qui se confondent. 256 / 32 tombe juste :
  -- tous les signes ont la même chance.
  c_signes constant text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  v_octets bytea := extensions.gen_random_bytes(8);
  v_code text := '';
begin
  for i in 0..7 loop
    v_code := v_code || substr(c_signes, get_byte(v_octets, i) % 32 + 1, 1);
  end loop;
  insert into public.code_enseignant (empreinte)
  values (extensions.crypt(v_code, extensions.gen_salt('bf', 8)))
  on conflict (id) do update set empreinte = excluded.empreinte, modifie_le = now();
  return left(v_code, 4) || '-' || right(v_code, 4);
end;
$$;

revoke execute on function public.changer_code_enseignant() from public, anon, authenticated;

-- ---------------------------------------------------------------------------
-- Effacer les empreintes d'adresse IP en une heure (comme D46)
-- ---------------------------------------------------------------------------

select cron.schedule(
  'effacer-essais-enseignant',
  '*/5 * * * *',
  $$ delete from public.essais_enseignant where depuis < now() - interval '55 minutes' $$
);

-- Retour en arrière :
--   select cron.unschedule('effacer-essais-enseignant');
--   drop function public.verifier_code_enseignant(text), public.changer_code_enseignant();
--   drop table public.code_enseignant, public.essais_enseignant;
