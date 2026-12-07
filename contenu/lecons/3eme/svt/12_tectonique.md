# La tectonique des plaques (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 12 « La tectonique des plaques » (`chapitre_id` 351, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Volcans, séismes et plaques lithosphériques

## Objectifs

- Distinguer les zones actives et les zones stables du globe
- Relier la répartition des volcans et des séismes aux limites des plaques
- Nommer les principales plaques lithosphériques
- Décrire les mouvements des plaques et leurs conséquences

## Introduction

Les volcans et les tremblements de terre ne se produisent pas n’importe où. Le Sénégal en est presque épargné, alors que le Japon ou l’Indonésie en subissent souvent. Pourquoi ? Parce que la surface de la Terre est découpée en grandes **plaques** qui bougent lentement.

## Corps

## 1. Zones actives et zones stables

Sur une carte du monde, on constate que les **volcans** et les **séismes** se concentrent sur des **bandes étroites** : autour de l’océan Pacifique (la « ceinture de feu »), au milieu des océans, de la Méditerranée à l’Himalaya.

- Ces bandes sont les **zones actives** (instables).
- Le reste du globe forme des **zones stables**, où volcans et séismes sont rares.

En superposant la carte des volcans et celle des séismes, on voit que ces zones **coïncident**.

## 2. Les plaques lithosphériques

La couche superficielle et rigide de la Terre, la **lithosphère** (environ 100 km d’épaisseur), est découpée en **plaques**. Les zones actives correspondent aux **limites** entre les plaques.

On compte une douzaine de grandes plaques, dont : **africaine**, **eurasienne**, **nord-américaine**, **sud-américaine**, **pacifique**, **indo-australienne**, **antarctique**, ainsi que des plaques plus petites (Nazca, arabique, Caraïbes, Cocos, Philippines).

Le **Sénégal** est situé **au milieu de la plaque africaine**, loin de ses limites : c’est une zone stable. Les collines des Mamelles, à Dakar, sont d’anciens volcans éteints depuis très longtemps.

*[Carte : principales plaques lithosphériques et sens de leurs mouvements]*

## 3. Les mouvements des plaques

Les plaques se déplacent de quelques **centimètres par an**. À leurs limites, trois types de mouvements :

| Mouvement | Ce qui se passe | Exemple |
|---|---|---|
| **Divergence** (écartement) | du magma monte et forme une nouvelle lithosphère ; volcanisme au niveau des **dorsales** océaniques | dorsale médio-atlantique, Islande, rift est-africain |
| **Convergence** (rapprochement) | une plaque océanique plonge sous une autre (**subduction**, fosse, volcans explosifs, séismes) ; ou deux continents se heurtent (**collision**, chaîne de montagnes) | Andes, Japon ; Himalaya |
| **Coulissement** | les plaques glissent l’une contre l’autre ; séismes | faille de San Andreas (Californie) |

## 4. Une idée ancienne : la dérive des continents

En 1912, **Alfred Wegener** remarque que les côtes de l’Afrique et de l’Amérique du Sud s’emboîtent comme un puzzle, et qu’on trouve les mêmes fossiles et les mêmes roches des deux côtés de l’Atlantique. Il propose que les continents étaient autrefois réunis en un seul (la **Pangée**) et se sont éloignés. Sa théorie, d’abord rejetée, a été confirmée et complétée dans les années 1960 : c’est la **tectonique des plaques**.

## À retenir

```json
[
  {"notion": "Zones actives", "essentiel": "Bandes étroites où se concentrent volcans et séismes ; elles coïncident"},
  {"notion": "Plaques", "essentiel": "La lithosphère est découpée en une douzaine de grandes plaques ; le Sénégal est sur la plaque africaine"},
  {"notion": "Divergence", "essentiel": "Écartement au niveau des dorsales ; formation de nouvelle lithosphère"},
  {"notion": "Convergence", "essentiel": "Subduction (fosses, volcans) ou collision (montagnes, Himalaya)"},
  {"notion": "Wegener", "essentiel": "Dérive des continents (1912), confirmée par la tectonique des plaques"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mouvement de plaques à un exemple.",
    "donnees": {
      "gauche": ["Divergence", "Subduction", "Collision", "Coulissement"],
      "droite": ["Faille de San Andreas", "Dorsale médio-atlantique", "Himalaya", "Cordillère des Andes"]
    },
    "reponse": {"Divergence": "Dorsale médio-atlantique", "Subduction": "Cordillère des Andes", "Collision": "Himalaya", "Coulissement": "Faille de San Andreas"},
    "corrige": "Divergence : dorsale médio-atlantique. Subduction : Andes. Collision : Himalaya. Coulissement : San Andreas.",
    "indice": "Relis le tableau des mouvements."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Les volcans et les séismes sont répartis au hasard sur le globe.",
      "Les zones actives correspondent aux limites des plaques.",
      "Le Sénégal se trouve à la limite de deux plaques.",
      "Les plaques se déplacent de quelques centimètres par an."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : ils se concentrent sur des bandes étroites. 2. Vrai. 3. Faux : il est au milieu de la plaque africaine, en zone stable. 4. Vrai.",
    "indice": "Relis les parties 1 et 2."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "L’Afrique et l’Amérique du Sud s’écartent d’environ 2 cm par an. De combien de kilomètres se seront-elles écartées en 1 million d’années ?",
    "donnees": null,
    "reponse": {"distance_km": 20},
    "corrige": "2 cm × 1 000 000 = 2 000 000 cm = 20 000 m = 20 km.",
    "indice": "Calcule en centimètres, puis convertis : 100 000 cm = 1 km."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Au niveau d’une dorsale, les plaques :", "choix": ["s’écartent", "se rapprochent", "coulissent"]},
      {"q": "Une plaque océanique qui plonge sous une autre plaque, c’est :", "choix": ["une collision", "une subduction", "une divergence"]},
      {"q": "L’Himalaya s’est formé par :", "choix": ["la collision de deux continents", "un volcan", "une dorsale"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Divergence. 2. Subduction. 3. Collision entre l’Inde et l’Asie.",
    "indice": "Relis le tableau des mouvements."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Quels indices ont permis à Wegener de penser que l’Afrique et l’Amérique du Sud étaient autrefois réunies ? Pourquoi sa théorie a-t-elle d’abord été rejetée, selon toi ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Indices : les côtes des deux continents s’emboîtent ; on retrouve les mêmes fossiles et les mêmes roches des deux côtés de l’Atlantique. Sa théorie a été rejetée parce qu’il ne pouvait pas expliquer comment des continents entiers pouvaient se déplacer. La découverte des dorsales et de la tectonique des plaques, dans les années 1960, a fourni cette explication.",
    "indice": "Pense à la forme des côtes, aux fossiles, et à ce qui manquait dans son explication."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 12, objectifs : cartes des volcans et des séismes, zones stables et actives, plaques, noms des plaques, mouvements) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Nombre de plaques retenu en classe (6, 7 ou 12) ?",
  "La mention des Mamelles comme anciens volcans convient-elle ?",
  "Une carte à fournir (plaques lithosphériques)."
]
```
