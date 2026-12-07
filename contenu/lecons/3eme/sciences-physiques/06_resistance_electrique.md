# Résistance électrique (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 6 « Résistance électrique » (`chapitre_id` 334, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La résistance électrique et la loi d’Ohm

## Objectifs

- Définir la résistance électrique et connaître son unité
- Mesurer une résistance avec un ohmmètre
- Utiliser la loi d’Ohm U = R × I
- Calculer la résistance équivalente d’une association en série ou en dérivation
- Connaître les facteurs dont dépend la résistance d’un fil

## Introduction

Dans un circuit, une lampe brille moins si l’on ajoute un fil très fin et très long, ou un composant appelé **résistor**. Ces éléments **s’opposent** au passage du courant : on dit qu’ils ont une **résistance**. Le fer à repasser, la bouilloire et l’ampoule à filament utilisent cette propriété pour chauffer.

## Corps

## 1. Définition et mesure

La **résistance** électrique R est la grandeur qui caractérise la propriété d’un dipôle à **s’opposer au passage du courant**.

- Unité : l’**ohm** (Ω). Multiples : 1 kΩ = 1 000 Ω ; 1 MΩ = 1 000 000 Ω.
- On la mesure avec un **ohmmètre**, branché aux bornes du dipôle **retiré du circuit** (hors tension).

Un **conducteur ohmique** (ou résistor) est un dipôle dont la résistance ne dépend ni de la tension ni de l’intensité.

## 2. La loi d’Ohm

> **Loi d’Ohm.** La tension U aux bornes d’un conducteur ohmique est égale au produit de sa résistance R par l’intensité I du courant qui le traverse :
>
> **U = R × I**
>
> U en **volts** (V), R en **ohms** (Ω), I en **ampères** (A).

On en déduit : **R = U / I** et **I = U / R**.

*Exemple :* un résistor de 220 Ω est traversé par un courant de 0,05 A. La tension à ses bornes est U = 220 × 0,05 = **11 V**.

> **NB :** l’intensité doit être en **ampères** : 50 mA = 0,05 A.

**Caractéristique.** La courbe U en fonction de I (ou I en fonction de U) d’un conducteur ohmique est une **droite qui passe par l’origine** : la tension est proportionnelle à l’intensité. Le coefficient de proportionnalité est R.

*[Schéma : caractéristique tension-intensité d’un conducteur ohmique, droite passant par l’origine]*

## 3. Associations de résistors

| Association | Résistance équivalente |
|---|---|
| **En série** (l’un après l’autre) | **Req = R₁ + R₂ + …** : elle est plus grande que chacune |
| **En dérivation** (en parallèle), deux résistors | **1/Req = 1/R₁ + 1/R₂**, soit **Req = (R₁ × R₂)/(R₁ + R₂)** : elle est plus petite que chacune |

*Exemples :* 10 Ω et 20 Ω en série : Req = **30 Ω**. 6 Ω et 3 Ω en dérivation : Req = (6 × 3)/(6 + 3) = 18/9 = **2 Ω**.

## 4. Résistance d’un fil

La résistance d’un fil conducteur :

- **augmente** avec sa **longueur** ;
- **diminue** quand sa **section** (son épaisseur) augmente ;
- dépend de la **matière** qui le constitue (le cuivre est meilleur conducteur que le fer).

C’est pourquoi les fils de connexion, en cuivre, épais et courts, ont une résistance presque nulle.

## 5. Sécurité : le corps humain

Le corps humain a une résistance, **plus faible quand il est mouillé**. Sous une même tension, il est alors traversé par un courant **plus intense**, donc plus dangereux. Il ne faut jamais toucher un appareil électrique avec des mains mouillées ni pieds nus sur un sol humide.

## À retenir

```json
[
  {"notion": "Résistance", "essentiel": "Opposition au passage du courant ; en ohms (Ω) ; mesurée à l’ohmmètre hors circuit"},
  {"notion": "Loi d’Ohm", "essentiel": "U = R × I (V, Ω, A) ; R = U/I ; I = U/R"},
  {"notion": "Caractéristique", "essentiel": "Droite passant par l’origine pour un conducteur ohmique"},
  {"notion": "Série", "essentiel": "Req = R₁ + R₂ + …"},
  {"notion": "Dérivation", "essentiel": "1/Req = 1/R₁ + 1/R₂ ; Req = (R₁ × R₂)/(R₁ + R₂)"},
  {"notion": "Résistance d’un fil", "essentiel": "Augmente avec la longueur, diminue avec la section, dépend de la matière"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Pour mesurer une résistance avec un ohmmètre, le dipôle doit être dans un circuit fermé.",
      "La résistance d’un fil conducteur dépend de sa longueur.",
      "La résistance d’un fil conducteur ne dépend pas de sa section.",
      "La résistance d’un fil ne dépend pas de la matière qui le constitue."
    ]},
    "reponse": [false, true, false, false],
    "corrige": "1. Faux : on mesure le dipôle hors circuit, sans tension. 2. Vrai. 3. Faux : plus le fil est épais, plus sa résistance est faible. 4. Faux : le cuivre conduit mieux que le fer, par exemple.",
    "indice": "Relis « Définition et mesure » et « Résistance d’un fil »."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un conducteur ohmique est traversé par un courant de 150 mA quand la tension à ses bornes vaut 6 V. Calcule sa résistance (en Ω).",
    "donnees": null,
    "reponse": {"R_ohms": 40},
    "corrige": "I = 150 mA = 0,15 A. R = U / I = 6 / 0,15 = 40 Ω.",
    "indice": "Convertis l’intensité en ampères, puis utilise R = U / I."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule la résistance équivalente (en Ω) : a. de R₁ = 10 Ω et R₂ = 2 Ω en série ; b. de R₃ = 6 Ω et R₄ = 12 Ω en dérivation.",
    "donnees": null,
    "reponse": {"serie_ohms": 12, "derivation_ohms": 4},
    "corrige": "a. Req = 10 + 2 = 12 Ω. b. Req = (6 × 12)/(6 + 12) = 72/18 = 4 Ω.",
    "indice": "En série, on additionne ; en dérivation, Req = produit / somme."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un résistor de 330 Ω est branché sous une tension de 9 V. Calcule l’intensité du courant qui le traverse, en milliampères, arrondie à l’unité.",
    "donnees": null,
    "reponse": {"I_mA": 27},
    "corrige": "I = U / R = 9 / 330 ≈ 0,0273 A ≈ 27 mA.",
    "indice": "I = U / R donne des ampères : multiplie par 1 000 pour avoir des milliampères."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Après la douche, Ibrahima veut brancher un sèche-cheveux, pieds nus sur le carrelage mouillé. Explique pourquoi c’est dangereux, à l’aide de la loi d’Ohm.",
    "donnees": null,
    "reponse": null,
    "corrige": "Mouillé, le corps a une résistance plus faible. D’après la loi d’Ohm, I = U / R : sous la même tension, si R diminue, l’intensité du courant qui traverserait son corps en cas de contact augmente. Le risque d’électrocution est donc plus grand. Il doit se sécher, se chausser et avoir les mains sèches.",
    "indice": "Que devient I = U / R quand R diminue ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P6 « Résistance électrique » : définition, loi d’Ohm, caractéristique, facteurs, corps humain, résistance équivalente) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exercice 1 repris des affirmations d’un exercice du fascicule.

## Points à vérifier

```json
[
  "L’association en dérivation (formule de Req) est-elle au programme de 3ème ? Le fascicule propose un exercice de résistance équivalente.",
  "Un schéma à dessiner (caractéristique d’un conducteur ohmique)."
]
```
