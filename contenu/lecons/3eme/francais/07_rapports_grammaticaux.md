# Les rapports grammaticaux (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 7 « Les rapports grammaticaux » (`chapitre_id` 361, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Juxtaposition, coordination et subordination

## Objectifs

- Distinguer phrase simple et phrase complexe
- Reconnaître les propositions indépendantes, principales et subordonnées
- Identifier les trois rapports entre propositions : juxtaposition, coordination, subordination
- Découper une phrase complexe en propositions

## Introduction

Une phrase peut contenir un seul verbe conjugué ou plusieurs. Quand elle en contient plusieurs, elle est formée de plusieurs **propositions**, reliées entre elles de différentes manières. Ces liens sont les **rapports grammaticaux**.

## Corps

## 1. Phrase simple et phrase complexe

- Une **phrase simple** contient **un seul verbe conjugué** : *Le soleil se lève sur Dakar.*
- Une **phrase complexe** contient **plusieurs verbes conjugués**, donc plusieurs **propositions** : *Le soleil se lève / et les pêcheurs partent en mer.*

> **Méthode :** pour compter les propositions, on compte les verbes conjugués (les infinitifs et les participes seuls ne comptent pas, sauf dans les subordonnées infinitive et participiale).

## 2. Les trois rapports

**La juxtaposition** : les propositions sont placées côte à côte, séparées par une **virgule**, un **point-virgule** ou **deux points**, sans mot de liaison.

- *Je suis venu, j’ai vu, j’ai vaincu.*
- *Il est fatigué : il a travaillé toute la nuit.*

**La coordination** : les propositions sont reliées par une **conjonction de coordination** (mais, ou, et, donc, or, ni, car) ou un adverbe de liaison.

- *Il est fatigué, car il a travaillé toute la nuit.*

Les propositions juxtaposées ou coordonnées sont des **indépendantes** : chacune a un sens complet.

**La subordination** : une proposition **subordonnée** dépend d’une proposition **principale**. Elle est introduite par un **mot subordonnant** : conjonction de subordination (*que, quand, parce que…*), pronom relatif (*qui, que, dont, où, lequel…*) ou mot interrogatif (*si, pourquoi, comment…*).

- *Il est fatigué / parce qu’il a travaillé toute la nuit.* (principale / subordonnée)

## 3. Les principales sortes de subordonnées

| Subordonnée | Introduite par | Exemple |
|---|---|---|
| **Relative** | un pronom relatif | Le livre *que tu m’as prêté* est passionnant. |
| **Complétive** | que, ou un mot interrogatif | Je crois *que tu as raison*. Je me demande *s’il viendra*. |
| **Circonstancielle** | une conjonction de subordination | Nous partirons *quand il fera jour*. |

## 4. Le sens est le même, le rapport change

Un même rapport logique peut s’exprimer par les trois constructions :

- juxtaposition : *Il pleut, nous restons.*
- coordination : *Il pleut, donc nous restons.*
- subordination : *Comme il pleut, nous restons.*

La subordination rend le lien le plus **explicite** ; la juxtaposition laisse le lecteur le deviner.

## À retenir

```json
[
  {"notion": "Proposition", "essentiel": "Groupe organisé autour d’un verbe conjugué ; autant de verbes conjugués que de propositions"},
  {"notion": "Juxtaposition", "essentiel": "Propositions côte à côte, séparées par une ponctuation, sans mot de liaison"},
  {"notion": "Coordination", "essentiel": "Propositions reliées par une conjonction de coordination"},
  {"notion": "Subordination", "essentiel": "Une subordonnée, introduite par un mot subordonnant, dépend d’une principale"},
  {"notion": "Subordonnées", "essentiel": "Relative, complétive, circonstancielle"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quel rapport unit les propositions ?",
    "donnees": {"questions": [
      {"q": "Le vent souffle, les arbres plient.", "choix": ["juxtaposition", "coordination", "subordination"]},
      {"q": "Le vent souffle et les arbres plient.", "choix": ["juxtaposition", "coordination", "subordination"]},
      {"q": "Les arbres plient quand le vent souffle.", "choix": ["juxtaposition", "coordination", "subordination"]},
      {"q": "Je pense que le vent va tomber.", "choix": ["juxtaposition", "coordination", "subordination"]}
    ]},
    "reponse": [0, 1, 2, 2],
    "corrige": "1. Juxtaposition (virgule). 2. Coordination (et). 3. Subordination (quand). 4. Subordination (que, complétive).",
    "indice": "Regarde ce qui relie les propositions : une virgule, une conjonction de coordination ou un subordonnant."
  },
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Combien de propositions compte chaque phrase ? A : « Le maître entre dans la classe. » B : « Le maître entre, les élèves se lèvent et le silence s’installe. » C : « Quand le maître entre, les élèves qui bavardaient se taisent. »",
    "donnees": null,
    "reponse": {"A": 1, "B": 3, "C": 3},
    "corrige": "A : 1 verbe conjugué (entre). B : 3 (entre, se lèvent, s’installe). C : 3 (entre, bavardaient, se taisent).",
    "indice": "Compte les verbes conjugués."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase à la sorte de la subordonnée placée entre guillemets.",
    "donnees": {
      "gauche": ["J’ai retrouvé la clé « que j’avais perdue ».", "Il a dit « qu’il viendrait ».", "Nous dînerons « dès que papa rentrera ».", "Dis-moi « où tu habites »."],
      "droite": ["Complétive interrogative indirecte", "Circonstancielle de temps", "Relative", "Complétive introduite par que"]
    },
    "reponse": {"J’ai retrouvé la clé « que j’avais perdue ».": "Relative", "Il a dit « qu’il viendrait ».": "Complétive introduite par que", "Nous dînerons « dès que papa rentrera ».": "Circonstancielle de temps", "Dis-moi « où tu habites ».": "Complétive interrogative indirecte"},
    "corrige": "Que j’avais perdue : relative (antécédent « la clé »). Qu’il viendrait : complétive COD de « a dit ». Dès que papa rentrera : circonstancielle de temps. Où tu habites : interrogative indirecte.",
    "indice": "Une relative complète un nom ; une complétive complète un verbe ; une circonstancielle exprime une circonstance."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une proposition indépendante a un sens complet.",
      "Une subordonnée peut exister seule comme phrase.",
      "Dans « Il rit, car il est content », les propositions sont coordonnées.",
      "Un pronom relatif introduit une subordonnée."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : elle dépend d’une principale. 3. Vrai : « car » est une conjonction de coordination. 4. Vrai : la subordonnée relative.",
    "indice": "Relis la partie 2."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Exprime l’idée « Les pluies ont été abondantes ; la récolte sera bonne » de trois façons : par juxtaposition, par coordination et par subordination. Laquelle rend le lien le plus clair ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Juxtaposition : « Les pluies ont été abondantes, la récolte sera bonne. » Coordination : « Les pluies ont été abondantes, donc la récolte sera bonne. » Subordination : « Comme les pluies ont été abondantes, la récolte sera bonne. » (ou « La récolte sera bonne parce que les pluies ont été abondantes. ») La subordination et la coordination expriment clairement le rapport de cause à conséquence ; la juxtaposition le laisse deviner.",
    "indice": "Utilise une virgule, puis « donc », puis « comme » ou « parce que »."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les rapports grammaticaux ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le chapitre « rapports grammaticaux » désigne-t-il bien les rapports entre propositions (juxtaposition, coordination, subordination) ?"
]
```
