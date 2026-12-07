# Phénomènes énergétiques accompagnant la respiration (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 4 « Phénomènes énergétiques accompagnant la respiration » (`chapitre_id` 343, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La respiration des organes libère de l'énergie

## Objectifs

- Identifier les changements de l'organisme pendant un effort
- Comparer le sang qui entre dans un muscle et celui qui en sort, au repos et en activité
- Relier la consommation de dioxygène et de glucose à la libération d'énergie
- Écrire le bilan de la respiration cellulaire

## Introduction

Après une course, on respire plus vite, le cœur bat fort et on a chaud. Les muscles qui travaillent ont besoin d'**énergie**. D'où vient-elle ? Elle est libérée par la **respiration** qui se déroule dans les organes eux-mêmes, grâce au dioxygène et aux nutriments apportés par le sang.

## Corps

## 1. Ce qui change pendant un effort

Pendant un effort physique, on observe que :

- le **rythme respiratoire** augmente (on respire plus vite et plus profondément) ;
- le **rythme cardiaque** augmente (le cœur envoie plus de sang aux muscles) ;
- la **température** du corps s'élève et on transpire ;
- la **consommation de dioxygène** augmente.

## 2. Le sang avant et après le muscle

On compare le sang qui **entre** dans un muscle (sang artériel) et celui qui en **sort** (sang veineux) :

| Pour 100 mL de sang | Entrée du muscle | Sortie, muscle au repos | Sortie, muscle en activité |
|---|---|---|---|
| Dioxygène | 20 mL | 15 mL | 10 mL |
| Dioxyde de carbone | 49 mL | 53 mL | 58 mL |
| Glucose | 90 mg | 85 mg | 75 mg |

*(valeurs d'ordre de grandeur)*

Le muscle **prélève** du dioxygène et du glucose dans le sang et **rejette** du dioxyde de carbone. En activité, il en prélève **davantage** ; de plus, le débit de sang qui le traverse augmente fortement.

## 3. La respiration cellulaire libère l'énergie

Dans les cellules du muscle, le **glucose** (nutriment) est dégradé grâce au **dioxygène**. Cette réaction libère de l'**énergie** :

> **Glucose + dioxygène → dioxyde de carbone + eau + énergie**

Une partie de cette énergie sert au **travail** du muscle (contraction) ; une grande partie est perdue sous forme de **chaleur** : c'est pourquoi on a chaud pendant l'effort.

Tous les organes respirent ainsi (cerveau, cœur, foie…), même au repos, car ils ont tous besoin d'énergie.

*[Schéma fonctionnel : le sang apporte O₂ et glucose au muscle ; le muscle rejette CO₂, eau et chaleur, et fournit un travail]*

## 4. Le rôle des appareils

- L'**appareil digestif** fournit les nutriments (glucose).
- L'**appareil respiratoire** fournit le dioxygène et rejette le dioxyde de carbone.
- L'**appareil circulatoire** transporte ces substances entre les organes.

Pendant l'effort, ces appareils travaillent plus pour répondre aux besoins accrus des muscles.

## À retenir

```json
[
  {"notion": "Effort physique", "essentiel": "Le rythme respiratoire, le rythme cardiaque et la température augmentent"},
  {"notion": "Échanges du muscle", "essentiel": "Il prélève O₂ et glucose dans le sang, rejette CO₂ ; davantage en activité"},
  {"notion": "Respiration cellulaire", "essentiel": "Glucose + dioxygène → dioxyde de carbone + eau + énergie"},
  {"notion": "Devenir de l’énergie", "essentiel": "Travail musculaire et chaleur"},
  {"notion": "Coopération", "essentiel": "Appareils digestif, respiratoire et circulatoire approvisionnent les organes"}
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
      "Pendant un effort, le rythme cardiaque diminue.",
      "Le muscle prélève du glucose et du dioxygène dans le sang.",
      "La respiration cellulaire produit du dioxyde de carbone et de l’eau.",
      "Seuls les muscles en activité respirent."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : il augmente. 2. Vrai. 3. Vrai. 4. Faux : tous les organes respirent, même au repos.",
    "indice": "Relis « Effort physique » et « Respiration cellulaire » dans À retenir."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le nutriment le plus utilisé par le muscle est :", "choix": ["le glucose", "l’eau", "le sel"]},
      {"q": "L’énergie libérée par la respiration sert :", "choix": ["seulement à produire du travail", "au travail et se perd en partie en chaleur", "à fabriquer du dioxygène"]},
      {"q": "L’appareil qui transporte le dioxygène jusqu’aux muscles est :", "choix": ["l’appareil digestif", "l’appareil circulatoire", "l’appareil urinaire"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Le glucose. 2. Une partie fait travailler le muscle, le reste devient chaleur. 3. L’appareil circulatoire (le sang).",
    "indice": "Relis les parties 3 et 4 de la leçon."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le sang entre dans un muscle avec 20 mL de dioxygène pour 100 mL. Il en ressort avec 15 mL au repos et 10 mL en activité. Combien de mL de dioxygène le muscle prélève-t-il dans 100 mL de sang au repos ? En activité ?",
    "donnees": null,
    "reponse": {"repos_mL": 5, "activite_mL": 10},
    "corrige": "Au repos : 20 − 15 = 5 mL. En activité : 20 − 10 = 10 mL. Le muscle en activité prélève deux fois plus de dioxygène dans le même volume de sang.",
    "indice": "Fais la différence entre la quantité à l’entrée et la quantité à la sortie."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Au repos, 1 L de sang traverse un muscle chaque minute ; en activité, 10 L par minute. Le muscle prélève 50 mL de dioxygène par litre de sang au repos et 100 mL par litre en activité. Calcule sa consommation de dioxygène par minute au repos, puis en activité (en mL).",
    "donnees": null,
    "reponse": {"repos_mL_min": 50, "activite_mL_min": 1000},
    "corrige": "Au repos : 1 × 50 = 50 mL/min. En activité : 10 × 100 = 1 000 mL/min, soit 20 fois plus.",
    "indice": "Multiplie le débit de sang par la quantité prélevée par litre."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pendant un match de football, Moussa respire vite, son cœur bat fort et il transpire. Explique chacun de ces trois phénomènes à l’aide de la leçon.",
    "donnees": null,
    "reponse": null,
    "corrige": "Ses muscles travaillent et ont besoin de plus d’énergie : ils consomment plus de glucose et de dioxygène. Il respire plus vite pour faire entrer plus de dioxygène et rejeter le dioxyde de carbone produit. Son cœur bat plus fort pour envoyer plus de sang aux muscles. La respiration cellulaire libère beaucoup de chaleur : il transpire pour éliminer cette chaleur.",
    "indice": "Relie chaque phénomène aux besoins des muscles en dioxygène, en glucose, et à la chaleur produite."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 4, objectifs : paramètres de l’activité musculaire, gaz échangés, sang avant et après le muscle, énergie libérée, schéma fonctionnel) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié. Valeurs du tableau : ordres de grandeur usuels.

## Points à vérifier

```json
[
  "Valeurs du tableau (sang artériel et veineux) : celles du manuel utilisé en classe ?",
  "Le mot ATP est-il employé en 3ème ?"
]
```
