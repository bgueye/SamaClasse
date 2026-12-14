# Repérage dans le plan (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 6 « Repérage dans le plan » (`chapitre_id` 515)
- Statut prévu : `a_verifier`

## Titre

Repérage dans le plan : équations de droites et de cercles

## Objectifs

- Écrire une équation cartésienne et une équation réduite d’une droite
- Reconnaître des droites parallèles ou perpendiculaires à partir de leurs équations
- Écrire une représentation paramétrique d’une droite
- Écrire l’équation d’un cercle et reconnaître une équation de cercle

## Introduction

Un GPS repère ta position par deux nombres. En géométrie, un **repère** fait de même : chaque point a des coordonnées, et chaque droite, chaque cercle a une **équation**. On transforme ainsi un problème de figure en problème de calcul : deux droites sont-elles parallèles ? Un point est-il sur un cercle ? Il suffit de calculer.

## Corps

## 1. Repères

Un repère (O ; i⃗, j⃗) est formé d’une origine O et de deux vecteurs non colinéaires. Il est **orthonormé** si i⃗ et j⃗ sont orthogonaux et de norme 1. Les formules de distance et d’orthogonalité ne valent que dans un repère orthonormé.

## 2. Équation cartésienne d’une droite

Toute droite a une équation de la forme **ax + by + c = 0**, avec (a ; b) ≠ (0 ; 0).

- Le vecteur **u⃗(−b ; a)** est un **vecteur directeur** de la droite.
- Dans un repère orthonormé, le vecteur **n⃗(a ; b)** est **normal** (orthogonal) à la droite.

**Trouver l’équation de la droite passant par A et dirigée par u⃗.** M(x ; y) est sur la droite ⇔ AM⃗ et u⃗ sont colinéaires.

*Exemple :* A(1 ; 2), u⃗(3 ; 1). AM⃗(x − 1 ; y − 2). Colinéarité : (x − 1) × 1 − 3(y − 2) = 0, soit **x − 3y + 5 = 0**.

## 3. Équation réduite

Si b ≠ 0, on peut écrire **y = mx + p** : m est le **coefficient directeur**, p l’**ordonnée à l’origine**. Si b = 0, la droite est parallèle à l’axe des ordonnées : **x = k**.

- Par A(xA ; yA) et B(xB ; yB) avec xA ≠ xB : **m = (yB − yA) ÷ (xB − xA)**.
- Droites **parallèles** ⇔ même coefficient directeur m = m′.
- Dans un repère orthonormé, droites **perpendiculaires** ⇔ **m × m′ = −1**.

*Exemple :* A(1 ; 3), B(3 ; 7). m = 4 ÷ 2 = 2 ; p = 3 − 2 × 1 = 1. La droite (AB) a pour équation **y = 2x + 1**.

## 4. Représentation paramétrique

La droite passant par A(xA ; yA) et dirigée par u⃗(α ; β) est l’ensemble des points M tels que AM⃗ = t u⃗, t réel :

**x = xA + tα et y = yA + tβ** (t ∈ ℝ).

*Exemple :* par A(1 ; 2), dirigée par u⃗(3 ; 1) : x = 1 + 3t, y = 2 + t. Pour t = 1, on obtient le point (4 ; 3).

## 5. Équation d’un cercle

Dans un repère orthonormé, le cercle de centre Ω(a ; b) et de rayon r a pour équation **(x − a)² + (y − b)² = r²**.

En développant, on obtient x² + y² − 2ax − 2by + c = 0. Inversement, pour savoir si une équation x² + y² + … = 0 est celle d’un cercle, on fait apparaître des carrés.

*Exemple :* x² + y² − 4x + 6y − 12 = 0 ⇔ (x − 2)² − 4 + (y + 3)² − 9 − 12 = 0 ⇔ (x − 2)² + (y + 3)² = 25. C’est le cercle de **centre Ω(2 ; −3)** et de **rayon 5**.

## À retenir

```json
[
  {"notion": "Équation cartésienne", "essentiel": "ax + by + c = 0 ; vecteur directeur (−b ; a), vecteur normal (a ; b)"},
  {"notion": "Équation réduite", "essentiel": "y = mx + p ou x = k ; m = (yB − yA) ÷ (xB − xA)"},
  {"notion": "Positions", "essentiel": "Parallèles : m = m′ ; perpendiculaires (repère orthonormé) : m × m′ = −1"},
  {"notion": "Paramétrique", "essentiel": "x = xA + tα, y = yA + tβ, t réel"},
  {"notion": "Cercle", "essentiel": "(x − a)² + (y − b)² = r² ; on fait apparaître des carrés pour trouver centre et rayon"}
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
      {"q": "Un vecteur directeur de la droite 2x − y + 3 = 0 est :", "choix": ["(1 ; 2)", "(2 ; −1)", "(−1 ; 2)"]},
      {"q": "Les droites y = 3x + 1 et y = −⅓x + 4 sont :", "choix": ["parallèles", "perpendiculaires", "confondues"]},
      {"q": "Le cercle (x − 1)² + (y + 2)² = 9 a pour rayon :", "choix": ["9", "3", "81"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Pour ax + by + c = 0, u⃗(−b ; a) = (1 ; 2). 2. 3 × (−⅓) = −1 : perpendiculaires. 3. r² = 9, donc r = 3.",
    "indice": "Vecteur directeur de ax + by + c = 0 : (−b ; a)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Donne l’équation réduite y = mx + p de la droite passant par A(1 ; 3) et B(3 ; 7). Donne m et p.",
    "donnees": null,
    "reponse": {"m": 2, "p": 1},
    "corrige": "m = (7 − 3) ÷ (3 − 1) = 2. A est sur la droite : 3 = 2 × 1 + p, donc p = 1. Équation : y = 2x + 1. Vérification avec B : 2 × 3 + 1 = 7.",
    "indice": "Calcule d’abord le coefficient directeur."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "L’équation x² + y² − 4x + 6y − 12 = 0 est celle d’un cercle. Donne les coordonnées (a ; b) de son centre et son rayon r.",
    "donnees": null,
    "reponse": {"a": 2, "b": -3, "r": 5},
    "corrige": "x² − 4x = (x − 2)² − 4 et y² + 6y = (y + 3)² − 9. L’équation devient (x − 2)² + (y + 3)² = 4 + 9 + 12 = 25. Centre (2 ; −3), rayon 5.",
    "indice": "Écris x² − 4x et y² + 6y comme des carrés moins un nombre."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le point (4 ; 3) est sur la droite x − 3y + 5 = 0.",
      "La droite x = 2 a une équation réduite de la forme y = mx + p.",
      "Les droites 2x + y − 1 = 0 et 4x + 2y + 7 = 0 sont parallèles.",
      "Le point O(0 ; 0) est sur le cercle (x − 3)² + (y − 4)² = 25."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : 4 − 9 + 5 = 0. 2. Faux : c’est une droite parallèle à l’axe des ordonnées, sans coefficient directeur. 3. Vrai : vecteurs directeurs (−1 ; 2) et (−2 ; 4), colinéaires. 4. Vrai : 9 + 16 = 25.",
    "indice": "Remplace les coordonnées du point dans l’équation."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans un repère orthonormé, A(1 ; 2). Détermine une équation cartésienne de la droite (D) passant par A et perpendiculaire à la droite (Δ) : y = 2x − 5.",
    "donnees": null,
    "reponse": null,
    "corrige": "(Δ) a pour coefficient directeur 2. (D) est perpendiculaire, donc son coefficient directeur m vérifie 2m = −1, m = −½. (D) : y = −½x + p, et A ∈ (D) donne 2 = −½ + p, p = 5/2. Donc y = −½x + 5/2, soit en multipliant par 2 : x + 2y − 5 = 0. Vérification : 1 + 4 − 5 = 0.",
    "indice": "Perpendiculaires : m × m′ = −1."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Repère cartésien » (Seconde) : colinéarité, orthogonalité, équations cartésiennes et réduites, parallélisme et orthogonalité de droites, équations paramétriques, équations de cercle, changement de repère ; SunuMaths, fiche « Repérage » de 2nde S.
- Rédaction originale, aucun passage recopié. Le changement de repère n’est pas traité ici.

## Points à vérifier

```json
[
  "La formule de changement de repère (translation de l’origine) est-elle au programme de Seconde S ?",
  "Le vecteur normal (a ; b) est-il vu en Seconde ou seulement avec le produit scalaire ?"
]
```
