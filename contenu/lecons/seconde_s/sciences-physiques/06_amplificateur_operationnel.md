# Amplificateur opérationnel (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 6 « Amplificateur opérationnel » (`chapitre_id` 502)
- Statut prévu : `a_verifier`

## Titre

L’amplificateur opérationnel : régimes et montages de base

## Objectifs

- Décrire l’amplificateur opérationnel (AO) et son brochage
- Distinguer le régime linéaire et le régime saturé
- Utiliser les propriétés de l’AO idéal : courants d’entrée nuls, ε = 0 en régime linéaire
- Calculer l’amplification des montages inverseur, non inverseur et suiveur

## Introduction

Le micro d’un animateur de lutte à l’arène nationale capte une tension de quelques millivolts ; les haut-parleurs ont besoin de plusieurs volts. Entre les deux, un **amplificateur** augmente la tension. Le composant de base de nombreux amplificateurs est l’**amplificateur opérationnel**, un petit circuit intégré à huit pattes. Dans cette leçon, tu apprends à calculer ce qu’il donne en sortie.

## Corps

## 1. Présentation

L’**amplificateur opérationnel** (AO, ou AOP) est un **circuit intégré** : des dizaines de transistors, résistors et autres composants réunis dans un petit boîtier. Le modèle courant (type 741) possède huit broches :

- **2** : entrée **inverseuse** E⁻ ;
- **3** : entrée **non inverseuse** E⁺ ;
- **6** : **sortie** S ;
- **4 et 7** : **alimentation**, souvent −15 V et +15 V par rapport à la masse ;
- 1 et 5 : réglage du décalage (offset) ; 8 : non utilisée.

Sur les schémas, on ne dessine pas l’alimentation, mais elle est indispensable. Toutes les tensions sont mesurées **par rapport à la masse** du montage.

## 2. Grandeurs caractéristiques

- **Tension d’entrée différentielle :** **ε = V⁺ − V⁻**, différence entre les potentiels des entrées non inverseuse et inverseuse.
- **Courants d’entrée :** ils sont si faibles qu’on les considère **nuls** : i⁺ = i⁻ = 0.
- **Tension de sortie** V_s : elle ne peut pas dépasser les **tensions de saturation** ±V_sat, un peu inférieures aux tensions d’alimentation (environ ±14 V pour une alimentation ±15 V).

## 3. Deux régimes de fonctionnement

La **caractéristique de transfert** V_s = f(ε) présente trois zones :

- **régime linéaire :** ε ≈ 0 et −V_sat < V_s < +V_sat ;
- **saturation haute :** ε > 0 et V_s = +V_sat ;
- **saturation basse :** ε < 0 et V_s = −V_sat.

Sans précaution, la moindre tension ε suffit à saturer la sortie, car l’amplification propre de l’AO est énorme (de l’ordre de 10⁵).

- Si la sortie est reliée à l’entrée **inverseuse** par un dipôle (**contre-réaction**), l’AO fonctionne en **régime linéaire** : pour un AO idéal, **ε = 0, donc V⁺ = V⁻**.
- Sans contre-réaction (boucle ouverte), ou si la sortie est reliée à l’entrée non inverseuse (**réaction positive**), l’AO est **saturé**.

## 4. Montages amplificateurs

L’**amplification en tension** (ou gain) est **A = U_s ÷ U_e**.

**Montage inverseur.** E⁺ est reliée à la masse. La tension d’entrée U_e est appliquée à E⁻ à travers R₁ ; la sortie est reliée à E⁻ par R₂. Comme V⁻ = V⁺ = 0 et i⁻ = 0, le même courant I traverse R₁ et R₂ : U_e = R₁ × I et U_s = −R₂ × I. Donc :

**A = −R₂ ÷ R₁**.

La sortie est de **signe opposé** à l’entrée, d’où le nom « inverseur ».

*[Schéma : montage amplificateur inverseur, entrée U_e reliée à l’entrée inverseuse par R₁, sortie reliée à l’entrée inverseuse par R₂, entrée non inverseuse à la masse]*

**Montage non inverseur.** U_e est appliquée directement à E⁺. La sortie est reliée à E⁻ par R₁, et E⁻ est reliée à la masse par R₂. Comme V⁻ = V⁺ = U_e et i⁻ = 0, R₁ et R₂ forment un diviseur de tension : U_e = U_s × R₂ ÷ (R₁ + R₂). Donc :

**A = 1 + R₁ ÷ R₂**, toujours supérieure ou égale à 1, et positive.

**Montage suiveur.** La sortie est reliée **directement à l’entrée inverseuse** et U_e est appliquée à E⁺ : **U_s = U_e**, A = 1. Il n’amplifie pas, mais comme il ne prélève aucun courant à l’entrée, il permet de transmettre une tension sans perturber le circuit qui la fournit (adaptation).

**Limite :** ces formules ne valent qu’en régime linéaire. Si le calcul donne |U_s| > V_sat, la sortie est saturée : U_s = ±V_sat.

## À retenir

```json
[
  {"notion": "AO idéal", "essentiel": "Courants d’entrée nuls ; en régime linéaire (contre-réaction sur E⁻), ε = V⁺ − V⁻ = 0"},
  {"notion": "Saturation", "essentiel": "Sans contre-réaction, V_s = +V_sat si ε > 0 et −V_sat si ε < 0"},
  {"notion": "Inverseur", "essentiel": "A = −R₂ ÷ R₁"},
  {"notion": "Non inverseur", "essentiel": "A = 1 + R₁ ÷ R₂"},
  {"notion": "Suiveur", "essentiel": "U_s = U_e, A = 1 ; adaptation sans prélever de courant"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque broche d’un AO de type 741 à son rôle.",
    "donnees": {"gauche": ["Broche 2", "Broche 3", "Broche 6", "Broches 4 et 7"], "droite": ["sortie", "alimentation", "entrée inverseuse", "entrée non inverseuse"]},
    "reponse": {"Broche 2": "entrée inverseuse", "Broche 3": "entrée non inverseuse", "Broche 6": "sortie", "Broches 4 et 7": "alimentation"},
    "corrige": "2 : entrée inverseuse E⁻ ; 3 : entrée non inverseuse E⁺ ; 6 : sortie ; 4 et 7 : alimentation (−15 V et +15 V).",
    "indice": "La sortie est la broche 6."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ? (AO idéal)",
    "donnees": {"affirmations": [
      "Les courants qui entrent dans les entrées de l’AO sont nuls.",
      "En régime linéaire, V⁺ = V⁻.",
      "Un AO sans contre-réaction fonctionne en régime linéaire.",
      "Le montage suiveur a une amplification égale à 1."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : on les considère nuls. 2. Vrai : ε = 0. 3. Faux : en boucle ouverte, il sature. 4. Vrai : U_s = U_e.",
    "indice": "Le régime linéaire exige une contre-réaction sur l’entrée inverseuse."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un montage inverseur utilise R₁ = 10 kΩ et R₂ = 40 kΩ. Calcule son amplification A et la tension de sortie U_s pour U_e = 0,5 V (V_sat = 14 V).",
    "donnees": null,
    "reponse": {"A": -4, "Us_V": -2},
    "corrige": "A = −R₂ ÷ R₁ = −40 ÷ 10 = −4. U_s = A × U_e = −4 × 0,5 = −2 V. |U_s| < 14 V : le régime est bien linéaire.",
    "indice": "A = −R₂ ÷ R₁."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un montage non inverseur utilise R₁ = 90 kΩ (entre sortie et E⁻) et R₂ = 10 kΩ (entre E⁻ et la masse). V_sat = 14 V. Calcule A, puis U_s pour U_e = 0,8 V et pour U_e = 2 V.",
    "donnees": null,
    "reponse": {"A": 10, "Us1_V": 8, "Us2_V": 14},
    "corrige": "A = 1 + R₁ ÷ R₂ = 1 + 9 = 10. Pour U_e = 0,8 V : U_s = 8 V, inférieure à 14 V. Pour U_e = 2 V, le calcul donnerait 20 V, plus que V_sat : la sortie est saturée, U_s = 14 V.",
    "indice": "Vérifie que le résultat ne dépasse pas V_sat."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Établis l’expression A = −R₂ ÷ R₁ du montage inverseur, en utilisant les propriétés de l’AO idéal en régime linéaire.",
    "donnees": null,
    "reponse": null,
    "corrige": "E⁺ est à la masse : V⁺ = 0. En régime linéaire, V⁻ = V⁺ = 0. Le courant d’entrée i⁻ est nul, donc le courant I qui traverse R₁ traverse aussi R₂. Loi d’Ohm sur R₁ : U_e − 0 = R₁ × I, donc I = U_e ÷ R₁. Sur R₂ : 0 − U_s = R₂ × I, donc U_s = −R₂ × I = −R₂ × U_e ÷ R₁. D’où A = U_s ÷ U_e = −R₂ ÷ R₁.",
    "indice": "Utilise V⁻ = 0 et le même courant dans R₁ et R₂."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Amplificateur opérationnel » (Seconde S).
- Erreurs de la source non reprises : pour le suiveur, elle relie la sortie à l’entrée non inverseuse (c’est l’entrée inverseuse) ; les courants i⁺ et i⁻ sont intervertis dans ses définitions ; quelques erreurs de signe dans ses calculs de l’inverseur.
- Rédaction originale, aucun passage recopié. Le brochage est celui du 741, donné par la source.

## Points à vérifier

```json
[
  "Le cahier note-t-il R₁ et R₂ comme ici (inverseur : R₁ à l’entrée, R₂ de contre-réaction ; non inverseur : A = 1 + R₁ ÷ R₂) ? Les conventions varient d’un manuel à l’autre.",
  "Les montages sommateur, soustracteur ou comparateur sont-ils au programme de Seconde S ? Je ne les ai pas mis."
]
```
