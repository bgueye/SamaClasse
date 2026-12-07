# Repérage dans le plan (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 12 « Repérage dans le plan » (`chapitre_id` 327, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Coordonnées, vecteurs et équations de droites

## Objectifs

- Calculer les coordonnées d’un vecteur, d’un milieu, et une distance
- Reconnaître des vecteurs égaux, colinéaires ou orthogonaux par leurs coordonnées
- Déterminer l’équation d’une droite
- Reconnaître des droites parallèles ou perpendiculaires

## Introduction

Sur une carte, on repère une ville par deux nombres, comme sa longitude et sa latitude. Dans un plan muni d’un **repère**, chaque point a de même deux **coordonnées**. Avec elles, on calcule des longueurs, on prouve qu’une figure est un parallélogramme ou que deux droites sont perpendiculaires, sans rien mesurer.

## Corps

Le plan est muni d’un **repère orthonormal** (O, I, J) : les axes sont perpendiculaires et OI = OJ = 1. Le vecteur AB s’écrit **→AB**.

## 1. Coordonnées d’un vecteur

Si A(x_A ; y_A) et B(x_B ; y_B), le vecteur →AB a pour coordonnées :

> **→AB (x_B − x_A ; y_B − y_A)**

*Exemple :* A(−2 ; 1), B(3 ; 4) : →AB (3 − (−2) ; 4 − 1) = **(5 ; 3)**.

- Deux vecteurs sont **égaux** si et seulement s’ils ont les **mêmes coordonnées**.
- Si →u (x ; y) et →v (x’ ; y’), alors →u + →v (x + x’ ; y + y’) et k→u (kx ; ky).

## 2. Milieu et distance

> **Milieu** I de [AB] : **I ((x_A + x_B)/2 ; (y_A + y_B)/2)**
>
> **Distance** : **AB = √((x_B − x_A)² + (y_B − y_A)²)**

*Exemple :* A(−2 ; 1), B(3 ; 4) : milieu I(0,5 ; 2,5) ; AB = √(25 + 9) = **√34**.

**Parallélogramme.** ABCD est un parallélogramme si et seulement si **→AB = →DC**, ou si ses diagonales [AC] et [BD] ont le **même milieu**.

*Exemple :* O(−5 ; 1), P(−3 ; 4), Q(3 ; 2), R(1 ; −1). →OP (2 ; 3) et →RQ (2 ; 3) sont égaux : **OPQR est un parallélogramme**.

## 3. Vecteurs colinéaires et orthogonaux

Soit →u (x ; y) et →v (x’ ; y’).

> **Colinéaires** si et seulement si **xy’ − x’y = 0**.
>
> **Orthogonaux** (directions perpendiculaires) si et seulement si **xx’ + yy’ = 0**.

*Exemples :* →u (2 ; 3) et →v (−4 ; −6) : 2 × (−6) − (−4) × 3 = −12 + 12 = 0, **colinéaires**. →u (2 ; 3) et →w (3 ; −2) : 2 × 3 + 3 × (−2) = 0, **orthogonaux**.

## 4. Équation d’une droite

Une droite non parallèle à l’axe des ordonnées a une équation de la forme **y = ax + b** :

- **a** est le **coefficient directeur** ; si A et B sont sur la droite, **a = (y_B − y_A)/(x_B − x_A)** ;
- **b** est l’**ordonnée à l’origine**.

Une droite parallèle à l’axe des ordonnées a une équation de la forme **x = c**.

*Exemple :* droite (AB) avec A(1 ; 2) et B(3 ; 6) : a = (6 − 2)/(3 − 1) = 2 ; puis 2 = 2 × 1 + b, donc b = 0. **(AB) : y = 2x**.

**Un point est-il sur la droite ?** On remplace ses coordonnées dans l’équation : C(2 ; 4) vérifie 4 = 2 × 2, donc C est sur (AB).

## 5. Droites parallèles et perpendiculaires

Soit (D) : y = ax + b et (D’) : y = a’x + b’.

> **(D) et (D’) sont parallèles** si et seulement si **a = a’**.
>
> **(D) et (D’) sont perpendiculaires** si et seulement si **a × a’ = −1**.

*Exemple :* y = 2x + 1 et y = 2x − 3 sont parallèles ; y = 2x + 1 et y = −½x + 4 sont perpendiculaires (2 × (−½) = −1).

## À retenir

```json
[
  {"notion": "Coordonnées de →AB", "essentiel": "(x_B − x_A ; y_B − y_A) ; vecteurs égaux : mêmes coordonnées"},
  {"notion": "Milieu et distance", "essentiel": "I((x_A + x_B)/2 ; (y_A + y_B)/2) ; AB = √((x_B − x_A)² + (y_B − y_A)²)"},
  {"notion": "Colinéaires, orthogonaux", "essentiel": "Colinéaires : xy’ − x’y = 0 ; orthogonaux : xx’ + yy’ = 0"},
  {"notion": "Équation de droite", "essentiel": "y = ax + b avec a = (y_B − y_A)/(x_B − x_A) ; ou x = c"},
  {"notion": "Parallèles, perpendiculaires", "essentiel": "Parallèles : a = a’ ; perpendiculaires : a × a’ = −1"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "A(1 ; −2) et B(5 ; 1). Calcule les coordonnées de →AB, puis la distance AB.",
    "donnees": null,
    "reponse": {"x_AB": 4, "y_AB": 3, "AB": 5},
    "corrige": "→AB (5 − 1 ; 1 − (−2)) = (4 ; 3). AB = √(4² + 3²) = √25 = 5.",
    "indice": "Coordonnées de →AB : arrivée moins départ. La distance vient de Pythagore."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "E(4 ; 3), F(−2 ; 2) et G(5 ; −1). Calcule les coordonnées du point H tel que EFGH soit un parallélogramme.",
    "donnees": null,
    "reponse": {"x_H": 11, "y_H": 0},
    "corrige": "EFGH parallélogramme : →EF = →HG. →EF (−6 ; −1). →HG (5 − x ; −1 − y). Donc 5 − x = −6, x = 11 ; −1 − y = −1, y = 0. H(11 ; 0).",
    "indice": "Écris l’égalité →EF = →HG avec les coordonnées, puis résous deux petites équations."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Les vecteurs sont-ils colinéaires, orthogonaux, ou ni l’un ni l’autre ?",
    "donnees": {"questions": [
      {"q": "→u (3 ; −1) et →v (−6 ; 2)", "choix": ["colinéaires", "orthogonaux", "ni l’un ni l’autre"]},
      {"q": "→u (2 ; 5) et →v (5 ; −2)", "choix": ["colinéaires", "orthogonaux", "ni l’un ni l’autre"]},
      {"q": "→u (1 ; 2) et →v (3 ; 1)", "choix": ["colinéaires", "orthogonaux", "ni l’un ni l’autre"]}
    ]},
    "reponse": [0, 1, 2],
    "corrige": "1. 3 × 2 − (−6) × (−1) = 6 − 6 = 0 : colinéaires. 2. 2 × 5 + 5 × (−2) = 0 : orthogonaux. 3. 1 × 1 − 3 × 2 = −5 ≠ 0 et 1 × 3 + 2 × 1 = 5 ≠ 0 : ni l’un ni l’autre.",
    "indice": "Calcule xy’ − x’y (colinéaires si 0), puis xx’ + yy’ (orthogonaux si 0)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Détermine l’équation y = ax + b de la droite passant par A(−1 ; 5) et B(2 ; −1) : donne a et b.",
    "donnees": null,
    "reponse": {"a": -2, "b": 3},
    "corrige": "a = (−1 − 5)/(2 − (−1)) = −6/3 = −2. Puis 5 = −2 × (−1) + b, donc b = 3. (AB) : y = −2x + 3.",
    "indice": "Calcule d’abord le coefficient directeur, puis remplace les coordonnées de A pour trouver b."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On donne (D) : y = 3x − 2 et le point A(3 ; 1). Détermine l’équation de la droite (Δ) qui passe par A et qui est perpendiculaire à (D).",
    "donnees": null,
    "reponse": null,
    "corrige": "(Δ) : y = a’x + b’ avec 3 × a’ = −1, donc a’ = −1/3. A est sur (Δ) : 1 = −1/3 × 3 + b’, donc b’ = 2. (Δ) : y = −(1/3)x + 2.",
    "indice": "Deux droites perpendiculaires ont des coefficients dont le produit vaut −1 ; utilise ensuite les coordonnées de A."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Repérage dans le plan » : coordonnées, parallélogramme, colinéaires, orthogonaux) ;
  [Sunudaara, Repérage dans le plan 3e](https://www.sunudaara.com/mathematiques/rep%C3%A9rage-dans-le-plan-3e).
- Rédaction originale, aucun passage recopié. Exemples et exercice 2 repris des points d’exercices du fascicule.

## Points à vérifier

```json
[
  "Équations de droites et condition a × a’ = −1 : dans ce chapitre ou dans « Applications affines » au Sénégal ?",
  "Notation des coordonnées avec indices x_A : l’application n’affiche pas d’indice ; acceptable ?"
]
```
