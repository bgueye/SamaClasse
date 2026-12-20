# Les propositions subordonnées infinitive et participiale (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 13 « Les propositions subordonnées infinitive et participiale » (`chapitre_id` 665)
- Statut prévu : `a_verifier`

## Titre

Les propositions subordonnées infinitive et participiale

## Objectifs

- Reconnaître une subordonnée infinitive et une subordonnée participiale
- Vérifier que l’infinitif ou le participe a son propre sujet
- Identifier la fonction de l’infinitive (COD) et de la participiale (complément circonstanciel)
- Transformer une participiale en subordonnée conjonctive

## Introduction

« J’entends **les enfants chanter**. » « **La pluie tombée**, les paysans sèment. » Ces groupes contiennent un verbe à l’infinitif ou au participe, mais **aucun mot subordonnant** (ni qui, ni que, ni quand). Ce sont pourtant des propositions subordonnées, car l’infinitif et le participe y ont **leur propre sujet**.

## Corps

## 1. Ce qui les rend particulières

L’infinitive et la participiale sont les seules subordonnées **sans mot subordonnant** : elles se rattachent directement à la principale.

Leur verbe n’est pas conjugué : c’est un **infinitif** ou un **participe** (présent ou passé). Mais ce verbe a un **sujet propre**, **différent du sujet** du verbe principal.

*Nous apercevons **les réfugiés traverser** la frontière.* → « nous » est sujet de « apercevons » ; « les réfugiés » est sujet de « traverser ».

**À ne pas confondre** : dans *Je veux **partir***, l’infinitif n’a pas de sujet propre (c’est moi qui pars) : ce n’est **pas** une proposition infinitive, c’est un simple infinitif COD.

## 2. La subordonnée infinitive

- Son verbe est à l’**infinitif**.
- Elle suit le plus souvent un verbe de **perception** (voir, regarder, entendre, écouter, sentir) ou les verbes *laisser* et *faire*.
- Sa fonction est **COD** du verbe principal.

*J’écoute **les choristes chanter**.* (j’écoute quoi ? COD) — *Le berger laisse **les chèvres brouter**.*

## 3. La subordonnée participiale

- Son verbe est un **participe** présent ou passé.
- Elle est souvent placée **en tête de phrase**, séparée par une **virgule**.
- Elle est **complément circonstanciel** du verbe principal. On trouve la circonstance en la remplaçant par une subordonnée conjonctive.

| Circonstance | Exemple | Équivalent |
| --- | --- | --- |
| Temps | ***La cloche ayant sonné**, les élèves rentrent.* | quand la cloche a sonné |
| Cause | ***Le problème réglé**, ils sont soulagés.* | parce que le problème est réglé |
| Condition | ***Les champs labourés à temps**, nous aurons de bonnes récoltes.* | si les champs sont labourés à temps |
| Opposition | ***Ses erreurs pourtant démontrées**, il persistait.* | bien que ses erreurs soient démontrées |

## À retenir

```json
[
  {"notion": "Point commun", "essentiel": "Pas de mot subordonnant ; verbe à l’infinitif ou au participe avec un sujet propre"},
  {"notion": "Sujet propre", "essentiel": "Le sujet de l’infinitif ou du participe est différent de celui du verbe principal"},
  {"notion": "Infinitive", "essentiel": "Après voir, entendre, écouter, sentir, laisser, faire ; fonction COD"},
  {"notion": "Participiale", "essentiel": "Souvent en tête, avec une virgule ; complément circonstanciel de temps, cause, condition ou opposition"},
  {"notion": "Test", "essentiel": "Remplacer la participiale par « quand », « parce que », « si » ou « bien que » pour trouver la circonstance"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "La phrase contient-elle une subordonnée infinitive, une subordonnée participiale, ou aucune ?",
    "donnees": {"questions": [
      {"q": "Je regarde les pirogues rentrer au port.", "choix": ["infinitive", "participiale", "aucune"]},
      {"q": "Le soleil couché, les pêcheurs allument leurs lampes.", "choix": ["infinitive", "participiale", "aucune"]},
      {"q": "Je voudrais voyager à Saint-Louis.", "choix": ["infinitive", "participiale", "aucune"]},
      {"q": "La pluie tombant, les enfants rentrent vite.", "choix": ["infinitive", "participiale", "aucune"]}
    ]},
    "reponse": [0, 1, 2, 1],
    "corrige": "1. Infinitive : « les pirogues » est sujet de « rentrer ». 2. Participiale : « le soleil » est sujet de « couché ». 3. Aucune : c’est moi qui voyagerais, l’infinitif n’a pas de sujet propre. 4. Participiale : « la pluie » est sujet de « tombant ».",
    "indice": "Cherche si l’infinitif ou le participe a un sujet différent de celui du verbe principal."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque participiale à la circonstance qu’elle exprime.",
    "donnees": {"gauche": ["Le repas terminé, chacun alla se reposer.", "Le pont étant fermé, nous avons fait un détour.", "Le temps le permettant, nous irons à la plage.", "Ses efforts pourtant récompensés, il restait insatisfait."], "droite": ["condition", "opposition", "temps", "cause"]},
    "reponse": {"Le repas terminé, chacun alla se reposer.": "temps", "Le pont étant fermé, nous avons fait un détour.": "cause", "Le temps le permettant, nous irons à la plage.": "condition", "Ses efforts pourtant récompensés, il restait insatisfait.": "opposition"},
    "corrige": "Quand le repas fut terminé : temps. Parce que le pont était fermé : cause. Si le temps le permet : condition. Bien que ses efforts soient récompensés : opposition.",
    "indice": "Remplace chaque participiale par « quand », « parce que », « si » ou « bien que »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La subordonnée infinitive est COD du verbe principal.",
      "Dans « Nous entendons le coq chanter », le sujet de « chanter » est « nous ».",
      "Une participiale est introduite par une conjonction de subordination.",
      "Dans « La moisson passée, les lutteurs s’affrontent », la participiale est complément de temps."
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai : nous entendons quoi ? 2. Faux : c’est le coq qui chante. 3. Faux : elle n’a aucun mot subordonnant. 4. Vrai : quand la moisson est passée.",
    "indice": "Qui fait l’action de l’infinitif ? Qui fait celle du verbe conjugué ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle subordonnée conjonctive a le même sens que la participiale ?",
    "donnees": {"questions": [
      {"q": "Les devoirs faits, Awa peut jouer.", "choix": ["Quand ses devoirs sont faits", "Bien que ses devoirs soient faits", "Pour que ses devoirs soient faits"]},
      {"q": "La route étant inondée, le car n’a pas pu passer.", "choix": ["Si la route est inondée", "Parce que la route était inondée", "Bien que la route soit inondée"]}
    ]},
    "reponse": [0, 1],
    "corrige": "1. Temps : quand ses devoirs sont faits (on peut aussi comprendre une cause). 2. Cause : parce que la route était inondée.",
    "indice": "Demande-toi quel lien logique unit les deux faits."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique pourquoi « Je vois les élèves sortir » contient une subordonnée infinitive, alors que « Je veux sortir » n’en contient pas. Donne la fonction de la subordonnée dans la première phrase.",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans « Je vois les élèves sortir », le verbe à l’infinitif « sortir » a son propre sujet, « les élèves », différent du sujet de « vois » (je). « Les élèves sortir » forme donc une proposition subordonnée infinitive ; elle est COD de « vois » (je vois quoi ?). Dans « Je veux sortir », c’est moi qui sors : l’infinitif a le même sujet que le verbe principal, il n’a pas de sujet propre. Ce n’est donc pas une proposition, mais un infinitif COD de « veux ».",
    "indice": "Cherche le sujet de l’infinitif dans chaque phrase."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les propositions subordonnées infinitive et participiale ».
- Rédaction originale, aucun passage recopié. Nomad traduit « La cloche sonnant » par « quand la cloche a sonné », ce qui mêle deux temps ; la leçon emploie « La cloche ayant sonné ». Nomad appelle la dernière valeur « concession » puis « opposition » ; la leçon garde « opposition ».

## Points à vérifier

```json
[
  "Le cahier appelle-t-il la dernière circonstance « concession » ou « opposition » ?",
  "La participiale de condition est-elle vue en 5ème ?"
]
```
