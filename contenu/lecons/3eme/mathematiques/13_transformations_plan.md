# Transformations du plan (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 13 « Transformations du plan » (`chapitre_id` 328, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Translations, symétries, rotations et leurs composées

## Objectifs

- Construire l’image d’une figure par une translation, une symétrie centrale, une symétrie orthogonale ou une rotation
- Connaître les propriétés de conservation de ces transformations
- Reconnaître la composée de deux translations et de deux symétries

## Introduction

Les motifs des tissus wax, des carreaux ou des broderies se répètent en glissant, en se retournant ou en tournant. Ces mouvements sont des **transformations** du plan. Elles déplacent les figures **sans les déformer**, et en enchaîner deux donne encore une transformation connue.

## Corps

Dans cette leçon, le vecteur AB s’écrit **→AB**.

## 1. Les transformations connues

| Transformation | Image M’ d’un point M |
|---|---|
| **Translation** de vecteur →u | →MM’ = →u |
| **Symétrie centrale** de centre O | O est le milieu de [MM’] |
| **Symétrie orthogonale** d’axe (D) | (D) est la médiatrice de [MM’] (si M n’est pas sur (D)) |
| **Rotation** de centre O et d’angle α | OM’ = OM et l’angle MOM’ mesure α, dans le sens donné |

*Remarques :*

- par la translation de vecteur →AB, l’image de A est B ;
- si I est le milieu de [AB], A est l’image de B par la symétrie de centre I ;
- par une rotation de centre O, l’image de O est O lui-même ;
- une symétrie centrale de centre O est une rotation de centre O et d’angle 180°.

*[Schéma : un triangle et ses images par une translation, une symétrie centrale, une symétrie orthogonale et une rotation de 90°]*

## 2. Propriétés communes

Ces quatre transformations **conservent** :

- les **longueurs** (ce sont des isométries) ;
- les **mesures d’angles** ;
- l’**alignement** des points ;
- le **parallélisme** ;
- les **aires**.

L’image d’une droite est une **droite**, l’image d’un cercle de centre C et de rayon r est un **cercle** de centre C’ (image de C) et de **même rayon**.

> **NB :** une translation et une symétrie centrale transforment une droite en une droite **parallèle** ; une rotation (d’angle autre que 180°) ou une symétrie orthogonale, **en général non**.

## 3. Composée de deux translations

> **Propriété.** La translation de vecteur →u suivie de la translation de vecteur →v est la **translation de vecteur →u + →v**.

C’est la relation de Chasles : si →MM₁ = →u et →M₁M’ = →v, alors →MM’ = →u + →v.

## 4. Composée de deux symétries orthogonales

Soit s₁ la symétrie d’axe (D₁) et s₂ celle d’axe (D₂). On applique s₁ puis s₂.

| Position des axes | Composée |
|---|---|
| (D₁) et (D₂) **parallèles** | une **translation**, de vecteur perpendiculaire aux axes et de longueur **double** de la distance entre eux |
| (D₁) et (D₂) **perpendiculaires** en O | la **symétrie centrale** de centre O |
| (D₁) et (D₂) **sécantes** en O | une **rotation** de centre O, d’angle **double** de l’angle formé par les axes |

*Exemple :* deux axes parallèles distants de 3 cm donnent une translation de 6 cm.

## 5. Composée de deux symétries centrales

> **Propriété.** La symétrie de centre A suivie de la symétrie de centre B est la **translation de vecteur 2→AB**.

*[Schéma : un point M, son image M₁ par la symétrie de centre A, puis M’ par la symétrie de centre B]*

## À retenir

```json
[
  {"notion": "Translation", "essentiel": "→MM’ = →u ; elle transforme une droite en une droite parallèle"},
  {"notion": "Symétries", "essentiel": "Centrale : O milieu de [MM’] ; orthogonale : l’axe est la médiatrice de [MM’]"},
  {"notion": "Rotation", "essentiel": "OM’ = OM et l’angle MOM’ vaut α ; l’image du centre est le centre"},
  {"notion": "Conservation", "essentiel": "Longueurs, angles, alignement, parallélisme, aires"},
  {"notion": "Deux translations", "essentiel": "Translation de vecteur →u + →v"},
  {"notion": "Deux symétries orthogonales", "essentiel": "Axes parallèles : translation ; perpendiculaires : symétrie centrale ; sécantes : rotation"},
  {"notion": "Deux symétries centrales", "essentiel": "Centres A puis B : translation de vecteur 2→AB"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La translation de vecteur →u suivie de la translation de vecteur →v est la translation de vecteur →u + →v.",
      "Une rotation transforme toujours une droite en une droite qui lui est parallèle.",
      "Par une rotation de centre A, l’image du point A est A lui-même.",
      "Si (D) et (D’) sont perpendiculaires, la symétrie d’axe (D) suivie de celle d’axe (D’) est une symétrie centrale.",
      "Si (D) et (D’) sont sécantes, la symétrie d’axe (D) suivie de celle d’axe (D’) est une translation."
    ]},
    "reponse": [true, false, true, true, false],
    "corrige": "1. Vrai. 2. Faux : seulement pour un angle de 180°. 3. Vrai. 4. Vrai : la symétrie de centre le point d’intersection. 5. Faux : c’est une rotation.",
    "indice": "Relis « Deux symétries orthogonales » dans À retenir."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "L’image de B par la translation de vecteur →AB est le point B’ tel que :", "choix": ["→BB’ = →AB", "→AB’ = →AB", "B’ = A"]},
      {"q": "Si I est le milieu de [AB], A est l’image de B par :", "choix": ["la symétrie de centre I", "la translation de vecteur →AB", "la symétrie d’axe (AB)"]},
      {"q": "Un carré de centre O est sa propre image par la rotation de centre O et d’angle :", "choix": ["45°", "90°", "60°"]}
    ]},
    "reponse": [0, 0, 1],
    "corrige": "1. →BB’ = →AB par définition de la translation. 2. I est le milieu de [AB] : symétrie de centre I. 3. Les sommets d’un carré se correspondent par un quart de tour : 90°.",
    "indice": "Relis le tableau de la partie 1."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux droites parallèles (D₁) et (D₂) sont distantes de 2,5 cm. Quelle est la longueur du vecteur de la translation obtenue en appliquant la symétrie d’axe (D₁) puis celle d’axe (D₂) ? (en cm)",
    "donnees": null,
    "reponse": {"longueur_cm": 5},
    "corrige": "La composée est une translation de vecteur perpendiculaire aux axes, de longueur double de leur distance : 2 × 2,5 = 5 cm.",
    "indice": "La longueur du vecteur est le double de la distance entre les axes."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux axes (D₁) et (D₂) se coupent en O et forment un angle de 35°. Quel est l’angle de la rotation obtenue en appliquant la symétrie d’axe (D₁) puis celle d’axe (D₂) ? (en degrés)",
    "donnees": null,
    "reponse": {"angle_degres": 70},
    "corrige": "La composée est une rotation de centre O d’angle double de l’angle des axes : 2 × 35° = 70°.",
    "indice": "L’angle de la rotation est le double de l’angle formé par les deux axes."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Awa applique à un triangle la symétrie de centre A, puis la symétrie de centre B, avec AB = 4 cm. Elle dit : « Le triangle final est le triangle de départ tourné d’un demi-tour. » A-t-elle raison ? Décris précisément la transformation obtenue.",
    "donnees": null,
    "reponse": null,
    "corrige": "Non. Chaque symétrie centrale est un demi-tour, mais deux demi-tours de centres différents donnent une translation : celle de vecteur 2→AB. Le triangle final a la même orientation que le triangle de départ, glissé de 8 cm dans la direction et le sens de A vers B.",
    "indice": "Relis « Deux symétries centrales » dans À retenir."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Transformations du plan » : translations, rotations, composées de symétries) ; aucun cours rédigé trouvé en ligne pour ce chapitre.
- Rédaction originale. Les deux premiers exercices reprennent des affirmations d’exercices du fascicule.

## Points à vérifier

```json
[
  "Aucune source de cours trouvée : contenu exact du chapitre (composées, rotations) à confirmer avec un cahier ou un enseignant.",
  "La composée de deux symétries centrales est-elle au programme de 3ème ?",
  "Deux schémas à dessiner (images d’un triangle, composée de deux symétries centrales)."
]
```
