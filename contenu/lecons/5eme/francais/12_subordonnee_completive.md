# La proposition subordonnée complétive introduite par « que » (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 12 « La proposition subordonnée complétive introduite par « que » » (`chapitre_id` 664)
- Statut prévu : `a_verifier`

## Titre

La proposition subordonnée complétive introduite par « que »

## Objectifs

- Reconnaître une subordonnée complétive introduite par « que »
- Ne pas confondre « que » conjonction et « que » pronom relatif
- Identifier la fonction de la complétive
- Choisir le mode du verbe : indicatif ou subjonctif

## Introduction

« Je sais **que tu as réussi**. » « Je souhaite **que tu réussisses**. » Les deux propositions en gras complètent le verbe principal, comme le ferait un COD : on les appelle **complétives**. Mais le verbe n’est pas au même mode : indicatif dans la première, subjonctif dans la seconde. C’est le verbe principal qui décide.

## Corps

## 1. Reconnaître la complétive

La subordonnée **complétive** :

- est introduite par la **conjonction de subordination « que »** (parfois *à ce que*, *de ce que*) ;
- **complète le verbe** de la principale, le plus souvent ;
- ne peut **ni être supprimée ni être déplacée** : sans elle, la phrase est incomplète.

*Nous attendons **que le car passe**. Il s’attendait **à ce qu’on le félicite**.*

**« Que » conjonction ou « que » pronom relatif ?**

- Le **pronom relatif** « que » a un **antécédent** et remplace un nom : *Le car **que** j’attends* (j’attends le car).
- La **conjonction** « que » n’a pas d’antécédent et ne remplace rien ; elle suit souvent un verbe : *J’attends **que** le car passe.*

## 2. Les fonctions de la complétive

| Fonction | Exemple | Question |
| --- | --- | --- |
| COD | *Tu désires **qu’elle vienne**.* | désires quoi ? |
| COI | *Je doute **qu’il soit sincère**.* | doute de quoi ? |
| Sujet | ***Qu’il vienne** me surprendrait.* | qu’est-ce qui me surprendrait ? |
| Attribut du sujet | *Mon souhait est **qu’elle guérisse**.* | après « être » |
| Complément du nom | *L’idée **qu’il est en retard** l’inquiète.* | complète « idée » |

La fonction **COD** est de loin la plus fréquente.

## 3. Le mode du verbe de la complétive

Le mode dépend du **sens du verbe principal**.

- **Indicatif** après un verbe de **déclaration** (dire, affirmer, annoncer), d’**opinion** (penser, croire, estimer), de **perception** (voir, entendre, sentir) ou de **certitude** (savoir, être sûr). *Je vois **qu’il est** fatigué. Je pense **qu’il viendra**.*
- **Subjonctif** après un verbe de **volonté** (vouloir, souhaiter, exiger, ordonner), de **sentiment** (aimer, craindre, regretter, se réjouir) ou de **doute** (douter). *Nous voulons **qu’il soit** soigné. Je crains **qu’il pleuve**.*

**Attention** : un verbe d’opinion à la **forme négative** ou **interrogative** entraîne souvent le **subjonctif**. *Je pense qu’il **pourra** gagner.* → *Je ne pense pas qu’il **puisse** gagner.*

## À retenir

```json
[
  {"notion": "Complétive", "essentiel": "Proposition introduite par la conjonction « que » ; elle complète le verbe et ne peut être supprimée"},
  {"notion": "Que conjonction / pronom", "essentiel": "Le pronom relatif a un antécédent (le car que j’attends) ; la conjonction non (j’attends que le car passe)"},
  {"notion": "Fonctions", "essentiel": "Surtout COD ; aussi COI, sujet, attribut, complément du nom"},
  {"notion": "Indicatif", "essentiel": "Après dire, penser, croire, voir, savoir : je sais qu’il est là"},
  {"notion": "Subjonctif", "essentiel": "Après vouloir, souhaiter, craindre, douter, et souvent après « je ne pense pas que »"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Le mot « que » est-il une conjonction (complétive) ou un pronom relatif ?",
    "donnees": {"questions": [
      {"q": "Je crois que la pluie va tomber.", "choix": ["conjonction", "pronom relatif"]},
      {"q": "Le livre que tu m’as prêté est passionnant.", "choix": ["conjonction", "pronom relatif"]},
      {"q": "Le maître exige que nous soyons à l’heure.", "choix": ["conjonction", "pronom relatif"]},
      {"q": "La chanson que j’écoute est de Youssou Ndour.", "choix": ["conjonction", "pronom relatif"]}
    ]},
    "reponse": [0, 1, 0, 1],
    "corrige": "1. Conjonction : pas d’antécédent, la proposition complète « crois ». 2. Pronom relatif : antécédent « livre » (tu m’as prêté le livre). 3. Conjonction. 4. Pronom relatif : antécédent « chanson ».",
    "indice": "Y a-t-il un nom juste avant « que », que le mot remplace ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le mode correct du verbe.",
    "donnees": {"questions": [
      {"q": "Je sais que tu (…) raison.", "choix": ["as", "aies"]},
      {"q": "Ma mère veut que je (…) mes devoirs.", "choix": ["fais", "fasse"]},
      {"q": "Je ne crois pas qu’il (…) venir.", "choix": ["peut", "puisse"]},
      {"q": "On annonce que la route (…) fermée demain.", "choix": ["sera", "soit"]}
    ]},
    "reponse": [0, 1, 1, 0],
    "corrige": "1. Indicatif après « savoir ». 2. Subjonctif après « vouloir ». 3. Subjonctif : verbe d’opinion à la forme négative. 4. Indicatif après un verbe de déclaration.",
    "indice": "Demande-toi si le verbe principal exprime une certitude ou une volonté, un sentiment, un doute."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque complétive en gras à sa fonction. « Je souhaite **que tu viennes**. » « **Qu’il ait menti** me déçoit. » « Mon espoir est **que la pluie tombe**. » « Je doute **qu’il dise la vérité**. »",
    "donnees": {"gauche": ["que tu viennes", "Qu’il ait menti", "que la pluie tombe", "qu’il dise la vérité"], "droite": ["COI", "attribut du sujet", "COD", "sujet"]},
    "reponse": {"que tu viennes": "COD", "Qu’il ait menti": "sujet", "que la pluie tombe": "attribut du sujet", "qu’il dise la vérité": "COI"},
    "corrige": "Je souhaite quoi ? COD. Qu’est-ce qui me déçoit ? sujet. Après « est » : attribut du sujet. Je doute de quoi ? COI.",
    "indice": "Pose la question après le verbe principal : quoi ? de quoi ? ou qu’est-ce qui ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "On peut supprimer une complétive sans rendre la phrase incomplète.",
      "Après « je crains que », on emploie le subjonctif.",
      "Dans « Il s’attend à ce qu’on le félicite », la complétive est introduite par « à ce que ».",
      "Après « je vois que », on emploie le subjonctif."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : « Nous attendons » seul est incomplet. 2. Vrai : verbe de sentiment (crainte). 3. Vrai. 4. Faux : verbe de perception, donc indicatif (je vois qu’il est fatigué).",
    "indice": "Relis la partie sur le mode du verbe."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Compare : « Je pense qu’il viendra » et « Je ne pense pas qu’il vienne ». Explique pourquoi le mode change, puis transforme de la même manière : « Je crois que la réunion est utile. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans la première phrase, le verbe d’opinion « penser » est à la forme affirmative : celui qui parle tient le fait pour probable, on emploie l’indicatif (viendra). Dans la seconde, « penser » est à la forme négative : le fait devient incertain, on emploie le subjonctif (vienne). Transformation : « Je ne crois pas que la réunion soit utile. »",
    "indice": "La forme négative rend le fait douteux : quel mode exprime le doute ?"
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « La proposition subordonnée complétive par « que » ».
- Rédaction originale, aucun passage recopié. Nomad écrit « quand le verbe de la subordonnée est un verbe de sentiment » au lieu du verbe de la principale ; la leçon corrige. Le verbe « douter » est rangé ici parmi les verbes qui demandent le subjonctif.

## Points à vérifier

```json
[
  "Les fonctions sujet, attribut et complément du nom de la complétive sont-elles au programme de 5ème, ou seulement COD et COI ?",
  "La complétive introduite par « à ce que » et « de ce que » est-elle vue en 5ème ?"
]
```
