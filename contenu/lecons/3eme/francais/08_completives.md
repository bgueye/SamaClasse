# Les propositions subordonnées complétives (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 8 « Les propositions subordonnées complétives » (`chapitre_id` 362, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les subordonnées complétives

## Objectifs

- Reconnaître les trois sortes de complétives
- Identifier la fonction d’une complétive
- Choisir le mode du verbe dans une complétive introduite par « que »
- Passer de l’interrogation directe à l’interrogation indirecte

## Introduction

« Je sais **que tu as raison** », « Je me demande **pourquoi il est parti** », « J’entends **les oiseaux chanter** » : ces propositions complètent le verbe principal comme le ferait un complément d’objet. Ce sont des **subordonnées complétives**.

## Corps

## 1. La complétive conjonctive (introduite par « que »)

Elle est introduite par la conjonction **que**. Elle est le plus souvent **COD** du verbe principal, mais elle peut avoir d’autres fonctions :

- **COD** : Je crois *que la pluie va tomber*.
- **sujet** : *Que tu sois venu* me fait plaisir.
- **attribut** : L’important est *que tu réussisses*.
- **apposition** : Je n’ai qu’un souhait, *que tu guérisses vite*.
- **complément de l’adjectif** : Je suis heureux *que tu sois là*.

> **Ne pas confondre :** « que » **conjonction** ne remplace rien (Je sais *que* tu viendras). « Que » **pronom relatif** a un antécédent (Le livre *que* tu lis).

## 2. Le mode dans la complétive

- **Indicatif** après les verbes de **déclaration, d’opinion, de certitude, de perception** : dire, affirmer, penser, croire, savoir, voir, espérer… — *Je pense qu’il viendra.*
- **Subjonctif** après les verbes de **volonté, d’ordre, de souhait, de sentiment, de doute, de crainte** : vouloir, exiger, souhaiter, aimer, regretter, douter, craindre, il faut que… — *Je veux qu’il vienne. Je doute qu’il soit là.*
- Après un verbe d’opinion à la **forme négative ou interrogative**, on emploie souvent le subjonctif : *Je ne crois pas qu’il vienne.*

## 3. La complétive interrogative indirecte

Elle rapporte une question à l’intérieur d’une phrase, après un verbe comme *demander, se demander, ignorer, savoir, dire*. Elle est introduite par **si** ou par un mot interrogatif (*qui, quand, où, comment, pourquoi, combien, ce que, ce qui*). Elle n’a **pas de point d’interrogation**.

| Interrogation directe | Interrogation indirecte |
|---|---|
| Viendras-tu ? | Je te demande **si** tu viendras. |
| Où habites-tu ? | Il me demande **où** j’habite. |
| Que veux-tu ? | Dis-moi **ce que** tu veux. |
| Qu’est-ce qui se passe ? | Je me demande **ce qui** se passe. |

Il faut aussi changer les **pronoms** et souvent les **temps** : *Il demanda : « Viendras-tu ? »* → *Il demanda si je viendrais.*

## 4. La subordonnée infinitive

Après les verbes de **perception** (voir, entendre, regarder, sentir, écouter) et *laisser, faire*, une proposition peut avoir un **verbe à l’infinitif** avec **son propre sujet**.

- J’entends *les oiseaux chanter*. (= J’entends que les oiseaux chantent.)
- Le sujet de l’infinitif (*les oiseaux*) est différent de celui du verbe principal (*je*).

## À retenir

```json
[
  {"notion": "Complétive conjonctive", "essentiel": "Introduite par « que » ; souvent COD, parfois sujet, attribut, apposition"},
  {"notion": "Indicatif", "essentiel": "Après dire, penser, croire, savoir, espérer : je pense qu’il viendra"},
  {"notion": "Subjonctif", "essentiel": "Après vouloir, souhaiter, craindre, douter, il faut que : je veux qu’il vienne"},
  {"notion": "Interrogative indirecte", "essentiel": "Introduite par si, où, quand, pourquoi, ce que, ce qui… ; pas de point d’interrogation"},
  {"notion": "Infinitive", "essentiel": "Après un verbe de perception : j’entends les oiseaux chanter"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la sorte de complétive dans chaque phrase ?",
    "donnees": {"questions": [
      {"q": "Je sais que tu es courageux.", "choix": ["conjonctive", "interrogative indirecte", "infinitive"]},
      {"q": "Je regarde les enfants jouer.", "choix": ["conjonctive", "interrogative indirecte", "infinitive"]},
      {"q": "Dis-moi quand tu pars.", "choix": ["conjonctive", "interrogative indirecte", "infinitive"]}
    ]},
    "reponse": [0, 2, 1],
    "corrige": "1. Conjonctive (que). 2. Infinitive (les enfants, sujet de « jouer »). 3. Interrogative indirecte (quand).",
    "indice": "Regarde le mot qui introduit la subordonnée, ou cherche un infinitif avec son propre sujet."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne forme du verbe.",
    "donnees": {"questions": [
      {"q": "Je souhaite que tu (réussir).", "choix": ["réussis", "réussisses", "réussiras"]},
      {"q": "Il affirme qu’il (être) innocent.", "choix": ["est", "soit", "fût"]},
      {"q": "Il faut que nous (partir) tôt.", "choix": ["partons", "partions", "partirons"]},
      {"q": "Je crains qu’il ne (pleuvoir).", "choix": ["pleut", "pleuve", "pleuvra"]}
    ]},
    "reponse": [1, 0, 1, 1],
    "corrige": "1. Réussisses (subjonctif après « souhaiter »). 2. Est (indicatif après « affirmer »). 3. Partions (subjonctif après « il faut que »). 4. Pleuve (subjonctif après « craindre » ; le « ne » est explétif).",
    "indice": "Volonté, souhait, obligation, crainte → subjonctif ; déclaration, opinion → indicatif."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque question directe à sa forme indirecte.",
    "donnees": {
      "gauche": ["« Es-tu prêt ? »", "« Où vas-tu ? »", "« Que fais-tu ? »", "« Qu’est-ce qui t’inquiète ? »"],
      "droite": ["Il me demande ce qui m’inquiète.", "Il me demande si je suis prêt.", "Il me demande ce que je fais.", "Il me demande où je vais."]
    },
    "reponse": {"« Es-tu prêt ? »": "Il me demande si je suis prêt.", "« Où vas-tu ? »": "Il me demande où je vais.", "« Que fais-tu ? »": "Il me demande ce que je fais.", "« Qu’est-ce qui t’inquiète ? »": "Il me demande ce qui m’inquiète."},
    "corrige": "Question totale → si. Où → où. Que / qu’est-ce que → ce que. Qu’est-ce qui → ce qui. Les pronoms changent (tu → je) et le point d’interrogation disparaît.",
    "indice": "Une question à laquelle on répond par oui ou non devient « si »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Je sais que tu mens », « que » est un pronom relatif.",
      "Dans « Que tu partes m’attriste », la complétive est sujet.",
      "Une interrogative indirecte se termine par un point d’interrogation.",
      "Après « je ne pense pas que », on emploie souvent le subjonctif."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : c’est une conjonction, elle ne remplace aucun nom. 2. Vrai. 3. Faux : la phrase est déclarative. 4. Vrai : je ne pense pas qu’il vienne.",
    "indice": "Un pronom relatif a toujours un antécédent."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Transforme au style indirect : Le maître demanda aux élèves : « Avez-vous appris votre leçon ? Pourquoi êtes-vous en retard ? » Explique les changements que tu as faits.",
    "donnees": null,
    "reponse": null,
    "corrige": "« Le maître demanda aux élèves s’ils avaient appris leur leçon et pourquoi ils étaient en retard. » Changements : la question totale est introduite par « si », l’autre par « pourquoi » ; les pronoms et déterminants passent de la 2e à la 3e personne (vous → ils, votre → leur) ; le verbe introducteur étant au passé, le passé composé devient plus-que-parfait (avez appris → avaient appris) et le présent devient imparfait (êtes → étaient) ; on supprime les guillemets et les points d’interrogation.",
    "indice": "Pense aux mots introducteurs, aux personnes et aux temps."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les propositions subordonnées complétives ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La subordonnée infinitive est-elle rattachée aux complétives en classe ?",
  "La concordance des temps au style indirect est-elle exigée en 3ème ?"
]
```
