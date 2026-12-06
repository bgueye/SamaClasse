-- Migration chapitres_sans_classe (D42, seconde étape de la transition)
--
-- Les programmes partagés (migration programmes_partages) ont rendu
-- chapitres.classe_id obsolète : la classe d'un chapitre se lit par son
-- programme (classes_programmes). La colonne avait été gardée, facultative,
-- le temps que la nouvelle application soit partout (site et téléphone de
-- Bocar, vérifiés le 06/12/2026). On la retire, avec son index ; la clé
-- étrangère vers classes part avec elle.
--
-- Effet sur les règles RLS : aucun (aucune règle, fonction ni vue ne lit
-- cette colonne ; matieres_par_classe passe par classes_programmes).

drop index if exists public.chapitres_classe_idx;
alter table public.chapitres drop column classe_id;
