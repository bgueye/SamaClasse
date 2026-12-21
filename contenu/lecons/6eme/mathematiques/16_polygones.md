# Polygones (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 16 « Polygones » (`chapitre_id` 864, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les polygones : triangles et quadrilatères

## Objectifs

- Construire un triangle à partir de ses côtés ou de ses angles
- Connaître les droites remarquables d’un triangle
- Reconnaître les triangles particuliers et leurs propriétés
- Reconnaître les quadrilatères particuliers et leurs propriétés
- Calculer le périmètre d’un polygone

## Introduction

Un **polygone** est une figure fermée formée de segments : le triangle (3 côtés), le quadrilatère (4 côtés), le pentagone (5), l’hexagone (6)… Les champs, les terrains de football, les panneaux de signalisation ont souvent la forme de polygones.

## Corps

## 1. Le triangle

Un triangle ABC a **3 sommets** (A, B, C), **3 côtés** ([AB], [BC], [CA]) et **3 angles**. Le côté [BC] est **opposé** au sommet A.

**Construire un triangle connaissant ses trois côtés** (AB = 6 cm, AC = 5 cm, BC = 4 cm) :
1. on trace [AB] de 6 cm ;
2. on trace un arc de centre A et de rayon 5 cm ;
3. on trace un arc de centre B et de rayon 4 cm ;
4. le point d’intersection des deux arcs est C.

On peut aussi construire un triangle avec deux côtés et l’angle compris entre eux, ou avec un côté et ses deux angles.

> **La somme des trois angles d’un triangle est égale à 180°.** Si M = 50° et N = 70°, alors P = 180 − 50 − 70 = **60°**.

## 2. Les droites remarquables du triangle

| Droite | Définition |
|---|---|
| **Médiatrice** d’un côté | perpendiculaire à ce côté en son milieu |
| **Hauteur** issue d’un sommet | passe par ce sommet, perpendiculaire au côté opposé |
| **Médiane** issue d’un sommet | passe par ce sommet et par le milieu du côté opposé |
| **Bissectrice** d’un angle | partage l’angle en deux angles égaux |

Dans un triangle, les trois médiatrices se coupent en un même point (elles sont **concourantes**). C’est aussi vrai pour les trois hauteurs, les trois médianes et les trois bissectrices.

## 3. Les triangles particuliers

| Triangle | Définition | Propriétés |
|---|---|---|
| **Isocèle** en A | deux côtés égaux : AB = AC | les angles à la base B et C sont égaux ; 1 axe de symétrie |
| **Équilatéral** | trois côtés égaux | trois angles de 60° ; 3 axes de symétrie |
| **Rectangle** en A | un angle droit en A | le côté opposé à l’angle droit est l’**hypoténuse**, le plus long côté ; les deux autres angles sont complémentaires |
| **Rectangle isocèle** | un angle droit et deux côtés égaux | deux angles de 45° |

## 4. Les quadrilatères particuliers

| Quadrilatère | Définition | Propriétés utiles |
|---|---|---|
| **Trapèze** | deux côtés parallèles (les **bases**) | isocèle : 1 axe de symétrie |
| **Parallélogramme** | côtés opposés parallèles deux à deux | côtés opposés de même longueur ; diagonales de même milieu |
| **Rectangle** | quatre angles droits | diagonales de même longueur ; 2 axes de symétrie |
| **Losange** | quatre côtés égaux | diagonales perpendiculaires ; 2 axes (les diagonales) |
| **Carré** | quatre côtés égaux et quatre angles droits | c’est à la fois un rectangle et un losange ; 4 axes |

Le rectangle, le losange et le carré sont des parallélogrammes particuliers.

## 5. Polygones réguliers et périmètre

- Un polygone est **régulier** si tous ses côtés et tous ses angles sont égaux : triangle équilatéral, carré, pentagone régulier, hexagone régulier. Pour tracer un hexagone régulier, on reporte six fois le rayon d’un cercle sur ce cercle.
- Le **périmètre** d’un polygone est la somme des longueurs de ses côtés. Triangle équilatéral de côté 6,5 cm : P = 3 × 6,5 = **19,5 cm**.

## À retenir

```json
[
  {"notion": "Construire un triangle", "essentiel": "Avec trois côtés : un segment, puis deux arcs de cercle dont l’intersection est le troisième sommet"},
  {"notion": "Somme des angles", "essentiel": "Dans un triangle, la somme des trois angles est 180°"},
  {"notion": "Droites remarquables", "essentiel": "Médiatrices, hauteurs, médianes, bissectrices ; chaque famille de trois est concourante"},
  {"notion": "Triangles particuliers", "essentiel": "Isocèle (2 côtés égaux), équilatéral (3 côtés égaux, angles de 60°), rectangle (un angle droit, hypoténuse)"},
  {"notion": "Quadrilatères", "essentiel": "Parallélogramme, rectangle (4 angles droits), losange (4 côtés égaux), carré (les deux)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque figure à sa définition.",
    "donnees": {"gauche": ["triangle isocèle", "triangle équilatéral", "triangle rectangle", "losange", "rectangle"], "droite": ["quatre angles droits", "trois côtés égaux", "un angle droit", "deux côtés égaux", "quatre côtés égaux"]},
    "reponse": {"triangle isocèle": "deux côtés égaux", "triangle équilatéral": "trois côtés égaux", "triangle rectangle": "un angle droit", "losange": "quatre côtés égaux", "rectangle": "quatre angles droits"},
    "corrige": "Isocèle : deux côtés égaux. Équilatéral : trois côtés égaux. Triangle rectangle : un angle droit. Losange : quatre côtés égaux. Rectangle : quatre angles droits.",
    "indice": "Relis les tableaux des parties 3 et 4."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La droite qui passe par un sommet et le milieu du côté opposé est :", "choix": ["la hauteur", "la médiane", "la médiatrice"]},
      {"q": "Dans un triangle rectangle, le côté opposé à l’angle droit s’appelle :", "choix": ["la base", "l’hypoténuse", "la diagonale"]},
      {"q": "Un carré a :", "choix": ["2 axes de symétrie", "4 axes de symétrie", "aucun axe"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. La médiane. 2. L’hypoténuse. 3. 4 axes de symétrie.",
    "indice": "Relis les parties 2 à 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Dans le triangle MNP, M = 50° et N = 70°. Calcule l’angle P. 2. Le triangle BIC a pour côtés BI = IC = 5 cm et BC = 7 cm. Calcule son périmètre. 3. Le triangle RAT a ses trois côtés de 6,5 cm. Calcule son périmètre.",
    "donnees": null,
    "reponse": {"angle P": 60, "périmètre de BIC en cm": 17, "périmètre de RAT en cm": 19.5},
    "corrige": "1. P = 180 − 50 − 70 = 60°. 2. 5 + 5 + 7 = 17 cm (BIC est isocèle en I). 3. 3 × 6,5 = 19,5 cm (RAT est équilatéral).",
    "indice": "La somme des angles d’un triangle est 180°."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un carré est un rectangle particulier.",
      "Un losange a toujours quatre angles droits.",
      "Les diagonales d’un rectangle ont la même longueur.",
      "Les trois angles d’un triangle équilatéral mesurent 60°."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : il a quatre angles droits. 2. Faux : seulement si c’est un carré. 3. Vrai. 4. Vrai : 180 ÷ 3 = 60.",
    "indice": "Relis le tableau de la partie 4."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Le périmètre d’un triangle est 21 cm. Deux de ses côtés mesurent 6,5 cm et 8 cm. 1. Calcule la longueur du troisième côté. 2. Quelle est la nature de ce triangle ?",
    "donnees": null,
    "reponse": {"troisième côté en cm": 6.5},
    "corrige": "1. 21 − 6,5 − 8 = 6,5 cm. 2. Deux côtés mesurent 6,5 cm : le triangle est isocèle (sa base mesure 8 cm).",
    "indice": "Le périmètre est la somme des trois côtés."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 64 à 68) ; Nomad Education, 6e Sénégal, « Polygones ». Sunudaara n’a pas de cours pour ce chapitre.
- Rédaction originale, aucun passage recopié. Le triangle ABC (6, 5, 4), MNP (50°, 70°), BIC, RAT et le triangle de périmètre 21 cm viennent des exercices 1, 4, 8, 9 et 31 du fascicule.
- Erreur de Nomad non reprise : « [AB] et [AC] sont les côtés adjacents à l’angle ABC » (ce sont [BA] et [BC]).

## Points à vérifier

```json
[
  "La somme des angles d’un triangle (180°) est-elle énoncée en 6ème ? Le fascicule la fait calculer (exercice 4).",
  "Les propriétés des diagonales des quadrilatères sont-elles au programme de 6ème, ou en 5ème ?"
]
```
