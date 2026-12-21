# Les pronoms et les déterminants (6ème, anglais)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, anglais, n° 6 « Les pronoms et les déterminants » (`chapitre_id` 964)
- Statut prévu : `a_verifier`

## Titre

Pronouns and possessive determiners

## Objectifs

- Employer les pronoms sujets et les pronoms compléments
- Employer les déterminants possessifs, accordés avec le possesseur
- Demander à qui appartient un objet avec whose

## Introduction

« **She** loves **him**, but **he** doesn’t like **her**. » « This is **my** bag and that is **her** bag. » Pour ne pas répéter un nom, on le remplace par un **pronom**. Pour dire à qui appartient quelque chose, on emploie un **déterminant possessif**. En anglais, ces petits mots changent selon leur place dans la phrase et selon le possesseur.

## Corps

## 1. Les pronoms sujets

Ils se placent **devant le verbe**.

| Anglais | Français |
| --- | --- |
| I | je (toujours en majuscule) |
| you | tu, vous |
| he | il (une personne de sexe masculin) |
| she | elle (une personne de sexe féminin) |
| it | il, elle (une chose, un animal) |
| we | nous |
| they | ils, elles |

- *It* remplace un objet ou un animal : *Where is my pen? — It is on the table.*
- *It* sert aussi pour le temps qu’il fait : *It is raining.*

## 2. Les pronoms compléments

Ils se placent **après le verbe** ou **après une préposition**.

| Sujet | Complément | Exemple |
| --- | --- | --- |
| I | me | Give **me** your book! |
| you | you | Can I come with **you**? |
| he | him | I know **him**. |
| she | her | She loves him, but he doesn’t like **her**. |
| it | it | This mango is sweet. I like **it**. |
| we | us | Can you help **us**? |
| they | them | I see **them** every day. |

On dit *Listen to me* (et non « Listen to I »).

## 3. Les déterminants possessifs

| Possesseur | Déterminant | Français |
| --- | --- | --- |
| I | my | mon, ma, mes |
| you | your | ton, ta, tes, votre, vos |
| he | his | son, sa, ses (à lui) |
| she | her | son, sa, ses (à elle) |
| it | its | son, sa, ses (d’un animal, d’une chose) |
| we | our | notre, nos |
| they | their | leur, leurs |

**Règle importante** : le déterminant s’accorde avec le **possesseur**, et pas avec l’objet possédé.

- *Moussa and **his** mother* : la mère de Moussa (possesseur masculin).
- *Awa and **her** father* : le père d’Awa (possesseur féminin).
- *The dog is wagging **its** tail* : la queue du chien.

Le déterminant possessif ne change jamais au pluriel : *my book, my books.*

## 4. Whose : à qui ?

Pour demander à qui appartient quelque chose, on emploie **whose** :

- *Whose bag is this? — It is her bag.*
- *Whose is this ball? — It is their ball.*

## À retenir

```json
[
  {"notion": "Pronoms sujets", "essentiel": "I, you, he, she, it, we, they : devant le verbe"},
  {"notion": "Pronoms compléments", "essentiel": "me, you, him, her, it, us, them : après le verbe ou une préposition"},
  {"notion": "Déterminants possessifs", "essentiel": "my, your, his, her, its, our, their"},
  {"notion": "His ou her ?", "essentiel": "On regarde le possesseur : Moussa and his mother, Awa and her father"},
  {"notion": "Whose", "essentiel": "À qui ? Whose bag is this? — It is her bag."}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choose the right pronoun.",
    "donnees": {"questions": [
      {"q": "Where is the cat? — ___ is under the bed.", "choix": ["He", "It", "She"]},
      {"q": "Fatou and I are cousins. ___ live in Mbour.", "choix": ["They", "We", "You"]},
      {"q": "My father is a fisherman. I help ___ every Saturday.", "choix": ["he", "his", "him"]},
      {"q": "Can you come with ___? We are going to the market.", "choix": ["we", "us", "our"]}
    ]},
    "reponse": [1, 1, 2, 1],
    "corrige": "1. It : un animal. 2. We : Fatou and I = nous. 3. him : pronom complément, après le verbe help. 4. us : pronom complément, après la préposition with.",
    "indice": "Devant le verbe : pronom sujet ; après le verbe ou with : pronom complément."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Match each subject pronoun with its possessive determiner.",
    "donnees": {"gauche": ["I", "he", "she", "we", "they"], "droite": ["our", "their", "my", "her", "his"]},
    "reponse": {"I": "my", "he": "his", "she": "her", "we": "our", "they": "their"},
    "corrige": "I → my, he → his, she → her, we → our, they → their.",
    "indice": "We se termine par une voyelle, our commence par une voyelle."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choose his or her.",
    "donnees": {"questions": [
      {"q": "Ibrahima is with ___ sister.", "choix": ["his", "her"]},
      {"q": "Mariama is washing ___ hands.", "choix": ["his", "her"]},
      {"q": "Mr Diop is reading ___ newspaper.", "choix": ["his", "her"]},
      {"q": "Aminata is playing with ___ brother.", "choix": ["his", "her"]}
    ]},
    "reponse": [0, 1, 0, 1],
    "corrige": "1. his : le possesseur est Ibrahima (masculin), même si sister est féminin. 2. her : Mariama. 3. his : Mr Diop. 4. her : le possesseur est Aminata (féminin), même si brother est masculin.",
    "indice": "Regarde à qui appartient la chose, pas la chose elle-même."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Replace the words in brackets with a pronoun, in this order: (Awa) is my friend. — I see (my cousins) every day. — Give the ball to (Moussa). — (My brother and I) are tall.",
    "donnees": null,
    "reponse": ["She", "them", "him", "We"],
    "corrige": "She (Awa, sujet féminin) — them (my cousins, complément pluriel) — him (Moussa, complément masculin, après to) — We (my brother and I, sujet).",
    "indice": "Le mot remplacé est-il sujet ou complément ?"
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Describe your family in 5 sentences. Use at least three possessive determiners (my, his, her, our, their) and two object pronouns (me, him, her, us, them).",
    "donnees": null,
    "reponse": null,
    "corrige": "Example: « My father is a driver. His car is white. My mother is a teacher; her school is near our house. I love them very much. My little sister often helps me with the dishes. » Vérifie : his pour le père, her pour la mère, them et me après le verbe.",
    "indice": "His pour un homme, her pour une femme ; them et me après le verbe."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 6e Sénégal (« Les pronoms et les déterminants », contenu signalé comme venant du programme français) ; British Council LearnEnglish (grammaire).
- Rédaction originale, aucun passage recopié ; les trois tableaux (sujets, compléments, possessifs) et la règle d’accord avec le possesseur suivent la source, avec d’autres exemples.
- Ajouts sans source : it pour le temps qu’il fait, l’invariabilité du possessif au pluriel ; l’exercice sur his / her reprend la difficulté soulignée par la source.

## Points à vérifier

```json
[
  "Les pronoms possessifs (mine, yours, his…) sont-ils vus en 6ème ? La leçon n’en parle pas.",
  "Whose est-il traité dans ce chapitre ou dans celui des questions ?"
]
```
