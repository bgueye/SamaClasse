# Triangle rectangle (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 10 « Triangle rectangle » (`chapitre_id` 10, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Triangle rectangle : cercle circonscrit, Pythagore et cosinus

## Objectifs

- Connaître les propriétés du cercle circonscrit à un triangle rectangle
- Utiliser le théorème de Pythagore pour calculer une longueur
- Utiliser la réciproque pour démontrer qu’un triangle est rectangle
- Définir et utiliser le cosinus d’un angle aigu

## Introduction

Les maçons vérifient qu’un mur est bien d’équerre avec une corde à nœuds : un triangle de côtés 3, 4 et 5 a toujours un angle droit. Cette astuce, connue depuis l’Antiquité, repose sur le **théorème de Pythagore**. Le triangle rectangle possède bien d’autres propriétés utiles.

## Corps

## 1. Vocabulaire

Dans un triangle ABC rectangle en A :

- [BC], le côté opposé à l’angle droit, est l’**hypoténuse** ; c’est le plus long côté ;
- [AB] et [AC] sont les **côtés de l’angle droit**.

## 2. Le cercle circonscrit

> **Propriété 1.** Si un triangle est rectangle, alors son cercle circonscrit a pour **centre le milieu de l’hypoténuse**.
>
> **Propriété 2.** Dans un triangle rectangle, la **médiane** issue du sommet de l’angle droit mesure la **moitié de l’hypoténuse**.
>
> **Réciproque.** Si un triangle est inscrit dans un cercle ayant pour **diamètre** l’un de ses côtés, alors il est **rectangle**.

*Exemple :* ABC rectangle en A, BC = 10 cm, I milieu de [BC] : AI = 5 cm.

## 3. Le théorème de Pythagore

> **Théorème.** Si un triangle ABC est rectangle en A, alors **BC² = AB² + AC²**.
>
> (Le carré de l’hypoténuse est égal à la somme des carrés des deux autres côtés.)

*Exemple 1 (calculer l’hypoténuse) :* AB = 6 cm, AC = 8 cm. BC² = 36 + 64 = 100, donc **BC = 10 cm**.

*Exemple 2 (calculer un côté de l’angle droit) :* BC = 13 cm, AB = 5 cm. AC² = 169 − 25 = 144, donc **AC = 12 cm**.

## 4. La réciproque du théorème de Pythagore

> **Réciproque.** Si, dans un triangle ABC, **BC² = AB² + AC²**, alors le triangle est **rectangle en A**.

*Méthode :* on calcule séparément le carré du **plus grand côté** et la somme des carrés des deux autres.

*Exemple :* EF = 7, FG = 24, EG = 25. EG² = 625 ; EF² + FG² = 49 + 576 = 625. Égalité : le triangle EFG est **rectangle en F**.

Si l’égalité est fausse, le triangle **n’est pas rectangle**.

## 5. Le cosinus d’un angle aigu

> Dans un triangle rectangle, le **cosinus** d’un angle aigu est :
>
> **cos(angle) = côté adjacent / hypoténuse**

*Exemple :* ABC rectangle en A, angle B : côté adjacent [AB], hypoténuse [BC]. cos B = AB / BC.

- Le cosinus d’un angle aigu est toujours **compris entre 0 et 1**.
- La calculatrice donne le cosinus d’un angle (touche cos) et l’angle connaissant son cosinus (touche cos⁻¹), en mode degrés.

*Exemple :* AB = 4 cm, BC = 8 cm : cos B = 4/8 = 0,5, donc l’angle B mesure **60°**.

*Exemple :* BC = 10 cm et l’angle B mesure 30° : AB = BC × cos 30° ≈ 10 × 0,866 ≈ 8,7 cm.

*[Schéma : triangle ABC rectangle en A, hypoténuse et côté adjacent à l’angle B]*

## À retenir

```json
[
  {"notion": "Cercle circonscrit", "essentiel": "Centre au milieu de l’hypoténuse ; médiane issue de l’angle droit = moitié de l’hypoténuse"},
  {"notion": "Théorème de Pythagore", "essentiel": "Triangle rectangle en A : BC² = AB² + AC²"},
  {"notion": "Réciproque", "essentiel": "Si BC² = AB² + AC², le triangle est rectangle en A"},
  {"notion": "Cosinus", "essentiel": "cos(angle aigu) = côté adjacent / hypoténuse, compris entre 0 et 1"},
  {"notion": "Valeur utile", "essentiel": "cos 60° = 0,5"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le triangle RST est rectangle en R, avec RS = 9 cm et RT = 12 cm. Calcule l’hypoténuse ST (en cm).",
    "donnees": null,
    "reponse": {"ST": 15},
    "corrige": "ST² = RS² + RT² = 81 + 144 = 225, donc ST = 15 cm.",
    "indice": "Le carré de l’hypoténuse est la somme des carrés des deux autres côtés."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le triangle KLM est rectangle en K, avec LM = 17 cm et KL = 8 cm. Calcule KM (en cm).",
    "donnees": null,
    "reponse": {"KM": 15},
    "corrige": "LM² = KL² + KM², donc KM² = 289 − 64 = 225, et KM = 15 cm.",
    "indice": "LM est l’hypoténuse : retranche."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces triangles (longueurs des côtés en cm) : 6, 8, 10 ; 5, 6, 7 ; 5, 12, 13 ; 4, 5, 6 ; 8, 15, 17 ; 3, 3, 5.",
    "donnees": {"categories": {"rectangle": "Rectangle", "non_rectangle": "Non rectangle"}},
    "reponse": {"rectangle": ["6, 8, 10", "5, 12, 13", "8, 15, 17"], "non_rectangle": ["5, 6, 7", "4, 5, 6", "3, 3, 5"]},
    "corrige": "6² + 8² = 100 = 10² ; 5² + 12² = 169 = 13² ; 8² + 15² = 289 = 17² : rectangles. 25 + 36 = 61 ≠ 49 ; 16 + 25 = 41 ≠ 36 ; 9 + 9 = 18 ≠ 25 : non rectangles.",
    "indice": "Compare le carré du plus grand côté à la somme des carrés des deux autres."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "ABC est rectangle en A. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "L’hypoténuse est :", "choix": ["[AB]", "[BC]", "[AC]"]},
      {"q": "cos B est égal à :", "choix": ["AB / BC", "AC / BC", "AB / AC"]},
      {"q": "Le centre du cercle circonscrit à ABC est :", "choix": ["le point A", "le milieu de [BC]", "le milieu de [AB]"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. [BC], opposé à l’angle droit. 2. cos B = côté adjacent / hypoténuse = AB / BC. 3. Le milieu de l’hypoténuse [BC].",
    "indice": "Repère d’abord l’hypoténuse, en face de l’angle droit."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Une échelle de 5 m est posée contre un mur vertical. Son pied est à 3 m du mur. À quelle hauteur l’échelle touche-t-elle le mur ? Quel angle fait-elle avec le sol (donne son cosinus) ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Le mur, le sol et l’échelle forment un triangle rectangle au pied du mur ; l’échelle est l’hypoténuse (5 m). Hauteur h : 5² = 3² + h², donc h² = 25 − 9 = 16 et h = 4 m. L’angle avec le sol a pour côté adjacent le sol (3 m) : son cosinus vaut 3/5 = 0,6, ce qui donne environ 53°.",
    "indice": "Fais un schéma : où est l’angle droit, où est l’hypoténuse ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 46) ; Sunudaara, « Triangle rectangle, théorème de Pythagore, 4e » et « Le cosinus d’un angle aigu, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le chapitre contient-il dans le cahier les trois parties (cercle circonscrit, Pythagore, cosinus), ou le cosinus est-il vu ailleurs ?",
  "Un schéma à dessiner (triangle rectangle, hypoténuse, côté adjacent)."
]
```
