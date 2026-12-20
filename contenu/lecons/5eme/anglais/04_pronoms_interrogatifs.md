# Les pronoms interrogatifs (5ème, anglais)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, anglais, n° 4 « Les pronoms interrogatifs » (`chapitre_id` 721)
- Statut prévu : `a_verifier`

## Titre

Question words

## Objectifs

- Connaître les mots interrogatifs en wh- et en how
- Choisir le mot selon ce que l’on demande : chose, personne, lieu, moment, cause, manière, quantité
- Construire une question dans le bon ordre, avec be ou avec do, does, did
- Distinguer how much et how many

## Introduction

« **Where** do you live? » « **When** is your birthday? » « **How many** brothers have you got? » Pour poser une question précise, on commence par un **mot interrogatif**. En anglais, presque tous commencent par **wh-**, sauf **how**.

## Corps

## 1. Les mots interrogatifs

| Mot | Ce que l’on demande | Exemple |
| --- | --- | --- |
| What | une chose | *What is this?* |
| Who | une personne | *Who is that boy?* |
| Where | un lieu | *Where is the post office?* |
| When | un moment, une date | *When is your birthday?* |
| Why | une cause (réponse : Because…) | *Why are you late?* |
| How | la manière, l’état | *How are you? How do you go to school?* |
| Which | un choix parmi plusieurs | *Which bag is yours, the red one or the blue one?* |
| Whose | le possesseur | *Whose pen is this?* |

## 2. What + nom, how + adjectif

- **What** + nom : *What colour is your boubou? What time is it? What size are you?*
- **How** + adjectif ou adverbe :
  - *How old are you?* (l’âge)
  - *How tall is he?* (la taille)
  - *How far is Thiès from Dakar?* (la distance)
  - *How often do you play football?* (la fréquence)

## 3. How much ou how many ?

- **How many** + nom **au pluriel** (ce que l’on peut compter) : *How many students are there in your class?*
- **How much** + nom **au singulier** que l’on ne compte pas : *How much water do you drink?*
- **How much** pour demander un **prix** : *How much is this mango? — It’s 200 francs.*

## 4. L’ordre des mots dans la question

**Avec be** (ou can, have got) : mot interrogatif + **be** + sujet.

- *Where **is** your father? Why **are** they tired?*

**Avec un autre verbe** : mot interrogatif + **do / does / did** + sujet + **base verbale**.

- *Where **do** you live?* (présent)
- *What **does** she eat in the morning?* (présent, 3e personne)
- *When **did** they arrive?* (prétérit)

**Attention** : quand **who** ou **what** est **sujet**, pas de do : *Who lives here? What happened?*

## À retenir

```json
[
  {"notion": "Mots en wh-", "essentiel": "What (chose), who (personne), where (lieu), when (moment), why (cause), which (choix), whose (possesseur)"},
  {"notion": "How", "essentiel": "How are you? How old, how tall, how far, how often"},
  {"notion": "How much / how many", "essentiel": "How many + pluriel (on compte) ; how much + singulier ou prix"},
  {"notion": "Ordre avec be", "essentiel": "Mot interrogatif + be + sujet : Where is your father?"},
  {"notion": "Ordre avec un autre verbe", "essentiel": "Mot interrogatif + do / does / did + sujet + base verbale : Where do you live?"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Match each question word with what it asks about.",
    "donnees": {"gauche": ["Where", "When", "Who", "Why", "Whose"], "droite": ["the owner", "a reason", "a person", "a time", "a place"]},
    "reponse": {"Where": "a place", "When": "a time", "Who": "a person", "Why": "a reason", "Whose": "the owner"},
    "corrige": "Where : un lieu ; when : un moment ; who : une personne ; why : une cause ; whose : le possesseur.",
    "indice": "Relis le tableau des mots interrogatifs."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choose the right question word.",
    "donnees": {"questions": [
      {"q": "___ is your brother? — He is fourteen.", "choix": ["How old", "How much", "When"]},
      {"q": "___ do you live? — In Pikine.", "choix": ["What", "Where", "Who"]},
      {"q": "___ students are there in your class? — Fifty.", "choix": ["How much", "How many", "How often"]},
      {"q": "___ is this bag? — It’s 5,000 francs.", "choix": ["How much", "How many", "What"]},
      {"q": "___ are you crying? — Because I’m sad.", "choix": ["How", "Why", "When"]}
    ]},
    "reponse": [0, 1, 1, 0, 1],
    "corrige": "1. How old : l’âge. 2. Where : un lieu. 3. How many : on compte les élèves. 4. How much : un prix. 5. Why : la réponse commence par because.",
    "indice": "Lis la réponse : elle te dit ce que la question demande."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choose the correct question.",
    "donnees": {"questions": [
      {"q": "Question about where she works:", "choix": ["Where she works?", "Where does she work?", "Where does she works?"]},
      {"q": "Question about when they arrived:", "choix": ["When did they arrive?", "When did they arrived?", "When they arrived?"]},
      {"q": "Question about who lives here:", "choix": ["Who does live here?", "Who lives here?", "Who live here?"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Where does she work? : does + base verbale, sans -s. 2. When did they arrive? : did + base verbale. 3. Who lives here? : who est sujet, donc pas de do.",
    "indice": "Après do, does ou did, le verbe reste à la base verbale."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Write the question words, in this order: « ___ pen is this? — It’s Awa’s. » « ___ colour is your bike? — Blue. » « ___ often do you go to the cinema? — Once a month. » « ___ is your teacher? — Mr Diallo. »",
    "donnees": null,
    "reponse": ["Whose", "What", "How", "Who"],
    "corrige": "Whose : le possesseur (Awa’s). What colour : une couleur. How often : la fréquence. Who : une personne.",
    "indice": "Regarde la réponse : un possesseur, une couleur, une fréquence, une personne."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "A new student arrives in your class. Write 5 questions to know him or her better, with 5 different question words. Use do or does in at least two questions.",
    "donnees": null,
    "reponse": null,
    "corrige": "Example: « What is your name? How old are you? Where do you live? Which subject do you like best? Why did you change school? » Vérifie l’ordre des mots : avec be, le verbe avant le sujet ; avec un autre verbe, do, does ou did avant le sujet et la base verbale après.",
    "indice": "Pense au nom, à l’âge, au quartier, aux goûts et à l’ancienne école."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 5e Sénégal (« Les pronoms interrogatifs », contenu signalé comme venant du programme français) ; British Council LearnEnglish (grammaire).
- Rédaction originale, aucun passage recopié. Ajouts sans source : which, whose, how far, how often, l’ordre des mots avec do / does / did et le cas de who sujet.
- Exemple de la source clarifié : « How much is an apple ? » contredit la règle « how much + indénombrable » ; la leçon présente l’emploi de how much pour un prix à part.

## Points à vérifier

```json
[
  "Which et whose sont-ils vus en 5ème ? Ils ne sont pas chez Nomad.",
  "L’ordre des mots avec do, does, did fait-il partie de ce chapitre dans le cahier ?"
]
```
