# Mole et grandeurs molaires (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 15 « Mole et grandeurs molaires » (`chapitre_id` 493)
- Statut prévu : `a_verifier`

## Titre

La mole, la masse molaire et le volume molaire

## Objectifs

- Définir la mole et utiliser la constante d’Avogadro
- Calculer une masse molaire moléculaire
- Utiliser la relation n = m ÷ M
- Utiliser le volume molaire et l’équation d’état des gaz parfaits
- Calculer la densité d’un gaz par rapport à l’air

## Introduction

Un seul grain de riz ne se compte pas sur une balance : on vend le riz au kilo. De même, les atomes sont si petits qu’une cuillerée d’eau en contient des milliers de milliards de milliards. Pour compter les entités chimiques, les chimistes les regroupent en « paquets » géants appelés **moles**. Dans cette leçon, tu apprends à passer de la masse ou du volume d’un corps au nombre de moles qu’il contient.

## Corps

## 1. La mole

La **mole** (symbole **mol**) est l’unité de **quantité de matière** n. Une mole contient **N_A = 6,02 × 10²³** entités (atomes, molécules, ions…). N_A est la **constante d’Avogadro**, en mol⁻¹.

Si un échantillon contient N entités : **n = N ÷ N_A**.

*Exemple :* 1,204 × 10²⁴ molécules d’eau représentent n = 1,204 × 10²⁴ ÷ 6,02 × 10²³ = **2 mol**.

## 2. La masse molaire

La **masse molaire** M est la masse d’une mole d’entités, en **g/mol**.

- **Masse molaire atomique :** donnée dans la classification. *Exemples :* M(H) = 1 g/mol, M(C) = 12 g/mol, M(N) = 14 g/mol, M(O) = 16 g/mol, M(Na) = 23 g/mol, M(Cl) = 35,5 g/mol.
- **Masse molaire moléculaire :** somme des masses molaires atomiques des atomes de la molécule. *Exemples :* M(H₂O) = 2 × 1 + 16 = **18 g/mol** ; M(CO₂) = 12 + 2 × 16 = **44 g/mol** ; M(C₄H₁₀) = 4 × 12 + 10 × 1 = **58 g/mol**.
- **Masse molaire d’un composé ionique :** on additionne de la même façon (la masse des électrons est négligeable). M(NaCl) = 23 + 35,5 = **58,5 g/mol**.

**Relation fondamentale :** **n = m ÷ M**, avec m en g, M en g/mol, n en mol.

*Exemple :* 9 g de glucose C₆H₁₂O₆ (M = 180 g/mol) : n = 9 ÷ 180 = **0,05 mol**.

## 3. Le volume molaire des gaz

**Température absolue :** en physique, on utilise le kelvin : **T (K) = θ (°C) + 273**.

**Pression :** elle s’exprime en pascal (Pa). La pression atmosphérique normale vaut 1,013 × 10⁵ Pa.

**Équation d’état des gaz parfaits :** pour n moles d’un gaz :

**P × V = n × R × T**, avec P en Pa, V en m³, T en K et **R = 8,31 J·mol⁻¹·K⁻¹**.

**Loi d’Avogadro-Ampère :** dans les mêmes conditions de température et de pression, des volumes égaux de gaz différents contiennent le même nombre de moles.

Le **volume molaire** V_m est donc le même pour tous les gaz, dans des conditions données :

- à **0 °C et 1,013 × 10⁵ Pa** (conditions normales) : **V_m = 22,4 L/mol** ;
- à **20 °C** et sous la même pression : V_m ≈ **24 L/mol**.

**Relation :** **n = V ÷ V_m**.

*Exemple :* 6 L de dioxygène à 20 °C : n = 6 ÷ 24 = **0,25 mol**.

## 4. Densité d’un gaz par rapport à l’air

La **densité** d’un gaz par rapport à l’air est le quotient de la masse d’un volume de ce gaz par la masse du même volume d’air, dans les mêmes conditions. On montre que :

**d = M ÷ 29**, M étant la masse molaire du gaz en g/mol (29 g/mol est la masse molaire moyenne de l’air).

- d > 1 : le gaz est **plus lourd** que l’air, il s’accumule près du sol ;
- d < 1 : il est **plus léger** et monte.

*Exemple :* le butane des bouteilles de gaz : d = 58 ÷ 29 = **2**. En cas de fuite, il s’accumule au ras du sol : il faut aérer par le bas et ne jamais allumer de flamme. Le dihydrogène (d = 2 ÷ 29 ≈ 0,07) monte très vite.

## À retenir

```json
[
  {"notion": "Mole", "essentiel": "Paquet de N_A = 6,02 × 10²³ entités ; n = N ÷ N_A"},
  {"notion": "Masse molaire", "essentiel": "Masse d’une mole, en g/mol ; M(H₂O) = 18 g/mol"},
  {"notion": "Relation masse", "essentiel": "n = m ÷ M"},
  {"notion": "Gaz", "essentiel": "PV = nRT ; n = V ÷ V_m ; V_m = 22,4 L/mol à 0 °C, ≈ 24 L/mol à 20 °C"},
  {"notion": "Densité d’un gaz", "essentiel": "d = M ÷ 29 ; d > 1 : plus lourd que l’air"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Calcule les masses molaires de l’ammoniac NH₃, de l’éthanol C₂H₆O et du carbonate de calcium CaCO₃. Données : H = 1 ; C = 12 ; N = 14 ; O = 16 ; Ca = 40 (g/mol).",
    "donnees": null,
    "reponse": {"M_NH3": 17, "M_C2H6O": 46, "M_CaCO3": 100},
    "corrige": "M(NH₃) = 14 + 3 × 1 = 17 g/mol. M(C₂H₆O) = 2 × 12 + 6 × 1 + 16 = 46 g/mol. M(CaCO₃) = 40 + 12 + 3 × 16 = 100 g/mol.",
    "indice": "Additionne les masses molaires de tous les atomes."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un sachet contient 11,7 g de sel NaCl (M = 58,5 g/mol). Calcule la quantité de matière n en mol, puis le nombre N d’unités NaCl (en 10²³). N_A = 6,02 × 10²³ mol⁻¹.",
    "donnees": null,
    "reponse": {"n_mol": 0.2, "N_1e23": 1.204},
    "corrige": "n = m ÷ M = 11,7 ÷ 58,5 = 0,2 mol. N = n × N_A = 0,2 × 6,02 × 10²³ = 1,204 × 10²³.",
    "indice": "n = m ÷ M, puis N = n × N_A."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une bouteille de gaz contient 6 kg de butane C₄H₁₀ (M = 58 g/mol). Calcule la quantité de matière (en mol, à l’unité près), puis le volume (en m³, à 0,1 près) qu’occuperait ce butane à l’état gazeux à 20 °C (V_m = 24 L/mol).",
    "donnees": null,
    "reponse": {"n_mol": 103, "V_m3": 2.5},
    "corrige": "n = 6 000 ÷ 58 ≈ 103 mol. V = n × V_m = 103 × 24 ≈ 2 480 L ≈ 2,5 m³. C’est pourquoi on stocke le butane liquéfié sous pression.",
    "indice": "6 kg = 6 000 g ; 1 m³ = 1 000 L."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un flacon de 2,4 L contient un gaz à 20 °C sous une pression de 1,0 × 10⁵ Pa. Calcule la quantité de gaz avec PV = nRT (R = 8,31 J·mol⁻¹·K⁻¹), à 0,01 mol près.",
    "donnees": null,
    "reponse": {"n_mol": 0.1},
    "corrige": "T = 20 + 273 = 293 K ; V = 2,4 × 10⁻³ m³. n = PV ÷ RT = 1,0 × 10⁵ × 2,4 × 10⁻³ ÷ (8,31 × 293) = 240 ÷ 2 435 ≈ 0,10 mol.",
    "indice": "Mets V en m³ et T en kelvin."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Calcule la densité par rapport à l’air du butane C₄H₁₀, du méthane CH₄ et du dioxyde de carbone CO₂ (H = 1, C = 12, O = 16). Pour chacun, dis où il s’accumule dans une pièce fermée. Explique pourquoi une fuite de butane dans une cuisine est particulièrement dangereuse.",
    "donnees": null,
    "reponse": null,
    "corrige": "Butane : M = 58 g/mol, d = 58 ÷ 29 = 2 > 1 : il s’accumule près du sol. Méthane : M = 16 g/mol, d = 16 ÷ 29 ≈ 0,55 < 1 : il monte vers le plafond. CO₂ : M = 44 g/mol, d ≈ 1,52 > 1 : il s’accumule en bas. Le butane d’une fuite reste au ras du sol sans se disperser ; le mélange avec l’air peut exploser à la moindre flamme ou étincelle. Il faut couper le gaz, ouvrir portes et fenêtres et ne rien allumer.",
    "indice": "d = M ÷ 29."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Mole et grandeurs molaires » (Seconde S).
- Erreur de la source non reprise : V_m = 22,4 L/mol associé à P = 10⁵ Pa. Sous 10⁵ Pa et à 0 °C, V_m ≈ 22,7 L/mol ; la valeur 22,4 L/mol correspond à 1,013 × 10⁵ Pa.
- Rédaction originale, aucun passage recopié. L’exemple de la bouteille de butane reprend l’idée de l’exercice de la source, avec d’autres données.

## Points à vérifier

```json
[
  "L’équation d’état PV = nRT est-elle exigée en Seconde S, ou seulement le volume molaire ?",
  "Le cahier prend-il V_m = 24 L/mol à 20 °C ou une autre valeur (22,4 ; 24,0 ; 25) dans les exercices ?",
  "La masse molaire du chlore : 35,5 g/mol, comme ici ?"
]
```
