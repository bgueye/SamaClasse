# Poids, masse : relation poids-masse (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 1 « Poids, masse : relation poids-masse » (`chapitre_id` 181)
- Statut prévu : `a_verifier`

## Titre

Le poids, la masse et la relation P = m × g

## Objectifs

- Distinguer la masse d’un corps et son poids
- Donner les caractéristiques du poids et le représenter par un vecteur
- Utiliser la relation P = m × g
- Calculer une masse volumique et une densité

## Introduction

Un sac de riz de 50 kg reste un sac de 50 kg à Dakar, à Kédougou ou sur la Lune. Pourtant, sur la Lune, un astronaute le soulèverait sans peine. Ce qui change, ce n’est pas la **masse** du sac, c’est son **poids**. Dans cette leçon, tu apprends à distinguer ces deux grandeurs et à passer de l’une à l’autre.

## Corps

## 1. La masse

- La **masse** d’un corps mesure la **quantité de matière** qu’il contient.
- Elle se note **m** et s’exprime en **kilogramme (kg)**. On utilise aussi le gramme (1 g = 10⁻³ kg) et la tonne (1 t = 10³ kg).
- Elle se mesure avec une **balance**.
- La masse d’un corps **ne dépend pas du lieu** : elle est la même sur la Terre et sur la Lune.

## 2. Le poids

Le **poids** d’un corps est la **force d’attraction** que la Terre exerce sur lui. C’est une action **à distance**.

Ses quatre caractéristiques :

| Caractéristique | Poids |
|---|---|
| Point d’application | le **centre de gravité G** du corps |
| Direction | la **verticale** du lieu |
| Sens | **vers le bas** (vers le centre de la Terre) |
| Valeur | **P**, en **newton (N)**, mesurée avec un **dynamomètre** |

On représente le poids par un **vecteur** (une flèche) qui part de G, vertical, vers le bas, dont la longueur est proportionnelle à P selon une échelle choisie.

*[Schéma : un objet de 500 g accroché à un dynamomètre ; son poids représenté par une flèche verticale vers le bas partant du centre de gravité G, de longueur 4,9 cm avec l’échelle 1 cm pour 1 N]*

## 3. La relation entre poids et masse

On accroche des masses de plus en plus grandes à un dynamomètre : le poids est **proportionnel** à la masse. Le coefficient de proportionnalité s’appelle l’**intensité de la pesanteur**, notée **g**.

> **P = m × g**   avec P en N, m en kg et g en N/kg

- À la surface de la Terre, **g ≈ 9,8 N/kg**. Il varie un peu selon le lieu : environ 9,78 N/kg à l’équateur et 9,83 N/kg aux pôles ; il diminue avec l’altitude.
- Sur la Lune, **g ≈ 1,6 N/kg** : un même corps y pèse environ six fois moins.

*Exemple :* un sac de riz de 50 kg a pour poids P = 50 × 9,8 = **490 N** sur la Terre, et P = 50 × 1,6 = **80 N** sur la Lune. Sa masse reste 50 kg.

| | Masse | Poids |
|---|---|---|
| Nature | quantité de matière | force |
| Unité | kilogramme (kg) | newton (N) |
| Instrument | balance | dynamomètre |
| Dépend du lieu ? | non | oui |

## 4. Masse volumique et densité

- La **masse volumique** d’une substance est la masse d’une unité de volume : **ρ = m ÷ V** (ρ se lit « rhô »). Unités : kg/m³, ou g/cm³. Pour l’eau : **ρ = 1 g/cm³ = 1 kg/L = 1 000 kg/m³**.
- La **densité** d’un solide ou d’un liquide est le rapport de sa masse volumique à celle de l’eau : **d = ρ ÷ ρ(eau)**. Elle **n’a pas d’unité**.
- Un corps de densité inférieure à 1 **flotte** sur l’eau (bois, huile, glace : d ≈ 0,92) ; un corps de densité supérieure à 1 **coule** (fer : d ≈ 7,9 ; aluminium : d = 2,7).
- Pour un gaz, la densité se calcule par rapport à l’**air**.

## À retenir

```json
[
  {"notion": "Masse", "essentiel": "Quantité de matière ; en kg ; balance ; ne dépend pas du lieu"},
  {"notion": "Poids", "essentiel": "Force d’attraction de la Terre ; en N ; dynamomètre ; appliqué en G, vertical, vers le bas"},
  {"notion": "Relation", "essentiel": "P = m × g ; g ≈ 9,8 N/kg sur la Terre, environ 1,6 N/kg sur la Lune"},
  {"notion": "Masse volumique", "essentiel": "ρ = m ÷ V ; eau : 1 g/cm³ = 1 kg/L"},
  {"notion": "Densité", "essentiel": "d = ρ ÷ ρ(eau), sans unité ; d < 1 : le corps flotte sur l’eau"}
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
      {"q": "Le poids d’un corps s’exprime en :", "choix": ["kilogramme", "newton", "N/kg"]},
      {"q": "Le poids se mesure avec :", "choix": ["une balance", "un dynamomètre", "un thermomètre"]},
      {"q": "Quand on va de la Terre à la Lune, la masse d’un objet :", "choix": ["diminue", "ne change pas", "augmente"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. Le poids est une force : il s’exprime en newton (N). 2. On le mesure avec un dynamomètre. 3. La masse ne dépend pas du lieu.",
    "indice": "Le poids est une force, la masse est une quantité de matière."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élève a une masse de 60 kg. Calcule son poids sur la Terre (g = 9,8 N/kg), puis sur la Lune (g = 1,6 N/kg).",
    "donnees": null,
    "reponse": {"poids_terre_N": 588, "poids_lune_N": 96},
    "corrige": "Sur la Terre : P = m × g = 60 × 9,8 = 588 N. Sur la Lune : P = 60 × 1,6 = 96 N. Sa masse reste 60 kg dans les deux cas.",
    "indice": "P = m × g, avec m en kg."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un dynamomètre indique 14,7 N quand on y accroche un sac de sucre. Calcule la masse du sac en kg (g = 9,8 N/kg).",
    "donnees": null,
    "reponse": {"masse_kg": 1.5},
    "corrige": "m = P ÷ g = 14,7 ÷ 9,8 = 1,5 kg.",
    "indice": "De P = m × g, on tire m = P ÷ g."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un bloc de métal a une masse de 540 g et un volume de 200 cm³. Calcule sa masse volumique en g/cm³, puis sa densité. Flotte-t-il sur l’eau ?",
    "donnees": null,
    "reponse": {"masse_volumique_g_cm3": 2.7, "densite": 2.7},
    "corrige": "ρ = m ÷ V = 540 ÷ 200 = 2,7 g/cm³. d = 2,7 ÷ 1 = 2,7 (sans unité). Comme d > 1, le bloc coule. C’est la masse volumique de l’aluminium.",
    "indice": "La masse volumique de l’eau vaut 1 g/cm³."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un astronaute dit : « Sur la Lune, je suis six fois plus léger. » Que veut-il dire ? Sa phrase est-elle exacte si on parle de sa masse ? Justifie avec la relation P = m × g.",
    "donnees": null,
    "reponse": null,
    "corrige": "Il veut dire que son poids est environ six fois plus petit sur la Lune : la Lune l’attire moins que la Terre, car g y vaut environ 1,6 N/kg au lieu de 9,8 N/kg (9,8 ÷ 1,6 ≈ 6). Sa masse, elle, ne change pas : il a toujours la même quantité de matière. Dans P = m × g, m reste la même et seul g change. La phrase est donc exacte pour le poids, pas pour la masse.",
    "indice": "Dans P = m × g, qu’est-ce qui change d’un astre à l’autre ?"
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Poids, masse d’un corps, relation poids-masse » (Seconde L). Erreurs de la source non reprises : table des multiples du gramme (hectogramme et décagramme faux), égalité « 1 g/L = 1 g/cm³ », pente de la droite P(m) mal calculée.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le cours prend-il g = 9,8 N/kg ou g = 10 N/kg dans les exercices ?",
  "La double pesée et la définition du kilogramme, présentes dans la source, sont-elles attendues en Seconde L ? Je ne les ai pas mises.",
  "Un schéma à dessiner : le poids d’un objet de 500 g accroché à un dynamomètre."
]
```
