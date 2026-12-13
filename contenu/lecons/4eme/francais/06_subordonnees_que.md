# Les subordonnées introduites par « que » (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 6 « Les subordonnées introduites par « que » » (`chapitre_id` 45, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

Les subordonnées introduites par « que »

## Objectifs

- Distinguer « que » pronom relatif et « que » conjonction
- Reconnaître une subordonnée relative et une subordonnée complétive
- Donner la fonction de « que » relatif et de la complétive
- Choisir le mode du verbe dans la complétive

## Introduction

« Le livre **que** tu lis » et « Je sais **que** tu lis » : le même petit mot introduit deux subordonnées très différentes. Dans la première, « que » reprend le nom « livre » ; dans la seconde, il ne reprend rien, il relie seulement « tu lis » au verbe « sais ». Savoir les distinguer évite bien des erreurs d’analyse.

## Corps

## 1. « Que » pronom relatif : la subordonnée relative

- « Que » **reprend un nom** placé juste avant : l’**antécédent**.
- Dans la relative, il est le plus souvent **COD** du verbe de la subordonnée.
- La relative **complète l’antécédent** : elle est **complément de l’antécédent**.

*Nous mangeons les légumes **que nous cultivons**.* → « que » reprend « légumes » ; il est COD de « cultivons » (nous cultivons les légumes).

> Test : on peut remplacer « que » par l’antécédent dans une phrase simple : *nous cultivons **les légumes***. Si c’est possible, « que » est un pronom relatif.

## 2. « Que » conjonction : la subordonnée complétive

- « Que » **ne reprend aucun nom** ; il sert seulement à relier la subordonnée au verbe.
- La complétive est le plus souvent **COD du verbe** de la principale : *Nous estimons **que l’examen est proche**.* (nous estimons quoi ?)
- Elle peut aussi être **sujet** (*Qu’il soit absent m’inquiète*), **attribut** (*Mon souhait est que tu réussisses*) ou **complément d’un nom ou d’un adjectif** (*l’idée que tu partes ; je suis content que tu viennes*).

> Test : on peut remplacer la complétive par « cela » : *Nous estimons **cela**.*

## 3. Le mode dans la complétive

| Le verbe de la principale exprime… | Mode | Exemple |
|---|---|---|
| une déclaration, une certitude, une opinion | indicatif | *Je sais qu’il **viendra**. Je pense qu’il **a raison**.* |
| une volonté, un souhait, un ordre | subjonctif | *Je veux qu’il **vienne**.* |
| un sentiment (joie, peur, regret) | subjonctif | *Je crains qu’il **soit** en retard.* |
| un doute, une possibilité | subjonctif | *Je doute qu’il **puisse** venir.* |

> Après « penser, croire » à la forme **négative** ou **interrogative**, on emploie souvent le subjonctif : *Je ne pense pas qu’il **ait** raison.*

## 4. Un « que » circonstanciel

Dans la langue soignée, « que » peut remplacer une conjonction déjà employée, ou exprimer le but après un impératif :

- *Quand il pleut et **qu’**il fait froid, nous restons dedans.* (« que » = quand)
- *Approche, **que** je te voie mieux.* (« que » = pour que)

## À retenir

```json
[
  {"notion": "Que relatif", "essentiel": "Reprend un antécédent ; il est COD dans la relative, qui complète ce nom"},
  {"notion": "Que conjonction", "essentiel": "Ne reprend rien ; il introduit une complétive, le plus souvent COD du verbe"},
  {"notion": "Tests", "essentiel": "Relatif : remplacer « que » par l’antécédent ; complétive : remplacer la subordonnée par « cela »"},
  {"notion": "Mode de la complétive", "essentiel": "Indicatif après une déclaration ou une certitude ; subjonctif après une volonté, un sentiment ou un doute"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "« Que » est-il un pronom relatif ou une conjonction ?",
    "donnees": {"questions": [
      {"q": "La chanson que tu fredonnes me plaît.", "choix": ["pronom relatif", "conjonction"]},
      {"q": "Le directeur annonce que l’école fermera tôt.", "choix": ["pronom relatif", "conjonction"]},
      {"q": "Je souhaite que tu réussisses.", "choix": ["pronom relatif", "conjonction"]},
      {"q": "Les mangues que ma tante a cueillies sont mûres.", "choix": ["pronom relatif", "conjonction"]}
    ]},
    "reponse": [0, 1, 1, 0],
    "corrige": "1. Relatif (antécédent « chanson »). 2. Conjonction (complétive COD de « annonce »). 3. Conjonction (complétive COD de « souhaite »). 4. Relatif (antécédent « mangues »).",
    "indice": "Y a-t-il un nom juste avant « que », que le mot reprend ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte du verbe dans la complétive.",
    "donnees": {"questions": [
      {"q": "Je suis sûr qu’il (dire) la vérité.", "choix": ["dit", "dise"]},
      {"q": "Ma mère veut que je (faire) mes devoirs.", "choix": ["fais", "fasse"]},
      {"q": "Nous regrettons que tu (partir) si tôt.", "choix": ["pars", "partes"]},
      {"q": "Il affirme que la route (être) coupée.", "choix": ["est", "soit"]}
    ]},
    "reponse": [0, 1, 1, 0],
    "corrige": "1. dit : certitude, indicatif. 2. fasse : volonté, subjonctif. 3. partes : sentiment (regret), subjonctif. 4. est : déclaration, indicatif.",
    "indice": "Demande-toi si le verbe principal exprime un fait affirmé ou une volonté, un sentiment, un doute."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Le pagne que je porte », la relative est COD du verbe « porte ».",
      "Dans « Je crois qu’il pleuvra », on peut remplacer la subordonnée par « cela ».",
      "Dans « Le pagne que je porte », « que » est COD du verbe « porte ».",
      "On écrit « Je ne pense pas qu’il ait raison »."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : la relative est complément de l’antécédent « pagne » ; c’est « que » qui est COD de « porte ». 2. Vrai : « Je crois cela » ; c’est une complétive. 3. Vrai. 4. Vrai : après « penser » à la forme négative, on emploie le subjonctif.",
    "indice": "Distingue la fonction du mot « que » et la fonction de toute la subordonnée."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase à la fonction de sa subordonnée complétive.",
    "donnees": {
      "gauche": ["Je pense que tu as raison.", "Qu’il soit malade m’étonne.", "Mon espoir est que tu guérisses.", "Je suis heureux que tu sois là."],
      "droite": ["attribut du sujet", "COD du verbe", "complément de l’adjectif", "sujet du verbe"]
    },
    "reponse": {
      "Je pense que tu as raison.": "COD du verbe",
      "Qu’il soit malade m’étonne.": "sujet du verbe",
      "Mon espoir est que tu guérisses.": "attribut du sujet",
      "Je suis heureux que tu sois là.": "complément de l’adjectif"
    },
    "corrige": "1. COD de « pense ». 2. Sujet de « étonne » (qu’est-ce qui m’étonne ?). 3. Attribut de « espoir », après le verbe « être ». 4. Complément de l’adjectif « heureux ».",
    "indice": "Pose les questions habituelles : qui est-ce qui ? (sujet), quoi ? (COD), après « être » (attribut)."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Écris deux phrases sur ton quartier ou ton village : la première avec une subordonnée relative introduite par « que », la seconde avec une complétive introduite par « que ». Pour chacune, explique comment tu sais de quelle subordonnée il s’agit.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple de relative : « Le baobab que les anciens ont planté ombrage la place. » « Que » reprend l’antécédent « baobab » et il est COD de « ont planté » (les anciens ont planté le baobab). Exemple de complétive : « Les habitants espèrent que la route sera goudronnée. » « Que » ne reprend aucun nom ; la subordonnée peut être remplacée par « cela » : elle est COD de « espèrent ».",
    "indice": "Utilise les deux tests de la leçon : remplacer « que » par l’antécédent, ou remplacer la subordonnée par « cela »."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Les subordonnées introduites par que ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. Nomad dit que le « que » relatif est « toujours complément de l’antécédent » ; la leçon distingue la fonction de « que » (COD dans la relative) de celle de la relative (complément de l’antécédent).

## Points à vérifier

```json
[
  "Le « que » circonstanciel (« Approche, que je te voie ») est-il au programme de 4ème ?",
  "Les fonctions de la complétive autres que COD (sujet, attribut, complément de l’adjectif) sont-elles enseignées à ce niveau ?"
]
```
