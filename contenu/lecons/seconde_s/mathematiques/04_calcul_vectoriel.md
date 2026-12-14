# Calcul vectoriel (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 4 « Calcul vectoriel » (`chapitre_id` 517)
- Statut prévu : `a_verifier`

## Titre

Calcul vectoriel : somme, produit par un réel, colinéarité et coordonnées

## Objectifs

- Additionner des vecteurs avec la relation de Chasles
- Multiplier un vecteur par un réel et reconnaître des vecteurs colinéaires
- Calculer les coordonnées d’un vecteur, sa norme, le milieu d’un segment
- Démontrer un alignement ou un parallélisme avec les vecteurs

## Introduction

Une pirogue quitte Soumbédioune vers le large ; le courant la pousse vers le sud. Son déplacement réel combine les deux mouvements : c’est une **somme de vecteurs**. Un vecteur porte trois informations : une **direction**, un **sens** et une **longueur**. Avec eux, on démontre en quelques lignes des alignements et des parallélismes qui demanderaient sinon de longs raisonnements.

## Corps

## 1. Somme de vecteurs

- **Relation de Chasles** : pour tous points A, B, C, **AB⃗ + BC⃗ = AC⃗**.
- **Règle du parallélogramme** : AB⃗ + AD⃗ = AC⃗ lorsque ABCD est un parallélogramme.
- Le vecteur **nul** 0⃗ vérifie AA⃗ = 0⃗ ; l’**opposé** de AB⃗ est BA⃗ = −AB⃗.

*Exemple :* AB⃗ + CA⃗ + BC⃗ = AB⃗ + BC⃗ + CA⃗ = AC⃗ + CA⃗ = AA⃗ = 0⃗.

## 2. Produit d’un vecteur par un réel

Pour un réel k et un vecteur u⃗ non nul, k u⃗ a la **même direction** que u⃗, le **même sens** si k > 0 (sens contraire si k < 0) et une longueur multipliée par |k|.

- k(u⃗ + v⃗) = k u⃗ + k v⃗ ; (k + k′) u⃗ = k u⃗ + k′ u⃗ ; k(k′ u⃗) = (kk′) u⃗.

**Vecteurs colinéaires.** u⃗ et v⃗ sont **colinéaires** s’il existe un réel k tel que v⃗ = k u⃗ (ou si u⃗ = 0⃗).

- A, B, C sont **alignés** ⇔ AB⃗ et AC⃗ sont colinéaires.
- (AB) et (CD) sont **parallèles** ⇔ AB⃗ et CD⃗ sont colinéaires.

## 3. Coordonnées dans un repère

Dans un repère (O ; i⃗, j⃗), si A(xA ; yA) et B(xB ; yB) :
- **AB⃗ (xB − xA ; yB − yA)** ;
- le **milieu** I de [AB] a pour coordonnées ((xA + xB)/2 ; (yA + yB)/2) ;
- u⃗(x ; y) et v⃗(x′ ; y′) sont **colinéaires** ⇔ **xy′ − x′y = 0** ;
- dans un repère **orthonormé** : u⃗ et v⃗ sont **orthogonaux** ⇔ **xx′ + yy′ = 0**, et **‖u⃗‖ = √(x² + y²)**, d’où AB = √((xB − xA)² + (yB − yA)²).

*Exemple :* A(1 ; 2), B(4 ; 6). AB⃗(3 ; 4), AB = √(9 + 16) = 5, milieu I(2,5 ; 4).

## 4. Configurations utiles

- I est le milieu de [AB] ⇔ **IA⃗ + IB⃗ = 0⃗** ⇔ AI⃗ = ½ AB⃗.
- G est le **centre de gravité** du triangle ABC ⇔ **GA⃗ + GB⃗ + GC⃗ = 0⃗** ; si I est le milieu de [BC], AG⃗ = ⅔ AI⃗.
- **Thalès (forme vectorielle)** : si M ∈ (AB), N ∈ (AC) et AM⃗ = k AB⃗, alors (MN) ∥ (BC) ⇔ AN⃗ = k AC⃗, et alors MN⃗ = k BC⃗.

*Exemple de démonstration :* A(0 ; 1), B(2 ; 5), C(3 ; 7). AB⃗(2 ; 4), AC⃗(3 ; 6). 2 × 6 − 3 × 4 = 0 : les vecteurs sont colinéaires, donc **A, B, C sont alignés**.

## À retenir

```json
[
  {"notion": "Chasles", "essentiel": "AB⃗ + BC⃗ = AC⃗"},
  {"notion": "Colinéarité", "essentiel": "v⃗ = k u⃗ ; en coordonnées xy′ − x′y = 0 ; sert à prouver un alignement ou un parallélisme"},
  {"notion": "Coordonnées", "essentiel": "AB⃗(xB − xA ; yB − yA) ; milieu ((xA + xB)/2 ; (yA + yB)/2)"},
  {"notion": "Repère orthonormé", "essentiel": "‖u⃗‖ = √(x² + y²) ; orthogonaux ⇔ xx′ + yy′ = 0"},
  {"notion": "Configurations", "essentiel": "Milieu : IA⃗ + IB⃗ = 0⃗ ; centre de gravité : GA⃗ + GB⃗ + GC⃗ = 0⃗"}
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
      {"q": "AB⃗ + BC⃗ est égal à :", "choix": ["AC⃗", "CA⃗", "BA⃗"]},
      {"q": "u⃗(2 ; −1) et v⃗(−6 ; 3) sont :", "choix": ["colinéaires", "orthogonaux", "ni l’un ni l’autre"]},
      {"q": "Si G est le centre de gravité de ABC, GA⃗ + GB⃗ + GC⃗ vaut :", "choix": ["0⃗", "AG⃗", "3 AG⃗"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Relation de Chasles : AC⃗. 2. v⃗ = −3 u⃗ (2 × 3 − (−6) × (−1) = 6 − 6 = 0) : colinéaires. 3. C’est la définition vectorielle du centre de gravité : 0⃗.",
    "indice": "Pour la colinéarité, calcule xy′ − x′y."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère orthonormé, A(1 ; 2) et B(4 ; 6). Donne les coordonnées (x ; y) du vecteur AB⃗, la distance AB et les coordonnées (xI ; yI) du milieu I de [AB].",
    "donnees": null,
    "reponse": {"x": 3, "y": 4, "AB": 5, "xI": 2.5, "yI": 4},
    "corrige": "AB⃗(4 − 1 ; 6 − 2) = (3 ; 4). AB = √(3² + 4²) = √25 = 5. I((1 + 4)/2 ; (2 + 6)/2) = (2,5 ; 4).",
    "indice": "Coordonnées de AB⃗ : arrivée moins départ."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Les vecteurs u⃗(2 ; 3) et v⃗(m ; 6) sont colinéaires. Calcule m. Puis trouve le réel p tel que u⃗(2 ; 3) et w⃗(p ; 4) soient orthogonaux (repère orthonormé).",
    "donnees": null,
    "reponse": {"m": 4, "p": -6},
    "corrige": "Colinéarité : 2 × 6 − m × 3 = 0, donc 3m = 12, m = 4. Orthogonalité : 2p + 3 × 4 = 0, donc p = −6.",
    "indice": "Colinéaires : xy′ − x′y = 0 ; orthogonaux : xx′ + yy′ = 0."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si AB⃗ = CD⃗, alors ABDC est un parallélogramme (éventuellement aplati).",
      "Les points A(0 ; 1), B(2 ; 5) et C(3 ; 7) sont alignés.",
      "−2 u⃗ a le même sens que u⃗.",
      "Si I est le milieu de [AB], alors AI⃗ = ½ AB⃗."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : c’est la caractérisation vectorielle du parallélogramme ABDC. 2. Vrai : AB⃗(2 ; 4) et AC⃗(3 ; 6), 2 × 6 − 3 × 4 = 0. 3. Faux : k = −2 < 0, le sens est contraire. 4. Vrai.",
    "indice": "Attention à l’ordre des lettres dans le parallélogramme."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABC est un triangle. On définit M par AM⃗ = ⅓ AB⃗ et N par AN⃗ = ⅓ AC⃗. Démontre que (MN) est parallèle à (BC) et que MN = ⅓ BC.",
    "donnees": null,
    "reponse": null,
    "corrige": "Avec Chasles : MN⃗ = MA⃗ + AN⃗ = −⅓ AB⃗ + ⅓ AC⃗ = ⅓ (AC⃗ − AB⃗) = ⅓ (AC⃗ + BA⃗) = ⅓ (BA⃗ + AC⃗) = ⅓ BC⃗. Les vecteurs MN⃗ et BC⃗ sont colinéaires, donc (MN) ∥ (BC) ; et la longueur MN est le tiers de BC.",
    "indice": "Décompose MN⃗ en passant par A."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Calcul vectoriel » (Seconde) et sa page « savoir-faire » (combinaisons linéaires, Chasles, relations de colinéarité) ; SunuMaths, fiche d’exercices « Vecteurs » de 2nde S.
- Rédaction originale, aucun passage recopié. Notation : la flèche est écrite après les lettres (AB⃗) pour l’affichage dans l’application.

## Points à vérifier

```json
[
  "Le cours introduit-il les coordonnées (base, repère) dans ce chapitre ou dans « Repérage dans le plan » ?",
  "La forme vectorielle du théorème de Thalès est-elle exigée en Seconde S ?"
]
```
