# La fermentation, un autre moyen de se procurer de l’énergie (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 5 « La fermentation, un autre moyen de se procurer de l’énergie » (`chapitre_id` 344, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La fermentation : de l’énergie sans dioxygène

## Objectifs

- Décrire la fermentation du glucose par la levure
- Donner les caractéristiques de la fermentation
- Comparer la respiration et la fermentation
- Citer des utilisations de la fermentation dans la vie courante

## Introduction

La pâte à pain gonfle, le jus de palme devient du vin de palme, le lait se transforme en lait caillé. Dans tous ces cas, des êtres vivants microscopiques (levures, bactéries) transforment les sucres, souvent en l’absence de dioxygène : c’est la **fermentation**.

## Corps

## 1. L’expérience de la levure de bière

On place de la **levure de bière** dans de l’eau sucrée (glucose), dans un flacon **fermé**, sans air, vers 30 °C.

Après quelque temps, on observe :

- un **dégagement gazeux** : le gaz **trouble l’eau de chaux**, c’est du **dioxyde de carbone** ;
- une **odeur d’alcool** : il s’est formé de l’**éthanol** ;
- la quantité de **glucose diminue** ;
- la température s’élève **légèrement**.

## 2. Les caractéristiques de la fermentation

La **fermentation alcoolique** se déroule **sans dioxygène** :

> **Glucose → éthanol (alcool) + dioxyde de carbone + un peu d’énergie**

- La dégradation du glucose est **incomplète** : l’éthanol contient encore beaucoup d’énergie (il brûle).
- Elle libère **peu d’énergie** : la levure se multiplie lentement.

*Remarque :* si on fournit du dioxygène à la levure, elle **respire** : elle se multiplie beaucoup plus vite et produit peu d’alcool.

**Autre fermentation :** la **fermentation lactique**, réalisée par des bactéries, transforme le sucre du lait en **acide lactique** (lait caillé, yaourt). Nos **muscles**, lors d’un effort intense où le dioxygène manque, produisent aussi de l’acide lactique.

## 3. Respiration et fermentation comparées

| | Respiration | Fermentation |
|---|---|---|
| Dioxygène | **nécessaire** | **pas nécessaire** |
| Dégradation du glucose | **complète** | **incomplète** |
| Produits | dioxyde de carbone + eau | éthanol (ou acide lactique) + dioxyde de carbone |
| Énergie libérée | **beaucoup** | **peu** (environ vingt fois moins) |

## 4. La fermentation dans la vie courante

- **Boulangerie** : le dioxyde de carbone produit par la levure fait **lever** la pâte.
- **Boissons** : vin de palme, bière.
- **Produits laitiers** : lait caillé, yaourt, fromage (fermentation lactique).
- **Biogaz** : la fermentation des déchets produit un gaz combustible.

## À retenir

```json
[
  {"notion": "Fermentation alcoolique", "essentiel": "Glucose → éthanol + dioxyde de carbone + peu d’énergie, sans dioxygène"},
  {"notion": "Dégradation incomplète", "essentiel": "L’éthanol contient encore de l’énergie"},
  {"notion": "Fermentation lactique", "essentiel": "Sucre → acide lactique (lait caillé, yaourt, muscle sans assez de dioxygène)"},
  {"notion": "Comparaison", "essentiel": "Respiration : O₂, dégradation complète, beaucoup d’énergie ; fermentation : sans O₂, incomplète, peu d’énergie"},
  {"notion": "Utilisations", "essentiel": "Pain, vin de palme, lait caillé, biogaz"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces caractéristiques : besoin de dioxygène, produit de l’éthanol, dégradation complète du glucose, libère peu d’énergie, produit de l’eau, dégradation incomplète du glucose.",
    "donnees": {"categories": {"respiration": "Respiration", "fermentation": "Fermentation"}},
    "reponse": {"respiration": ["besoin de dioxygène", "dégradation complète du glucose", "produit de l’eau"], "fermentation": ["produit de l’éthanol", "libère peu d’énergie", "dégradation incomplète du glucose"]},
    "corrige": "Respiration : dioxygène, dégradation complète, eau. Fermentation : éthanol, peu d’énergie, dégradation incomplète.",
    "indice": "Relis le tableau de comparaison."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La fermentation alcoolique a lieu sans dioxygène.",
      "Le gaz produit par la levure trouble l’eau de chaux.",
      "La fermentation libère plus d’énergie que la respiration.",
      "Le lait caillé est obtenu par une fermentation lactique."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai. 2. Vrai : c’est du dioxyde de carbone. 3. Faux : elle en libère beaucoup moins. 4. Vrai.",
    "indice": "Relis « Fermentation alcoolique » et « Comparaison »."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "On met de la levure dans de l’eau sucrée, en flacon fermé. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Au bout de quelques heures, le glucose :", "choix": ["augmente", "diminue", "ne change pas"]},
      {"q": "L’odeur qui se dégage est celle :", "choix": ["de l’alcool", "du vinaigre", "du chlore"]},
      {"q": "Si on fait barboter de l’air dans le flacon, la levure :", "choix": ["meurt", "respire et se multiplie plus vite", "produit plus d’alcool"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. La levure consomme le glucose. 2. Il se forme de l’éthanol. 3. Avec du dioxygène, la levure respire : plus d’énergie, multiplication plus rapide, moins d’alcool.",
    "indice": "Relis l’expérience et la remarque de la partie 2."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "La respiration d’une mole de glucose libère environ 2 840 kJ. La fermentation alcoolique de la même quantité en libère environ 20 fois moins. Calcule l’énergie libérée par la fermentation (en kJ).",
    "donnees": null,
    "reponse": {"energie_kJ": 142},
    "corrige": "2 840 ÷ 20 = 142 kJ. La fermentation libère beaucoup moins d’énergie, car l’éthanol formé en contient encore.",
    "indice": "Divise l’énergie de la respiration par 20."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "La boulangère laisse reposer sa pâte avec de la levure dans un endroit tiède. Explique pourquoi la pâte gonfle. Que devient l’alcool formé à la cuisson ?",
    "donnees": null,
    "reponse": null,
    "corrige": "La levure fait fermenter les sucres de la farine : elle produit du dioxyde de carbone, qui forme des bulles dans la pâte et la fait gonfler. La chaleur douce favorise l’activité de la levure. À la cuisson, la chaleur fait évaporer l’alcool (et tue la levure) : le pain ne contient presque plus d’alcool.",
    "indice": "Quel gaz produit la fermentation ? Que lui arrive-t-il dans une pâte élastique ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 5, objectifs : fermentation du glucose par la levure de bière, comparaison avec la respiration) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Valeurs énergétiques retenues en classe (2 840 kJ ; fermentation environ 20 fois moins) ?",
  "La fermentation lactique est-elle au programme de 3ème ?"
]
```
