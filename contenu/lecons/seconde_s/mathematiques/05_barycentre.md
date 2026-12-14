# Barycentre (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 5 « Barycentre » (`chapitre_id` 516)
- Statut prévu : `a_verifier`

## Titre

Barycentre de deux et de trois points pondérés

## Objectifs

- Définir et construire le barycentre de deux points pondérés
- Utiliser l’homogénéité et la propriété caractéristique
- Calculer les coordonnées d’un barycentre
- Construire le barycentre de trois points par associativité

## Introduction

Deux enfants s’assoient sur une balançoire à bascule : l’un pèse 30 kg, l’autre 60 kg. Pour qu’elle tienne en équilibre, le point d’appui doit être **plus près de l’enfant le plus lourd**. Ce point d’équilibre est un **barycentre**. En mathématiques, on attribue à chaque point un nombre, son **poids** (ou coefficient), et on cherche le point qui « équilibre » l’ensemble.

## Corps

## 1. Barycentre de deux points

Soient A et B deux points, α et β deux réels avec **α + β ≠ 0**. Il existe un unique point G tel que **α GA⃗ + β GB⃗ = 0⃗**. C’est le **barycentre** des points pondérés (A ; α) et (B ; β).

- Si α + β = 0, ce point n’existe pas.
- Si α = β, G est le **milieu** de [AB] (on l’appelle l’**isobarycentre**).

**Construction.** On transforme la relation avec Chasles : **AG⃗ = β/(α + β) AB⃗**.

*Exemple :* G barycentre de (A ; 1) et (B ; 2). AG⃗ = 2/3 AB⃗ : G est sur [AB], aux deux tiers à partir de A, donc plus près de B, le point le plus « lourd ».

## 2. Propriétés

- **Homogénéité** : on peut multiplier tous les coefficients par un même réel non nul sans changer le barycentre. (A ; 2), (B ; 4) a le même barycentre que (A ; 1), (B ; 2).
- **Position** : si α et β sont de même signe, G est sur le segment [AB] ; sinon, G est sur la droite (AB), à l’extérieur du segment.
- **Propriété caractéristique** : pour tout point M, **α MA⃗ + β MB⃗ = (α + β) MG⃗**.

## 3. Coordonnées du barycentre

Dans un repère, si G est le barycentre de (A ; α) et (B ; β) :

**xG = (α xA + β xB) ÷ (α + β)** et **yG = (α yA + β yB) ÷ (α + β)**.

*Exemple :* A(1 ; 2), B(7 ; 5), coefficients 2 et 1. xG = (2 + 7) ÷ 3 = 3 ; yG = (4 + 5) ÷ 3 = 3. **G(3 ; 3)**.

## 4. Barycentre de trois points

Pour α + β + γ ≠ 0, le barycentre G de (A ; α), (B ; β), (C ; γ) est l’unique point tel que **α GA⃗ + β GB⃗ + γ GC⃗ = 0⃗**. Ses coordonnées : xG = (α xA + β xB + γ xC) ÷ (α + β + γ), de même pour yG.

- Avec trois coefficients égaux, G est le **centre de gravité** du triangle ABC.
- **Associativité** : si α + β ≠ 0 et H est le barycentre de (A ; α), (B ; β), alors G est le barycentre de (H ; α + β) et (C ; γ). On peut ainsi construire G en deux étapes.

*[Schéma : construction du barycentre G de (A ; 1), (B ; 1), (C ; 2) : H milieu de [AB], puis G milieu de [HC]]*

*Exemple :* G barycentre de (A ; 1), (B ; 1), (C ; 2). H, milieu de [AB], est le barycentre de (A ; 1), (B ; 1). Alors G est le barycentre de (H ; 2) et (C ; 2) : c’est le **milieu de [HC]**.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "α GA⃗ + β GB⃗ = 0⃗, avec α + β ≠ 0"},
  {"notion": "Construction", "essentiel": "AG⃗ = β/(α + β) AB⃗ ; G est plus près du point de plus grand coefficient"},
  {"notion": "Homogénéité", "essentiel": "Multiplier tous les coefficients par un même réel non nul ne change pas G"},
  {"notion": "Coordonnées", "essentiel": "xG = (α xA + β xB) ÷ (α + β), de même pour yG"},
  {"notion": "Associativité", "essentiel": "On remplace deux points par leur barycentre partiel, affecté de la somme de leurs coefficients"}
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
      {"q": "Le barycentre de (A ; 3) et (B ; 3) est :", "choix": ["le milieu de [AB]", "le point A", "il n’existe pas"]},
      {"q": "Le barycentre de (A ; 2) et (B ; −2) :", "choix": ["est le milieu de [AB]", "n’existe pas", "est le point B"]},
      {"q": "G barycentre de (A ; 1), (B ; 3). AG⃗ est égal à :", "choix": ["¾ AB⃗", "⅓ AB⃗", "¼ AB⃗"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Coefficients égaux : milieu (isobarycentre). 2. 2 + (−2) = 0 : le barycentre n’existe pas. 3. AG⃗ = β/(α + β) AB⃗ = 3/4 AB⃗.",
    "indice": "Vérifie d’abord que la somme des coefficients n’est pas nulle."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère, A(1 ; 2) et B(7 ; 5). Calcule les coordonnées (x ; y) du barycentre G de (A ; 2) et (B ; 1).",
    "donnees": null,
    "reponse": {"x": 3, "y": 3},
    "corrige": "x = (2 × 1 + 1 × 7) ÷ 3 = 9 ÷ 3 = 3 ; y = (2 × 2 + 1 × 5) ÷ 3 = 9 ÷ 3 = 3. G(3 ; 3). Vérification : AG⃗(2 ; 1) = ⅓ AB⃗(6 ; 3).",
    "indice": "Somme des coefficients : 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "A(0 ; 0), B(6 ; 0) et C(0 ; 9). Calcule les coordonnées (x ; y) du barycentre G de (A ; 1), (B ; 1), (C ; 1).",
    "donnees": null,
    "reponse": {"x": 2, "y": 3},
    "corrige": "x = (0 + 6 + 0) ÷ 3 = 2 ; y = (0 + 0 + 9) ÷ 3 = 3. G(2 ; 3) est le centre de gravité du triangle ABC.",
    "indice": "Avec trois coefficients égaux, on fait la moyenne des coordonnées."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le barycentre de (A ; 2), (B ; 4) est le même que celui de (A ; 1), (B ; 2).",
      "Le barycentre de (A ; 3), (B ; −1) est sur le segment [AB].",
      "Pour tout point M, 2 MA⃗ + 3 MB⃗ = 5 MG⃗ si G est le barycentre de (A ; 2), (B ; 3).",
      "Le centre de gravité d’un triangle est l’isobarycentre de ses trois sommets."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : homogénéité (coefficients divisés par 2). 2. Faux : coefficients de signes contraires, G est hors du segment (AG⃗ = −½ AB⃗). 3. Vrai : propriété caractéristique avec α + β = 5. 4. Vrai.",
    "indice": "Regarde le signe des coefficients."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABC est un triangle. G est le barycentre de (A ; 1), (B ; 1), (C ; 2). Explique comment construire G avec la règle et le compas, en justifiant.",
    "donnees": null,
    "reponse": null,
    "corrige": "On utilise l’associativité. Soit H le barycentre de (A ; 1), (B ; 1) : les coefficients sont égaux, H est le milieu de [AB]. Comme 1 + 1 = 2 ≠ 0, G est le barycentre de (H ; 2) et (C ; 2). Les coefficients sont encore égaux, donc G est le milieu de [HC]. Construction : on place le milieu H de [AB], puis le milieu G de [HC].",
    "indice": "Regroupe d’abord A et B."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Barycentre » (Seconde) : définitions, construction, homogénéité, propriétés caractéristiques, coordonnées, trois points, associativité, ensembles de points ; SunuMaths, fiche d’exercices « Barycentre » de 2nde S.
- Rédaction originale, aucun passage recopié. Les lignes de niveau et ensembles de points (‖α MA⃗ + β MB⃗‖ = k) ne sont pas traités ici.

## Points à vérifier

```json
[
  "Les ensembles de points définis par une relation vectorielle (réduction de α MA⃗ + β MB⃗) sont-ils attendus dans cette leçon ?",
  "Le barycentre de quatre points est-il au programme de Seconde S ?"
]
```
