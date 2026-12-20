# Les fonctions du pronom (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 6 « Les fonctions du pronom » (`chapitre_id` 658)
- Statut prévu : `a_verifier`

## Titre

Les fonctions du pronom

## Objectifs

- Reconnaître les différentes sortes de pronoms
- Trouver ce que remplace un pronom
- Identifier la fonction d’un pronom : sujet, COD, COI, COS, complément du nom, complément circonstanciel
- Choisir la forme du pronom personnel selon sa fonction

## Introduction

« Awa a perdu son stylo. Awa cherche son stylo partout. » Pour éviter de répéter, on écrit : « Elle **le** cherche partout. » Les **pronoms** remplacent un nom ou un groupe nominal. Comme le nom, ils ont une **fonction** dans la phrase. Pour la trouver, il suffit souvent de remettre le nom à leur place.

## Corps

## 1. Les sortes de pronoms

| Nature | Exemples |
| --- | --- |
| Personnels | je, tu, il, elle, nous, vous, ils, me, te, le, la, les, lui, leur, eux, en, y, soi |
| Démonstratifs | ce, ceci, cela, ça, celui, celle, ceux, celles |
| Possessifs | le mien, la tienne, les siens, le nôtre, les leurs |
| Relatifs | qui, que, quoi, dont, où, lequel, auquel, duquel |
| Interrogatifs | qui ? que ? quoi ? lequel ? |
| Indéfinis | on, tout, chacun, personne, rien, quelqu’un, nul, l’un, l’autre |

## 2. La méthode

1. Repère le pronom.
2. Cherche le **nom qu’il remplace** (son antécédent).
3. Remets ce nom dans la phrase et pose les questions habituelles : qui est-ce qui ? quoi ? à qui ? où ?

*Je **lui** parle.* → Je parle **à Moussa** → « à qui ? » → COI.

## 3. Les fonctions du pronom

- **Sujet** : toutes les sortes de pronoms peuvent être sujet. *Elles reviendront ce soir. **Chacune** apportera des beignets. Prête-moi une règle, **la mienne** est cassée.*
- **COD** : *le, la, l’, les, me, te, nous, vous*, mais aussi *que*, *cela*, *quelqu’un*… *On **nous** a choisis. L’élève **que** je cherche vient de sortir.*
- **COI** : *lui, leur, en, y*, ou un pronom après une préposition. *Je **lui** parle* (à lui). *J’**en** rêve* (de cela). *Je pense **à eux**.*
- **COS** : *On **lui** a confié la tâche* (à lui ; la tâche est COD).
- **Complément du nom** : *dont* et un pronom après « de ». *Le village **dont** je connais le chef* (le chef du village). *Un cadeau **pour elle**.*
- **Complément circonstanciel** : *où*, *y*, *en*, ou un pronom après une préposition. *Le quartier **où** il habite. J’**y** vais* (au marché). *Il n’y a pas mieux que **chez soi**.*

## 4. Le pronom personnel change de forme selon sa fonction

| Fonction | 3e personne du singulier | 3e personne du pluriel |
| --- | --- | --- |
| Sujet | il, elle | ils, elles |
| COD | le, la, l’ | les |
| COI ou COS sans préposition | lui | leur |
| Après une préposition | lui, elle | eux, elles |

**Attention** : *leur* devant un verbe est un **pronom** et ne prend **jamais de s** : *Je **leur** parle.* Devant un nom, c’est un adjectif possessif qui s’accorde : ***leurs** cahiers*.

## À retenir

```json
[
  {"notion": "Pronom", "essentiel": "Il remplace un nom ou un groupe nominal (son antécédent) et a une fonction comme lui"},
  {"notion": "Méthode", "essentiel": "Remettre le nom à la place du pronom, puis poser les questions habituelles"},
  {"notion": "Formes du pronom personnel", "essentiel": "Sujet : il, ils ; COD : le, la, les ; COI ou COS : lui, leur"},
  {"notion": "En, y, dont, où", "essentiel": "En et dont remplacent un groupe avec « de » ; y et où indiquent souvent un lieu"},
  {"notion": "Leur", "essentiel": "Pronom devant un verbe : jamais de s ; adjectif possessif devant un nom : s’accorde"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque pronom à sa nature.",
    "donnees": {"gauche": ["le mien", "celui-ci", "dont", "chacun", "nous"], "droite": ["pronom relatif", "pronom personnel", "pronom démonstratif", "pronom indéfini", "pronom possessif"]},
    "reponse": {"le mien": "pronom possessif", "celui-ci": "pronom démonstratif", "dont": "pronom relatif", "chacun": "pronom indéfini", "nous": "pronom personnel"},
    "corrige": "le mien : possessif ; celui-ci : démonstratif ; dont : relatif ; chacun : indéfini ; nous : personnel.",
    "indice": "Relis le tableau des sortes de pronoms."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle est la fonction du pronom entre guillemets ?",
    "donnees": {"questions": [
      {"q": "Les mangues ? Je « les » ai cueillies ce matin.", "choix": ["sujet", "COD", "COI"]},
      {"q": "Mon grand-père ? Je « lui » téléphone chaque soir.", "choix": ["COD", "COI", "sujet"]},
      {"q": "Le marché ? J’« y » vais demain.", "choix": ["COD", "CC de lieu", "complément du nom"]},
      {"q": "C’est un ami « dont » je connais le père.", "choix": ["complément du nom", "COD", "sujet"]},
      {"q": "« Celle-ci » coûte moins cher.", "choix": ["COD", "sujet", "COI"]}
    ]},
    "reponse": [1, 1, 1, 0, 1],
    "corrige": "1. COD : j’ai cueilli les mangues. 2. COI : je téléphone à mon grand-père. 3. CC de lieu : je vais au marché. 4. Complément du nom : je connais le père de cet ami. 5. Sujet : qu’est-ce qui coûte moins cher ?",
    "indice": "Remplace le pronom par le nom qu’il représente, puis pose la question."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le pronom qui convient.",
    "donnees": {"questions": [
      {"q": "Les élèves attendent : le directeur (…) parle.", "choix": ["les", "leur", "leurs"]},
      {"q": "Fatou est malade ; je vais (…) rendre visite.", "choix": ["la", "lui", "elle"]},
      {"q": "Ces cahiers ? Je (…) ai rangés.", "choix": ["leur", "les", "lui"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. leur : parler à eux (COI), sans s. 2. lui : rendre visite à Fatou (COI). 3. les : j’ai rangé les cahiers (COD).",
    "indice": "Le verbe se construit-il avec « à » (lui, leur) ou sans préposition (le, la, les) ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Je leurs donne du pain », l’orthographe de « leurs » est correcte.",
      "Dans « Le quartier où il habite est calme », « où » est complément circonstanciel de lieu.",
      "Un pronom possessif ne peut jamais être sujet.",
      "Dans « On lui a confié la clé », « lui » est complément d’objet second."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : devant un verbe, le pronom « leur » ne prend jamais de s. 2. Vrai : il habite dans ce quartier. 3. Faux : « La mienne est cassée » : sujet. 4. Vrai : « la clé » est COD, « lui » (à lui) est COS.",
    "indice": "Relis l’encadré « Attention » sur le mot « leur »."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Réécris ce texte en remplaçant les noms répétés par des pronoms, puis donne la fonction de chaque pronom : « Mamadou a reçu une lettre. Mamadou lit la lettre à ses parents. Ses parents remercient Mamadou. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Texte possible : « Mamadou a reçu une lettre. Il la lit à ses parents. Ceux-ci le remercient. » (ou « Ils le remercient »). Fonctions : « Il » est sujet de « lit » ; « la » est COD de « lit » (la lettre) ; « Ceux-ci » (ou « Ils ») est sujet de « remercient » ; « le » est COD de « remercient » (Mamadou). On peut aussi écrire « Il leur lit la lettre » : « leur » est alors COS.",
    "indice": "Choisis la forme du pronom selon la fonction : sujet (il), COD (le, la), COI ou COS (lui, leur)."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les fonctions du pronom ».
- Rédaction originale, aucun passage recopié. Le tableau des formes du pronom personnel selon la fonction est ajouté pour l’accord de « leur ».

## Points à vérifier

```json
[
  "Les pronoms « en » et « y » (pronoms adverbiaux) sont-ils vus en 5ème, ou seulement en 4ème avec la pronominalisation ?",
  "Le cahier range-t-il « dont » complément du nom parmi les fonctions du pronom, comme Nomad ?"
]
```
