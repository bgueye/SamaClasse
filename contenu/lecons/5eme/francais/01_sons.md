# Les sons (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 1 « Les sons » (`chapitre_id` 653)
- Statut prévu : `a_verifier`

## Titre

Les sons du français

## Objectifs

- Savoir ce qu’est l’alphabet phonétique international (API)
- Distinguer voyelles, consonnes et semi-voyelles
- Distinguer les voyelles proches : [e] et [ɛ], [o] et [ɔ], [ø] et [œ]
- Savoir qu’un même son peut s’écrire de plusieurs façons

## Introduction

On écrit « eau », « au », « o » et « ô », mais on prononce partout le même son. À l’inverse, la lettre « e » se prononce différemment dans « été », « mère » et « le ». L’écrit et l’oral ne se correspondent donc pas toujours. Pour noter exactement les sons, on utilise l’**alphabet phonétique international** (API), qu’on trouve dans les dictionnaires, entre crochets.

## Corps

## 1. Lettres et sons

- Une **lettre** s’écrit ; un **son** s’entend.
- Le français a 26 lettres, mais environ **36 sons**.
- Dans l’API, chaque son a un seul signe, toujours le même, placé entre **crochets** : *chat* se note [ʃa], *eau* se note [o].

Un son peut s’écrire de plusieurs façons : le son [ɛ̃] s’écrit *in* (lapin), *ain* (pain), *ein* (peinture), *im* (timbre), *un* (lundi, pour beaucoup de locuteurs).

## 2. Les trois familles de sons

**Les voyelles** : l’air sort librement par la bouche (ou aussi par le nez). On en compte 16.

- Voyelles **orales** : [i] (lit), [e] (blé), [ɛ] (mère), [a] (patte), [ɑ] (pâte), [ɔ] (porte), [o] (rose), [u] (fou), [y] (rue), [ø] (feu), [œ] (peur), [ə] (le).
- Voyelles **nasales** (l’air passe aussi par le nez) : [ɑ̃] (enfant), [ɛ̃] (pain), [ɔ̃] (bonbon), [œ̃] (brun).

**Les consonnes** : l’air rencontre un obstacle (lèvres, dents, langue). On en compte 17 : [p], [b], [t], [d], [k] (car, quatre), [g] (gare), [f], [v], [s] (sel, ceci, leçon), [z] (zéro, rose), [ʃ] (chat), [ʒ] (jour, gilet), [m], [n], [ɲ] (montagne), [l], [ʁ] (rue).

**Les semi-voyelles** (ou semi-consonnes) : elles sont entre voyelle et consonne, toujours prononcées avec une autre voyelle. Il y en a 3 : [j] (fille, yeux, pied), [w] (oui, roi), [ɥ] (nuit, lui).

## 3. Les voyelles qu’il ne faut pas confondre

Certaines voyelles vont par deux : l’une est **fermée** (la bouche est peu ouverte), l’autre est **ouverte**.

| Fermée | Exemples | Ouverte | Exemples |
| --- | --- | --- | --- |
| [e] | blé, chanter, nez, les | [ɛ] | mère, fête, lait, merci |
| [o] | rose, eau, chaud, dôme | [ɔ] | porte, bol, homme |
| [ø] | feu, deux, heureuse | [œ] | peur, fleur, œuf |

**Pour ne pas confondre é et è** : en fin de syllabe ouverte, on écrit souvent *é* (é-té, cé-lé-bré) ; devant une consonne prononcée dans la même syllabe, on entend [ɛ] et on écrit *è* ou *e* sans accent (mè-re, mer-ci, ses-ter).

Cette différence a du sens : *pêcher* (le poisson) et *pécher* (commettre une faute) ; *jeune* (pas vieux, [œ]) et *jeûne* (le carême, [ø]).

## 4. Les sons qui s’écrivent de plusieurs façons

- [s] : *s* (sel), *ss* (poisson), *c* devant e, i (ceci), *ç* (leçon), *t* devant i (patience).
- [k] : *c* (car), *qu* (quatre), *k* (kilo), *ch* (chorale).
- [ʒ] : *j* (jour), *g* devant e, i (gilet), *ge* devant a, o (pigeon).
- [o] : *o*, *ô*, *au*, *eau*.

## À retenir

```json
[
  {"notion": "API", "essentiel": "Alphabet phonétique international : un signe par son, noté entre crochets, par exemple [ʃa] pour chat"},
  {"notion": "Voyelles", "essentiel": "L’air passe librement ; orales (i, é, è, a, o, ou, u…) ou nasales (an, in, on, un)"},
  {"notion": "Consonnes", "essentiel": "L’air rencontre un obstacle : [p], [b], [t], [s], [ʃ], [ʒ]…"},
  {"notion": "Semi-voyelles", "essentiel": "[j] fille, [w] oui, [ɥ] nuit : toujours prononcées avec une voyelle"},
  {"notion": "Voyelles par paires", "essentiel": "Fermée / ouverte : [e] blé / [ɛ] mère ; [o] rose / [ɔ] porte ; [ø] feu / [œ] peur"},
  {"notion": "Un son, plusieurs écritures", "essentiel": "[s] s, ss, c, ç ; [k] c, qu, k ; [o] o, au, eau"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Dans l’API, les sons sont notés entre :", "choix": ["guillemets", "parenthèses", "crochets"]},
      {"q": "Le son [ɔ̃] est une voyelle :", "choix": ["orale", "nasale", "semi-voyelle"]},
      {"q": "Le son [w] de « oui » est :", "choix": ["une voyelle", "une consonne", "une semi-voyelle"]},
      {"q": "Dans « chat », le son [ʃ] est :", "choix": ["une consonne", "une voyelle", "une semi-voyelle"]}
    ]},
    "reponse": [2, 1, 2, 0],
    "corrige": "1. Crochets, par exemple [ʃa]. 2. [ɔ̃] (bonbon) est nasale : l’air passe aussi par le nez. 3. [w] est une semi-voyelle. 4. [ʃ] est une consonne : l’air rencontre un obstacle.",
    "indice": "Relis les trois familles de sons dans « À retenir »."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots selon le son de la syllabe en gras, [e] fermé ou [ɛ] ouvert : « été », « mère », « nez », « fête », « chanter », « lait ».",
    "donnees": {"categories": {"ferme": "[e] fermé", "ouvert": "[ɛ] ouvert"}},
    "reponse": {"ferme": ["été", "nez", "chanter"], "ouvert": ["mère", "fête", "lait"]},
    "corrige": "[e] fermé : été, nez, chanter (terminaison -er). [ɛ] ouvert : mère, fête, lait.",
    "indice": "Prononce le mot lentement : la bouche est-elle peu ouverte (blé) ou plus ouverte (mère) ?"
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque son à un mot qui le contient.",
    "donnees": {"gauche": ["[ʃ]", "[ʒ]", "[ɲ]", "[ɥ]", "[ɑ̃]"], "droite": ["nuit", "montagne", "enfant", "gilet", "chèvre"]},
    "reponse": {"[ʃ]": "chèvre", "[ʒ]": "gilet", "[ɲ]": "montagne", "[ɥ]": "nuit", "[ɑ̃]": "enfant"},
    "corrige": "[ʃ] chèvre ; [ʒ] gilet (g devant i) ; [ɲ] montagne (gn) ; [ɥ] nuit ; [ɑ̃] enfant (en, an).",
    "indice": "Cherche dans chaque mot les lettres qui écrivent le son : ch, g, gn, ui, en."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « poisson », « leçon » et « ceci », on entend le même son [s].",
      "« Eau », « au » et « ô » s’écrivent différemment mais se prononcent [o].",
      "« Pêcher » et « pécher » se prononcent exactement de la même façon.",
      "Le français a autant de sons que de lettres."
    ]},
    "reponse": [true, true, false, false],
    "corrige": "1. Vrai : ss, ç et c devant e, i notent [s]. 2. Vrai. 3. Faux : pêcher a un [ɛ] ouvert, pécher un [e] fermé. 4. Faux : 26 lettres pour environ 36 sons.",
    "indice": "Un son peut s’écrire de plusieurs façons, et une lettre peut noter plusieurs sons."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Awa écrit « Je vais pécher au fleuve avec mon père. » Explique son erreur en parlant des sons, puis écris la phrase correcte.",
    "donnees": null,
    "reponse": null,
    "corrige": "Awa confond deux voyelles proches. « Pécher » se prononce avec un [e] fermé et veut dire commettre une faute. Pour attraper du poisson, on prononce un [ɛ] ouvert et on écrit « pêcher », avec un accent circonflexe. Phrase correcte : « Je vais pêcher au fleuve avec mon père. »",
    "indice": "Compare la prononciation de la première syllabe et le sens des deux verbes."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les sons » (seule l’introduction est lisible, les tableaux sont des images) ; liste des chapitres du fichier `contenu/sources_lecons/lettres_langues.md`.
- Rédaction originale, aucun passage recopié. Tableaux de l’API et des voyelles par paires rédigés sans source lisible.

## Points à vérifier

```json
[
  "Le cahier donne-t-il tous les signes de l’API, ou seulement les sons difficiles ?",
  "Le son [œ̃] (brun) et la différence [a] / [ɑ] (patte / pâte) sont-ils enseignés, alors que beaucoup de locuteurs ne les distinguent plus ?",
  "Quels sont les « sons voyelles doubles » du titre de Nomad : les paires fermée / ouverte, comme ici, ou autre chose ?"
]
```
