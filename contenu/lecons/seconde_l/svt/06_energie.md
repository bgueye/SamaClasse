# L’énergie (Seconde L, SVT)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, SVT, n° 6 « L’énergie » (`chapitre_id` 178)
- Statut prévu : `a_verifier`

## Titre

Les sources d’énergie et leur gestion

## Objectifs

- Distinguer les sources d’énergie renouvelables et non renouvelables
- Connaître les sources d’énergie utilisées au Sénégal
- Calculer une consommation d’énergie en kilowattheures
- Proposer des comportements pour économiser l’énergie

## Introduction

Le soir, la lampe s’allume, le ventilateur tourne, la marmite chauffe sur le charbon ou le gaz. Le car qui emmène les élèves roule au gazole. Tout cela demande de l’**énergie**. D’où vient-elle ? Combien de temps durera-t-elle ? Et quel est son prix pour l’environnement ?

## Corps

## 1. Qu’est-ce que l’énergie ?

L’**énergie** est ce qui permet de produire un mouvement, de la chaleur, de la lumière ou de faire fonctionner un appareil. Elle se mesure en **joule (J)** ; pour l’électricité, on utilise le **kilowattheure (kWh)**.

Un appareil de **puissance P** (en watts, W) qui fonctionne pendant une **durée t** (en heures, h) consomme l’énergie **E = P × t** (en wattheures, Wh) ; 1 kWh = 1 000 Wh.

*Exemple :* une ampoule de 60 W allumée 5 h consomme 60 × 5 = 300 Wh = 0,3 kWh ; une lampe à DEL de 9 W, pour le même éclairage, consomme 45 Wh seulement.

## 2. Les sources d’énergie

**Sources non renouvelables** : leur stock est limité et ne se reconstitue pas à l’échelle humaine.
- les **combustibles fossiles** : **pétrole**, **gaz naturel**, **charbon**, formés en des millions d’années à partir d’êtres vivants enfouis. Leur combustion libère du **dioxyde de carbone**, principal gaz responsable du réchauffement climatique ;
- l’**uranium**, combustible des centrales nucléaires : un minerai dont les gisements sont limités.

**Sources renouvelables** : elles se renouvellent sans cesse.
- le **soleil** : panneaux **photovoltaïques** (électricité) et chauffe-eau solaires ;
- le **vent** : **éoliennes** ;
- l’**eau** : barrages **hydroélectriques** ;
- la **biomasse** : bois, charbon de bois, résidus agricoles, **biogaz** produit par la fermentation des déjections animales dans un biodigesteur ;
- la **géothermie** : la chaleur du sous-sol.

Attention : le bois n’est renouvelable que si l’on replante au moins autant d’arbres qu’on en coupe.

## 3. L’énergie au Sénégal

- L’électricité est encore produite en grande partie dans des **centrales thermiques** au fioul et au gaz.
- Le Sénégal développe les énergies renouvelables : **centrales solaires**, **parc éolien de Taïba Ndiaye**, électricité hydraulique du **barrage de Manantali** (sur le fleuve Sénégal, au Mali, partagée par les pays de l’OMVS).
- Le pays exploite depuis 2024 du **pétrole** (gisement de Sangomar) et prépare l’exploitation du **gaz** au large.
- Dans beaucoup de foyers, on cuisine au **bois**, au **charbon de bois** ou au **gaz butane**. La fabrication du charbon de bois contribue au **déboisement**.

## 4. Gérer l’énergie de façon rationnelle

- **À la maison** : éteindre les lampes et débrancher les appareils inutilisés, utiliser des lampes à DEL, ne pas laisser la porte du réfrigérateur ouverte, sécher le linge au soleil.
- **Pour la cuisine** : foyers améliorés qui consomment moins de bois ou de charbon, marmites couvertes, cuisson au gaz ou au biogaz plutôt qu’au bois.
- **Dans les bâtiments** : constructions bien orientées, aérées, isolées, pour moins climatiser.
- **Dans les transports** : transports en commun (BRT, TER), entretien des moteurs.
- **Développer les énergies renouvelables** : électrification rurale par le solaire, biodigesteurs dans les élevages.

## À retenir

```json
[
  {"notion": "Énergie", "essentiel": "En joule (J) ; pour l’électricité en kWh ; E = P × t"},
  {"notion": "Non renouvelables", "essentiel": "Pétrole, gaz, charbon, uranium : stocks limités ; les fossiles rejettent du CO₂"},
  {"notion": "Renouvelables", "essentiel": "Soleil, vent, eau, biomasse (si l’on replante), géothermie"},
  {"notion": "Au Sénégal", "essentiel": "Centrales thermiques, solaire, éolien de Taïba Ndiaye, barrage de Manantali, pétrole de Sangomar"},
  {"notion": "Économiser", "essentiel": "Lampes à DEL, foyers améliorés, appareils éteints, transports en commun"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces sources d’énergie : soleil ; pétrole ; vent ; gaz naturel ; biogaz ; uranium ; eau d’un barrage ; charbon minéral.",
    "donnees": {"categories": {"renouvelable": "Renouvelable", "non_renouvelable": "Non renouvelable"}},
    "reponse": {"renouvelable": ["soleil", "vent", "biogaz", "eau d’un barrage"], "non_renouvelable": ["pétrole", "gaz naturel", "uranium", "charbon minéral"]},
    "corrige": "Renouvelables : soleil, vent, biogaz, eau. Non renouvelables : pétrole, gaz naturel, charbon minéral (fossiles) et uranium (minerai limité).",
    "indice": "Le stock se reconstitue-t-il à l’échelle d’une vie humaine ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un ventilateur de 50 W fonctionne 8 h par jour. Calcule son énergie consommée en kWh par jour, puis sur 30 jours.",
    "donnees": null,
    "reponse": {"energie_jour_kWh": 0.4, "energie_30_jours_kWh": 12},
    "corrige": "E = P × t = 50 × 8 = 400 Wh = 0,4 kWh par jour. Sur 30 jours : 0,4 × 30 = 12 kWh.",
    "indice": "E = P × t, puis divise par 1 000 pour passer en kWh."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une famille remplace 5 ampoules de 60 W par 5 lampes à DEL de 9 W, allumées 5 h par jour. Calcule l’énergie économisée en kWh par jour, puis sur 30 jours.",
    "donnees": null,
    "reponse": {"economie_jour_kWh": 1.275, "economie_30_jours_kWh": 38.25},
    "corrige": "Économie de puissance : 5 × (60 − 9) = 255 W. Par jour : 255 × 5 = 1 275 Wh = 1,275 kWh. Sur 30 jours : 1,275 × 30 = 38,25 kWh.",
    "indice": "Calcule d’abord la puissance économisée pour les 5 lampes."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Le charbon de bois est toujours une énergie renouvelable.", "La combustion du pétrole rejette du dioxyde de carbone.", "Un biodigesteur produit du gaz à partir des déjections animales.", "Une éolienne transforme l’énergie du vent en électricité."]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : il n’est renouvelable que si l’on replante autant d’arbres qu’on en coupe ; sinon il entraîne le déboisement. 2. Vrai. 3. Vrai : le biogaz. 4. Vrai.",
    "indice": "Le bois repousse-t-il toujours aussi vite qu’on le coupe ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un village du Sénégal oriental n’est pas relié au réseau électrique. Les familles cuisinent au bois et s’éclairent à la lampe à pétrole. Quelles solutions énergétiques proposerais-tu ? Donne leurs avantages pour les habitants et pour l’environnement.",
    "donnees": null,
    "reponse": null,
    "corrige": "Électricité : des panneaux solaires (kits individuels ou mini-centrale du village), car le soleil est abondant toute l’année ; ils remplacent la lampe à pétrole, coûteuse, enfumée et dangereuse. Cuisine : des foyers améliorés qui consomment moins de bois, et des biodigesteurs si le village a du bétail ; le biogaz remplace le bois. Avantages : moins de dépenses, moins de fumée dans les maisons, moins de déboisement, moins de rejets de dioxyde de carbone. On peut aussi organiser le reboisement pour que le bois reste une ressource renouvelable.",
    "indice": "Quelles ressources naturelles le village a-t-il en abondance ?"
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « L’énergie » (Seconde L), de Daouda Tine. Points de la source non repris : pourcentages d’économie d’énergie des techniques culturales sans source, uranium présenté comme formé en des millions d’années comme les fossiles, termes hors contexte (« pré-refroidisseur », « tank »). La définition de l’énergie, le calcul E = P × t et les exemples sénégalais sont ajoutés.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le calcul E = P × t en kWh est-il attendu en SVT de Seconde L, ou réservé aux sciences physiques ?",
  "Les exemples sénégalais (Taïba Ndiaye, Manantali, Sangomar) sont à dater au moment de la publication.",
  "Les techniques culturales économes en énergie (semis direct) figurent-elles dans le cours ? Je ne les ai pas détaillées."
]
```
