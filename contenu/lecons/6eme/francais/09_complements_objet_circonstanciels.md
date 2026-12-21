# Le groupe verbal : les compléments d’objet et les compléments circonstanciels (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 9 « Le groupe verbal : les compléments d’objet et les compléments circonstanciels » (`chapitre_id` 888)
- Statut prévu : `a_verifier`

## Titre

Le groupe verbal : les compléments d’objet et les compléments circonstanciels

## Objectifs

- Reconnaître le complément d’objet direct (COD) et le complément d’objet indirect (COI)
- Reconnaître le complément d’objet second (COS)
- Identifier les principaux compléments circonstanciels
- Distinguer complément d’objet et complément circonstanciel

## Introduction

« Il cherche **du travail**. » « Elle pense **à sa camarade**. » « Des enfants jouent **à la plage**. » Ces trois groupes complètent le verbe, mais pas de la même façon. Les deux premiers sont des **compléments d’objet** ; le troisième est un **complément circonstanciel** : il indique une circonstance, ici le lieu.

## Corps

## 1. Le complément d’objet direct (COD)

Il complète le verbe **sans préposition**. On le trouve avec la question **qui ?** ou **quoi ?** posée après le verbe.

*Il cherche **du travail**.* → Il cherche quoi ? du travail : COD de « cherche ».

## 2. Le complément d’objet indirect (COI)

Il complète le verbe **avec une préposition** (à, de…). On le trouve avec la question **à qui ? à quoi ? de qui ? de quoi ?**

*Elle pense **à sa camarade**.* → Elle pense à qui ? à sa camarade : COI de « pense ».
*Il parle **de son voyage**.* → COI de « parle ».

## 3. Le complément d’objet second (COS)

Quand un verbe a **à la fois** un COD et un COI, le COI s’appelle **complément d’objet second** (COS).

*Elle offre **des étrennes** (COD) **aux enfants** (COS).*

## 4. La nature des compléments d’objet

| Nature | Exemple |
| --- | --- |
| nom ou groupe nominal | Il parle **de la lutte**. |
| pronom | Elle **lui** lance un défi. Je **la** vois. |
| verbe à l’infinitif | Nous aimons **chanter**. |

Le complément d’objet fait partie du **groupe verbal** : en général, on ne peut ni le supprimer ni le déplacer.

## 5. Les compléments circonstanciels (CC)

Ils indiquent les **circonstances** de l’action. On peut souvent les **supprimer** et les **déplacer**.

| Complément circonstanciel | Question | Exemple |
| --- | --- | --- |
| de lieu | où ? | Des enfants jouent **à la plage**. |
| de temps | quand ? | Mon père rentre toujours **tard**. |
| de manière | comment ? | Elle s’exprime **couramment** en anglais. |
| de cause | pourquoi ? | Elle a gagné ce concours **grâce à son éloquence**. |
| de but | dans quel but ? | Elles se forment **pour mieux servir**. |
| de moyen | avec quoi ? | Il écrit **avec un stylo rouge**. |

## 6. COD ou CC ?

*Il mange **une mangue**.* (il mange quoi ? → COD)
*Il mange **à midi**.* (il mange quand ? → CC de temps)

On ne peut pas déplacer le COD : « Une mangue, il mange » n’est pas correct. On peut déplacer le CC : « À midi, il mange. »

## À retenir

```json
[
  {"notion": "COD", "essentiel": "Sans préposition ; verbe + qui ? quoi ? : Il cherche du travail"},
  {"notion": "COI", "essentiel": "Avec à, de ; verbe + à qui ? de quoi ? : Elle pense à sa camarade"},
  {"notion": "COS", "essentiel": "Le COI d’un verbe qui a déjà un COD : offrir des étrennes aux enfants"},
  {"notion": "Compléments circonstanciels", "essentiel": "Lieu (où ?), temps (quand ?), manière (comment ?), cause (pourquoi ?), but, moyen"},
  {"notion": "Test", "essentiel": "Le CC se supprime et se déplace ; le complément d’objet, en général, non"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la fonction du groupe souligné (en majuscules) ?",
    "donnees": {"questions": [
      {"q": "Awa prépare LE DÉJEUNER.", "choix": ["COD", "COI", "CC de temps"]},
      {"q": "Je téléphone À MA TANTE.", "choix": ["COD", "COI", "CC de lieu"]},
      {"q": "Nous partirons DEMAIN.", "choix": ["COD", "COI", "CC de temps"]},
      {"q": "Le maître explique la leçon AUX ÉLÈVES.", "choix": ["COD", "COS", "CC de lieu"]}
    ]},
    "reponse": [0, 1, 2, 1],
    "corrige": "1. COD : prépare quoi ? 2. COI : téléphone à qui ? 3. CC de temps : partirons quand ? 4. COS : le verbe a déjà un COD (la leçon).",
    "indice": "Pose les questions quoi ?, à qui ?, quand ?"
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque complément circonstanciel souligné (en majuscules) à sa sorte.",
    "donnees": {"gauche": ["Il pleut À ZIGUINCHOR.", "Elle marche LENTEMENT.", "Il est absent À CAUSE DE LA FIÈVRE.", "Nous révisons POUR RÉUSSIR.", "Ils se lèvent À L’AUBE."], "droite": ["but", "temps", "lieu", "cause", "manière"]},
    "reponse": {"Il pleut À ZIGUINCHOR.": "lieu", "Elle marche LENTEMENT.": "manière", "Il est absent À CAUSE DE LA FIÈVRE.": "cause", "Nous révisons POUR RÉUSSIR.": "but", "Ils se lèvent À L’AUBE.": "temps"},
    "corrige": "à Ziguinchor : lieu (où ?) ; lentement : manière (comment ?) ; à cause de la fièvre : cause (pourquoi ?) ; pour réussir : but (dans quel but ?) ; à l’aube : temps (quand ?).",
    "indice": "Où ? comment ? pourquoi ? dans quel but ? quand ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Dans la phrase « Chaque soir, ma grand-mère raconte des contes à ses petits-enfants dans la cour. », classe les groupes : Chaque soir, des contes, à ses petits-enfants, dans la cour.",
    "donnees": {"categories": {"objet": "Complément d’objet (COD ou COS)", "circonstanciel": "Complément circonstanciel"}},
    "reponse": {"objet": ["des contes", "à ses petits-enfants"], "circonstanciel": ["Chaque soir", "dans la cour"]},
    "corrige": "Compléments d’objet : « des contes » (COD : raconte quoi ?), « à ses petits-enfants » (COS : raconte à qui ?). Compléments circonstanciels : « Chaque soir » (temps), « dans la cour » (lieu) ; on peut les supprimer ou les déplacer.",
    "indice": "Essaie de supprimer chaque groupe."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Le COD est introduit par une préposition.", "Dans « Nous aimons danser », « danser » est COD.", "Un complément circonstanciel peut souvent être déplacé.", "Dans « Elle lui donne un cadeau », « lui » est COS."]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : le COD n’a pas de préposition ; c’est le COI qui en a une. 2. Vrai : aimons quoi ? danser (infinitif). 3. Vrai. 4. Vrai : « lui » = à elle ou à lui, et le verbe a déjà un COD (un cadeau).",
    "indice": "COD : sans préposition."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Complète la phrase « Le pêcheur répare. » pour obtenir une phrase longue : ajoute un COD, puis un complément circonstanciel de lieu, de temps et de manière. Écris la phrase et souligne (avec des majuscules) chaque complément en donnant sa fonction.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Le matin, le pêcheur répare SON FILET (COD) SOIGNEUSEMENT (CC de manière) SUR LA PLAGE (CC de lieu). » avec « LE MATIN » (CC de temps). Toute phrase correcte avec les quatre compléments est acceptée.",
    "indice": "Répare quoi ? où ? quand ? comment ?"
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le groupe verbal : les compléments d’objet et les compléments circonstanciels ».
- Rédaction originale, aucun passage recopié ; les définitions et plusieurs exemples (du travail, à sa camarade, les étrennes, la plage) reprennent les situations de la source.
- Erreur de la source non reprise : « Elle s’expriment couramment en anglais » (corrigé en « Elle s’exprime »).
- Les CC de conséquence et d’opposition de la source ne sont pas repris, jugés difficiles pour la 6ème ; le CC de moyen est ajouté.

## Points à vérifier

```json
[
  "Les compléments circonstanciels de conséquence et d’opposition, présents dans la source, sont-ils au programme de 6ème ?",
  "Le cahier emploie-t-il le terme « COS » ou « complément d’attribution » ?"
]
```
