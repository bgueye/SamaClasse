# Équations et inéquations du second degré (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 4 « Équations et inéquations du second degré » (`chapitre_id` 115)
- Statut prévu : `a_verifier`

## Titre

Le second degré : discriminant, racines et signe du trinôme

## Objectifs

- Reconnaître une équation du second degré et résoudre les cas simples
- Calculer le discriminant et résoudre ax² + bx + c = 0
- Factoriser un trinôme qui a des racines
- Étudier le signe d’un trinôme et résoudre une inéquation du second degré

## Introduction

Un terrain rectangulaire a un périmètre de 34 m et une aire de 60 m². Quelles sont ses dimensions ? Si la longueur est x, la largeur est 17 − x, et l’aire donne x(17 − x) = 60, c’est-à-dire **x² − 17x + 60 = 0**. Une telle équation, où l’inconnue apparaît au carré, est une **équation du second degré**. Cette leçon te donne une méthode qui marche à tous les coups.

## Corps

## 1. Définitions

- Un **trinôme du second degré** est une expression **ax² + bx + c**, où a, b, c sont des réels et **a ≠ 0**.
- Une **racine** du trinôme est une solution de l’équation ax² + bx + c = 0.

**Cas simples, sans formule :**
- si c = 0 : ax² + bx = x(ax + b) = 0, donc x = 0 ou x = −b/a. *Exemple :* x² − 5x = 0 donne x = 0 ou x = 5 ;
- si b = 0 : ax² + c = 0, donc x² = −c/a. *Exemple :* 3x² − 12 = 0 donne x² = 4, soit x = −2 ou x = 2. Si −c/a < 0, pas de solution.

## 2. Le discriminant

Le **discriminant** du trinôme est le nombre **Δ = b² − 4ac** (Δ se lit « delta »).

| Signe de Δ | Solutions de ax² + bx + c = 0 |
|---|---|
| Δ > 0 | deux racines : **x₁ = (−b − √Δ) ÷ 2a** et **x₂ = (−b + √Δ) ÷ 2a** |
| Δ = 0 | une racine double : **x₀ = −b ÷ 2a** |
| Δ < 0 | aucune racine réelle |

*Exemple :* 2x² + 2x − 24 = 0. a = 2, b = 2, c = −24. Δ = 4 + 192 = 196 et √196 = 14. x₁ = (−2 − 14) ÷ 4 = −4 ; x₂ = (−2 + 14) ÷ 4 = 3. S = {−4 ; 3}.

*Autres exemples :* x² − 4x + 4 = 0 : Δ = 16 − 16 = 0, racine double x₀ = 2. x² + x + 1 = 0 : Δ = 1 − 4 = −3 < 0, pas de solution.

## 3. Factorisation

- Si Δ > 0 : **ax² + bx + c = a(x − x₁)(x − x₂)**.
- Si Δ = 0 : **ax² + bx + c = a(x − x₀)²**.
- Si Δ < 0 : le trinôme ne se factorise pas en facteurs du premier degré.

*Exemple :* 2x² + 2x − 24 = 2(x + 4)(x − 3).

## 4. Signe du trinôme

- Si Δ < 0 : le trinôme a **le signe de a** pour tout réel x.
- Si Δ = 0 : il a le signe de a, et s’annule en x₀.
- Si Δ > 0 : il a **le signe de a à l’extérieur des racines** et **le signe contraire de a entre les racines**.

*Exemple :* x² − x − 6. Δ = 1 + 24 = 25, racines −2 et 3, a = 1 > 0.

| x | −∞ | | −2 | | 3 | | +∞ |
|---|---|---|---|---|---|---|---|
| x² − x − 6 | | + | 0 | − | 0 | + | |

## 5. Inéquations du second degré

On ramène l’inéquation à la forme ax² + bx + c > 0 (ou <, ≥, ≤), puis on lit le tableau de signes.

*Exemple :* x² − x − 6 ≤ 0. D’après le tableau, S = **[−2 ; 3]**.

*Exemple :* 2x² − 3x − 2 > 0. Δ = 9 + 16 = 25 ; racines (3 − 5) ÷ 4 = −1/2 et (3 + 5) ÷ 4 = 2 ; a = 2 > 0, donc le trinôme est positif à l’extérieur des racines : S = **]−∞ ; −1/2[ ∪ ]2 ; +∞[**.

## 6. Retour au terrain

x² − 17x + 60 = 0 : Δ = 289 − 240 = 49, √49 = 7. x₁ = (17 − 7) ÷ 2 = 5 et x₂ = (17 + 7) ÷ 2 = 12. Le terrain mesure **12 m sur 5 m** (12 + 5 = 17 et 12 × 5 = 60).

**Remarque (somme et produit).** Quand Δ > 0, x₁ + x₂ = −b/a et x₁ × x₂ = c/a. Ici : 5 + 12 = 17 et 5 × 12 = 60.

## À retenir

```json
[
  {"notion": "Trinôme", "essentiel": "ax² + bx + c avec a ≠ 0 ; ses racines sont les solutions de ax² + bx + c = 0"},
  {"notion": "Discriminant", "essentiel": "Δ = b² − 4ac"},
  {"notion": "Racines", "essentiel": "Δ > 0 : x = (−b ± √Δ) ÷ 2a ; Δ = 0 : x₀ = −b ÷ 2a ; Δ < 0 : aucune racine"},
  {"notion": "Factorisation", "essentiel": "Δ > 0 : a(x − x₁)(x − x₂) ; Δ = 0 : a(x − x₀)²"},
  {"notion": "Signe", "essentiel": "Signe de a à l’extérieur des racines, signe contraire entre les racines ; signe de a partout si Δ < 0"}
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
      {"q": "Le discriminant de x² − 4x + 4 vaut :", "choix": ["0", "8", "−8"]},
      {"q": "L’équation x² + x + 1 = 0 a :", "choix": ["aucune solution réelle", "une solution", "deux solutions"]},
      {"q": "Les solutions de 3x² − 12 = 0 sont :", "choix": ["2 seulement", "−2 et 2", "4"]}
    ]},
    "reponse": [0, 0, 1],
    "corrige": "1. Δ = 16 − 16 = 0. 2. Δ = 1 − 4 = −3 < 0 : aucune solution réelle. 3. x² = 4, donc x = −2 ou x = 2.",
    "indice": "Δ = b² − 4ac."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous l’équation x² − 5x + 6 = 0. Donne la plus petite racine x₁, puis la plus grande x₂.",
    "donnees": null,
    "reponse": {"x1": 2, "x2": 3},
    "corrige": "a = 1, b = −5, c = 6. Δ = 25 − 24 = 1, √Δ = 1. x₁ = (5 − 1) ÷ 2 = 2 et x₂ = (5 + 1) ÷ 2 = 3. S = {2 ; 3}. Vérification : 4 − 10 + 6 = 0 et 9 − 15 + 6 = 0.",
    "indice": "Attention : b = −5, donc −b = 5."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un terrain rectangulaire a un périmètre de 34 m et une aire de 60 m². Calcule sa longueur et sa largeur.",
    "donnees": null,
    "reponse": {"longueur": 12, "largeur": 5},
    "corrige": "Longueur + largeur = 17. Si la longueur est x, x(17 − x) = 60, soit x² − 17x + 60 = 0. Δ = 289 − 240 = 49. Racines : (17 − 7) ÷ 2 = 5 et (17 + 7) ÷ 2 = 12. Le terrain mesure 12 m sur 5 m.",
    "indice": "Le demi-périmètre donne la somme des deux dimensions."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "−x² + x + 2 est positif pour x = 0.",
      "x² + 1 est strictement positif pour tout réel x.",
      "Si Δ < 0, le trinôme change de signe.",
      "Les solutions de x² − x − 6 ≤ 0 forment l’intervalle [−2 ; 3]."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : il vaut 2. 2. Vrai : Δ = −4 < 0 et a = 1 > 0. 3. Faux : il garde le signe de a. 4. Vrai : racines −2 et 3, a > 0, trinôme négatif entre les racines.",
    "indice": "Utilise la règle du signe du trinôme."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Résous l’inéquation 2x² − 3x − 2 > 0 en expliquant chaque étape.",
    "donnees": null,
    "reponse": null,
    "corrige": "a = 2, b = −3, c = −2. Δ = 9 + 16 = 25, √Δ = 5. Racines : (3 − 5) ÷ 4 = −1/2 et (3 + 5) ÷ 4 = 2. Comme a = 2 > 0, le trinôme est positif à l’extérieur des racines et négatif entre elles. L’inégalité est stricte, donc les racines sont exclues : S = ]−∞ ; −1/2[ ∪ ]2 ; +∞[.",
    "indice": "Calcule Δ, les racines, puis fais le tableau de signes."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiches de TD de Seconde L (« Équations et inéquations du second degré ») ; Sunudaara, cours « Équation du second degré » (Seconde S). Deux erreurs relevées chez Sunudaara (facteur −2 oublié dans une forme canonique, signe d’une racine dans l’exemple à paramètre) ne concernent pas ce brouillon. Les fiches SunuMaths n’ont pas pu être ouvertes (protection du site).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La forme canonique et le discriminant réduit Δ′ sont-ils au programme de Seconde L ? Je ne les ai pas mis.",
  "Somme et produit des racines : simple remarque ici ; le cours les développe-t-il ?"
]
```
