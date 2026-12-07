# Exprimer la cause, la condition ou la supposition (3ème, anglais)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, anglais, n° 6 « Exprimer la cause, la condition ou la supposition » (`chapitre_id` 413, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Cause, condition and supposition: because, if, unless

## Objectifs

- Exprimer la cause avec because, because of, as, since, due to
- Former les trois types de phrases conditionnelles avec if
- Employer unless, provided that, in case
- Exprimer une supposition (suppose, supposing, if I were you)

## Introduction

« Il est absent **parce qu’**il est malade », « **Si** tu travailles, tu réussiras », « **Si** j’étais riche, j’aiderais les pauvres » : l’anglais exprime la cause et la condition avec des mots et des concordances de temps précises.

## Corps

## I. Cause

| Mot | Suivi de | Exemple |
|---|---|---|
| **because** | une proposition | He is absent **because** he is ill. |
| **because of** | un nom | The match was cancelled **because of** the rain. |
| **as / since** | une proposition (souvent en début de phrase) | **As** it was late, we went home. |
| **due to / owing to** | un nom | The delay was **due to** the traffic. |

On répond à une question en **Why…?** par **Because…**

## II. Condition: the three types of conditionals

| Type | Sens | If… | Principale | Exemple |
|---|---|---|---|---|
| **0** | vérité générale | présent | présent | If you heat ice, it **melts**. |
| **1** | réel, possible | présent | **will** + base verbale | If you **work** hard, you **will pass**. |
| **2** | imaginaire au présent | prétérit (**were** pour tous) | **would** + base verbale | If I **were** rich, I **would help** the poor. |
| **3** | irréel du passé (regret) | past perfect | **would have** + participe passé | If you **had studied**, you **would have passed**. |

> **Règle d’or** : **jamais de will ni de would après if**. On dit *If it rains*, et non *If it will rain*.

La proposition en *if* peut être placée en premier (avec une virgule) ou en second (sans virgule) : *You will pass if you work hard.*

## III. Other conditional words

- **unless** = if… not : You will fail **unless** you work. (= if you don’t work)
- **provided (that) / as long as** = à condition que : I’ll lend you my bike **provided that** you bring it back.
- **in case** = au cas où : Take an umbrella **in case** it rains.

## IV. Supposition and advice

- **Suppose / Supposing** you won a million francs, what would you do?
- **If I were you**, I would see a doctor. (conseil)

## À retenir

```json
[
  {"notion": "Cause", "essentiel": "Because + proposition ; because of / due to + nom ; as, since en début de phrase"},
  {"notion": "Condition type 1", "essentiel": "If + présent, will + base verbale : if you work, you will pass"},
  {"notion": "Condition type 2", "essentiel": "If + prétérit (were), would + base verbale : if I were rich, I would…"},
  {"notion": "Condition type 3", "essentiel": "If + past perfect, would have + participe passé : regret sur le passé"},
  {"notion": "Unless et règle d’or", "essentiel": "Unless = if… not ; jamais de will ni de would après if"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choose the right answer.",
    "donnees": {"questions": [
      {"q": "The school was closed ___ the strike.", "choix": ["because", "because of", "unless"]},
      {"q": "If it ___ tomorrow, we will stay at home.", "choix": ["rains", "will rain", "rained"]},
      {"q": "If I ___ a bird, I would fly to Saint-Louis.", "choix": ["am", "were", "will be"]},
      {"q": "You will miss the bus ___ you hurry.", "choix": ["if", "unless", "because"]}
    ]},
    "reponse": [1, 0, 1, 1],
    "corrige": "1. « because of » + nom. 2. « rains » : pas de will après if. 3. « were » : condition imaginaire (type 2). 4. « unless » = if you don’t hurry.",
    "indice": "Because of + nom ; pas de will après if."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Put the verbs in brackets in the right form.\n\n1. If you (heat) water to 100 °C, it boils.\n2. If she studies hard, she (pass) her exam.\n3. If I had a lot of money, I (build) a school.\n4. If we had left earlier, we (not / miss) the train.\n\nWrite the four verbs.",
    "donnees": null,
    "reponse": ["heat", "will pass", "would build", "wouldn’t have missed"],
    "corrige": "1. heat (type 0). 2. will pass (type 1). 3. would build (type 2). 4. wouldn’t have missed (type 3).",
    "indice": "Regarde le temps du verbe de l’autre proposition."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Match the beginnings and the endings.",
    "donnees": {
      "gauche": ["If you eat too many sweets,", "If I were the president,", "If he had listened to me,", "Take some water"],
      "droite": ["in case you get thirsty.", "I would build more hospitals.", "you will get toothache.", "he wouldn’t have got lost."]
    },
    "reponse": {"If you eat too many sweets,": "you will get toothache.", "If I were the president,": "I would build more hospitals.", "If he had listened to me,": "he wouldn’t have got lost.", "Take some water": "in case you get thirsty."},
    "corrige": "Présent → will (type 1). Were → would (type 2). Past perfect → would have (type 3). In case = au cas où.",
    "indice": "Associe les temps : présent/will, prétérit/would, past perfect/would have."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Are these sentences correct?",
    "donnees": {"affirmations": [
      "If it will rain, I will take my umbrella.",
      "I stayed at home because I was sick.",
      "If I would be rich, I would buy a car.",
      "Unless you hurry, you will be late."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : « If it rains ». 2. Correct. 3. Faux : pas de would après if : « If I were rich, I would buy a car ». 4. Correct.",
    "indice": "Rappelle-toi la règle d’or et la forme « were »."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Answer in 4 or 5 sentences: « If you were the Minister of Education, what would you do for pupils in Senegal? » Give reasons with because.",
    "donnees": null,
    "reponse": null,
    "corrige": "Example: « If I were the Minister of Education, I would build more classrooms because many classes are overcrowded. I would give free books to every pupil. I would also train more teachers. If pupils had computers, they would learn faster. » Vérifie : if + prétérit (were), would + base verbale ; because + proposition.",
    "indice": "Utilise if I were…, I would… et because."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Exprimer la cause et la condition ou la supposition ») ; British Council LearnEnglish (grammaire).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le conditionnel de type 3 est-il au programme de 3ème ?",
  "Le professeur accepte-t-il « If I was » ou exige-t-il « If I were » ?"
]
```
