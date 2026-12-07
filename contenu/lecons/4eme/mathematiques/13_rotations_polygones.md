# Rotations – polygones réguliers (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 13 « Rotations – polygones réguliers » (`chapitre_id` 13, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La rotation et les polygones réguliers

## Objectifs

- Définir une rotation par son centre, son angle et son sens
- Construire l’image d’un point et d’une figure par une rotation
- Connaître les propriétés de conservation de la rotation
- Reconnaître et construire un polygone régulier

## Introduction

Les aiguilles d’une montre, les pales d’un ventilateur ou une roue de vélo **tournent autour d’un point fixe**. Chaque point se déplace sur un cercle, et tous tournent du même angle. En géométrie, ce mouvement s’appelle une **rotation**.

## Corps

## 1. Définition

Une **rotation** est définie par :

- un **centre** O (le point fixe) ;
- un **angle** α (en degrés) ;
- un **sens** : le sens des aiguilles d’une montre (sens indirect) ou le sens contraire (sens direct).

> L’image d’un point M (différent de O) par la rotation de centre O, d’angle α, est le point M′ tel que :
>
> - **OM′ = OM** (M′ est sur le cercle de centre O passant par M) ;
> - l’angle **MOM′ = α**, mesuré dans le sens choisi.
>
> L’image du centre O est O lui-même.

## 2. Construire l’image d’un point

1. Tracer la demi-droite [OM).
2. Avec le rapporteur, construire l’angle de mesure α dans le sens indiqué.
3. Avec le compas, reporter la longueur OM sur le nouveau côté : on obtient M′.

*[Schéma : centre O, point M, image M′ par la rotation de 60° dans le sens contraire des aiguilles d’une montre]*

## 3. Propriétés

Une rotation **conserve** :

- les **longueurs** ;
- les **angles** ;
- l’**alignement** ;
- le **parallélisme**.

L’image d’une figure est une figure **superposable** ; l’image d’un cercle est un cercle de **même rayon**, dont le centre est l’image du centre.

> La rotation de centre O et d’angle **180°** est la **symétrie de centre O**.

## 4. Les polygones réguliers

> Un **polygone régulier** est un polygone dont **tous les côtés ont la même longueur** et **tous les angles ont la même mesure**.

*Exemples :* le **triangle équilatéral** (3 côtés), le **carré** (4), le **pentagone régulier** (5), l’**hexagone régulier** (6), l’**octogone régulier** (8).

- Un polygone régulier est **inscrit dans un cercle** ; le centre de ce cercle est le **centre du polygone**.
- L’**angle au centre** (entre deux sommets consécutifs, vu depuis le centre) mesure :

> **angle au centre = 360° ÷ n** (n = nombre de côtés)

- La rotation de centre O et d’angle 360°/n transforme chaque sommet en le **sommet suivant** : le polygone est **invariant** (il « se superpose à lui-même »).

| Polygone | n | Angle au centre |
|---|---|---|
| Triangle équilatéral | 3 | 120° |
| Carré | 4 | 90° |
| Pentagone | 5 | 72° |
| Hexagone | 6 | 60° |
| Octogone | 8 | 45° |

## 5. Construire un polygone régulier

1. Tracer un cercle de centre O et placer un premier sommet A.
2. Calculer l’angle au centre 360° ÷ n.
3. Avec le rapporteur, placer les sommets successifs en tournant chaque fois de cet angle.
4. Relier les sommets.

*Cas de l’hexagone :* son côté est égal au **rayon** du cercle ; on peut le construire au compas seul en reportant six fois le rayon sur le cercle.

## À retenir

```json
[
  {"notion": "Rotation", "essentiel": "Définie par un centre, un angle et un sens ; OM′ = OM et angle MOM′ = α"},
  {"notion": "Propriétés", "essentiel": "Conserve longueurs, angles, alignement, parallélisme"},
  {"notion": "Rotation de 180°", "essentiel": "C’est la symétrie centrale"},
  {"notion": "Polygone régulier", "essentiel": "Côtés de même longueur et angles de même mesure ; inscrit dans un cercle"},
  {"notion": "Angle au centre", "essentiel": "360° ÷ n ; hexagone : côté = rayon"}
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
      {"q": "Une rotation est définie par :", "choix": ["un centre, un angle et un sens", "un vecteur", "un axe"]},
      {"q": "Si M′ est l’image de M par une rotation de centre O, alors :", "choix": ["OM′ = OM", "OM′ = 2 OM", "M′ est sur (OM)"]},
      {"q": "La rotation de centre O et d’angle 180° est :", "choix": ["une translation", "la symétrie de centre O", "une symétrie axiale"]}
    ]},
    "reponse": [0, 0, 1],
    "corrige": "1. Centre, angle, sens. 2. OM′ = OM. 3. La symétrie de centre O.",
    "indice": "Relis les parties 1 et 3."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque polygone régulier à la mesure de son angle au centre.",
    "donnees": {
      "gauche": ["Triangle équilatéral", "Carré", "Pentagone régulier", "Hexagone régulier", "Octogone régulier"],
      "droite": ["45°", "60°", "72°", "90°", "120°"]
    },
    "reponse": {"Triangle équilatéral": "120°", "Carré": "90°", "Pentagone régulier": "72°", "Hexagone régulier": "60°", "Octogone régulier": "45°"},
    "corrige": "360° ÷ 3 = 120° ; 360° ÷ 4 = 90° ; 360° ÷ 5 = 72° ; 360° ÷ 6 = 60° ; 360° ÷ 8 = 45°.",
    "indice": "Angle au centre = 360° ÷ nombre de côtés."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un polygone régulier a un angle au centre de 30°. Combien a-t-il de côtés ? S’il est inscrit dans un cercle de rayon 5 cm, combien mesure OA si A est l’un de ses sommets et O son centre (en cm) ?",
    "donnees": null,
    "reponse": {"nombre_de_cotes": 12, "OA": 5},
    "corrige": "n = 360 ÷ 30 = 12 côtés (un dodécagone régulier). Tous les sommets sont sur le cercle de centre O : OA = 5 cm.",
    "indice": "n = 360° ÷ angle au centre."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un losange est un polygone régulier.",
      "Le côté d’un hexagone régulier est égal au rayon de son cercle circonscrit.",
      "Une rotation conserve les longueurs.",
      "La rotation de centre O et d’angle 90° transforme chaque sommet d’un carré de centre O en un autre sommet."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : ses côtés sont égaux mais ses angles ne le sont pas toujours (sauf si c’est un carré). 2. Vrai. 3. Vrai. 4. Vrai : l’angle au centre du carré est 90°.",
    "indice": "Un polygone régulier a ses côtés ET ses angles égaux."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique comment construire un hexagone régulier inscrit dans un cercle de rayon 4 cm, au compas seul. Quelle est la mesure de chacun de ses angles intérieurs ?",
    "donnees": null,
    "reponse": null,
    "corrige": "On trace un cercle de centre O et de rayon 4 cm, et on place un point A sur le cercle. Sans changer l’écartement du compas (4 cm), on reporte cette longueur six fois sur le cercle à partir de A : on obtient les six sommets, qu’on relie. Chaque triangle formé par O et deux sommets consécutifs est équilatéral (angle au centre 60°, deux côtés égaux au rayon). Chaque angle intérieur de l’hexagone est formé de deux angles de triangles équilatéraux : 60° + 60° = 120°.",
    "indice": "Le côté de l’hexagone est égal au rayon ; regarde les triangles formés avec le centre."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 57) ; Nomad Education 4e Sénégal (« Rotation et polygones réguliers »). Pas de cours Sunudaara repéré.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Vocabulaire du sens de rotation attendu (sens direct ou indirect, sens des aiguilles d’une montre) à confirmer avec un cahier.",
  "Un schéma à dessiner (image d’un point par une rotation, hexagone régulier)."
]
```
