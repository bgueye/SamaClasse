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
- Plusieurs sources nouvelles : `Nouvelle source [<mot-clé>] : « … » (url),
  fiabilité « … »`, le mot-clé servant ensuite dans les sections.
- Une matière pas encore en base : `Nouvelle matière : « <Nom> » (`<slug>`)`,
  et sa couleur dans `lib/core/theme/matieres.dart` (vérifiée par
  `test/core/matieres_test.dart`).
- Une matière sans source s'écrit avec un titre de section sans
  « N chapitres » : elle est ignorée.

## Écrire en base

```powershell
# Une classe
dart run tool/programmes/generer_requete.dart contenu/programmes/3eme.md --code 3e --libelle 3ème --cycle moyen --ordre 10 > requete.sql
# Plusieurs séries d'une même année : chaque section se termine par [L1, L2…]
dart run tool/programmes/generer_requete.dart contenu/programmes/premiere.md --classes "1ere-L1=Première L1,1ere-L2=Première L2,1ere-S1=Première S1,1ere-S2=Première S2" --cycle secondaire --ordre 12 > requete.sql
```

La requête est relue, testée dans un bloc `do $$ … $$` terminé par
`raise exception` (rien n'est gardé), puis appliquée avec l'accord de Bocar.
Les séries d'une même année ont le même `ordre` (D40).

## Règles de choix des sources

- Un fascicule ADEM-Dakar (ministère) prime sur un site privé ; un
  chapitre cité par un seul site privé n'est pas repris.
- **Nomad Education, langues vivantes** : quand une page affiche
  « ⚠ En attendant tes contenus d'anglais (ou d'espagnol), nous te
  proposons ceux du programme français », ses thèmes « Cultures et
  civilisations… » (« Langage et communication », « École et société »,
  « Voyager », « À la rencontre d'autres cultures ») viennent du programme
  **français** : ne pas les reprendre. Seule l'« Étude de la langue » est
  gardée, au statut `a_valider` (correction du 06/12/2026 sur la 3ème et la
  5ème).
- Les « Programmes éducatifs » hébergés sur apprendre.auf.org sont
  ivoiriens : ne pas les utiliser.
