# Transformation d’énergies (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 7 « Transformation d’énergies » (`chapitre_id` 335, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les formes d’énergie et leurs transformations

## Objectifs

- Calculer l’énergie cinétique et l’énergie potentielle de pesanteur
- Définir l’énergie mécanique
- Identifier les transformations d’énergie dans des appareils courants
- Calculer une puissance et une énergie électriques
- Calculer le rendement d’un appareil

## Introduction

Une mangue tombe de l’arbre et prend de la vitesse ; un panneau solaire fait marcher une radio ; un fer à repasser chauffe. Dans chaque cas, de l’**énergie** passe d’une forme à une autre. L’énergie ne se crée pas et ne disparaît pas : elle se **transforme**.

## Corps

## 1. L’énergie mécanique

**Énergie cinétique** : c’est l’énergie que possède un corps **en mouvement**.

> **Ec = ½ × m × v²** (Ec en joules, m en kg, v en m/s)

*Exemple :* un ballon de 0,4 kg lancé à 10 m/s : Ec = ½ × 0,4 × 10² = **20 J**.

> **NB :** pour convertir des km/h en m/s, on divise par 3,6 : 72 km/h = 20 m/s.

**Énergie potentielle de pesanteur** : c’est l’énergie que possède un corps du fait de sa **hauteur** au-dessus du sol (pris comme référence).

> **Ep = m × g × h** (Ep en joules, m en kg, g ≈ 10 N/kg, h en m)

*Exemple :* une mangue de 0,12 kg à 3 m du sol : Ep = 0,12 × 10 × 3 = **3,6 J**.

L’**énergie mécanique** est la somme : **Em = Ec + Ep**.

Quand la mangue tombe, son énergie **potentielle** diminue et son énergie **cinétique** augmente : l’énergie potentielle se **transforme** en énergie cinétique. Sans frottements, l’énergie mécanique reste constante.

## 2. Les formes d’énergie et les convertisseurs

Formes d’énergie : mécanique, **électrique**, **thermique** (chaleur), **chimique** (dans les piles, les aliments, le carburant), **lumineuse** (rayonnante), nucléaire.

| Appareil (convertisseur) | Énergie reçue | Énergie utile produite |
|---|---|---|
| Pile | chimique | électrique |
| Photopile (panneau solaire) | lumineuse | électrique |
| Moteur électrique (ventilateur) | électrique | mécanique |
| Fer à repasser, bouilloire | électrique | thermique |
| Lampe | électrique | lumineuse |
| Alternateur (dynamo, centrale) | mécanique | électrique |
| Chargeur de téléphone (batterie) | électrique | chimique |

Une partie de l’énergie est toujours **perdue**, le plus souvent sous forme de chaleur (une lampe à incandescence chauffe beaucoup).

## 3. Puissance et énergie électriques

> **Puissance électrique** d’un appareil : **P = U × I** (P en watts, U en volts, I en ampères)
>
> **Énergie électrique** consommée : **E = P × t** (E en joules si t en secondes ; en **kilowattheures** (kWh) si P en kW et t en heures)

1 kWh = 1 000 W × 3 600 s = **3 600 000 J**.

*Exemple :* une lampe de 15 W allumée 4 h consomme E = 15 × 4 = 60 Wh = **0,06 kWh**.

L’indication portée sur un appareil (« 220 V – 1 000 W ») donne sa **tension nominale** et sa **puissance nominale**.

## 4. Le rendement

Le **rendement** d’un appareil est le rapport de l’énergie **utile** à l’énergie **absorbée** :

> **η = énergie utile / énergie absorbée** (sans unité, toujours **inférieur à 1**, souvent exprimé en %)

*Exemple :* un moteur absorbe 500 J et fournit 400 J de travail mécanique : η = 400 / 500 = 0,8 = **80 %**.

## À retenir

```json
[
  {"notion": "Énergie cinétique", "essentiel": "Ec = ½ m v² ; énergie d’un corps en mouvement"},
  {"notion": "Énergie potentielle", "essentiel": "Ep = m g h ; énergie due à la hauteur"},
  {"notion": "Énergie mécanique", "essentiel": "Em = Ec + Ep ; en tombant, Ep se transforme en Ec"},
  {"notion": "Convertisseurs", "essentiel": "Pile : chimique → électrique ; photopile : lumineuse → électrique ; moteur : électrique → mécanique"},
  {"notion": "Électricité", "essentiel": "P = U × I ; E = P × t ; 1 kWh = 3 600 000 J"},
  {"notion": "Rendement", "essentiel": "Énergie utile / énergie absorbée, toujours inférieur à 1"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque appareil à la transformation d’énergie qu’il réalise.",
    "donnees": {
      "gauche": ["Pile", "Panneau solaire", "Ventilateur", "Fer à repasser"],
      "droite": ["électrique → thermique", "chimique → électrique", "électrique → mécanique", "lumineuse → électrique"]
    },
    "reponse": {
      "Pile": "chimique → électrique",
      "Panneau solaire": "lumineuse → électrique",
      "Ventilateur": "électrique → mécanique",
      "Fer à repasser": "électrique → thermique"
    },
    "corrige": "Pile : chimique → électrique. Panneau solaire : lumineuse → électrique. Ventilateur (moteur) : électrique → mécanique. Fer à repasser : électrique → thermique.",
    "indice": "Relis le tableau des convertisseurs."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une mangue de 120 g est sur un arbre à 3,2 m du sol (g = 9,8 N/kg). Calcule son énergie potentielle de pesanteur (en J), arrondie au centième.",
    "donnees": null,
    "reponse": {"Ep_J": 3.76},
    "corrige": "m = 120 g = 0,12 kg. Ep = 0,12 × 9,8 × 3,2 ≈ 3,76 J.",
    "indice": "Convertis la masse en kilogrammes, puis applique Ep = m × g × h."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une moto de 150 kg (avec son conducteur) roule à 72 km/h. Convertis la vitesse en m/s, puis calcule son énergie cinétique (en J).",
    "donnees": null,
    "reponse": {"vitesse_m_s": 20, "Ec_J": 30000},
    "corrige": "72 km/h = 72 ÷ 3,6 = 20 m/s. Ec = ½ × 150 × 20² = ½ × 150 × 400 = 30 000 J.",
    "indice": "Divise les km/h par 3,6 ; n’oublie pas d’élever la vitesse au carré."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un ventilateur de 60 W fonctionne 5 heures par jour pendant 30 jours. Calcule l’énergie consommée en kWh, puis son prix si le kWh coûte 100 F.",
    "donnees": null,
    "reponse": {"energie_kWh": 9, "prix_F": 900},
    "corrige": "Durée totale : 5 × 30 = 150 h. E = 0,060 kW × 150 h = 9 kWh. Prix : 9 × 100 = 900 F.",
    "indice": "Exprime la puissance en kilowatts (60 W = 0,060 kW) et la durée totale en heures."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Awa compare deux ampoules qui éclairent autant : une ampoule à incandescence de 60 W et une ampoule basse consommation de 12 W. Laquelle a le meilleur rendement ? Laquelle conseilles-tu, et pourquoi ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Elles produisent la même énergie lumineuse utile, mais l’ampoule basse consommation absorbe cinq fois moins d’énergie électrique (12 W contre 60 W). Son rendement est donc bien meilleur : l’ampoule à incandescence perd l’essentiel de l’énergie en chaleur. On conseille l’ampoule basse consommation : elle consomme moins et la facture d’électricité baisse.",
    "indice": "Même énergie utile, énergie absorbée différente : que devient le rendement ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P7 « Transformations d’énergies » : énergies cinétique, potentielle, mécanique, convertisseurs, rendement, puissance électrique) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exercice 2 repris des données d’un exercice du fascicule.

## Points à vérifier

```json
[
  "Le kilowattheure et le calcul d’une facture sont-ils au programme de 3ème ?",
  "Notation du rendement : η (lettre grecque) ou r ?"
]
```
