# Polynômes et fractions rationnelles (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 8 « Polynômes et fractions rationnelles » (`chapitre_id` 513)
- Statut prévu : `a_verifier`

## Titre

Polynômes, factorisation par une racine et fractions rationnelles

## Objectifs

- Reconnaître un polynôme, son degré et ses coefficients
- Utiliser l’égalité de deux polynômes (identification des coefficients)
- Factoriser un polynôme dont on connaît une racine (division, identification, Hörner)
- Déterminer l’ensemble de définition d’une fraction rationnelle et la simplifier

## Introduction

Les trinômes du second degré ne suffisent pas toujours : le volume d’une boîte fabriquée en découpant des carrés dans une plaque de carton s’écrit avec x³. Pour résoudre une équation du troisième degré, on cherche une **racine évidente**, puis on **factorise** pour revenir au second degré. C’est la technique centrale de ce chapitre.

## Corps

## 1. Polynômes

Un **polynôme** est une expression de la forme P(x) = aₙxⁿ + … + a₁x + a₀, où les aᵢ sont des réels. Si aₙ ≠ 0, n est le **degré** de P.

- 3x³ − 2x + 1 est de degré 3 ; 5 est de degré 0 ; √x et 1/x ne sont **pas** des polynômes.
- **Égalité** : deux polynômes sont égaux (pour tout x) si et seulement s’ils ont le même degré et les **mêmes coefficients**.
- Le degré d’un produit est la **somme** des degrés.

## 2. Racines et factorisation

Un réel α est **racine** de P si **P(α) = 0**.

**Théorème.** α est racine de P ⇔ P(x) se factorise par (x − α) : **P(x) = (x − α) Q(x)**, où Q est de degré un de moins.

On cherche d’abord une **racine évidente** parmi 0, 1, −1, 2, −2…

*Exemple :* P(x) = x³ − 2x² − 5x + 6. P(1) = 1 − 2 − 5 + 6 = 0 : 1 est racine. Donc P(x) = (x − 1)(ax² + bx + c).

## 3. Trouver le quotient Q

**Par identification.** On développe (x − 1)(ax² + bx + c) = ax³ + (b − a)x² + (c − b)x − c, et on identifie avec x³ − 2x² − 5x + 6 : a = 1 ; b − a = −2, donc b = −1 ; −c = 6, donc c = −6 (contrôle : c − b = −6 + 1 = −5). Q(x) = x² − x − 6.

**Par la méthode de Hörner.** On écrit les coefficients de P et la racine :

| | 1 | −2 | −5 | 6 |
|---|---|---|---|---|
| α = 1 | | 1 | −1 | −6 |
| | **1** | **−1** | **−6** | **0** |

On abaisse le premier coefficient, on le multiplie par α, on l’ajoute au suivant, et ainsi de suite. La dernière case est le reste (0, car 1 est racine) ; les autres sont les coefficients de Q.

**Fin de la factorisation.** x² − x − 6 a pour racines −2 et 3. Donc **P(x) = (x − 1)(x + 2)(x − 3)**, et l’équation P(x) = 0 a pour solutions {−2 ; 1 ; 3}.

On peut aussi poser une **division euclidienne** de P par (x − 1), comme une division de nombres.

## 4. Fractions rationnelles

Une **fraction rationnelle** est un quotient F(x) = P(x) ÷ Q(x) de deux polynômes. Elle est définie pour les réels x tels que **Q(x) ≠ 0**.

*Exemple :* F(x) = (x² − 4) ÷ (x² − x − 2). Le dénominateur s’annule pour x = −1 et x = 2 (racines de x² − x − 2). Ensemble de définition : **D = ℝ − {−1 ; 2}**. Pour x ∈ D :

F(x) = (x − 2)(x + 2) ÷ ((x − 2)(x + 1)) = **(x + 2) ÷ (x + 1)**.

La simplification n’est valable **que sur D** : F n’est pas définie en 2, même si l’expression simplifiée l’est.

## À retenir

```json
[
  {"notion": "Polynôme", "essentiel": "aₙxⁿ + … + a₀ ; degré n si aₙ ≠ 0 ; égaux ⇔ mêmes coefficients"},
  {"notion": "Racine", "essentiel": "P(α) = 0 ⇔ P(x) = (x − α) Q(x)"},
  {"notion": "Quotient", "essentiel": "Identification des coefficients, méthode de Hörner ou division euclidienne"},
  {"notion": "Racine évidente", "essentiel": "On teste 0, 1, −1, 2, −2 pour commencer"},
  {"notion": "Fraction rationnelle", "essentiel": "P/Q définie quand Q(x) ≠ 0 ; une simplification n’est valable que sur l’ensemble de définition"}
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
      {"q": "Le degré de (2x² + 1)(x³ − x) est :", "choix": ["5", "6", "3"]},
      {"q": "Une racine évidente de x³ − 2x² − 5x + 6 est :", "choix": ["1", "0", "−1"]},
      {"q": "L’expression 1/x + x est-elle un polynôme ?", "choix": ["oui", "non"]}
    ]},
    "reponse": [0, 0, 1],
    "corrige": "1. Degré du produit = 2 + 3 = 5. 2. P(1) = 1 − 2 − 5 + 6 = 0. 3. Non : 1/x n’est pas une puissance positive de x.",
    "indice": "Le degré d’un produit est la somme des degrés."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On sait que x³ − 2x² − 5x + 6 = (x − 1)(ax² + bx + c). Trouve a, b et c par identification.",
    "donnees": null,
    "reponse": {"a": 1, "b": -1, "c": -6},
    "corrige": "(x − 1)(ax² + bx + c) = ax³ + (b − a)x² + (c − b)x − c. Donc a = 1, b − a = −2 soit b = −1, −c = 6 soit c = −6 ; contrôle : c − b = −5. Q(x) = x² − x − 6.",
    "indice": "Développe, puis compare les coefficients terme à terme."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous x³ − 2x² − 5x + 6 = 0. Donne les trois solutions dans l’ordre croissant : x1, x2, x3.",
    "donnees": null,
    "reponse": {"x1": -2, "x2": 1, "x3": 3},
    "corrige": "1 est racine, et x³ − 2x² − 5x + 6 = (x − 1)(x² − x − 6). Pour x² − x − 6 : Δ = 1 + 24 = 25, racines (1 − 5) ÷ 2 = −2 et (1 + 5) ÷ 2 = 3. S = {−2 ; 1 ; 3}.",
    "indice": "Utilise la factorisation de l’exercice précédent."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si P(2) = 0, alors P(x) est divisible par (x − 2).",
      "F(x) = (x² − 4) ÷ (x² − x − 2) est définie pour x = 2.",
      "Pour x ≠ −1 et x ≠ 2, F(x) = (x + 2) ÷ (x + 1).",
      "Les polynômes 2x² + 3 et ax² + bx + 3 sont égaux si a = 2 et b = 0."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : c’est le théorème de factorisation. 2. Faux : le dénominateur vaut 4 − 2 − 2 = 0 en 2. 3. Vrai : on simplifie par (x − 2), non nul sur D. 4. Vrai : mêmes coefficients.",
    "indice": "Une fraction n’est pas définie là où son dénominateur s’annule."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Soit P(x) = 2x³ + x² − 5x + 2. Vérifie que 1 est racine, puis factorise P(x) en produit de facteurs du premier degré avec la méthode de Hörner.",
    "donnees": null,
    "reponse": null,
    "corrige": "P(1) = 2 + 1 − 5 + 2 = 0 : 1 est racine. Hörner avec les coefficients 2, 1, −5, 2 et α = 1 : on abaisse 2 ; 2 × 1 + 1 = 3 ; 3 × 1 − 5 = −2 ; −2 × 1 + 2 = 0 (reste nul). Donc P(x) = (x − 1)(2x² + 3x − 2). Pour 2x² + 3x − 2 : Δ = 9 + 16 = 25, racines (−3 − 5) ÷ 4 = −2 et (−3 + 5) ÷ 4 = ½. Donc 2x² + 3x − 2 = 2(x + 2)(x − ½) = (x + 2)(2x − 1), et P(x) = (x − 1)(x + 2)(2x − 1).",
    "indice": "La dernière case du tableau de Hörner doit valoir 0."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Polynômes » (Seconde) : égalités remarquables, définitions, égalité, opérations, racine, division euclidienne (algorithme, identification, Hörner), fractions rationnelles et ensemble de définition ; SunuMaths, fiche de TD de 2nde S.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les trois méthodes (division posée, identification, Hörner) sont-elles toutes exigées, ou le professeur en privilégie-t-il une ?",
  "Le signe d’une fraction rationnelle (tableau de signes) est-il traité dans ce chapitre ?"
]
```
