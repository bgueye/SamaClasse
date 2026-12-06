# Programmes des classes (phase 6, D40)

Brouillons du programme d'une classe (`<classe>.md`), à relire par Bocar
**avant** toute écriture en base. Un brouillon validé reste la référence de
ce qui a été ajouté.

## Format

- Une section par matière :
  `## <Nom de la matière> : N chapitres, `<statut>` (<Source>)`, où
  `<statut>` est une valeur de `statut_programme` et `<Source>` vaut `ADEM`
  (ou `Sunudaara`, `SVT 2016` : sources déjà en base) ou `Nomad` (source nouvelle, déclarée par une ligne
  `Nouvelle source : « … » (url), fiabilité « … »`).
- Sous chaque section, un tableau `| N° | Partie | Titre |`, numéros 1 à N.
- Une matière dont le programme est celui d'une autre classe (D42) :
  `## <Matière> : partagé avec « <Libellé de l'autre classe> »`. Le
  programme existant est renommé (« Histoire, Seconde L et S ») et relié à
  la nouvelle classe ; ses chapitres et ses leçons servent aux deux.
- Une matière sans source s'écrit avec un titre de section sans
  « N chapitres » : elle est ignorée.

## Écrire en base

```powershell
dart run tool/programmes/generer_requete.dart contenu/programmes/3eme.md --code 3e --libelle 3ème --cycle moyen --ordre 10 > requete.sql
```

La requête est relue, testée dans un bloc `do $$ … $$` terminé par
`raise exception` (rien n'est gardé), puis appliquée avec l'accord de Bocar.
Les séries d'une même année ont le même `ordre` (D40).
