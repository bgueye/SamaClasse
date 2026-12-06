-- Migration programmes_partages (option B, D40) — appliquée le 06/12/2026 avec l’accord de Bocar
--
-- But : un programme (liste de chapitres d'une matière) peut servir à
-- plusieurs classes (séries d'une même année). Les chapitres, et donc les
-- leçons et les exercices, sont rangés une seule fois, sous le programme.
--
--   classes ─< classes_programmes >─ programmes ─< chapitres ─< lecons
--                (classe, matière)       │
--                                      matieres
--
-- Transition en deux temps, pour ne pas casser les applications déjà
-- installées (elles lisent chapitres.classe_id et matieres_par_classe) :
--   1. cette migration ajoute programmes et liens, garde chapitres.classe_id
--      (devenu facultatif) et chapitres.matiere_id, et recalcule la vue avec
--      les mêmes colonnes ;
--   2. plus tard, une fois la nouvelle application partout, une seconde
--      migration retire chapitres.classe_id.

-- 1. Programmes ----------------------------------------------------------
create table public.programmes (
  id          smallint generated always as identity primary key,
  matiere_id  smallint not null references public.matieres(id) on delete restrict,
  -- Pour les rédacteurs : « Mathématiques, Terminale S1 et S3 ». Jamais
  -- affiché aux élèves (ils voient leur classe et la matière).
  libelle     text not null unique check (char_length(libelle) between 3 and 120),
  source_id   smallint references public.sources(id) on delete set null,
  remarque    text,                       -- note interne, jamais affichée aux élèves
  -- Cible de la clé composée des chapitres et des liens : garantit que la
  -- matière d'un chapitre ou d'un lien est celle de son programme.
  unique (id, matiere_id)
);
create index programmes_matiere_idx on public.programmes (matiere_id);
create index programmes_source_idx on public.programmes (source_id);

-- 2. Liens classe ↔ programme ------------------------------------------
-- Une classe a au plus un programme par matière (clé primaire
-- classe + matière) ; un programme peut servir à plusieurs classes.
create table public.classes_programmes (
  classe_id    smallint not null references public.classes(id) on delete restrict,
  matiere_id   smallint not null,
  programme_id smallint not null,
  primary key (classe_id, matiere_id),
  foreign key (programme_id, matiere_id) references public.programmes (id, matiere_id) on delete restrict
);
create index classes_programmes_programme_idx on public.classes_programmes (programme_id, matiere_id);

-- 3. Reprise de l'existant : un programme par couple (classe, matière) ---
-- 18 programmes aujourd'hui (9 matières en 4ème, 9 en Seconde L).
insert into public.programmes (matiere_id, libelle)
select distinct ch.matiere_id, m.nom || ', ' || c.libelle
from public.chapitres ch
join public.classes c on c.id = ch.classe_id
join public.matieres m on m.id = ch.matiere_id;

insert into public.classes_programmes (classe_id, matiere_id, programme_id)
select distinct ch.classe_id, ch.matiere_id, p.id
from public.chapitres ch
join public.classes c on c.id = ch.classe_id
join public.matieres m on m.id = ch.matiere_id
join public.programmes p on p.libelle = m.nom || ', ' || c.libelle;

-- 4. Chapitres rattachés à leur programme ---------------------------------
alter table public.chapitres add column programme_id smallint;

update public.chapitres ch
set programme_id = cp.programme_id
from public.classes_programmes cp
where cp.classe_id = ch.classe_id and cp.matiere_id = ch.matiere_id;

alter table public.chapitres
  alter column programme_id set not null,
  add constraint chapitres_programme_fkey
    foreign key (programme_id, matiere_id) references public.programmes (id, matiere_id) on delete restrict,
  -- Numéro unique dans le programme (et non plus dans classe + matière).
  drop constraint chapitres_classe_id_matiere_id_numero_key,
  add constraint chapitres_programme_numero_key unique (programme_id, numero),
  -- Transition : rempli pour les chapitres d'un programme propre à une
  -- seule classe, vide pour un programme partagé. À retirer à l'étape 2.
  alter column classe_id drop not null;

drop index if exists public.chapitres_classe_matiere_idx;
create index chapitres_classe_idx on public.chapitres (classe_id);
comment on column public.chapitres.classe_id is
  'Obsolète (D40, option B) : utiliser programme_id et classes_programmes. Retiré après la transition.';

-- 5. Vue des matières d'une classe : mêmes colonnes, calculée par programme
create or replace view public.matieres_par_classe with (security_invoker = true) as
select cp.classe_id,
       m.id   as matiere_id,
       m.slug,
       m.nom,
       count(distinct ch.id) as nb_chapitres,
       count(distinct l.id) filter (where l.statut = 'publiee') as nb_lecons
from public.classes_programmes cp
join public.programmes p on p.id = cp.programme_id
join public.matieres m on m.id = p.matiere_id
left join public.chapitres ch on ch.programme_id = p.id
left join public.lecons l on l.chapitre_id = ch.id
group by cp.classe_id, m.id, m.slug, m.nom;

-- 6. Règles RLS : lecture publique, comme classes, matières et chapitres ---
-- Aucune règle d'écriture : le programme ne s'écrit qu'en SQL, par Bocar
-- (ou Claude Code avec son accord), comme aujourd'hui pour les chapitres.
alter table public.programmes enable row level security;
alter table public.classes_programmes enable row level security;

create policy "lecture publique" on public.programmes
  for select to anon, authenticated using (true);
create policy "lecture publique" on public.classes_programmes
  for select to anon, authenticated using (true);
