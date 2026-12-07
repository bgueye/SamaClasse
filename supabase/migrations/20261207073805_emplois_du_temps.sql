-- Emploi du temps des enfants (D44, plan docs/PLAN_EMPLOI_DU_TEMPS.md).
--
-- Une ligne par cours : jour, heures, matière (ou libellé libre) et note
-- courte. Jamais de photo, de nom d'école ni de nom de professeur : un
-- emploi du temps dit où se trouve un enfant à chaque heure.
--
-- Accès :
-- * le parent lit et écrit les créneaux de ses enfants ;
-- * le téléphone lié d'un enfant (session anonyme, D32) lit seulement ;
-- * sans session (anon) : rien.

create table public.creneaux (
  id bigint generated always as identity primary key,
  -- Supprimer l'enfant (ou le compte du parent) efface son emploi du temps.
  enfant_id bigint not null references public.enfants(id) on delete cascade,
  -- 1 = lundi … 7 = dimanche, comme DateTime.weekday en Dart.
  jour smallint not null check (jour between 1 and 7),
  -- Heures locales, sans fuseau : celles affichées sur l'emploi du temps.
  debut time not null,
  fin time not null,
  -- Matière de l'application (lien vers ses leçons), ou libellé libre pour
  -- une matière absente (EPS, arabe).
  matiere_id smallint references public.matieres(id),
  libelle text check (libelle is null or char_length(btrim(libelle)) between 1 and 30),
  -- « Salle 07 », « Tous les 15 jours ».
  note text check (note is null or char_length(note) <= 40),
  constraint creneaux_heures check (fin > debut),
  -- Une case vide n'est pas enregistrée.
  constraint creneaux_contenu check (matiere_id is not null or libelle is not null),
  constraint creneaux_unique unique (enfant_id, jour, debut)
);

comment on table public.creneaux is
  'Emploi du temps des enfants (D44) : jour, heures, matière ou libellé, note courte. Visible du parent et du téléphone lié seulement.';

-- L'index de la contrainte unique commence par enfant_id : il sert aussi
-- aux lectures « tous les créneaux de cet enfant ». Index sur la clé
-- étrangère matiere_id, recommandé par le conseiller de performance.
create index creneaux_matiere_id_idx on public.creneaux (matiere_id);

alter table public.creneaux enable row level security;

-- Parent : tout sur les créneaux de ses enfants (même forme que lectures).
create policy "parent lit les creneaux de ses enfants" on public.creneaux
  for select to authenticated
  using (exists (select 1 from public.enfants e where e.id = enfant_id and e.parent_id = (select auth.uid())));
create policy "parent ajoute des creneaux a ses enfants" on public.creneaux
  for insert to authenticated
  with check (exists (select 1 from public.enfants e where e.id = enfant_id and e.parent_id = (select auth.uid())));
create policy "parent modifie les creneaux de ses enfants" on public.creneaux
  for update to authenticated
  using (exists (select 1 from public.enfants e where e.id = enfant_id and e.parent_id = (select auth.uid())))
  with check (exists (select 1 from public.enfants e where e.id = enfant_id and e.parent_id = (select auth.uid())));
create policy "parent supprime les creneaux de ses enfants" on public.creneaux
  for delete to authenticated
  using (exists (select 1 from public.enfants e where e.id = enfant_id and e.parent_id = (select auth.uid())));

-- Téléphone lié : lecture seule, pour son enfant.
create policy "appareil lit les creneaux de son enfant" on public.creneaux
  for select to authenticated
  using (enfant_id = (select public.enfant_de_cet_appareil()));

-- Une session anonyme n'écrit jamais d'emploi du temps. Règles
-- restrictives : elles s'ajoutent (ET) aux règles des parents.
create policy "pas de creneaux ecrits par une session anonyme (ajout)" on public.creneaux
  as restrictive for insert to authenticated with check (not public.est_anonyme());
create policy "pas de creneaux ecrits par une session anonyme (modification)" on public.creneaux
  as restrictive for update to authenticated using (not public.est_anonyme());
create policy "pas de creneaux ecrits par une session anonyme (suppression)" on public.creneaux
  as restrictive for delete to authenticated using (not public.est_anonyme());

revoke all on public.creneaux from anon;
revoke truncate on public.creneaux from authenticated;

-- Remplace d'un coup tout l'emploi du temps d'un enfant : suppression puis
-- insertion dans la même transaction, jamais d'état à moitié écrit.
-- security invoker : les règles RLS ci-dessus s'appliquent, la fonction ne
-- contourne rien. Un enfant d'un autre parent : rien n'est supprimé, et
-- l'insertion est refusée par la règle (erreur 42501).
-- p_creneaux : tableau JSON [{jour, debut, fin, matiere_id, libelle, note}].
create function public.enregistrer_emploi_du_temps(p_enfant_id bigint, p_creneaux jsonb)
returns void
language plpgsql
security invoker
set search_path = ''
as $$
begin
  if jsonb_typeof(p_creneaux) is distinct from 'array' then
    raise exception 'p_creneaux doit être un tableau JSON' using errcode = '22023';
  end if;
  delete from public.creneaux where enfant_id = p_enfant_id;
  insert into public.creneaux (enfant_id, jour, debut, fin, matiere_id, libelle, note)
  select p_enfant_id,
         (c ->> 'jour')::smallint,
         (c ->> 'debut')::time,
         (c ->> 'fin')::time,
         (c ->> 'matiere_id')::smallint,
         nullif(btrim(c ->> 'libelle'), ''),
         nullif(btrim(c ->> 'note'), '')
  from jsonb_array_elements(p_creneaux) as c;
end;
$$;

revoke execute on function public.enregistrer_emploi_du_temps(bigint, jsonb) from public, anon;
grant execute on function public.enregistrer_emploi_du_temps(bigint, jsonb) to authenticated;
