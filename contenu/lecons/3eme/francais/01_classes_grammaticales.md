# Les classes grammaticales (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 1 « Les classes grammaticales » (`chapitre_id` 355, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les classes grammaticales : la nature des mots

## Objectifs

- Connaître les neuf classes grammaticales
- Distinguer les mots variables et les mots invariables
- Identifier la classe d’un mot dans une phrase
- Distinguer un même mot employé dans deux classes différentes

## Introduction

Chaque mot de la langue appartient à une **classe grammaticale** : c’est sa **nature**. Le dictionnaire l’indique (n., adj., v., adv.…). Connaître la nature d’un mot permet de savoir s’il s’accorde, et quel rôle il peut jouer dans la phrase.

## Corps

## 1. Les mots variables

Ils changent de forme selon le genre, le nombre, la personne ou le temps.

| Classe | Rôle | Exemples |
|---|---|---|
| **Nom** | désigne un être, une chose, une idée | Awa, baobab, courage |
| **Déterminant** | introduit le nom | le, une, mon, ce, quelques, trois |
| **Adjectif qualificatif** | précise une qualité du nom | grand, verte, sénégalais |
| **Pronom** | remplace un nom ou un groupe nominal | il, elle, le, lui, qui, celui-ci |
| **Verbe** | exprime une action ou un état | marcher, être, devenir |

## 2. Les mots invariables

Ils ne changent jamais de forme.

| Classe | Rôle | Exemples |
|---|---|---|
| **Adverbe** | modifie le sens d’un verbe, d’un adjectif, d’un autre adverbe ou d’une phrase | vite, très, souvent, hier, heureusement |
| **Préposition** | introduit un complément | à, de, pour, avec, sans, dans, par |
| **Conjonction de coordination** | relie deux mots ou groupes de même fonction | mais, ou, et, donc, or, ni, car |
| **Conjonction de subordination** | introduit une proposition subordonnée | que, quand, si, comme, lorsque, puisque |
| **Interjection** | exprime un sentiment, un cri | ah !, hélas !, oh !, chut ! |

> **Astuce :** les conjonctions de coordination se retiennent avec la phrase « Mais où est donc Ornicar ? ».

## 3. Un même mot, plusieurs classes

La classe d’un mot dépend de son **emploi** dans la phrase :

- *Le* livre est sur la table (**déterminant** : il accompagne un nom). — Je *le* lis (**pronom** : il remplace « le livre »).
- Elle parle *fort* (**adverbe**). — Un vent *fort* souffle (**adjectif**).
- *Le* *dîner* est prêt (**nom**). — Nous allons *dîner* (**verbe**).
- Je pense *que* tu as raison (**conjonction**). — Le livre *que* tu lis (**pronom relatif**).

Pour trouver la classe, on observe **ce que le mot accompagne** ou **ce qu’il remplace**.

## À retenir

```json
[
  {"notion": "Classes variables", "essentiel": "Nom, déterminant, adjectif qualificatif, pronom, verbe"},
  {"notion": "Classes invariables", "essentiel": "Adverbe, préposition, conjonction (coordination, subordination), interjection"},
  {"notion": "Conjonctions de coordination", "essentiel": "Mais, ou, et, donc, or, ni, car"},
  {"notion": "Déterminant ou pronom", "essentiel": "Le déterminant accompagne un nom ; le pronom le remplace"},
  {"notion": "Nature selon l’emploi", "essentiel": "Un même mot peut changer de classe selon la phrase"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces mots : maison, rapidement, chanter, avec, belle, hélas, nous, mais.",
    "donnees": {
      "categories": {
        "variable": "Mot variable",
        "invariable": "Mot invariable"
      }
    },
    "reponse": {
      "variable": [
        "maison",
        "chanter",
        "belle",
        "nous"
      ],
      "invariable": [
        "rapidement",
        "avec",
        "hélas",
        "mais"
      ]
    },
    "corrige": "Variables : maison (nom), chanter (verbe), belle (adjectif), nous (pronom). Invariables : rapidement (adverbe), avec (préposition), hélas (interjection), mais (conjonction).",
    "indice": "Essaie de mettre le mot au pluriel, au féminin ou à un autre temps."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mot en gras à sa classe : « Le **petit** garçon court **vers** la mer **et** il plonge **courageusement**. »",
    "donnees": {
      "gauche": [
        "petit",
        "vers",
        "et",
        "courageusement"
      ],
      "droite": [
        "Conjonction de coordination",
        "Adverbe",
        "Adjectif qualificatif",
        "Préposition"
      ]
    },
    "reponse": {
      "petit": "Adjectif qualificatif",
      "vers": "Préposition",
      "et": "Conjonction de coordination",
      "courageusement": "Adverbe"
    },
    "corrige": "Petit : adjectif qualificatif (il qualifie « garçon »). Vers : préposition (elle introduit « la mer »). Et : conjonction de coordination. Courageusement : adverbe (il modifie « plonge »).",
    "indice": "Relis les deux tableaux de la leçon."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle est la classe du mot entre guillemets ?",
    "donnees": {
      "questions": [
        {
          "q": "Je « la » vois chaque matin.",
          "choix": [
            "déterminant",
            "pronom",
            "nom"
          ]
        },
        {
          "q": "« La » route est longue.",
          "choix": [
            "déterminant",
            "pronom",
            "adverbe"
          ]
        },
        {
          "q": "Il travaille « bien ».",
          "choix": [
            "adjectif",
            "adverbe",
            "nom"
          ]
        },
        {
          "q": "Le « rire » de Fatou est contagieux.",
          "choix": [
            "verbe",
            "nom",
            "adjectif"
          ]
        }
      ]
    },
    "reponse": [
      1,
      0,
      1,
      1
    ],
    "corrige": "1. Pronom : « la » remplace un nom et accompagne le verbe. 2. Déterminant : il introduit « route ». 3. Adverbe : il modifie « travaille ». 4. Nom : il est précédé du déterminant « le ».",
    "indice": "Regarde si le mot accompagne un nom, le remplace, ou modifie un verbe."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {
      "affirmations": [
        "L’adverbe s’accorde avec le verbe qu’il modifie.",
        "« Car » est une conjonction de coordination.",
        "« Quand » est une conjonction de subordination.",
        "Un adjectif qualificatif peut se mettre au féminin et au pluriel."
      ]
    },
    "reponse": [
      false,
      true,
      true,
      true
    ],
    "corrige": "1. Faux : l’adverbe est invariable. 2. Vrai. 3. Vrai : il introduit une subordonnée (quand il pleut…). 4. Vrai : c’est un mot variable.",
    "indice": "Relis la liste des mots invariables."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Le souper fini, nous irons souper chez Moussa », le mot « souper » apparaît deux fois. Donne sa classe à chaque fois et explique comment tu l’as trouvée.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le premier « souper » est un nom : il est précédé du déterminant « le » et on pourrait le remplacer par « le repas ». Le second est un verbe à l’infinitif : il suit le verbe « irons » et on pourrait le remplacer par « manger ». La classe d’un mot dépend de son emploi dans la phrase.",
    "indice": "Observe le mot qui précède chaque « souper »."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les classes grammaticales ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le professeur compte-t-il neuf classes (deux conjonctions à part) ou huit ?",
  "Les pronoms (personnels, relatifs, démonstratifs…) sont-ils détaillés dans cette leçon ?"
]
```
