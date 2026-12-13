# Quantité de matière (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 9 « Quantité de matière » (`chapitre_id` 189)
- Statut prévu : `a_verifier`

## Titre

La mole et la masse molaire

## Objectifs

- Définir la mole et utiliser la constante d’Avogadro
- Calculer une masse molaire moléculaire
- Utiliser la relation n = m ÷ M
- Utiliser le volume molaire des gaz et calculer la densité d’un gaz

## Introduction

Une seule goutte d’eau contient environ mille milliards de milliards de molécules. Compter les atomes un par un est impossible ! Les chimistes les comptent donc **par paquets**, comme le vendeur qui vend les œufs par plaques de 30. Ce paquet s’appelle la **mole**.

## Corps

## 1. La mole

La **mole** (symbole **mol**) est l’unité de **quantité de matière**. Une mole est un paquet de **6,02 × 10²³** entités identiques (atomes, molécules ou ions).

Ce nombre est la **constante d’Avogadro** : **N_A = 6,02 × 10²³ mol⁻¹**.

Pour un échantillon qui contient N entités et n moles :

> **N = n × N_A**   donc   **n = N ÷ N_A**

*Exemple :* 0,5 mol de fer contient N = 0,5 × 6,02 × 10²³ = 3,01 × 10²³ atomes de fer.

## 2. La masse molaire

La **masse molaire atomique** d’un élément est la masse d’une mole de ses atomes. Elle se note **M** et s’exprime en **g/mol**.

| Élément | H | C | N | O | Na | S | Cl | Ca | Fe |
|---|---|---|---|---|---|---|---|---|---|
| M (g/mol) | 1 | 12 | 14 | 16 | 23 | 32 | 35,5 | 40 | 56 |

La **masse molaire moléculaire** est la **somme** des masses molaires des atomes de la formule.

*Exemples :*
- M(H₂O) = 2 × 1 + 16 = **18 g/mol** ;
- M(CO₂) = 12 + 2 × 16 = **44 g/mol** ;
- M(NaCl) = 23 + 35,5 = **58,5 g/mol** ;
- M(C₄H₁₀) = 4 × 12 + 10 × 1 = **58 g/mol** (le butane de nos bouteilles de gaz).

## 3. Relation entre masse et quantité de matière

> **n = m ÷ M**   avec m en g, M en g/mol et n en mol

*Exemple :* 360 g d’eau correspondent à n = 360 ÷ 18 = **20 mol**, soit 20 × 6,02 × 10²³ ≈ 1,2 × 10²⁵ molécules.

## 4. Le volume molaire des gaz

Le **volume molaire** V_m est le volume occupé par une mole de gaz. Il est **le même pour tous les gaz** dans les mêmes conditions de température et de pression :

- **V_m = 22,4 L/mol** dans les conditions normales (0 °C et pression atmosphérique normale) ;
- **V_m ≈ 24 L/mol** à 20 °C, sous la pression atmosphérique normale.

> **n = V ÷ V_m**   avec V en L

*Exemple :* dans les conditions normales, 4,48 L de dioxyde de carbone correspondent à n = 4,48 ÷ 22,4 = 0,2 mol, soit m = 0,2 × 44 = 8,8 g.

## 5. La densité d’un gaz

La densité d’un gaz par rapport à l’air se calcule à partir de sa masse molaire :

> **d = M ÷ 29**   (29 g/mol est la « masse molaire » moyenne de l’air)

- Si **d > 1**, le gaz est plus lourd que l’air et s’accumule près du sol : c’est le cas du butane (d = 58 ÷ 29 = 2). Une fuite de gaz est donc dangereuse au ras du sol.
- Si **d < 1**, le gaz monte : le dihydrogène (d = 2 ÷ 29 ≈ 0,07), le méthane (d = 16 ÷ 29 ≈ 0,55).

## À retenir

```json
[
  {"notion": "Mole", "essentiel": "Paquet de 6,02 × 10²³ entités ; N = n × N_A"},
  {"notion": "Masse molaire", "essentiel": "Masse d’une mole, en g/mol ; pour une molécule, somme des masses molaires des atomes"},
  {"notion": "Masse et quantité", "essentiel": "n = m ÷ M"},
  {"notion": "Volume molaire", "essentiel": "Même pour tous les gaz ; 22,4 L/mol dans les conditions normales ; n = V ÷ V_m"},
  {"notion": "Densité d’un gaz", "essentiel": "d = M ÷ 29 ; d > 1 : le gaz est plus lourd que l’air"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Calcule la masse molaire du dioxyde de carbone CO₂ et celle du glucose C₆H₁₂O₆ (C = 12 ; H = 1 ; O = 16 g/mol).",
    "donnees": null,
    "reponse": {"M_CO2_g_mol": 44, "M_glucose_g_mol": 180},
    "corrige": "M(CO₂) = 12 + 2 × 16 = 44 g/mol. M(C₆H₁₂O₆) = 6 × 12 + 12 × 1 + 6 × 16 = 72 + 12 + 96 = 180 g/mol.",
    "indice": "Multiplie chaque masse molaire par l’indice de l’élément, puis additionne."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un morceau de sucre contient 6,0 g de saccharose C₁₂H₂₂O₁₁ (M = 342 g/mol). Calcule la quantité de matière en mol, arrondie au millième.",
    "donnees": null,
    "reponse": {"quantite_mol": 0.018},
    "corrige": "n = m ÷ M = 6,0 ÷ 342 ≈ 0,0175, soit environ 0,018 mol.",
    "indice": "n = m ÷ M."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On dispose de 0,25 mol de chlorure de sodium NaCl (M = 58,5 g/mol). Calcule la masse correspondante en g, puis le nombre d’ions Na⁺ sous la forme a × 10²³ (écris seulement a).",
    "donnees": null,
    "reponse": {"masse_g": 14.625, "a": 1.505},
    "corrige": "m = n × M = 0,25 × 58,5 = 14,625 g (environ 14,6 g). Chaque « unité » NaCl contient un ion Na⁺ : N = 0,25 × 6,02 × 10²³ = 1,505 × 10²³ ions Na⁺.",
    "indice": "m = n × M et N = n × N_A."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans les conditions normales (V_m = 22,4 L/mol), une bouteille contient 11,2 L de dioxygène O₂ (O = 16 g/mol). Calcule la quantité de matière, puis la masse de dioxygène.",
    "donnees": null,
    "reponse": {"quantite_mol": 0.5, "masse_g": 16},
    "corrige": "n = V ÷ V_m = 11,2 ÷ 22,4 = 0,5 mol. M(O₂) = 32 g/mol, donc m = 0,5 × 32 = 16 g.",
    "indice": "n = V ÷ V_m, puis m = n × M."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Une bouteille de gaz butane C₄H₁₀ fuit dans une cuisine. Calcule la densité du butane par rapport à l’air (C = 12 ; H = 1 g/mol). Où s’accumule le gaz qui fuit ? Quelles précautions faut-il prendre ?",
    "donnees": null,
    "reponse": null,
    "corrige": "M(C₄H₁₀) = 4 × 12 + 10 × 1 = 58 g/mol, donc d = 58 ÷ 29 = 2. Le butane est deux fois plus lourd que l’air : il s’accumule près du sol. Il faut fermer le robinet de la bouteille, ne rien allumer (ni flamme, ni interrupteur), aérer en ouvrant portes et fenêtres pour évacuer le gaz par le bas, et faire vérifier le tuyau et le détendeur.",
    "indice": "d = M ÷ 29 ; un gaz de densité supérieure à 1 descend."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Quantité de matière » (Seconde L). Erreurs de la source non reprises : valeurs de V_m incohérentes avec le calcul donné (R = 8,314 × 10³ et pression de 10⁵ Pa), unité de la masse molaire écrite « mol⁻¹ ». La relation PV = nRT de la source n’est pas reprise.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "L’équation d’état PV = nRT (présente dans la source) est-elle au programme de Seconde L ? Je ne l’ai pas mise.",
  "Quelle valeur du volume molaire le cours retient-il pour les « conditions ordinaires » : 24 L/mol (choix retenu) ?",
  "La concentration molaire est-elle vue dans ce chapitre ? Elle n’est pas dans la source."
]
```
