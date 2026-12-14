# Transformations du plan (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 12 « Transformations du plan » (`chapitre_id` 509)
- Statut prévu : `a_verifier`

## Titre

Translations, symétries, homothéties et rotations

## Objectifs

- Définir et construire l’image d’un point par une translation, une symétrie, une homothétie, une rotation
- Connaître les propriétés conservées par chaque transformation
- Écrire l’expression analytique d’une translation ou d’une homothétie
- Reconnaître une transformation à partir de son expression analytique

## Introduction

Les motifs des tissus wax, des pagnes tissés ou des carreaux d’une mosquée se répètent par glissement, par retournement, par rotation autour d’un point. En mathématiques, ces mouvements sont des **transformations** du plan : à chaque point M, elles associent un unique point M′, son **image**. Bien les connaître permet de démontrer qu’une figure est l’image d’une autre, et donc qu’elles ont les mêmes propriétés.

## Corps

## 1. Translation

La **translation de vecteur u⃗** associe à M le point M′ tel que **MM′⃗ = u⃗**.

- Si M′ et N′ sont les images de M et N, alors **M′N′⃗ = MN⃗** : la translation conserve les distances, les angles, le parallélisme.
- L’image d’une droite est une droite **parallèle**.
- Aucun point n’est invariant (sauf si u⃗ = 0⃗).

**Expression analytique.** Si u⃗(a ; b) : **x′ = x + a et y′ = y + b**.

## 2. Symétries

- **Symétrie centrale** de centre Ω : Ω est le milieu de [MM′], soit **ΩM′⃗ = −ΩM⃗**. Expression : si Ω(a ; b), x′ = 2a − x, y′ = 2b − y. L’image d’une droite est une droite parallèle.
- **Symétrie orthogonale** d’axe (D) : (D) est la médiatrice de [MM′] (si M ∉ (D)). Elle conserve les distances, mais **inverse l’orientation** des angles.

## 3. Homothétie

L’**homothétie de centre Ω et de rapport k** (k ≠ 0) associe à M le point M′ tel que **ΩM′⃗ = k ΩM⃗**.

- **M′N′⃗ = k MN⃗**, donc **M′N′ = |k| × MN** : les longueurs sont multipliées par |k|, les aires par k².
- L’image d’une droite est une droite **parallèle** ; les angles sont conservés.
- Ω est le seul point invariant (si k ≠ 1). Avec k = −1, c’est la symétrie de centre Ω.

**Expression analytique.** Si Ω(a ; b) : **x′ − a = k(x − a) et y′ − b = k(y − b)**.

*Exemple :* homothétie de centre Ω(1 ; 2) et de rapport 3. Image de M(2 ; 0) : x′ = 1 + 3 × 1 = 4, y′ = 2 + 3 × (−2) = −4. **M′(4 ; −4)**.

## 4. Rotation

La **rotation de centre Ω et d’angle θ** associe à M ≠ Ω le point M′ tel que **ΩM′ = ΩM** et **(ΩM⃗, ΩM′⃗) = θ** ; l’image de Ω est Ω.

- Elle conserve les distances et les angles orientés.
- L’image d’une droite (D) est une droite (D′) qui fait avec (D) un angle θ. Avec θ = π/2, (D) et (D′) sont **perpendiculaires**.
- Avec θ = π, c’est la symétrie de centre Ω.

## 5. Reconnaître une transformation

On lit l’expression analytique :
- x′ = x + a, y′ = y + b : **translation** de vecteur (a ; b) ;
- x′ = kx + p, y′ = ky + q avec k ≠ 1 : **homothétie** de rapport k ; son centre est le point invariant, solution de x = kx + p, y = ky + q.

*Exemple :* x′ = −x − 2, y′ = −y + 6. C’est une homothétie de rapport −1, donc une symétrie centrale. Centre : x = −x − 2 donne x = −1, y = −y + 6 donne y = 3. **Centre Ω(−1 ; 3)**.

*[Schéma : un triangle ABC et ses images par une translation de vecteur u⃗, par une homothétie de centre Ω et de rapport 2, et par une rotation de centre Ω et d’angle π/2]*

## À retenir

```json
[
  {"notion": "Translation", "essentiel": "MM′⃗ = u⃗ ; x′ = x + a, y′ = y + b ; pas de point invariant"},
  {"notion": "Symétrie centrale", "essentiel": "Ω milieu de [MM′] ; x′ = 2a − x, y′ = 2b − y"},
  {"notion": "Homothétie", "essentiel": "ΩM′⃗ = k ΩM⃗ ; longueurs × |k|, aires × k² ; image d’une droite parallèle"},
  {"notion": "Rotation", "essentiel": "ΩM′ = ΩM et (ΩM⃗, ΩM′⃗) = θ ; conserve distances et angles"},
  {"notion": "Reconnaître", "essentiel": "x′ = x + a : translation ; x′ = kx + p (k ≠ 1) : homothétie de centre le point invariant"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque transformation à une propriété qui la caractérise.",
    "donnees": {
      "gauche": ["Translation de vecteur u⃗", "Homothétie de centre Ω et de rapport k", "Rotation de centre Ω et d’angle θ", "Symétrie de centre Ω"],
      "droite": ["ΩM′⃗ = k ΩM⃗", "MM′⃗ = u⃗", "Ω est le milieu de [MM′]", "ΩM′ = ΩM et (ΩM⃗, ΩM′⃗) = θ"]
    },
    "reponse": {"Translation de vecteur u⃗": "MM′⃗ = u⃗", "Homothétie de centre Ω et de rapport k": "ΩM′⃗ = k ΩM⃗", "Rotation de centre Ω et d’angle θ": "ΩM′ = ΩM et (ΩM⃗, ΩM′⃗) = θ", "Symétrie de centre Ω": "Ω est le milieu de [MM′]"},
    "corrige": "Ce sont les définitions de chaque transformation.",
    "indice": "Relis la définition de chaque transformation."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Donne les coordonnées (x ; y) de l’image de M(2 ; 0) par l’homothétie de centre Ω(1 ; 2) et de rapport 3.",
    "donnees": null,
    "reponse": {"x": 4, "y": -4},
    "corrige": "ΩM⃗(1 ; −2), donc ΩM′⃗ = 3 ΩM⃗ = (3 ; −6). M′ = (1 + 3 ; 2 − 6) = (4 ; −4).",
    "indice": "Calcule ΩM⃗, multiplie par 3, puis ajoute aux coordonnées de Ω."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "L’application f est définie par x′ = −x − 2 et y′ = −y + 6. C’est une symétrie centrale. Donne les coordonnées (a ; b) de son centre.",
    "donnees": null,
    "reponse": {"a": -1, "b": 3},
    "corrige": "Le centre est invariant : a = −a − 2 donne a = −1, et b = −b + 6 donne b = 3. Centre (−1 ; 3). Contrôle : x′ = 2 × (−1) − x et y′ = 2 × 3 − y.",
    "indice": "Cherche le point M tel que M′ = M."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une homothétie de rapport 2 multiplie les aires par 2.",
      "L’image d’une droite par une translation est une droite parallèle.",
      "Une rotation d’angle π/2 transforme une droite en une droite perpendiculaire.",
      "Une translation de vecteur non nul a un point invariant."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : les aires sont multipliées par k² = 4. 2. Vrai. 3. Vrai : l’angle entre (D) et son image est π/2. 4. Faux : tous les points sont déplacés de u⃗.",
    "indice": "Les longueurs sont multipliées par |k|, les aires par k²."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "La droite (D) a pour équation x + 2y − 3 = 0. Détermine une équation de son image (D′) par la translation de vecteur u⃗(2 ; 1).",
    "donnees": null,
    "reponse": null,
    "corrige": "La translation s’écrit x′ = x + 2, y′ = y + 1, donc x = x′ − 2 et y = y′ − 1. M est sur (D) ⇔ (x′ − 2) + 2(y′ − 1) − 3 = 0 ⇔ x′ + 2y′ − 7 = 0. (D′) : x + 2y − 7 = 0. Elle est bien parallèle à (D) (mêmes coefficients de x et y). Contrôle : A(3 ; 0) ∈ (D) a pour image (5 ; 1), et 5 + 2 − 7 = 0.",
    "indice": "Exprime x et y en fonction de x′ et y′, puis remplace dans l’équation de (D)."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiche de TD « Transformations » du lycée de Louga (2nde S, 2012-2013) : translation, homothétie, rotation, images de droites, expressions analytiques, points invariants ; l’exercice sur la droite x + 2y − 3 = 0 et le vecteur (2 ; 1) en est inspiré. Aucun cours rédigé trouvé pour ce chapitre : contenu d’après le programme et les connaissances usuelles.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La symétrie orthogonale et la composition de transformations sont-elles au programme de Seconde S ?",
  "L’expression analytique de la rotation (au moins pour θ = π/2) est-elle demandée ?"
]
```
