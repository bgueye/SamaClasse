-- Index de la clé composée chapitres (programme_id, matiere_id) → programmes,
-- relevé par le conseiller de performance après programmes_partages (D42).
-- Sans effet sur les règles RLS. Appliquée le 06/12/2026 avec l'accord de Bocar.
create index chapitres_programme_matiere_idx on public.chapitres (programme_id, matiere_id);
