# Second degré (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 7 « Second degré » (`chapitre_id` 514)
- Statut prévu : `a_verifier`

## Titre

Le trinôme du second degré : forme canonique, racines, signe et équations associées

## Objectifs

- Écrire un trinôme sous forme canonique
- Résoudre ax² + bx + c = 0 et factoriser un trinôme
- Étudier le signe d’un trinôme et résoudre une inéquation
- Utiliser la somme et le produit des racines ; résoudre une équation bicarrée

## Introduction

Un ballon tiré au stade Léopold-Senghor suit une trajectoire en forme d’arc : sa hauteur est donnée par un **trinôme** du type −0,1x² + 2x. Quand retombe-t-il ? À quel moment est-il le plus haut ? En Seconde S, on étudie le trinôme à fond : sa **forme canonique**, ses **racines**, son **signe**, et des équations qui s’y ramènent.

## Corps

## 1. Forme canonique

Un **trinôme du second degré** s’écrit f(x) = ax² + bx + c avec **a ≠ 0**. On pose **Δ = b² − 4ac** (le **discriminant**). Pour tout x :

**ax² + bx + c = a[(x + b/2a)² − Δ/4a²]**.

C’est la **forme canonique**. On la retrouve en complétant le carré.

*Exemple :* x² − 6x + 5 = (x − 3)² − 9 + 5 = **(x − 3)² − 4**.

## 2. Racines et factorisation

| Signe de Δ | Solutions de ax² + bx + c = 0 | Factorisation |
|---|---|---|
| Δ > 0 | x₁ = (−b − √Δ) ÷ 2a et x₂ = (−b + √Δ) ÷ 2a | a(x − x₁)(x − x₂) |
| Δ = 0 | une racine double x₀ = −b ÷ 2a | a(x − x₀)² |
| Δ < 0 | aucune racine réelle | impossible en facteurs du premier degré |

*Exemple :* 2x² − 5x + 2 = 0. Δ = 25 − 16 = 9. x₁ = (5 − 3) ÷ 4 = ½ et x₂ = (5 + 3) ÷ 4 = 2. Donc 2x² − 5x + 2 = 2(x − ½)(x − 2) = (2x − 1)(x − 2).

**Discriminant réduit.** Si b = 2b′, on peut utiliser Δ′ = b′² − ac ; les racines sont (−b′ ± √Δ′) ÷ a.

## 3. Signe du trinôme

- Δ < 0 : le trinôme a **le signe de a** pour tout x.
- Δ = 0 : il a le signe de a et s’annule en x₀.
- Δ > 0 : il a **le signe de a à l’extérieur des racines**, le **signe de −a entre les racines**.

*Exemple :* −x² + x + 6 > 0. Δ = 1 + 24 = 25 ; racines (−1 − 5) ÷ (−2) = 3 et (−1 + 5) ÷ (−2) = −2. a = −1 < 0 : le trinôme est positif **entre** les racines. S = **]−2 ; 3[**.

## 4. Somme et produit des racines

Si Δ ≥ 0 : **S = x₁ + x₂ = −b/a** et **P = x₁ × x₂ = c/a**.

- Si on connaît une racine, on trouve l’autre. *Exemple :* 1 est racine de 3x² + 2x − 5 = 0 (3 + 2 − 5 = 0) ; l’autre vérifie 1 × x₂ = −5/3, donc **x₂ = −5/3**.
- Deux nombres de somme S et de produit P sont les solutions de **X² − SX + P = 0**.

## 5. Équations qui se ramènent au second degré

**Équation bicarrée** : ax⁴ + bx² + c = 0. On pose **X = x²** (avec X ≥ 0).

*Exemple :* x⁴ − 5x² + 4 = 0. Avec X = x² : X² − 5X + 4 = 0, racines X = 1 et X = 4. Donc x² = 1 ou x² = 4 : **S = {−2 ; −1 ; 1 ; 2}**.

**Équation avec paramètre** : on discute selon les valeurs du paramètre m le signe de Δ, donc le nombre de solutions.

## À retenir

```json
[
  {"notion": "Discriminant", "essentiel": "Δ = b² − 4ac ; forme canonique a[(x + b/2a)² − Δ/4a²]"},
  {"notion": "Racines", "essentiel": "Δ > 0 : (−b ± √Δ) ÷ 2a ; Δ = 0 : −b ÷ 2a ; Δ < 0 : aucune"},
  {"notion": "Signe", "essentiel": "Signe de a à l’extérieur des racines, signe de −a entre elles ; signe de a partout si Δ < 0"},
  {"notion": "Somme et produit", "essentiel": "x₁ + x₂ = −b/a ; x₁x₂ = c/a ; deux nombres de somme S et produit P sont racines de X² − SX + P = 0"},
  {"notion": "Bicarrée", "essentiel": "On pose X = x², avec X ≥ 0"}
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
      {"q": "La forme canonique de x² − 6x + 5 est :", "choix": ["(x − 3)² − 4", "(x − 6)² + 5", "(x + 3)² − 4"]},
      {"q": "Pour 3x² + 2x − 5, la somme des racines vaut :", "choix": ["−2/3", "2/3", "−5/3"]},
      {"q": "Si a < 0 et Δ < 0, le trinôme est :", "choix": ["toujours négatif", "toujours positif", "de signe variable"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. x² − 6x = (x − 3)² − 9, donc x² − 6x + 5 = (x − 3)² − 4. 2. S = −b/a = −2/3. 3. Δ < 0 : le trinôme a le signe de a, ici négatif.",
    "indice": "Somme des racines : −b/a."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous 2x² − 5x + 2 = 0. Donne la plus petite racine x₁ et la plus grande x₂.",
    "donnees": null,
    "reponse": {"x1": 0.5, "x2": 2},
    "corrige": "Δ = (−5)² − 4 × 2 × 2 = 25 − 16 = 9, √Δ = 3. x₁ = (5 − 3) ÷ 4 = 0,5 et x₂ = (5 + 3) ÷ 4 = 2. Vérification : somme 2,5 = 5/2 = −b/a ; produit 1 = c/a.",
    "indice": "−b = 5 et 2a = 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Trouve deux nombres dont la somme vaut 13 et le produit 40. Donne le plus petit (n1) puis le plus grand (n2).",
    "donnees": null,
    "reponse": {"n1": 5, "n2": 8},
    "corrige": "Ce sont les solutions de X² − 13X + 40 = 0. Δ = 169 − 160 = 9. X = (13 − 3) ÷ 2 = 5 ou X = (13 + 3) ÷ 2 = 8. Vérification : 5 + 8 = 13 et 5 × 8 = 40.",
    "indice": "Écris l’équation X² − SX + P = 0."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "L’équation x⁴ − 5x² + 4 = 0 a quatre solutions réelles.",
      "L’ensemble des solutions de −x² + x + 6 > 0 est ]−2 ; 3[.",
      "Si Δ = 0, le trinôme s’écrit a(x − x₀)².",
      "L’équation x⁴ + 3x² + 2 = 0 a des solutions réelles."
    ]},
    "reponse": [true, true, true, false],
    "corrige": "1. Vrai : X² − 5X + 4 = 0 donne X = 1 ou 4, d’où x = ±1 ou ±2. 2. Vrai : racines −2 et 3, a < 0, positif entre les racines. 3. Vrai. 4. Faux : X² + 3X + 2 = 0 donne X = −1 ou X = −2, négatifs, alors que X = x² ≥ 0.",
    "indice": "Pour une bicarrée, ne garde que les X positifs ou nuls."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Selon les valeurs du réel m, combien l’équation x² − 4x + m = 0 a-t-elle de solutions ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "Δ = 16 − 4m. Si m < 4, Δ > 0 : deux solutions distinctes. Si m = 4, Δ = 0 : une racine double, x = 2. Si m > 4, Δ < 0 : aucune solution réelle.",
    "indice": "Étudie le signe de Δ en fonction de m."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Équation du second degré » (Seconde) : forme canonique, résolution, signe, somme et produit des racines, équations bicarrées et symétriques, équations paramétriques ; SunuMaths, fiche « Équation du second degré, complément » de 2nde S.
- Erreurs relevées chez Sunudaara et non reprises : un facteur oublié dans une forme canonique et un signe faux dans l’exemple à paramètre.
- Rédaction originale, aucun passage recopié. Les équations symétriques ne sont pas traitées ici.

## Points à vérifier

```json
[
  "Le discriminant réduit Δ′ est-il enseigné en Seconde S ?",
  "Les équations symétriques (ou réciproques) du quatrième degré sont-elles au programme ?"
]
```
