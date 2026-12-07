# Angles inscrits (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 8 « Angles inscrits » (`chapitre_id` 323, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Angles inscrits et angles au centre

## Objectifs

- Reconnaître un angle inscrit, un angle au centre et l’arc qu’ils interceptent
- Utiliser la relation entre un angle inscrit et l’angle au centre associé
- Utiliser l’égalité de deux angles inscrits qui interceptent le même arc
- Reconnaître un quadrilatère inscriptible et un polygone régulier

## Introduction

Sur un terrain de football tracé dans un cercle, deux joueurs voient les poteaux du but sous des angles différents selon leur place. Pourtant, tous les points d’un même arc de cercle voient un segment sous le **même angle**. Cette leçon explique pourquoi, grâce aux **angles inscrits**.

## Corps

## 1. Définitions

Soit (C) un cercle de centre O.

- Un **angle au centre** est un angle dont le **sommet est le centre O** du cercle. *Exemple :* l’angle AOB.
- Un **angle inscrit** est un angle dont le **sommet est sur le cercle** et dont les **côtés coupent le cercle** en deux autres points. *Exemple :* l’angle AMB, avec A, M et B sur (C).
- L’angle inscrit AMB **intercepte** l’arc AB qui ne contient pas M.
- L’angle au centre AOB et l’angle inscrit AMB sont **associés** s’ils interceptent le **même arc** AB.

*[Schéma : cercle de centre O, angle au centre AOB et angle inscrit AMB interceptant le même arc AB]*

## 2. Angle inscrit et angle au centre

> **Propriété.** Dans un cercle, la mesure d’un angle inscrit est égale à la **moitié** de celle de l’angle au centre associé.
>
> **mes AMB = ½ mes AOB**

*Exemples :*

- si l’angle au centre mesure 34°, l’angle inscrit associé mesure **17°** ;
- si un angle inscrit mesure 76°, l’angle au centre associé mesure **152°**.

**Cas particulier : le demi-cercle.** Si [AB] est un **diamètre**, l’angle au centre AOB est plat (180°), donc tout angle inscrit AMB est **droit** (90°) : le triangle AMB est rectangle en M.

## 3. Angles inscrits qui interceptent le même arc

> **Propriété.** Dans un cercle, deux angles inscrits qui interceptent le **même arc** ont la **même mesure**.

*Exemple :* si M et N sont sur le même arc et que l’angle AMB mesure 25°, alors l’angle ANB mesure aussi **25°**.

> **NB :** si M et N sont de part et d’autre de la corde [AB], les angles AMB et ANB interceptent des arcs différents : leurs mesures sont **supplémentaires** (leur somme vaut 180°).

## 4. Quadrilatère inscriptible

Un quadrilatère est **inscriptible** si ses quatre sommets sont sur un même cercle.

> **Propriété.** Dans un quadrilatère inscrit dans un cercle, deux angles **opposés** sont **supplémentaires** (leur somme vaut 180°).

*Exemple :* ABCD est inscrit dans un cercle et l’angle DAB mesure 70° ; alors l’angle BCD mesure 180° − 70° = **110°**.

## 5. Polygones réguliers

Un **polygone régulier** a tous ses côtés de même longueur et tous ses angles de même mesure. Il est inscrit dans un cercle de centre O.

Pour un polygone régulier à **n côtés**, chaque angle au centre (formé par O et deux sommets consécutifs) mesure **360° ÷ n**.

| Polygone | n | Angle au centre |
|---|---|---|
| Triangle équilatéral | 3 | 120° |
| Carré | 4 | 90° |
| Hexagone régulier | 6 | 60° |

*Application :* pour construire un hexagone régulier, on reporte six fois le rayon du cercle sur ce cercle, car chaque triangle formé avec le centre est équilatéral.

## À retenir

```json
[
  {"notion": "Angle inscrit", "essentiel": "Sommet sur le cercle, côtés qui coupent le cercle ; il intercepte un arc"},
  {"notion": "Angle au centre", "essentiel": "Sommet au centre du cercle ; associé à l’angle inscrit qui intercepte le même arc"},
  {"notion": "Relation", "essentiel": "Angle inscrit = moitié de l’angle au centre associé"},
  {"notion": "Même arc", "essentiel": "Deux angles inscrits qui interceptent le même arc ont la même mesure"},
  {"notion": "Demi-cercle", "essentiel": "Un angle inscrit qui intercepte un demi-cercle est droit"},
  {"notion": "Quadrilatère inscriptible", "essentiel": "Ses angles opposés sont supplémentaires"},
  {"notion": "Polygone régulier", "essentiel": "Angle au centre = 360° ÷ n"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Un angle au centre et deux angles inscrits interceptent le même arc. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "L’angle au centre mesure 34°. Chaque angle inscrit mesure :", "choix": ["34°", "17°", "68°"]},
      {"q": "L’un des angles inscrits mesure 25°. L’autre mesure :", "choix": ["25°", "12,5°", "50°"]},
      {"q": "L’un des angles inscrits mesure 76°. L’angle au centre mesure :", "choix": ["76°", "38°", "152°"]}
    ]},
    "reponse": [1, 0, 2],
    "corrige": "1. 34 ÷ 2 = 17°. 2. Même arc, même mesure : 25°. 3. 76 × 2 = 152°.",
    "indice": "Relis « Relation » et « Même arc » dans À retenir."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un angle dont le sommet est sur le cercle est toujours un angle inscrit.",
      "Si [AB] est un diamètre du cercle et M un point du cercle, le triangle AMB est rectangle en M.",
      "Dans un quadrilatère inscrit, deux angles opposés sont égaux.",
      "Chaque angle au centre d’un hexagone régulier mesure 60°."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : ses côtés doivent aussi couper le cercle (une tangente ne convient pas). 2. Vrai : l’angle intercepte un demi-cercle. 3. Faux : ils sont supplémentaires. 4. Vrai : 360 ÷ 6 = 60°.",
    "indice": "Relis la définition d’un angle inscrit, puis « Quadrilatère inscriptible »."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABCD est un quadrilatère inscrit dans un cercle. L’angle ABC mesure 108°. Calcule la mesure de l’angle ADC (en degrés).",
    "donnees": null,
    "reponse": {"ADC_degres": 72},
    "corrige": "Les angles ABC et ADC sont opposés dans un quadrilatère inscrit : ils sont supplémentaires. ADC = 180° − 108° = 72°.",
    "indice": "B et D sont des sommets opposés : leurs angles ont une somme de 180°."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "A, B, M sont sur un cercle de centre O. L’angle AMB mesure 40°. Calcule l’angle au centre AOB, puis l’angle OAB du triangle isocèle OAB (en degrés).",
    "donnees": null,
    "reponse": {"AOB_degres": 80, "OAB_degres": 50},
    "corrige": "AOB = 2 × 40° = 80°. OA = OB (rayons), donc le triangle OAB est isocèle en O : OAB = (180° − 80°) ÷ 2 = 50°.",
    "indice": "L’angle au centre vaut le double de l’angle inscrit ; dans un triangle isocèle, les deux angles à la base sont égaux."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pour construire un hexagone régulier dans un cercle de rayon 4 cm, Ibrahima reporte six fois 4 cm au compas sur le cercle. Explique pourquoi cette méthode est juste.",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans un hexagone régulier, chaque angle au centre mesure 360° ÷ 6 = 60°. Chaque triangle formé par le centre et deux sommets consécutifs est isocèle (deux rayons) avec un angle de 60° : il est donc équilatéral. Le côté de l’hexagone est égal au rayon, 4 cm.",
    "indice": "Calcule l’angle au centre de l’hexagone, puis regarde le triangle formé par le centre et deux sommets voisins."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Angles inscrits » : angles associés, mesures) ;
  [Sunudaara, Angle inscrit, angle au centre 3e](https://www.sunudaara.com/mathematiques/angle-inscrit-angle-au-centre-3e).
- Rédaction originale, aucun passage recopié. Premier exercice repris des valeurs d’un exercice du fascicule.

## Points à vérifier

```json
[
  "Notation des angles : l’application n’affiche pas le chapeau ; « l’angle AMB » et « mes AMB » conviennent-ils ?",
  "Quadrilatère inscriptible et polygones réguliers : au programme de 3ème ?",
  "Un schéma à dessiner (angle au centre et angle inscrit associés)."
]
```
