# Produit scalaire (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 11 « Produit scalaire » (`chapitre_id` 510)
- Statut prévu : `a_verifier`

## Titre

Produit scalaire : définitions, calcul et relations dans le triangle

## Objectifs

- Calculer un produit scalaire avec les normes et l’angle, la projection ou les coordonnées
- Utiliser le produit scalaire pour démontrer une orthogonalité
- Calculer la distance d’un point à une droite
- Appliquer la relation d’Al-Kashi et le théorème de la médiane

## Introduction

Pour pousser une charrette, on n’est efficace que dans la direction du déplacement : une force oblique ne travaille qu’en partie. Le **produit scalaire** mesure exactement cela : il combine deux vecteurs pour donner **un nombre**, qui tient compte de leurs longueurs et de l’angle qu’ils font. Il sert à calculer des angles, des longueurs et à prouver des perpendicularités.

## Corps

## 1. Définitions

Pour deux vecteurs non nuls u⃗ = AB⃗ et v⃗ = AC⃗, d’angle θ :

**u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos θ**.

Si l’un des vecteurs est nul, u⃗ · v⃗ = 0.

**Avec la projection.** Si H est le projeté orthogonal de C sur (AB) : **AB⃗ · AC⃗ = AB⃗ · AH⃗** ; il vaut AB × AH si AB⃗ et AH⃗ sont de même sens, −AB × AH sinon.

*Exemple :* AB = 4, AC = 3 et l’angle BAC mesure 60°. AB⃗ · AC⃗ = 4 × 3 × cos 60° = 12 × ½ = **6**.

## 2. Propriétés

- u⃗ · v⃗ = v⃗ · u⃗ ; u⃗ · (v⃗ + w⃗) = u⃗ · v⃗ + u⃗ · w⃗ ; (k u⃗) · v⃗ = k (u⃗ · v⃗).
- **u⃗ · u⃗ = ‖u⃗‖²** (on note u⃗²).
- **u⃗ et v⃗ sont orthogonaux ⇔ u⃗ · v⃗ = 0**.
- (u⃗ + v⃗)² = u⃗² + 2 u⃗ · v⃗ + v⃗², d’où u⃗ · v⃗ = ½ (‖u⃗ + v⃗‖² − ‖u⃗‖² − ‖v⃗‖²).

## 3. Dans un repère orthonormé

Si u⃗(x ; y) et v⃗(x′ ; y′) : **u⃗ · v⃗ = xx′ + yy′**.

*Exemple :* u⃗(2 ; 3), v⃗(4 ; −1) : u⃗ · v⃗ = 8 − 3 = 5. ‖u⃗‖ = √13, ‖v⃗‖ = √17, donc cos θ = 5 ÷ √221 ≈ 0,336 et θ ≈ 70°.

**Distance d’un point à une droite.** La distance de M(x₀ ; y₀) à la droite (D) : ax + by + c = 0 est

**d(M ; D) = |ax₀ + by₀ + c| ÷ √(a² + b²)**.

*Exemple :* distance de O(0 ; 0) à 3x + 4y − 10 = 0 : |−10| ÷ 5 = **2**.

## 4. Relations dans le triangle

Dans un triangle ABC, avec a = BC, b = AC, c = AB :

- **Relation d’Al-Kashi** : **a² = b² + c² − 2bc cos Â**. Si Â = 90°, on retrouve Pythagore.
- **Loi des sinus** : a ÷ sin Â = b ÷ sin B̂ = c ÷ sin Ĉ.
- **Théorème de la médiane** : si I est le milieu de [BC], **AB² + AC² = 2AI² + BC²/2**.

*Exemple :* b = 5, c = 8, Â = 60°. a² = 25 + 64 − 2 × 5 × 8 × ½ = 89 − 40 = 49, donc **a = 7**.

## 5. Lignes de niveau

L’ensemble des points M tels que **MA⃗ · MB⃗ = 0** est le **cercle de diamètre [AB]** : c’est une autre façon de dire qu’un angle inscrit dans un demi-cercle est droit.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos θ ; ou par projection orthogonale"},
  {"notion": "Coordonnées", "essentiel": "u⃗ · v⃗ = xx′ + yy′ dans un repère orthonormé"},
  {"notion": "Orthogonalité", "essentiel": "u⃗ · v⃗ = 0 ⇔ u⃗ et v⃗ orthogonaux"},
  {"notion": "Distance point-droite", "essentiel": "|ax₀ + by₀ + c| ÷ √(a² + b²)"},
  {"notion": "Triangle", "essentiel": "Al-Kashi : a² = b² + c² − 2bc cos Â ; médiane : AB² + AC² = 2AI² + BC²/2"}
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
      {"q": "Si AB = 4, AC = 3 et l’angle BAC = 60°, AB⃗ · AC⃗ vaut :", "choix": ["6", "12", "6√3"]},
      {"q": "u⃗(2 ; 3) et v⃗(−3 ; 2) sont :", "choix": ["orthogonaux", "colinéaires", "ni l’un ni l’autre"]},
      {"q": "u⃗ · u⃗ est égal à :", "choix": ["‖u⃗‖²", "‖u⃗‖", "0"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. 4 × 3 × cos 60° = 12 × ½ = 6. 2. 2 × (−3) + 3 × 2 = 0 : orthogonaux. 3. u⃗ · u⃗ = ‖u⃗‖².",
    "indice": "u⃗ · v⃗ = xx′ + yy′."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un triangle ABC, AC = 5, AB = 8 et l’angle Â mesure 60°. Calcule BC avec la relation d’Al-Kashi.",
    "donnees": null,
    "reponse": {"BC": 7},
    "corrige": "BC² = AC² + AB² − 2 × AC × AB × cos Â = 25 + 64 − 2 × 5 × 8 × ½ = 89 − 40 = 49. Donc BC = 7.",
    "indice": "cos 60° = ½."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère orthonormé, calcule la distance d du point M(1 ; 2) à la droite (D) : 3x + 4y + 4 = 0, puis le produit scalaire p de u⃗(2 ; 3) et v⃗(4 ; −1).",
    "donnees": null,
    "reponse": {"d": 3, "p": 5},
    "corrige": "d = |3 × 1 + 4 × 2 + 4| ÷ √(9 + 16) = 15 ÷ 5 = 3. p = 2 × 4 + 3 × (−1) = 8 − 3 = 5.",
    "indice": "√(a² + b²) = √(3² + 4²)."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si l’angle entre u⃗ et v⃗ est obtus, u⃗ · v⃗ est négatif.",
      "L’ensemble des points M tels que MA⃗ · MB⃗ = 0 est la médiatrice de [AB].",
      "La relation d’Al-Kashi avec Â = 90° redonne le théorème de Pythagore.",
      "u⃗ · (v⃗ + w⃗) = u⃗ · v⃗ + u⃗ · w⃗."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : cos θ < 0. 2. Faux : c’est le cercle de diamètre [AB]. 3. Vrai : cos 90° = 0, donc a² = b² + c². 4. Vrai : distributivité.",
    "indice": "Pense au signe du cosinus."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans un triangle ABC, AB = 6, AC = 8 et BC = 10. I est le milieu de [BC]. Calcule la longueur de la médiane AI de deux façons : avec le théorème de la médiane, puis en remarquant la nature du triangle.",
    "donnees": null,
    "reponse": null,
    "corrige": "Théorème de la médiane : AB² + AC² = 2AI² + BC²/2, soit 36 + 64 = 2AI² + 50, donc 2AI² = 50, AI² = 25, AI = 5. Autre méthode : 6² + 8² = 100 = 10², le triangle est rectangle en A (réciproque de Pythagore). Dans un triangle rectangle, la médiane issue de l’angle droit mesure la moitié de l’hypoténuse : AI = 10 ÷ 2 = 5.",
    "indice": "BC²/2 = 50."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Produit scalaire » (Seconde) : deux définitions, propriétés, expression dans une base orthonormée, distance d’un point à une droite, relations d’Al-Kashi et des sinus, lignes de niveau, théorème de la médiane ; SunuMaths, fiche de TD de 2nde S.
- Rédaction originale, aucun passage recopié. Sunudaara écrit « Alkashi » ; on écrit ici Al-Kashi, du nom du mathématicien persan Ghiyath al-Kashi.

## Points à vérifier

```json
[
  "La loi des sinus et la distance d’un point à une droite sont-elles exigées en Seconde S ?",
  "Quelles lignes de niveau (MA⃗ · MB⃗ = k, MA² + MB² = k) le cours traite-t-il ?"
]
```
