# Utiliser les déterminants et quantifier correctement (3ème, anglais)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, anglais, n° 8 « Utiliser les déterminants et quantifier correctement » (`chapitre_id` 415, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Articles and quantifiers: a, the, some, any, much, many, few, little

## Objectifs

- Employer a, an, the et l’article zéro
- Distinguer noms dénombrables et indénombrables
- Employer some, any, no, much, many, a lot of
- Employer few, a few, little, a little, each, every, both, all

## Introduction

« J’ai acheté **du** riz et **quelques** mangues », « Il n’y a **pas beaucoup d’**eau » : pour parler des quantités, l’anglais distingue les noms que l’on peut **compter** (*a mango, two mangoes*) et ceux que l’on ne peut pas compter (*rice, water*).

## Corps

## I. Articles

- **a / an** (un, une) : devant un nom dénombrable singulier. **a** devant un son consonne, **an** devant un son voyelle : **a** book, **a** university ; **an** apple, **an** hour.
- **the** (le, la, les) : quelque chose de précis, déjà connu : **The** book on the table is mine. — **The** sun, **the** Senegal River.
- **Article zéro** (pas d’article) : pour une généralité, au pluriel ou avec un indénombrable : **Dogs** are faithful. — **Water** is necessary for life. — I like **music**. Aussi devant la plupart des noms de pays, les repas, les matières : I live in **Senegal**. We have **lunch** at two. I love **English**.

## II. Countable and uncountable nouns

- **Dénombrables** : ont un pluriel : a pen → pens ; a child → children.
- **Indénombrables** : pas de pluriel, pas de *a* : water, rice, bread, sugar, money, advice, information, furniture, news.
  - *an advice* est faux ; on dit **a piece of advice** ou **some advice**.

## III. Some, any, no

- **some** : phrase affirmative (et offres) : I have **some** friends. — Would you like **some** tea?
- **any** : phrase négative et question : I don’t have **any** money. — Have you got **any** brothers?
- **no** = not any : There is **no** sugar. (= There isn’t any sugar.)

## IV. Much, many, a lot of

| | Dénombrable | Indénombrable |
|---|---|---|
| beaucoup | **many** (questions, négations) | **much** (questions, négations) |
| beaucoup (affirmatif) | **a lot of / lots of** | **a lot of / lots of** |
| combien ? | **How many** books? | **How much** water? |
| un peu de, quelques | **a few** | **a little** |
| peu de | **few** | **little** |

- *A few / a little* : une petite quantité, **suffisante** (sens positif) : I have **a few** friends here.
- *Few / little* : **pas assez** (sens négatif) : There is **little** hope.

## V. Each, every, both, all, either, neither

- **each / every** + singulier : **Every** pupil has a book. — **Each** student got a prize.
- **both** (les deux) : **Both** my parents are teachers.
- **all** (tous) : **All** the pupils are present.
- **either** (l’un ou l’autre) / **neither** (ni l’un ni l’autre) : You can take **either** road. — **Neither** answer is correct.

## À retenir

```json
[
  {"notion": "A / an / the", "essentiel": "A devant un son consonne, an devant un son voyelle (an hour) ; the pour quelque chose de précis"},
  {"notion": "Article zéro", "essentiel": "Généralités, pays, repas, matières : I like music ; I live in Senegal"},
  {"notion": "Some, any, no", "essentiel": "Some à l’affirmatif ; any au négatif et en question ; no = not any"},
  {"notion": "Much, many", "essentiel": "Many + dénombrable ; much + indénombrable ; a lot of pour les deux"},
  {"notion": "Few, little", "essentiel": "A few / a little : un peu (assez) ; few / little : peu (pas assez)"}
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
      {"q": "I waited for ___ hour.", "choix": ["a", "an", "the"]},
      {"q": "How ___ money have you got?", "choix": ["many", "much", "few"]},
      {"q": "There aren’t ___ eggs in the fridge.", "choix": ["some", "any", "no"]},
      {"q": "I have ___ friends in Thiès: three or four.", "choix": ["a few", "a little", "much"]}
    ]},
    "reponse": [1, 1, 1, 0],
    "corrige": "1. « an » : hour commence par un son voyelle. 2. « much » : money est indénombrable. 3. « any » : phrase négative. 4. « a few » : dénombrable, petite quantité.",
    "indice": "Dénombrable ou indénombrable ? Phrase affirmative ou négative ?"
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classify these nouns: book, rice, chair, water, child, advice, mango, money.",
    "donnees": {"categories": {"countable": "Countable (dénombrable)", "uncountable": "Uncountable (indénombrable)"}},
    "reponse": {"countable": ["book", "chair", "child", "mango"], "uncountable": ["rice", "water", "advice", "money"]},
    "corrige": "Dénombrables : book, chair, child, mango. Indénombrables : rice, water, advice, money.",
    "indice": "Peut-on dire « two… » ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Complete with a, an or the.\n\n1. She is ___ engineer.\n2. ___ moon shines at night.\n3. Can you close ___ door, please?\n4. He bought ___ new bicycle.\n\nWrite the four answers.",
    "donnees": null,
    "reponse": ["an", "The", "the", "a"],
    "corrige": "1. an (son voyelle). 2. The (unique). 3. the (une porte précise, connue de tous). 4. a (dénombrable singulier, son consonne).",
    "indice": "A ou an devant un nom non précisé ; the devant un nom précis ou unique."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Are these sentences correct?",
    "donnees": {"affirmations": [
      "Can you give me an advice?",
      "There is little water in the well; we must be careful.",
      "Every pupils has a uniform.",
      "Both my brothers live in Dakar."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : advice est indénombrable : « some advice » ou « a piece of advice ». 2. Correct : little = peu, pas assez. 3. Faux : every + singulier : « Every pupil has ». 4. Correct.",
    "indice": "Advice est indénombrable ; every est suivi du singulier."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "You are preparing a meal for your family. Write a shopping list in 5 sentences using some, any, much, many, a few and a little.",
    "donnees": null,
    "reponse": null,
    "corrige": "Example: « We need some rice and a little oil. We don’t have any onions, so I must buy a few. How much fish do we need? Not much: two kilos. We don’t need many tomatoes because we still have some. »",
    "indice": "Dénombrable : many, a few ; indénombrable : much, a little."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Savoir utiliser certains déterminants et quantifieurs ») ; British Council LearnEnglish (grammaire).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Either et neither sont-ils au programme de 3ème ?"
]
```
