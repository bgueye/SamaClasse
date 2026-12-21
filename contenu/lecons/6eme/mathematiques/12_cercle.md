# Le cercle (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 12 « Le cercle » (`chapitre_id` 860, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le cercle et le disque

## Objectifs

- Connaître le vocabulaire du cercle : centre, rayon, corde, diamètre, arc
- Savoir si un point est à l’intérieur, sur ou à l’extérieur d’un cercle
- Calculer le périmètre d’un cercle et l’aire d’un disque
- Reconnaître la position de deux cercles

## Introduction

Pour tracer un cercle dans la cour, on plante un piquet, on y attache une corde et on tourne en gardant la corde tendue. Tous les points tracés sont à la **même distance** du piquet. C’est exactement ce que fait le compas sur ta feuille.

## Corps

## 1. Définition et vocabulaire

> Le **cercle** de centre O et de rayon r est formé de **tous les points situés à la distance r du point O**. On le note **𝒞(O ; r)**.

*[Schéma : cercle de centre O avec un rayon [OA], un diamètre [BC] passant par O, une corde [DE] qui ne passe pas par O, et un arc de cercle DE repassé en couleur]*

- Un **rayon** est un segment qui joint le centre à un point du cercle ; c’est aussi sa longueur r.
- Une **corde** est un segment qui joint deux points du cercle.
- Un **diamètre** est une corde qui passe par le centre. Sa longueur est **d = 2 × r**, et le centre est le **milieu** de chaque diamètre.
- Un **arc** est une partie du cercle comprise entre deux de ses points.
- Le **disque** de centre O et de rayon r est la surface formée par le cercle et tout son intérieur.

## 2. Position d’un point par rapport à un cercle

Pour un cercle de centre O et de rayon r :
- si **OM < r**, le point M est **à l’intérieur** du cercle ;
- si **OM = r**, M est **sur** le cercle ;
- si **OM > r**, M est **à l’extérieur** du cercle.

## 3. Périmètre et aire

On utilise le nombre **π** (« pi »), qui vaut environ **3,14**.

| | Formule | Exemple : r = 4 cm |
|---|---|---|
| **Périmètre du cercle** | P = 2 × π × r = π × d | 2 × 3,14 × 4 = **25,12 cm** |
| **Aire du disque** | A = π × r × r | 3,14 × 4 × 4 = **50,24 cm²** |

On donne la **valeur exacte** avec π (P = 8π cm) ou une **valeur approchée** en remplaçant π par 3,14.

## 4. Position de deux cercles

- **Sécants** : ils ont **deux** points communs.
- **Tangents** : ils ont **un seul** point commun (ils se touchent).
- **Disjoints** : ils n’ont **aucun** point commun (l’un à côté de l’autre, ou l’un dans l’autre).
- **Concentriques** : ils ont le **même centre**. La surface entre deux cercles concentriques s’appelle une **couronne**.

## À retenir

```json
[
  {"notion": "Cercle", "essentiel": "Tous les points à la distance r du centre O ; noté 𝒞(O ; r)"},
  {"notion": "Vocabulaire", "essentiel": "Rayon, corde, diamètre (corde qui passe par le centre, d = 2r), arc"},
  {"notion": "Position d’un point", "essentiel": "OM < r : intérieur ; OM = r : sur le cercle ; OM > r : extérieur"},
  {"notion": "Formules", "essentiel": "Périmètre P = 2 × π × r ; aire du disque A = π × r × r ; π ≈ 3,14"},
  {"notion": "Deux cercles", "essentiel": "Sécants (2 points), tangents (1 point), disjoints (0 point), concentriques (même centre)"}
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
      {"q": "Une corde qui passe par le centre s’appelle :", "choix": ["un rayon", "un diamètre", "un arc"]},
      {"q": "Un cercle a un rayon de 2,5 cm. Son diamètre mesure :", "choix": ["1,25 cm", "5 cm", "7,85 cm"]},
      {"q": "Deux cercles qui ont un seul point commun sont :", "choix": ["sécants", "tangents", "concentriques"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. Un diamètre. 2. d = 2 × 2,5 = 5 cm. 3. Tangents.",
    "indice": "Relis les parties 1 et 4."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Un cercle a pour centre O et pour rayon 3 cm. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si OA = 2 cm, alors A est à l’intérieur du cercle.",
      "Si OB = 3 cm, alors B est sur le cercle.",
      "Si OC = 4,5 cm, alors C est sur le cercle.",
      "Un diamètre de ce cercle mesure 6 cm."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : 2 < 3. 2. Vrai. 3. Faux : 4,5 > 3, C est à l’extérieur. 4. Vrai : 2 × 3 = 6 cm.",
    "indice": "Compare la distance au centre avec le rayon."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un cercle a un rayon de 4 cm. Prends π ≈ 3,14. Calcule son périmètre et l’aire du disque correspondant.",
    "donnees": null,
    "reponse": {"périmètre en cm": 25.12, "aire en cm²": 50.24},
    "corrige": "P = 2 × 3,14 × 4 = 25,12 cm. A = 3,14 × 4 × 4 = 3,14 × 16 = 50,24 cm².",
    "indice": "P = 2 × π × r ; A = π × r × r."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Astou puise de l’eau avec une poulie de 15 cm de diamètre. Le puits a 9,42 m de profondeur. Prends π ≈ 3,14. 1. Quelle longueur de corde s’enroule en un tour de poulie, en cm ? 2. Combien de tours doit faire la poulie pour remonter le seau ?",
    "donnees": null,
    "reponse": {"longueur d’un tour en cm": 47.1, "nombre de tours": 20},
    "corrige": "1. Un tour = périmètre de la poulie = π × d = 3,14 × 15 = 47,1 cm. 2. 9,42 m = 942 cm ; 942 ÷ 47,1 = 20 tours.",
    "indice": "En un tour, la corde avance de la longueur du périmètre de la poulie."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un berger a un enclos circulaire de 12 m de diamètre. Il veut l’entourer d’un grillage à 450 F le mètre en laissant une porte de 3,5 m. Prends π ≈ 3,14. Calcule le périmètre de l’enclos, la longueur de grillage et son prix.",
    "donnees": null,
    "reponse": {"périmètre en m": 37.68, "grillage en m": 34.18, "prix en F": 15381},
    "corrige": "Périmètre : 3,14 × 12 = 37,68 m. Grillage : 37,68 − 3,5 = 34,18 m. Prix : 34,18 × 450 = 15 381 F.",
    "indice": "On ne met pas de grillage à l’endroit de la porte."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 47 à 49) ; Sunudaara, « Le cercle 6e ».
- Rédaction originale, aucun passage recopié. La poulie d’Astou et l’enclos du berger viennent des exercices 14 et 15 du fascicule ; les positions d’un point et de deux cercles suivent Sunudaara.
- Non repris : le vocabulaire « arc rentrant / arc saillant » de Sunudaara (à vérifier) ; les deux notations différentes de l’arc.
- Repère de schéma : cercle avec rayon, diamètre, corde et arc.

## Points à vérifier

```json
[
  "L’aire du disque est-elle au programme de 6ème, ou seulement le périmètre ?",
  "Le cahier note-t-il le cercle 𝒞(O ; r) ou (C) ?"
]
```
