# Le cycle des roches (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 14 « Le cycle des roches » (`chapitre_id` 353, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les trois familles de roches et leur cycle

## Objectifs

- Distinguer les roches magmatiques, sédimentaires et métamorphiques
- Décrire le mode de formation de chaque famille
- Construire le schéma du cycle des roches

## Introduction

Le sable des plages, le grès des falaises, le basalte des Mamelles, le granite : ces roches n’ont pas la même origine. Pourtant, sur des millions d’années, une roche peut se transformer en une autre. C’est le **cycle des roches**.

## Corps

## 1. Les trois familles de roches

| Famille | Formation | Exemples |
|---|---|---|
| **Magmatiques** | refroidissement d’un **magma** | **plutoniques** (refroidissement lent en profondeur, gros cristaux) : granite ; **volcaniques** (refroidissement rapide en surface, petits cristaux et verre) : basalte |
| **Sédimentaires** | dépôt et tassement de **sédiments** | sable, grès, argile, calcaire, latérite |
| **Métamorphiques** | transformation à l’état solide par la **température** et la **pression** | schiste, gneiss, marbre |

## 2. La formation des roches sédimentaires

1. **Érosion** : l’eau, le vent, les écarts de température désagrègent les roches en surface.
2. **Transport** : les débris sont emportés par les cours d’eau, le vent.
3. **Dépôt** (sédimentation) : ils se déposent en couches, surtout au fond des mers et des lacs.
4. **Diagenèse** : les couches s’enfouissent, se tassent et se cimentent : les sédiments meubles deviennent une roche dure (le sable devient du grès).

## 3. Le cycle

Les roches passent d’une famille à l’autre :

- les roches en surface sont **érodées** → sédiments → **roches sédimentaires** ;
- enfouies en profondeur, elles subissent le **métamorphisme** → **roches métamorphiques** ;
- à très haute température, elles **fondent** → **magma** ;
- le magma refroidit → **roches magmatiques** (en profondeur ou en surface) ;
- les mouvements de l’écorce terrestre (formation de montagnes) ramènent les roches en **surface**, où l’érosion recommence.

Ce cycle est très **lent** : il dure des dizaines ou des centaines de millions d’années. Il est entretenu par l’**énergie du Soleil** (érosion par l’eau et le vent) et par la **chaleur interne** de la Terre (magma, métamorphisme, mouvements des plaques).

*[Schéma : le cycle des roches, avec les trois familles reliées par érosion, sédimentation, métamorphisme, fusion, refroidissement et soulèvement]*

## À retenir

```json
[
  {"notion": "Magmatiques", "essentiel": "Refroidissement d’un magma : granite (en profondeur), basalte (en surface)"},
  {"notion": "Sédimentaires", "essentiel": "Érosion, transport, dépôt, diagenèse : grès, calcaire, argile"},
  {"notion": "Métamorphiques", "essentiel": "Transformation à l’état solide par température et pression : schiste, gneiss, marbre"},
  {"notion": "Cycle des roches", "essentiel": "Une roche peut devenir une autre : érosion, enfouissement, métamorphisme, fusion, refroidissement"},
  {"notion": "Moteurs", "essentiel": "Énergie solaire (érosion) et chaleur interne de la Terre"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces roches dans leur famille : granite, grès, gneiss, basalte, calcaire, marbre.",
    "donnees": {"categories": {"magmatique": "Magmatique", "sedimentaire": "Sédimentaire", "metamorphique": "Métamorphique"}},
    "reponse": {"magmatique": ["granite", "basalte"], "sedimentaire": ["grès", "calcaire"], "metamorphique": ["gneiss", "marbre"]},
    "corrige": "Magmatiques : granite, basalte. Sédimentaires : grès, calcaire. Métamorphiques : gneiss, marbre.",
    "indice": "Relis le tableau des trois familles."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range dans l’ordre les étapes de la formation d’une roche sédimentaire : dépôt, diagenèse, érosion, transport.",
    "donnees": null,
    "reponse": ["érosion", "transport", "dépôt", "diagenèse"],
    "corrige": "Érosion → transport → dépôt → diagenèse.",
    "indice": "Il faut d’abord arracher les débris avant de les déplacer."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque transformation au phénomène qui la provoque.",
    "donnees": {
      "gauche": ["Granite → sable", "Sable → grès", "Grès → quartzite", "Roche → magma"],
      "droite": ["Fusion", "Métamorphisme", "Érosion", "Diagenèse"]
    },
    "reponse": {"Granite → sable": "Érosion", "Sable → grès": "Diagenèse", "Grès → quartzite": "Métamorphisme", "Roche → magma": "Fusion"},
    "corrige": "Granite → sable : érosion. Sable → grès : diagenèse. Grès → quartzite : métamorphisme. Roche → magma : fusion.",
    "indice": "Suis le cycle : surface, enfouissement, profondeur, fusion."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le basalte a de petits cristaux parce que le magma a refroidi :", "choix": ["lentement en profondeur", "rapidement en surface", "dans l’eau des rivières"]},
      {"q": "Le granite a de gros cristaux parce qu’il a refroidi :", "choix": ["lentement en profondeur", "rapidement en surface", "au contact de l’air"]}
    ]},
    "reponse": [1, 0],
    "corrige": "1. Refroidissement rapide en surface : les cristaux n’ont pas le temps de grossir. 2. Refroidissement lent en profondeur : les cristaux grossissent.",
    "indice": "Plus le refroidissement est lent, plus les cristaux ont le temps de grandir."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique comment un grain de sable de la plage de Yoff pourrait, en des millions d’années, faire partie d’un granite.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le sable se dépose en couches et, enfoui, se transforme en grès par diagenèse. Entraîné en profondeur (par exemple lors de la formation d’une chaîne de montagnes), le grès subit le métamorphisme et devient quartzite ou gneiss. À très haute température, la roche fond et donne un magma. Ce magma, en refroidissant lentement en profondeur, forme un granite.",
    "indice": "Suis les étapes du cycle : sédimentaire, métamorphique, fusion, magmatique."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 14, objectif : schéma du cycle des roches à partir des modes de formation) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La latérite est-elle classée parmi les roches sédimentaires en classe ?",
  "Un schéma à dessiner (cycle des roches)."
]
```
