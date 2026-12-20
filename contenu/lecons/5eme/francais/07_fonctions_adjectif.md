# Les fonctions de l’adjectif qualificatif (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 7 « Les fonctions de l’adjectif qualificatif » (`chapitre_id` 659)
- Statut prévu : `a_verifier`

## Titre

Les fonctions de l’adjectif qualificatif

## Objectifs

- Reconnaître l’adjectif épithète, liée ou détachée
- Reconnaître l’adjectif attribut du sujet et attribut du COD
- Distinguer l’épithète de l’attribut du COD
- Savoir que la place de l’adjectif peut changer le sens

## Introduction

« Monsieur Ali est un homme maigre, solide comme sa barque. » Dans un portrait, les adjectifs qualificatifs disent à quoi ressemble une personne ou une chose. Selon leur place et leur lien avec le nom, ils n’ont pas la même **fonction**.

## Corps

## 1. L’adjectif épithète

L’adjectif est **épithète** quand il est placé **directement** à côté du nom, à l’intérieur du groupe nominal, sans verbe entre eux.

- Il peut être **après** le nom (postposé) : *une contribution **riche**.*
- Il peut être **avant** le nom (antéposé) : *une **riche** contribution.*

Il peut être **supprimé** sans que la phrase perde son sens général.

**La place change parfois le sens** :

- *mon **propre** habit* (qui m’appartient) / *mon habit **propre*** (pas sale) ;
- *un **grand** homme* (célèbre) / *un homme **grand*** (de grande taille) ;
- *un **pauvre** homme* (malheureux) / *un homme **pauvre*** (sans argent).

## 2. L’épithète détachée

Quand l’adjectif est **séparé du nom par une virgule**, on parle d’**épithète détachée** (ou d’adjectif en apposition). Il peut se déplacer dans la phrase.

*Awa, **souriante**, reçoit son prix. **Courageuses**, les joueuses ont gagné tous leurs matchs.*

## 3. L’adjectif attribut

- **Attribut du sujet** : il est relié au sujet par le verbe **être** ou un **verbe d’état** (devenir, paraître, sembler, rester, demeurer, avoir l’air, se sentir…). *Elles sont **gentilles**. Il a l’air **sérieux**.* On ne peut pas le supprimer.
- **Attribut du COD** : il donne une qualité au COD, après un verbe de jugement, de perception ou de transformation (trouver, juger, croire, rendre, voir, nommer, déclarer…). *Je trouve ce jeu **dangereux**.* (ce jeu : COD ; dangereux : attribut du COD)

## 4. Épithète ou attribut du COD ?

Les deux sont placés juste après un nom COD. Deux tests permettent de les distinguer :

1. **La suppression** : si on supprime l’adjectif et que le sens de la phrase change, c’est un attribut du COD. *Je trouve ce jeu dangereux → Je trouve ce jeu* (le sens change : attribut). *Je joue à un jeu dangereux → Je joue à un jeu* (le sens reste : épithète).
2. **La transformation avec « que … est »** : *Je trouve **que** ce jeu **est** dangereux* : l’adjectif devient attribut du sujet, donc c’était un attribut du COD.

Dans tous les cas, l’adjectif **s’accorde** en genre et en nombre avec le nom qu’il qualifie.

## À retenir

```json
[
  {"notion": "Épithète", "essentiel": "Directement liée au nom, avant ou après : une riche contribution, une contribution riche"},
  {"notion": "Épithète détachée", "essentiel": "Séparée du nom par une virgule : Awa, souriante, reçoit son prix"},
  {"notion": "Attribut du sujet", "essentiel": "Après être ou un verbe d’état : elles sont gentilles"},
  {"notion": "Attribut du COD", "essentiel": "Après trouver, juger, rendre, nommer… : je trouve ce jeu dangereux"},
  {"notion": "Test", "essentiel": "Si la suppression de l’adjectif change le sens de la phrase, c’est un attribut du COD"},
  {"notion": "Place et sens", "essentiel": "Mon propre habit / mon habit propre ; un grand homme / un homme grand"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la fonction de l’adjectif entre guillemets ?",
    "donnees": {"questions": [
      {"q": "Le serpent est « venimeux ».", "choix": ["épithète", "attribut du sujet", "attribut du COD"]},
      {"q": "Un enfant « turbulent » dérange la foule.", "choix": ["épithète", "attribut du sujet", "attribut du COD"]},
      {"q": "Je trouve la classe « propre ».", "choix": ["épithète", "attribut du sujet", "attribut du COD"]},
      {"q": "« Fatigués », les marcheurs s’arrêtent sous un arbre.", "choix": ["épithète détachée", "attribut du sujet", "attribut du COD"]}
    ]},
    "reponse": [1, 0, 2, 0],
    "corrige": "1. Attribut du sujet, après « est ». 2. Épithète de « enfant ». 3. Attribut du COD « la classe », après « trouver » (je trouve que la classe est propre). 4. Épithète détachée de « marcheurs », séparée par une virgule.",
    "indice": "Y a-t-il un verbe entre le nom et l’adjectif ? Lequel ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Dans ce portrait, classe les adjectifs « maigre », « lent », « gros », « noires », « excellent » : « Monsieur Ali est maigre et lent. Il a un gros nez. Ses dents sont noires. C’est un excellent pêcheur. »",
    "donnees": {"categories": {"epithete": "Épithète", "attribut": "Attribut du sujet"}},
    "reponse": {"epithete": ["gros", "excellent"], "attribut": ["maigre", "lent", "noires"]},
    "corrige": "Épithètes : gros (nez), excellent (pêcheur). Attributs du sujet : maigre et lent (Monsieur Ali est…), noires (ses dents sont…).",
    "indice": "L’attribut du sujet vient après le verbe « être » ; l’épithète est collée au nom."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Il a l’air sérieux », « sérieux » est attribut du sujet.",
      "« Mon propre habit » et « mon habit propre » ont le même sens.",
      "Dans « La pluie a rendu la route glissante », « glissante » est attribut du COD.",
      "Une épithète ne peut jamais être placée avant le nom."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : « avoir l’air » est un verbe d’état. 2. Faux : « propre » avant le nom veut dire qui m’appartient, après le nom, qui n’est pas sale. 3. Vrai : sans l’adjectif, « La pluie a rendu la route » n’a plus de sens. 4. Faux : une riche contribution.",
    "indice": "Pour l’attribut du COD, supprime l’adjectif : la phrase veut-elle encore dire la même chose ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Épithète ou attribut du COD ? Applique le test de la suppression.",
    "donnees": {"questions": [
      {"q": "J’ai acheté un pagne « coloré ».", "choix": ["épithète", "attribut du COD"]},
      {"q": "Les juges ont déclaré le lutteur « vainqueur ».", "choix": ["épithète", "attribut du COD"]},
      {"q": "Je crois cet homme « honnête ».", "choix": ["épithète", "attribut du COD"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Épithète : « J’ai acheté un pagne » garde son sens. 2. Attribut du COD : « Les juges ont déclaré le lutteur » ne veut plus rien dire. 3. Attribut du COD : je crois que cet homme est honnête.",
    "indice": "Supprime l’adjectif, puis essaie la phrase « … que … est … »."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Écris le portrait d’une personne de ton entourage en 4 ou 5 phrases. Tu emploieras au moins deux adjectifs épithètes, un adjectif attribut du sujet et un adjectif épithète détachée. Souligne-les et indique leur fonction.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Ma grand-mère est une femme petite (épithète) mais énergique (épithète). Elle paraît sévère (attribut du sujet) au premier regard. Pourtant, elle a un cœur généreux (épithète). Souriante (épithète détachée), elle accueille chaque visiteur avec un verre de bissap. » Vérifie que chaque adjectif s’accorde avec le nom qu’il qualifie.",
    "indice": "Pour l’attribut, utilise être, paraître ou avoir l’air ; pour l’épithète détachée, une virgule."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les fonctions de l’adjectif qualificatif » ; fascicule ADEM-Dakar de français (collège), exercices 6 (serpent venimeux, enfant turbulent, classe propre) et 38 (portrait de Monsieur Ali, adapté).
- Rédaction originale, aucun passage recopié. Nomad écrit « Pour distinguer l’attribut du sujet de l’épithète » là où il s’agit de l’attribut du COD ; la leçon donne la bonne formulation.

## Points à vérifier

```json
[
  "Le cahier dit-il « épithète détachée » ou « adjectif mis en apposition » ?",
  "Les exemples « grand homme / homme grand » et « pauvre homme / homme pauvre » sont-ils vus en 5ème ?"
]
```
