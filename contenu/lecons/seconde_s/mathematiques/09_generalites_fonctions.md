# Généralités sur les fonctions (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 9 « Généralités sur les fonctions » (`chapitre_id` 512)
- Statut prévu : `a_verifier`

## Titre

Fonctions : ensemble de définition, sens de variation, parité et symétries

## Objectifs

- Déterminer l’ensemble de définition d’une fonction
- Étudier le sens de variation avec le taux de variation et dresser un tableau de variation
- Reconnaître une fonction paire ou impaire
- Utiliser un axe ou un centre de symétrie d’une courbe

## Introduction

La température à Kédougou au fil d’une journée, le prix d’un taxi selon la distance, l’aire d’un carré selon son côté : à chaque valeur d’une grandeur correspond **une seule** valeur d’une autre. C’est une **fonction**. Ce chapitre donne le vocabulaire et les outils pour les étudier toutes : où elles sont définies, où elles montent, où elles descendent, et quelles symétries a leur courbe.

## Corps

## 1. Définition et ensemble de définition

Une **fonction** f associe à chaque réel x d’un ensemble D_f **un unique** réel f(x), son **image**. D_f est l’**ensemble de définition**.

- Un **dénominateur** ne doit pas s’annuler.
- Ce qui est **sous une racine carrée** doit être positif ou nul.

*Exemples :* f(x) = 1/(x − 3) : D_f = ℝ − {3}. g(x) = √(2x − 4) : 2x − 4 ≥ 0, donc D_g = [2 ; +∞[. h(x) = (x + 1)/(x² − 4) : D_h = ℝ − {−2 ; 2}.

## 2. Courbe représentative

La **courbe** C_f est l’ensemble des points M(x ; f(x)) pour x ∈ D_f. Un point A(a ; b) est sur C_f ⇔ a ∈ D_f et f(a) = b.

## 3. Sens de variation

- f est **croissante** sur un intervalle I si, pour a < b dans I, f(a) ≤ f(b).
- f est **décroissante** sur I si, pour a < b dans I, f(a) ≥ f(b).
- Elle est **monotone** sur I si elle est croissante ou décroissante sur tout I.

**Taux de variation.** Pour a ≠ b dans I : **T = (f(b) − f(a)) ÷ (b − a)**. Si T ≥ 0 pour tous a ≠ b de I, f est croissante sur I ; si T ≤ 0, elle est décroissante.

*Exemple :* f(x) = x². T = (b² − a²) ÷ (b − a) = **a + b**. Sur [0 ; +∞[, a + b ≥ 0 : f est croissante. Sur ]−∞ ; 0], a + b ≤ 0 : f est décroissante.

| x | −∞ | | 0 | | +∞ |
|---|---|---|---|---|---|
| f(x) = x² | | ↘ | 0 | ↗ | |

## 4. Parité

D_f doit être **symétrique par rapport à 0** (si x ∈ D_f, alors −x ∈ D_f).

- f est **paire** si f(−x) = f(x) : sa courbe est **symétrique par rapport à l’axe des ordonnées**. *Exemples :* x², |x|.
- f est **impaire** si f(−x) = −f(x) : sa courbe est **symétrique par rapport à l’origine O**. *Exemples :* x³, 1/x.
- Une fonction peut n’être ni paire ni impaire : f(x) = x² + x donne f(−1) = 0 et f(1) = 2.

## 5. Axe et centre de symétrie

- La droite **x = a** est un **axe de symétrie** de C_f si, pour tout h tel que a + h et a − h sont dans D_f : **f(a − h) = f(a + h)**.
- Le point **Ω(a ; b)** est un **centre de symétrie** de C_f si : **f(a − h) + f(a + h) = 2b**.

*Exemple :* f(x) = x² − 4x + 1. f(2 + h) = (2 + h)² − 8 − 4h + 1 = h² − 3, et f(2 − h) = h² − 3. La droite **x = 2** est un axe de symétrie de la courbe.

**Périodicité.** f est **périodique de période T** (T > 0) si f(x + T) = f(x) pour tout x. Les fonctions sinus et cosinus sont périodiques de période 2π.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Dénominateur non nul ; quantité sous une racine positive ou nulle"},
  {"notion": "Variation", "essentiel": "Taux de variation (f(b) − f(a)) ÷ (b − a) : positif, croissante ; négatif, décroissante"},
  {"notion": "Parité", "essentiel": "Paire : f(−x) = f(x), symétrie par rapport à l’axe des ordonnées ; impaire : f(−x) = −f(x), symétrie par rapport à O"},
  {"notion": "Axe de symétrie", "essentiel": "x = a est axe si f(a − h) = f(a + h)"},
  {"notion": "Centre de symétrie", "essentiel": "Ω(a ; b) est centre si f(a − h) + f(a + h) = 2b"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque fonction à son ensemble de définition.",
    "donnees": {
      "gauche": ["f(x) = 1/(x − 3)", "g(x) = √(2x − 4)", "h(x) = (x + 1)/(x² − 4)", "k(x) = x³ − x"],
      "droite": ["ℝ", "ℝ − {3}", "[2 ; +∞[", "ℝ − {−2 ; 2}"]
    },
    "reponse": {"f(x) = 1/(x − 3)": "ℝ − {3}", "g(x) = √(2x − 4)": "[2 ; +∞[", "h(x) = (x + 1)/(x² − 4)": "ℝ − {−2 ; 2}", "k(x) = x³ − x": "ℝ"},
    "corrige": "f : x − 3 ≠ 0. g : 2x − 4 ≥ 0, soit x ≥ 2. h : x² − 4 ≠ 0, soit x ≠ ±2. k : polynôme, défini sur ℝ.",
    "indice": "Cherche les valeurs interdites."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La fonction x ↦ x³ est :", "choix": ["paire", "impaire", "ni paire ni impaire"]},
      {"q": "La fonction x ↦ |x| est :", "choix": ["paire", "impaire", "ni paire ni impaire"]},
      {"q": "Le taux de variation de x ↦ x² entre a et b vaut :", "choix": ["a + b", "a × b", "b − a"]}
    ]},
    "reponse": [1, 0, 0],
    "corrige": "1. (−x)³ = −x³ : impaire. 2. |−x| = |x| : paire. 3. (b² − a²) ÷ (b − a) = (b − a)(b + a) ÷ (b − a) = a + b.",
    "indice": "Calcule f(−x)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Soit f(x) = x² − 4x + 1. Montre que f(2 + h) = f(2 − h) et donne l’équation x = a de l’axe de symétrie de sa courbe, ainsi que la valeur minimale m de f.",
    "donnees": null,
    "reponse": {"a": 2, "m": -3},
    "corrige": "f(2 + h) = 4 + 4h + h² − 8 − 4h + 1 = h² − 3 et f(2 − h) = 4 − 4h + h² − 8 + 4h + 1 = h² − 3. Les deux sont égaux : x = 2 est un axe de symétrie. Comme f(2 + h) = h² − 3 ≥ −3, le minimum est f(2) = −3.",
    "indice": "Développe f(2 + h) et f(2 − h)."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La courbe d’une fonction paire est symétrique par rapport à l’axe des ordonnées.",
      "f(x) = x² + x est paire.",
      "Si f est croissante sur I et a < b dans I, alors f(a) ≤ f(b).",
      "Une fonction définie sur [−1 ; 3] peut être paire."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai. 2. Faux : f(−1) = 0 alors que f(1) = 2. 3. Vrai : c’est la définition. 4. Faux : [−1 ; 3] n’est pas symétrique par rapport à 0 (3 y est, mais pas −3).",
    "indice": "Pour la parité, l’ensemble de définition doit être symétrique par rapport à 0."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Soit f(x) = 1/(x − 1) + 2, définie sur ℝ − {1}. Montre que le point Ω(1 ; 2) est un centre de symétrie de sa courbe.",
    "donnees": null,
    "reponse": null,
    "corrige": "Pour h ≠ 0, 1 + h et 1 − h sont dans l’ensemble de définition. f(1 + h) = 1/h + 2 et f(1 − h) = 1/(−h) + 2 = −1/h + 2. Donc f(1 − h) + f(1 + h) = 4 = 2 × 2. Le point Ω(1 ; 2) est un centre de symétrie de la courbe.",
    "indice": "Calcule f(1 + h) + f(1 − h) et compare à 2b."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Généralités sur les fonctions » (Seconde) : définition, ensemble de définition, représentation graphique, sens de variation, taux de variation, tableau de variation, parité, périodicité, axe et centre de symétrie.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les fonctions de référence (carré, inverse, racine, valeur absolue) sont-elles étudiées en détail dans ce chapitre ?",
  "La périodicité est-elle traitée ici ou avec la trigonométrie ?"
]
```
