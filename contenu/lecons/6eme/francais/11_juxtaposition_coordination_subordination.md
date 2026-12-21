# La juxtaposition, la coordination et la subordination (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 11 « La juxtaposition, la coordination et la subordination » (`chapitre_id` 890)
- Statut prévu : `a_verifier`

## Titre

La juxtaposition, la coordination et la subordination

## Objectifs

- Distinguer phrase simple et phrase complexe
- Compter les propositions d’une phrase
- Reconnaître des propositions juxtaposées, coordonnées ou subordonnées
- Employer les conjonctions de coordination selon leur sens

## Introduction

« Il chante. » Cette phrase n’a qu’un verbe conjugué. « Il chante et il danse. » Celle-ci en a deux. Une phrase peut contenir **plusieurs propositions**. Il y a trois façons de les relier : les placer côte à côte, les coordonner, ou faire dépendre l’une de l’autre.

## Corps

## 1. Proposition, phrase simple et phrase complexe

Une **proposition** est un groupe de mots organisé autour d’un **verbe conjugué**.

- La **phrase simple** a **un seul** verbe conjugué, donc une seule proposition : *Les ouvriers se reposent.*
- La **phrase complexe** a **plusieurs** verbes conjugués : autant de verbes conjugués, autant de propositions. *Les ouvriers ont arrêté le travail : ils se reposent.* (2 propositions)

## 2. La juxtaposition

Deux propositions sont **juxtaposées** quand elles sont placées côte à côte et séparées par un **signe de ponctuation** : une virgule, un point-virgule ou deux-points.

- *Les ouvriers ont arrêté le travail **:** ils se reposent.*
- *Le soleil se couche**,** les oiseaux regagnent leurs nids.*

## 3. La coordination

Deux propositions sont **coordonnées** quand elles sont reliées par une **conjonction de coordination** : **mais, ou, et, donc, or, ni, car** (« Mais où est donc Ornicar ? »).

| Conjonction | Sens | Exemple |
| --- | --- | --- |
| et | addition | Il chante **et** il danse. |
| ou | choix | Il partira **ou** il restera avec nous. |
| ni | addition dans une phrase négative | Il **ne** chante **ni ne** danse. |
| mais | opposition | Elle a essayé **mais** elle n’a pas réussi. |
| donc | conséquence | Elle a faim, **donc** elle mange. |
| car | cause, explication | Elle mange **car** elle a faim. |
| or | ajout d’un argument | Il voulait sortir ; **or** il pleuvait. |

Un adverbe comme **puis**, **ensuite**, **alors** peut aussi relier deux propositions : *Il se lève, **puis** il se lave.*

## 4. La subordination

Une proposition **subordonnée** **dépend** d’une **proposition principale** : elle ne peut pas exister seule. Elle est introduite par un **mot subordonnant** :

| Mot subordonnant | Exemple |
| --- | --- |
| un pronom relatif (qui, que, dont, où) | L’arbre **que** j’ai coupé ne donnait pas de fruits. |
| une conjonction de subordination (quand, parce que, si, que, lorsque…) | **Quand** je travaille, je me concentre. |
| un mot interrogatif (si, combien, pourquoi…) | Je demande **combien** coûte un sac d’oranges. |

*Quand je travaille* (subordonnée) *, je me concentre* (principale). La principale peut exister seule : « Je me concentre. »

## À retenir

```json
[
  {"notion": "Proposition", "essentiel": "Groupe organisé autour d’un verbe conjugué ; autant de verbes conjugués, autant de propositions"},
  {"notion": "Juxtaposition", "essentiel": "Propositions côte à côte, séparées par , ; ou :"},
  {"notion": "Coordination", "essentiel": "Reliées par mais, ou, et, donc, or, ni, car"},
  {"notion": "Subordination", "essentiel": "La subordonnée dépend de la principale ; mot subordonnant : qui, que, quand, parce que…"},
  {"notion": "Sens des conjonctions", "essentiel": "Et (ajout), mais (opposition), donc (conséquence), car (cause), ou (choix)"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Combien de propositions y a-t-il dans chaque phrase ?",
    "donnees": {"questions": [
      {"q": "Le car rapide démarre.", "choix": ["1", "2", "3"]},
      {"q": "Il pleut, nous restons à la maison.", "choix": ["1", "2", "3"]},
      {"q": "Ma mère cuisine, mon père lit et mon frère dort.", "choix": ["1", "2", "3"]}
    ]},
    "reponse": [0, 1, 2],
    "corrige": "1. Un verbe conjugué (démarre) : 1 proposition. 2. Deux verbes (pleut, restons) : 2 propositions. 3. Trois verbes (cuisine, lit, dort) : 3 propositions.",
    "indice": "Compte les verbes conjugués."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases selon le lien entre leurs propositions : Le coq chante ; le village se réveille. — Il est fatigué mais il continue. — Quand le maître entre, les élèves se lèvent. — Elle étudie car l’examen approche. — Il pleut, la rue est inondée. — Je sais que tu viendras.",
    "donnees": {"categories": {"juxtaposition": "Juxtaposition", "coordination": "Coordination", "subordination": "Subordination"}},
    "reponse": {"juxtaposition": ["Le coq chante ; le village se réveille.", "Il pleut, la rue est inondée."], "coordination": ["Il est fatigué mais il continue.", "Elle étudie car l’examen approche."], "subordination": ["Quand le maître entre, les élèves se lèvent.", "Je sais que tu viendras."]},
    "corrige": "Juxtaposition (ponctuation seule) : point-virgule, virgule. Coordination : « mais », « car ». Subordination : « quand » et « que » introduisent une proposition qui dépend de la principale.",
    "indice": "Ponctuation seule, conjonction de coordination ou mot subordonnant ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la conjonction de coordination qui convient.",
    "donnees": {"questions": [
      {"q": "Il a beaucoup travaillé, ... il a réussi.", "choix": ["car", "donc", "or"]},
      {"q": "Je reste à la maison ... je suis malade.", "choix": ["car", "donc", "ou"]},
      {"q": "Veux-tu du thé ... du café ?", "choix": ["mais", "ou", "ni"]},
      {"q": "Le ciel est nuageux ... il ne pleut pas.", "choix": ["et", "donc", "mais"]}
    ]},
    "reponse": [1, 0, 1, 2],
    "corrige": "1. donc : la réussite est la conséquence du travail. 2. car : la maladie est la cause. 3. ou : un choix. 4. mais : une opposition (on s’attendait à la pluie).",
    "indice": "Conséquence : donc ; cause : car ; choix : ou ; opposition : mais."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Relie les deux propositions « Le marché est fermé. Nous rentrons. » de trois façons, dans l’ordre : par juxtaposition, par coordination, par subordination (avec « parce que »).",
    "donnees": null,
    "reponse": ["Le marché est fermé, nous rentrons.", "Le marché est fermé, donc nous rentrons.", "Nous rentrons parce que le marché est fermé."],
    "corrige": "Juxtaposition : « Le marché est fermé, nous rentrons. » (ou « : »). Coordination : « Le marché est fermé, donc nous rentrons. » Subordination : « Nous rentrons parce que le marché est fermé. »",
    "indice": "Une virgule ; puis « donc » ; puis « parce que »."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Lorsque la pluie arrive, les paysans sèment le mil et les enfants courent sous l’averse. », compte les propositions, puis explique comment elles sont reliées.",
    "donnees": null,
    "reponse": null,
    "corrige": "Trois propositions (trois verbes conjugués : arrive, sèment, courent). « Lorsque la pluie arrive » est une subordonnée introduite par la conjonction de subordination « lorsque » ; elle dépend de « les paysans sèment le mil » (principale). « les enfants courent sous l’averse » est coordonnée à la principale par « et ».",
    "indice": "Repère d’abord les verbes conjugués, puis les mots qui relient."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « La juxtaposition, la coordination et la subordination ».
- Rédaction originale, aucun passage recopié ; les trois procédés et la plupart des exemples (les ouvriers, il chante et il danse, l’arbre coupé, le sac d’oranges) reprennent les situations de la source.
- Imprécision de la source non reprise : « or » y est rangé avec « mais » sous l’opposition ; il est présenté ici comme l’ajout d’un argument.
- Ajouts sans source : la phrase simple et la phrase complexe, la phrase mnémotechnique « Mais où est donc Ornicar ? », les adverbes de liaison.

## Points à vérifier

```json
[
  "Le cahier emploie-t-il la phrase « Mais où est donc Ornicar ? » ?",
  "Le cahier présente-t-il « or » en 6ème ?"
]
```
