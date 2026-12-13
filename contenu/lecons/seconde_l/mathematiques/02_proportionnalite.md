# Situations de proportionnalité (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 2 « Situations de proportionnalité » (`chapitre_id` 113)
- Statut prévu : `a_verifier`

## Titre

Proportionnalité, pourcentages et partages

## Objectifs

- Reconnaître deux suites proportionnelles et calculer le coefficient de proportionnalité
- Calculer une quatrième proportionnelle par le produit en croix
- Appliquer un pourcentage, une augmentation ou une baisse, et enchaîner des évolutions
- Faire un partage proportionnel (directement ou inversement)

## Introduction

Au marché, le prix payé est proportionnel à la quantité achetée ; à la banque, les intérêts sont proportionnels à la somme placée ; sur une carte, les distances réelles sont proportionnelles aux distances mesurées. La proportionnalité est partout dans la vie courante. Dans cette leçon, tu revois les outils du collège et tu apprends à calculer des **évolutions en pourcentage** et des **partages proportionnels**.

## Corps

## 1. Suites proportionnelles

Deux suites de nombres (x₁ ; x₂ ; …) et (y₁ ; y₂ ; …) sont **proportionnelles** s’il existe un nombre k, non nul, tel que pour chaque rang : **y = k × x**. Le nombre k est le **coefficient de proportionnalité**.

*Exemple :*

| Quantité de riz (kg) | 2 | 5 | 8 |
|---|---|---|---|
| Prix (F) | 900 | 2 250 | 3 600 |

900 ÷ 2 = 2 250 ÷ 5 = 3 600 ÷ 8 = 450 : le prix est proportionnel à la quantité, avec k = 450 F par kg.

**Propriété (égalité des produits en croix).** Si a/b = c/d (avec b et d non nuls), alors **a × d = b × c**.

**Quatrième proportionnelle.** Si 2 kg coûtent 900 F, le prix x de 7 kg vérifie 2/900 = 7/x, donc 2 × x = 900 × 7 et x = 6 300 ÷ 2 = 3 150 F.

**Représentation graphique.** Dans un repère, les points de coordonnées (x ; y) de deux suites proportionnelles sont **alignés avec l’origine** : ils sont sur la droite d’équation y = kx.

## 2. Pourcentages

- Prendre **t %** d’une quantité Q, c’est calculer **Q × t/100**.
- **Augmenter** Q de t %, c’est la multiplier par **1 + t/100**.
- **Diminuer** Q de t %, c’est la multiplier par **1 − t/100**.

Le nombre par lequel on multiplie s’appelle le **coefficient multiplicateur**.

*Exemples :* une hausse de 20 % correspond au coefficient 1,20 ; une baisse de 15 % au coefficient 0,85. Un article de 5 000 F augmenté de 20 % coûte 5 000 × 1,20 = 6 000 F.

**Évolutions successives.** On **multiplie** les coefficients, on n’additionne pas les pourcentages. Une hausse de 10 % suivie d’une baisse de 10 % donne le coefficient 1,10 × 0,90 = 0,99, soit une **baisse de 1 %**, et non une évolution nulle.

**Retrouver la valeur de départ.** Si un prix après une hausse de 25 % vaut 10 000 F, le prix de départ est 10 000 ÷ 1,25 = 8 000 F.

## 3. Partages proportionnels

**Partage directement proportionnel.** Partager une somme S proportionnellement à des nombres a, b, c, c’est donner à chacun une part proportionnelle à son nombre :

> part de a = S × a ÷ (a + b + c)

*Exemple :* trois associés apportent 200 000 F, 300 000 F et 500 000 F. Ils partagent un bénéfice de 150 000 F proportionnellement à leurs apports. Total des apports : 1 000 000 F. Parts : 150 000 × 200 000 ÷ 1 000 000 = 30 000 F ; puis 45 000 F et 75 000 F. On vérifie : 30 000 + 45 000 + 75 000 = 150 000 F.

**Partage inversement proportionnel.** Partager S inversement proportionnellement à a, b, c, c’est partager S proportionnellement à 1/a, 1/b, 1/c.

*Exemple :* partager 1 300 F inversement proportionnellement à 2, 3 et 4. On partage proportionnellement à 1/2, 1/3, 1/4, c’est-à-dire à 6/12, 4/12, 3/12, donc à 6, 4 et 3 (total 13). Parts : 600 F, 400 F et 300 F.

## 4. Échelles et vitesses

- L’**échelle** d’une carte est le coefficient de proportionnalité entre distance sur la carte et distance réelle, exprimées dans la **même unité**. À l’échelle 1/200 000, 1 cm sur la carte représente 200 000 cm, soit 2 km.
- À **vitesse constante**, la distance parcourue est proportionnelle à la durée : **d = v × t**. Attention aux unités : 1 h 30 min = 1,5 h.

## À retenir

```json
[
  {"notion": "Proportionnalité", "essentiel": "y = k × x pour chaque rang ; k est le coefficient de proportionnalité"},
  {"notion": "Produit en croix", "essentiel": "Si a/b = c/d, alors a × d = b × c : sert à calculer une quatrième proportionnelle"},
  {"notion": "Coefficient multiplicateur", "essentiel": "Hausse de t % : × (1 + t/100) ; baisse de t % : × (1 − t/100)"},
  {"notion": "Évolutions successives", "essentiel": "On multiplie les coefficients ; +10 % puis −10 % donne −1 %"},
  {"notion": "Partage proportionnel", "essentiel": "Part = S × a ÷ (a + b + c) ; inversement proportionnel à a, b, c : proportionnel à 1/a, 1/b, 1/c"}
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
      {"q": "Un prix de 5 000 F augmente de 20 %. Le nouveau prix est :", "choix": ["5 200 F", "6 000 F", "7 000 F"]},
      {"q": "Le coefficient multiplicateur d’une baisse de 15 % est :", "choix": ["1,15", "0,85", "0,15"]},
      {"q": "Dans le tableau 2 → 6 ; 5 → 15 ; 7 → 21, le coefficient de proportionnalité est :", "choix": ["3", "4", "1/3"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. 5 000 × 1,20 = 6 000 F. 2. 1 − 15/100 = 0,85. 3. 6 ÷ 2 = 15 ÷ 5 = 21 ÷ 7 = 3.",
    "indice": "Hausse de t % : on multiplie par 1 + t/100 ; baisse : par 1 − t/100."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "3 kg de riz coûtent 1 350 F. Le prix est proportionnel à la masse. Calcule le prix de 7 kg, puis la masse de riz qu’on peut acheter avec 4 500 F.",
    "donnees": null,
    "reponse": {"prix_7_kg": 3150, "masse_kg_pour_4500_F": 10},
    "corrige": "Prix d’un kilogramme : 1 350 ÷ 3 = 450 F. Prix de 7 kg : 7 × 450 = 3 150 F. Masse pour 4 500 F : 4 500 ÷ 450 = 10 kg.",
    "indice": "Calcule d’abord le prix d’un kilogramme."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un article coûte 20 000 F. Son prix augmente de 10 %, puis baisse de 10 %. Calcule le prix final, puis l’évolution globale en pourcentage (écris −1 pour une baisse de 1 %).",
    "donnees": null,
    "reponse": {"prix_final": 19800, "evolution_pourcent": -1},
    "corrige": "Après la hausse : 20 000 × 1,10 = 22 000 F. Après la baisse : 22 000 × 0,90 = 19 800 F. Coefficient global : 1,10 × 0,90 = 0,99, soit une baisse de 1 %.",
    "indice": "Multiplie les deux coefficients multiplicateurs."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Trois associés ont apporté 200 000 F, 300 000 F et 500 000 F. Ils partagent un bénéfice de 150 000 F proportionnellement à leurs apports. Calcule la part de chacun.",
    "donnees": null,
    "reponse": {"part_1": 30000, "part_2": 45000, "part_3": 75000},
    "corrige": "Total des apports : 1 000 000 F. Part 1 : 150 000 × 200 000 ÷ 1 000 000 = 30 000 F. Part 2 : 150 000 × 300 000 ÷ 1 000 000 = 45 000 F. Part 3 : 150 000 × 500 000 ÷ 1 000 000 = 75 000 F. Vérification : 30 000 + 45 000 + 75 000 = 150 000 F.",
    "indice": "Part = bénéfice × apport ÷ total des apports."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Sur une carte à l’échelle 1/200 000, la route entre deux villages mesure 7,5 cm. Quelle est la distance réelle ? Un car roule sur cette route à la vitesse constante de 60 km/h : combien de temps met-il ? Explique où intervient la proportionnalité.",
    "donnees": null,
    "reponse": null,
    "corrige": "Distance réelle : 7,5 × 200 000 = 1 500 000 cm = 15 km. À vitesse constante, la distance est proportionnelle à la durée : t = d ÷ v = 15 ÷ 60 = 0,25 h, soit 15 minutes. La proportionnalité intervient deux fois : entre distance sur la carte et distance réelle (coefficient 200 000), puis entre distance parcourue et durée (coefficient 60 km par heure).",
    "indice": "Convertis les centimètres en kilomètres, puis utilise d = v × t."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiches de TD de Seconde L (« Proportionnalité ») ; Sunudaara, cours de Seconde L. Les fiches SunuMaths n’ont pas pu être ouvertes (protection du site) : le plan suit l’intitulé du programme.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le partage inversement proportionnel et les évolutions successives sont-ils au programme de Seconde L, ou seulement le partage direct et les pourcentages simples ?",
  "Le cours traite-t-il aussi les intérêts simples (placement à la banque) dans ce chapitre ?"
]
```
