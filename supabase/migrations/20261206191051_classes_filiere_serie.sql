-- Type d'enseignement et série de chaque classe, pour ranger le choix de
-- classe par type (onglets), puis par série (D43).
alter table public.classes
  add column filiere text not null default 'generale'
    check (filiere in ('generale', 'franco_arabe', 'technique')),
  add column serie text;

comment on column public.classes.filiere is
  'Type d''enseignement : generale, franco_arabe ou technique (D43).';
comment on column public.classes.serie is
  'Série du lycée servant au regroupement (L, S ; plus tard STEG, STIDD…), vide au collège (D43).';

update public.classes set filiere = 'franco_arabe'
  where code in ('2nde-LAR', '2nde-SA', '1ere-LAR', '1ere-S1A', '1ere-S2A', 'tle-LAR', 'tle-S1A', 'tle-S2A');
update public.classes set serie = 'L'
  where code in ('2nde-L', '1ere-L1', '1ere-L2', 'tle-L1', 'tle-L2', '2nde-LAR', '1ere-LAR', 'tle-LAR');
update public.classes set serie = 'S'
  where code in ('2nde-S', '1ere-S1', '1ere-S2', 'tle-S1', 'tle-S2', '2nde-SA', '1ere-S1A', '1ere-S2A', 'tle-S1A', 'tle-S2A');
