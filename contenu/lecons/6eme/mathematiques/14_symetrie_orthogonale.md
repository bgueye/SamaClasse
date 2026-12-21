# Symétrie orthogonale par rapport à une droite donnée (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 14 « Symétrie orthogonale par rapport à une droite donnée » (`chapitre_id` 862, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La symétrie orthogonale

## Objectifs

- Construire le symétrique d’un point par rapport à une droite
- Connaître les propriétés de la symétrie orthogonale
- Construire le symétrique d’un segment, d’une droite, d’un cercle
- Trouver les axes de symétrie d’une figure

## Introduction

Plie une feuille en deux après avoir fait une tache d’encre d’un côté : la tache se dédouble de l’autre côté du pli. Les deux taches sont **symétriques** par rapport à la ligne de pliage. La symétrie orthogonale, c’est ce pliage, fait avec précision à la règle et à l’équerre.

## Corps

## 1. Le symétrique d’un point

> Le point M′ est le **symétrique** du point M par rapport à la droite (D) si **(D) est la médiatrice du segment [MM′]**.

Cela veut dire que (MM′) est **perpendiculaire** à (D) et que (D) coupe [MM′] en son **milieu**.

- Un point **situé sur (D)** est son propre symétrique.
- La droite (D) s’appelle l’**axe de symétrie**.

*[Schéma : une droite (D) verticale, un point M à gauche, la perpendiculaire à (D) passant par M qui coupe (D) en I, et le point M′ à droite tel que IM = IM′, avec le codage de l’angle droit et des deux longueurs égales]*

## 2. Construire le symétrique d’un point

**À la règle et à l’équerre** :
1. on trace la perpendiculaire à (D) passant par M ; elle coupe (D) en I ;
2. on reporte la longueur MI de l’autre côté de (D) : on place M′ tel que **IM′ = IM**.

**Au compas** : on prend deux points A et B sur (D) ; on trace l’arc de centre A passant par M, puis l’arc de centre B passant par M ; ces deux arcs se recoupent de l’autre côté de (D) en M′.

## 3. Propriétés

La symétrie orthogonale **conserve** :
- les **longueurs** : le symétrique d’un segment est un segment **de même longueur** ;
- l’**alignement** : les symétriques de points alignés sont alignés ;
- les **angles** : le symétrique d’un angle est un angle de **même mesure** ;
- le **milieu**, le **parallélisme** et la **perpendicularité**.

Le symétrique d’une droite est une droite ; celui d’un cercle est un cercle **de même rayon**.

## 4. Axes de symétrie d’une figure

Une droite est un **axe de symétrie** d’une figure si le symétrique de la figure par rapport à cette droite est la figure elle-même (en pliant, les deux moitiés se superposent).

| Figure | Axes de symétrie |
|---|---|
| Segment [AB] | sa médiatrice (et la droite (AB)) |
| Cercle | toutes les droites qui passent par son centre (une infinité) |
| Triangle isocèle | 1 : la médiatrice de la base |
| Triangle équilatéral | 3 |
| Rectangle | 2 |
| Losange | 2 : ses diagonales |
| Carré | 4 |

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "M′ symétrique de M par rapport à (D) : (D) est la médiatrice de [MM′]"},
  {"notion": "Point de l’axe", "essentiel": "Un point de (D) est son propre symétrique"},
  {"notion": "Construction", "essentiel": "Perpendiculaire à (D) passant par M, puis report de la même longueur de l’autre côté"},
  {"notion": "Propriétés", "essentiel": "La symétrie conserve les longueurs, l’alignement, les angles, le milieu"},
  {"notion": "Axes de symétrie", "essentiel": "Rectangle 2, losange 2, carré 4, triangle isocèle 1, équilatéral 3, cercle une infinité"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Si A′ est le symétrique de A par rapport à (D), alors (D) est … de [AA′].", "choix": ["la médiatrice", "une parallèle", "le milieu"]},
      {"q": "Le symétrique d’un segment de 5 cm mesure :", "choix": ["2,5 cm", "5 cm", "10 cm"]},
      {"q": "Le symétrique d’un point de l’axe est :", "choix": ["le point lui-même", "un point de l’autre côté", "il n’existe pas"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. La médiatrice. 2. 5 cm : les longueurs sont conservées. 3. Le point lui-même.",
    "indice": "Relis les parties 1 et 3."
  },
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Donne le nombre d’axes de symétrie de chaque figure.",
    "donnees": null,
    "reponse": {"rectangle": 2, "carré": 4, "triangle équilatéral": 3, "triangle isocèle": 1},
    "corrige": "Rectangle : 2. Carré : 4. Triangle équilatéral : 3. Triangle isocèle (non équilatéral) : 1.",
    "indice": "Imagine qu’on plie la figure pour que les deux moitiés se superposent."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le segment [AB] mesure 8 cm et coupe la droite (D) en C, avec AC = 2 cm. On construit A′ et B′, symétriques de A et B par rapport à (D). Calcule CA′ et CB′.",
    "donnees": null,
    "reponse": {"CA′ en cm": 2, "CB′ en cm": 6},
    "corrige": "C est sur (D), il est son propre symétrique. La symétrie conserve les longueurs : CA′ = CA = 2 cm ; CB = 8 − 2 = 6 cm, donc CB′ = 6 cm. Les points A′, C et B′ sont alignés, car la symétrie conserve l’alignement.",
    "indice": "Quel est le symétrique du point C ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le symétrique d’un cercle de rayon 3 cm est un cercle de rayon 3 cm.",
      "Le symétrique d’un angle de 40° est un angle de 80°.",
      "Un cercle a exactement deux axes de symétrie.",
      "Les symétriques de trois points alignés sont alignés."
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai. 2. Faux : 40° (les angles sont conservés). 3. Faux : il en a une infinité, toutes les droites passant par son centre. 4. Vrai.",
    "indice": "La symétrie ne change ni les longueurs, ni les angles."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On trace un segment [RA] de 5,8 cm et on place un point K tel que KA = KR. On construit H, le symétrique de K par rapport à la droite (RA). Où se trouve K ? Et H ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "K est à égale distance de R et de A, donc K est sur la médiatrice de [RA]. La symétrie par rapport à (RA) conserve les longueurs : HR = KR et HA = KA, donc HR = HA. H est donc aussi à égale distance de R et de A : il est lui aussi sur la médiatrice de [RA]. (On peut aussi dire que (KH) est perpendiculaire à (RA), comme la médiatrice qui passe par K.)",
    "indice": "Utilise la propriété de la médiatrice et la conservation des longueurs."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 55 à 57) ; Sunudaara, « Symétrie orthogonale par rapport à une droite donnée 6e ».
- Rédaction originale, aucun passage recopié. Les phrases à compléter, le segment [AB] de 8 cm et le point K à égale distance de R et A viennent des exercices 2, 6 et 13 du fascicule.
- Imprécision de Sunudaara corrigée : « tout diamètre est axe de symétrie » ; c’est la droite qui porte le diamètre, et le cercle en a une infinité.
- Repère de schéma : construction du symétrique d’un point.

## Points à vérifier

```json
[
  "Le cahier présente-t-il la construction au compas du symétrique d’un point ?",
  "Les axes de symétrie du rectangle, du losange et du carré sont-ils vus ici ou au chapitre « Polygones » ?"
]
```
