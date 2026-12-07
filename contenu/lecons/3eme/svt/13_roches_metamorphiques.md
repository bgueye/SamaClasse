# La formation des roches métamorphiques (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 13 « La formation des roches métamorphiques » (`chapitre_id` 352, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le métamorphisme : des roches transformées sans fondre

## Objectifs

- Définir le métamorphisme à partir d'une série de roches
- Reconnaître les caractères communs des roches métamorphiques
- Comparer le granite et le gneiss
- Relier le métamorphisme à la pression et à la température

## Introduction

Le marbre des sols et des escaliers était autrefois du calcaire. L'ardoise était de l'argile. Ces roches ont été **transformées** en profondeur, sous l'effet de la chaleur et de la pression, **sans fondre** : ce sont des **roches métamorphiques**.

## Corps

## 1. Une série métamorphique

On compare des roches trouvées de plus en plus profondément dans une même région :

> **argile → schiste (ardoise) → micaschiste → gneiss**

D'une roche à l'autre :

- les **cristaux** deviennent de plus en plus **gros** et visibles ;
- la roche se débite en **feuillets** (schistosité, foliation) ;
- la **composition chimique** reste à peu près la même.

Le **métamorphisme** est la transformation d'une roche **à l'état solide**, sous l'effet d'une augmentation de la **température** et de la **pression**. Les minéraux changent et se réorganisent, mais la roche ne fond pas.

## 2. Les caractères des roches métamorphiques

- Elles sont formées de **cristaux** (visibles à l'œil nu ou au microscope).
- Leurs minéraux sont souvent **aplatis** et **alignés** en lits parallèles (foliation) : la roche se casse en plaques.
- Elles ne contiennent **pas de fossiles** (détruits par la transformation) ou seulement des traces déformées.

## 3. Granite et gneiss comparés

| | Granite | Gneiss |
|---|---|---|
| Origine | roche **magmatique** (refroidissement lent d'un magma en profondeur) | roche **métamorphique** |
| Minéraux | quartz, feldspath, mica | quartz, feldspath, mica |
| Disposition des cristaux | **en désordre**, dans tous les sens | **alignés en lits** clairs et sombres |

Les deux roches ont les mêmes minéraux, mais leur **architecture** diffère : la pression a orienté les minéraux du gneiss.

## 4. Autres exemples

| Roche d'origine | Roche métamorphique |
|---|---|
| Argile | schiste, micaschiste, gneiss |
| Calcaire | **marbre** |
| Grès | **quartzite** |

## 5. Où se produit le métamorphisme ?

- En **profondeur**, lors de la formation des chaînes de montagnes (collision de plaques) : pression et température élevées.
- Au **contact d'un magma** chaud qui monte : la chaleur transforme les roches voisines.

Au Sénégal oriental, on trouve des roches anciennes, dont des roches métamorphiques, témoins d'anciennes chaînes de montagnes aujourd'hui usées par l'érosion.

## À retenir

```json
[
  {"notion": "Métamorphisme", "essentiel": "Transformation d’une roche à l’état solide sous l’effet de la température et de la pression"},
  {"notion": "Série métamorphique", "essentiel": "Argile → schiste → micaschiste → gneiss ; cristaux de plus en plus gros"},
  {"notion": "Caractères", "essentiel": "Cristaux, minéraux alignés en feuillets, pas de fossiles"},
  {"notion": "Granite et gneiss", "essentiel": "Mêmes minéraux ; en désordre dans le granite, alignés en lits dans le gneiss"},
  {"notion": "Exemples", "essentiel": "Calcaire → marbre ; grès → quartzite"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range dans l’ordre la série métamorphique, du moins transformé au plus transformé : gneiss, argile, micaschiste, schiste.",
    "donnees": null,
    "reponse": ["argile", "schiste", "micaschiste", "gneiss"],
    "corrige": "Argile → schiste → micaschiste → gneiss.",
    "indice": "Les cristaux grossissent quand la température et la pression augmentent."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque roche d’origine à la roche métamorphique qu’elle donne.",
    "donnees": {
      "gauche": ["Calcaire", "Grès", "Argile"],
      "droite": ["Quartzite", "Schiste", "Marbre"]
    },
    "reponse": {"Calcaire": "Marbre", "Grès": "Quartzite", "Argile": "Schiste"},
    "corrige": "Calcaire → marbre ; grès → quartzite ; argile → schiste.",
    "indice": "Relis le tableau « Autres exemples »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Pendant le métamorphisme, la roche fond.",
      "Le granite et le gneiss contiennent les mêmes minéraux.",
      "Dans le gneiss, les minéraux sont disposés en désordre.",
      "On trouve rarement des fossiles dans les roches métamorphiques."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : la transformation se fait à l’état solide. 2. Vrai : quartz, feldspath, mica. 3. Faux : ils sont alignés en lits ; c’est dans le granite qu’ils sont en désordre. 4. Vrai : ils sont détruits.",
    "indice": "Relis la définition et le tableau granite et gneiss."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Un géologue observe une roche à cristaux bien visibles, disposés en lits clairs et sombres, qui se débite en plaques. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Cette roche est sans doute :", "choix": ["un granite", "un gneiss", "un calcaire"]},
      {"q": "Elle s’est formée :", "choix": ["par refroidissement d’un magma", "par transformation à l’état solide", "par dépôt de sédiments"]}
    ]},
    "reponse": [1, 1],
    "corrige": "1. Cristaux alignés en lits : c’est un gneiss. 2. C’est une roche métamorphique, transformée à l’état solide.",
    "indice": "La disposition des cristaux est le critère décisif."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On trouve en surface, dans une région sans montagne, des gneiss qui se sont formés à plus de 15 km de profondeur. Propose une explication.",
    "donnees": null,
    "reponse": null,
    "corrige": "Ces gneiss se sont formés en profondeur, sous forte pression et forte température, lors de la formation d’une ancienne chaîne de montagnes. Pendant des millions d’années, l’érosion a usé les montagnes et enlevé les roches qui les recouvraient. Les gneiss se retrouvent ainsi aujourd’hui en surface.",
    "indice": "Pense à la formation des montagnes, puis au travail de l’érosion pendant très longtemps."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 13, objectifs : série métamorphique, caractères communs, cristaux, granite et gneiss, transformation architecturale) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La mention des roches métamorphiques du Sénégal oriental convient-elle ?",
  "Des photos de roches (granite, gneiss, schiste) à ajouter."
]
```
