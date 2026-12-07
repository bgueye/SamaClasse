# Droites remarquables dans un triangle (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 9 « Droites remarquables dans un triangle » (`chapitre_id` 9, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Médiatrices, hauteurs, médianes et bissectrices d’un triangle

## Objectifs

- Définir et construire les quatre droites remarquables d’un triangle
- Connaître leur point de concours et sa propriété
- Construire le cercle circonscrit et le cercle inscrit
- Utiliser la position du centre de gravité sur une médiane

## Introduction

Dans un triangle, on peut tracer quatre familles de droites particulières : les **médiatrices**, les **hauteurs**, les **médianes** et les **bissectrices**. Chaque famille compte trois droites, et ces trois droites ont une propriété étonnante : elles passent toujours par **un même point**. On dit qu’elles sont **concourantes**.

## Corps

## 1. Les médiatrices

- La **médiatrice** d’un segment est la droite **perpendiculaire** à ce segment en son **milieu**.
- Tout point de la médiatrice de [AB] est **à égale distance** de A et de B.

> Les trois médiatrices d’un triangle sont **concourantes** en un point **O**, **centre du cercle circonscrit** au triangle (le cercle qui passe par les trois sommets).

## 2. Les hauteurs

- Une **hauteur** est la droite qui passe par un **sommet** et qui est **perpendiculaire** au côté opposé (ou à son prolongement).

> Les trois hauteurs d’un triangle sont concourantes en un point **H**, l’**orthocentre**.

Dans un triangle rectangle, l’orthocentre est le **sommet de l’angle droit**.

## 3. Les médianes

- Une **médiane** est la droite qui passe par un **sommet** et par le **milieu du côté opposé**.

> Les trois médianes d’un triangle sont concourantes en un point **G**, le **centre de gravité**.
>
> Le centre de gravité est situé **aux deux tiers** de chaque médiane **à partir du sommet** : si I est le milieu de [BC], alors **AG = (2/3) AI**.

*Exemple :* si la médiane [AI] mesure 9 cm, alors AG = 6 cm et GI = 3 cm.

## 4. Les bissectrices

- La **bissectrice** d’un angle est la droite qui partage cet angle en **deux angles égaux**.
- Tout point de la bissectrice est **à égale distance** des deux côtés de l’angle.

> Les trois bissectrices d’un triangle sont concourantes en un point **I**, **centre du cercle inscrit** dans le triangle (le cercle qui touche les trois côtés).

## 5. Tableau récapitulatif

| Droites | Définition | Point de concours |
|---|---|---|
| Médiatrices | perpendiculaires aux côtés en leur milieu | centre du cercle circonscrit |
| Hauteurs | par un sommet, perpendiculaires au côté opposé | orthocentre |
| Médianes | par un sommet et le milieu du côté opposé | centre de gravité (aux 2/3) |
| Bissectrices | partagent un angle en deux angles égaux | centre du cercle inscrit |

> Dans un **triangle équilatéral**, les quatre droites issues d’un même sommet sont **confondues**, et les quatre points sont **confondus**.

*[Schéma : un triangle avec ses trois médianes et son centre de gravité ; un triangle avec son cercle circonscrit]*

## À retenir

```json
[
  {"notion": "Médiatrices", "essentiel": "Concourantes au centre du cercle circonscrit (passe par les trois sommets)"},
  {"notion": "Hauteurs", "essentiel": "Concourantes à l’orthocentre"},
  {"notion": "Médianes", "essentiel": "Concourantes au centre de gravité, situé aux 2/3 de chaque médiane à partir du sommet"},
  {"notion": "Bissectrices", "essentiel": "Concourantes au centre du cercle inscrit (touche les trois côtés)"},
  {"notion": "Triangle équilatéral", "essentiel": "Les quatre points remarquables sont confondus"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque famille de droites à son point de concours.",
    "donnees": {
      "gauche": ["Médiatrices", "Hauteurs", "Médianes", "Bissectrices"],
      "droite": ["Centre du cercle inscrit", "Centre de gravité", "Orthocentre", "Centre du cercle circonscrit"]
    },
    "reponse": {"Médiatrices": "Centre du cercle circonscrit", "Hauteurs": "Orthocentre", "Médianes": "Centre de gravité", "Bissectrices": "Centre du cercle inscrit"},
    "corrige": "Médiatrices : cercle circonscrit. Hauteurs : orthocentre. Médianes : centre de gravité. Bissectrices : cercle inscrit.",
    "indice": "Relis le tableau récapitulatif."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La droite qui passe par un sommet et le milieu du côté opposé est :", "choix": ["une hauteur", "une médiane", "une médiatrice"]},
      {"q": "Le cercle circonscrit à un triangle passe par :", "choix": ["les trois sommets", "les milieux des côtés", "l’orthocentre"]},
      {"q": "Dans un triangle rectangle, l’orthocentre est :", "choix": ["le milieu de l’hypoténuse", "le sommet de l’angle droit", "le centre de gravité"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Une médiane. 2. Les trois sommets. 3. Le sommet de l’angle droit : les deux côtés de l’angle droit sont des hauteurs.",
    "indice": "Relis les parties 1 à 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans le triangle ABC, I est le milieu de [BC] et G le centre de gravité. La médiane [AI] mesure 12 cm. Calcule AG, puis GI (en cm).",
    "donnees": null,
    "reponse": {"AG": 8, "GI": 4},
    "corrige": "AG = (2/3) × 12 = 8 cm. GI = 12 − 8 = 4 cm (c’est aussi le tiers de la médiane).",
    "indice": "G est aux deux tiers de la médiane à partir du sommet."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Tout point de la médiatrice de [AB] est à égale distance de A et de B.",
      "Une hauteur passe toujours par le milieu d’un côté.",
      "Le centre du cercle inscrit est le point de concours des bissectrices.",
      "Dans un triangle équilatéral, le centre de gravité et l’orthocentre sont confondus."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : c’est la médiane (et la médiatrice) qui passe par le milieu ; la hauteur passe par un sommet, perpendiculairement au côté opposé. 3. Vrai. 4. Vrai.",
    "indice": "Ne confonds pas hauteur et médiane."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Trois villages A, B et C ne sont pas alignés. On veut construire un puits à égale distance des trois villages. Où faut-il le placer ? Explique comment trouver ce point.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le puits doit être à égale distance de A et de B : il est donc sur la médiatrice de [AB]. Il doit aussi être à égale distance de B et de C : il est sur la médiatrice de [BC]. On le place au point d’intersection des médiatrices du triangle ABC, c’est-à-dire au centre du cercle circonscrit à ABC. On le trouve en traçant deux médiatrices ; la troisième passe aussi par ce point.",
    "indice": "Quel point est à égale distance de deux points ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 42) ; Nomad Education 4e Sénégal (« Droites remarquables »). Pas de cours Sunudaara repéré pour ce chapitre.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La propriété des deux tiers du centre de gravité est-elle au programme de 4ème ?",
  "Des schémas à dessiner (médianes et centre de gravité, cercle circonscrit)."
]
```
