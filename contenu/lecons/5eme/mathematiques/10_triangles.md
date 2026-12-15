# Triangles (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 10 « Triangles » (`chapitre_id` 635, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les triangles et leurs droites remarquables

## Objectifs

- Construire un triangle à partir de données
- Utiliser la somme des angles d’un triangle
- Connaître les propriétés des triangles particuliers
- Tracer les médiatrices, hauteurs, bissectrices et médianes d’un triangle et nommer leur point de concours

## Introduction

Une ONG veut construire un forage à la même distance de trois villages. Où faut-il creuser ? La réponse se trouve dans ce chapitre : c’est le point où se coupent les **médiatrices** du triangle formé par les trois villages.

## Corps

## 1. Construire un triangle

On peut construire un triangle si l’on connaît :

- ses **trois côtés** (au compas) ;
- **deux côtés et l’angle** compris entre eux ;
- **un côté et les deux angles** qui lui sont adjacents.

Pour que trois longueurs forment un triangle, la plus grande doit être **plus petite que la somme des deux autres**. On ne peut pas construire un triangle de côtés 3 cm, 4 cm et 8 cm.

## 2. Somme des angles

> Dans tout triangle, la **somme des mesures des trois angles** est égale à **180°**.

*Exemple :* dans le triangle MNS, M̂ = 47° et N̂ = 63°, donc Ŝ = 180° − (47° + 63°) = **70°**.

## 3. Triangles particuliers

- **Isocèle** : deux côtés de même longueur ; les **angles à la base** sont égaux. Si l’angle au sommet mesure 80°, chaque angle à la base mesure (180° − 80°) ÷ 2 = 50°.
- **Équilatéral** : trois côtés de même longueur ; ses trois angles mesurent **60°**.
- **Rectangle** : un angle droit ; ses deux **angles aigus sont complémentaires**. Le plus grand côté, opposé à l’angle droit, est l’**hypoténuse**.
- **Rectangle isocèle** : un angle droit et deux angles de 45°.

## 4. Les droites remarquables

| Droite | Définition | Point de concours |
|---|---|---|
| **Médiatrice** d’un côté | perpendiculaire à ce côté en son milieu | centre du **cercle circonscrit** |
| **Hauteur** | passe par un sommet et est perpendiculaire au côté opposé | **orthocentre** |
| **Bissectrice** d’un angle | partage l’angle en deux angles égaux | centre du **cercle inscrit** |
| **Médiane** | passe par un sommet et par le milieu du côté opposé | **centre de gravité** |

- Tout point de la médiatrice d’un segment est à **égale distance** des extrémités de ce segment. Le point de concours des trois médiatrices est donc à la même distance des trois sommets : c’est le centre du cercle qui passe par les trois sommets.
- Le centre de gravité est situé aux **deux tiers** de chaque médiane à partir du sommet.
- L’orthocentre peut être à l’extérieur du triangle (triangle qui a un angle obtus).

*[Schéma : triangle ABC avec ses trois médiatrices qui se coupent en O, et le cercle circonscrit de centre O qui passe par A, B et C]*

## 5. Le cas du triangle rectangle

Si ABC est rectangle en A :

- l’**orthocentre** est le sommet A de l’angle droit ;
- le centre du **cercle circonscrit** est le **milieu de l’hypoténuse** [BC] ; le rayon est la moitié de BC.

## À retenir

```json
[
  {"notion": "Somme des angles", "essentiel": "Dans tout triangle, Â + B̂ + Ĉ = 180°"},
  {"notion": "Isocèle, équilatéral", "essentiel": "Isocèle : angles à la base égaux ; équilatéral : trois angles de 60°"},
  {"notion": "Rectangle", "essentiel": "Les angles aigus sont complémentaires ; le cercle circonscrit a pour centre le milieu de l’hypoténuse"},
  {"notion": "Médiatrices", "essentiel": "Elles se coupent au centre du cercle circonscrit, à égale distance des trois sommets"},
  {"notion": "Hauteurs, bissectrices, médianes", "essentiel": "Elles se coupent en l’orthocentre, au centre du cercle inscrit et au centre de gravité"}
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
      "Un triangle isocèle qui a un angle de 60° est équilatéral.",
      "L’orthocentre d’un triangle rectangle est le sommet de l’angle droit.",
      "Un triangle rectangle qui a un angle de 60° est isocèle.",
      "Un triangle qui a deux angles complémentaires est rectangle."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : les trois angles valent alors 60°. 2. Vrai : les deux côtés de l’angle droit sont des hauteurs. 3. Faux : ses angles mesurent 90°, 60° et 30°, tous différents. 4. Vrai : le troisième angle mesure 180° − 90° = 90°.",
    "indice": "Utilise la somme des angles d’un triangle pour chaque cas."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Dans le triangle MNS, l’angle MNS mesure 63° et l’angle SMN mesure 47°. Calcule l’angle MSN. 2. IJK est isocèle en I et l’angle Î mesure 80°. Calcule la mesure de chaque angle à la base.",
    "donnees": null,
    "reponse": {"MSN": 70, "angle à la base": 50},
    "corrige": "1. MSN = 180 − (63 + 47) = 70°. 2. Les deux angles à la base sont égaux : (180 − 80) ÷ 2 = 50°.",
    "indice": "La somme des trois angles vaut 180°."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque famille de droites remarquables à leur point de concours.",
    "donnees": {
      "gauche": ["Les trois médiatrices", "Les trois hauteurs", "Les trois bissectrices", "Les trois médianes"],
      "droite": ["Le centre de gravité", "Le centre du cercle inscrit", "L’orthocentre", "Le centre du cercle circonscrit"]
    },
    "reponse": {"Les trois médiatrices": "Le centre du cercle circonscrit", "Les trois hauteurs": "L’orthocentre", "Les trois bissectrices": "Le centre du cercle inscrit", "Les trois médianes": "Le centre de gravité"},
    "corrige": "Médiatrices : centre du cercle circonscrit. Hauteurs : orthocentre. Bissectrices : centre du cercle inscrit. Médianes : centre de gravité.",
    "indice": "Le cercle circonscrit passe par les trois sommets ; le cercle inscrit touche les trois côtés."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABC est un triangle rectangle en A ; l’angle ACB mesure 35° et l’hypoténuse BC mesure 10 cm. Calcule l’angle ABC, puis le rayon du cercle circonscrit (en cm).",
    "donnees": null,
    "reponse": {"ABC": 55, "rayon": 5},
    "corrige": "Les angles aigus d’un triangle rectangle sont complémentaires : ABC = 90 − 35 = 55°. Le centre du cercle circonscrit est le milieu de l’hypoténuse : rayon = 10 ÷ 2 = 5 cm.",
    "indice": "Dans un triangle rectangle, les deux angles aigus font 90° à eux deux."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pass, Véréane et Darou sont trois villages notés P, V et D, avec PV = 600 m, PD = 500 m et VD = 700 m. Une ONG veut construire un forage à égale distance des trois villages. Comment trouver son emplacement sur un plan à l’échelle 1/10 000 ? Explique.",
    "donnees": null,
    "reponse": null,
    "corrige": "À l’échelle 1/10 000, 1 cm représente 100 m : on construit au compas le triangle PVD avec PV = 6 cm, PD = 5 cm et VD = 7 cm. Le forage doit être à égale distance de P et de V : il est sur la médiatrice de [PV]. Il doit aussi être à égale distance de P et de D : il est sur la médiatrice de [PD]. On trace ces deux médiatrices ; leur point d’intersection est l’emplacement du forage (la troisième médiatrice passe aussi par ce point). C’est le centre du cercle circonscrit au triangle PVD.",
    "indice": "Les points à égale distance de deux villages sont sur la médiatrice du segment qui les joint."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 51 à 56) ; Sunudaara, « Les triangles, 5e ».
- Rédaction originale, aucun passage recopié. Le triangle MNS, les affirmations du vrai ou faux et le forage de Pass, Véréane et Darou viennent des exercices 1 et 18 du fascicule et de l’application de Sunudaara.

## Points à vérifier

```json
[
  "Les médianes et le centre de gravité (aux deux tiers) sont-ils au programme de 5ème ? Sunudaara les traite, le fascicule ne les utilise pas.",
  "L’inégalité triangulaire est-elle énoncée en 5ème ?",
  "Un schéma à dessiner (trois médiatrices et cercle circonscrit)."
]
```
