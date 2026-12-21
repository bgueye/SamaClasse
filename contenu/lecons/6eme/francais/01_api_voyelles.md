# L’API : les sons voyelles (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 1 « L’API : les sons voyelles » (`chapitre_id` 880)
- Statut prévu : `a_verifier`

## Titre

L’alphabet phonétique : les sons voyelles

## Objectifs

- Distinguer une lettre et un son
- Savoir ce qu’est l’alphabet phonétique international (API)
- Reconnaître et noter les principaux sons voyelles du français
- Repérer les différentes graphies d’un même son

## Introduction

Dans les mots « eau », « auto » et « mot », on n’écrit pas les mêmes lettres, et pourtant on entend le même son : [o]. À l’inverse, la lettre « e » ne se prononce pas de la même façon dans « le », « fée » et « fête ». Pour noter exactement les sons, les dictionnaires utilisent un alphabet spécial : l’**alphabet phonétique international** (API).

## Corps

## 1. Lettres et sons

- Les **lettres** servent à écrire. L’alphabet français en compte 26.
- Les **sons** sont ce que l’on entend quand on parle. Le français en compte environ 36.

Un même son peut s’écrire de plusieurs façons, et une même lettre peut noter plusieurs sons. Pour éviter toute confusion, on note les sons entre **crochets** avec les signes de l’API : [o], [ɛ], [ã].

Les sons du français se répartissent en trois groupes : les **voyelles**, les **consonnes** et les **semi-voyelles** (ou semi-consonnes).

## 2. Les voyelles orales

On les prononce en laissant passer l’air par la **bouche**.

| Son | Exemples | Graphies fréquentes |
| --- | --- | --- |
| [i] | lit, île, stylo | i, î, y |
| [e] (é fermé) | été, nez, chanter | é, ez, er, et |
| [ɛ] (è ouvert) | mère, fête, lait, neige | è, ê, ai, ei, e + deux consonnes |
| [a] | papa, là, femme | a, à, e (femme) |
| [ɔ] (o ouvert) | porte, robe | o |
| [o] (o fermé) | mot, eau, auto, côte | o, ô, au, eau |
| [u] | loup, où, goût | ou, où, oû |
| [y] | lune, mûr, il eut | u, û, eu (verbe avoir) |
| [ø] (eu fermé) | feu, nœud | eu, œu |
| [œ] (eu ouvert) | fleur, sœur | eu, œu |
| [ə] (e muet) | le, petit, cheval | e |

**Attention** : [u] s’écrit « ou », et [y] s’écrit « u ». Le signe [y] de l’API note donc le son de « lune », et non la lettre y.

## 3. Les voyelles nasales

On les prononce en faisant passer une partie de l’air par le **nez**.

| Son | Exemples | Graphies fréquentes |
| --- | --- | --- |
| [ã] | enfant, champ, temps | an, am, en, em |
| [ɛ̃] | pain, vin, plein, faim | in, im, ain, ein, aim, un (selon les régions) |
| [ɔ̃] | bonbon, ombre | on, om |
| [œ̃] | brun, parfum | un, um |

Devant **m**, **b** et **p**, le **n** devient **m** : ch**am**p, **om**bre, t**em**ps.

## 4. À quoi sert l’API ?

Dans le dictionnaire, la prononciation est donnée entre crochets juste après le mot. Par exemple, « femme » se prononce [fam] : on écrit « e » mais on entend [a].

## À retenir

```json
[
  {"notion": "Lettre et son", "essentiel": "On écrit des lettres, on entend des sons ; un son peut avoir plusieurs graphies"},
  {"notion": "API", "essentiel": "Alphabet phonétique international ; les sons se notent entre crochets : [o], [ã]"},
  {"notion": "Voyelles orales", "essentiel": "L’air passe par la bouche : [i], [e], [ɛ], [a], [o], [u], [y]…"},
  {"notion": "Voyelles nasales", "essentiel": "L’air passe aussi par le nez : [ã], [ɛ̃], [ɔ̃], [œ̃]"},
  {"notion": "Pièges", "essentiel": "[u] s’écrit ou ; [y] s’écrit u ; [o] peut s’écrire o, au, eau"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Le français compte plus de sons que de lettres.", "Dans l’API, le son [u] est celui du mot « lune ».", "Les mots « eau » et « mot » contiennent le même son voyelle.", "Pour prononcer une voyelle nasale, une partie de l’air passe par le nez.", "En API, les sons s’écrivent entre parenthèses."]},
    "reponse": [true, false, true, true, false],
    "corrige": "1. Vrai : environ 36 sons pour 26 lettres. 2. Faux : [u] est le son de « loup » ; celui de « lune » est [y]. 3. Vrai : on entend [o] dans les deux. 4. Vrai. 5. Faux : on les écrit entre crochets.",
    "indice": "Pense à la différence entre « loup » et « lune »."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mot au son voyelle indiqué entre parenthèses.",
    "donnees": {"gauche": ["champ", "bateau (dernière syllabe)", "maison (première syllabe)", "loup", "bonbon"], "droite": ["[u]", "[ɔ̃]", "[ã]", "[ɛ]", "[o]"]},
    "reponse": {"champ": "[ã]", "bateau (dernière syllabe)": "[o]", "maison (première syllabe)": "[ɛ]", "loup": "[u]", "bonbon": "[ɔ̃]"},
    "corrige": "champ : [ã] (am) ; bateau : [o] (eau) ; maison : [ɛ] (ai) ; loup : [u] (ou) ; bonbon : [ɔ̃] (on).",
    "indice": "Prononce chaque mot à voix haute."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots selon le son que l’on entend : pain, enfant, ombre, temps, vin, mouton.",
    "donnees": {"categories": {"an": "[ã] comme dans « enfant »", "in": "[ɛ̃] comme dans « vin »", "on": "[ɔ̃] comme dans « bonbon »"}},
    "reponse": {"an": ["enfant", "temps"], "in": ["pain", "vin"], "on": ["ombre", "mouton"]},
    "corrige": "[ã] : enfant, temps (en, em). [ɛ̃] : pain, vin (ain, in). [ɔ̃] : ombre, mouton (om, on).",
    "indice": "Ce sont trois voyelles nasales : écoute bien la dernière syllabe."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Quel mot contient le son [y] ?", "choix": ["roue", "rue", "rien"]},
      {"q": "Dans « femme », on entend :", "choix": ["[ɛ]", "[e]", "[a]"]},
      {"q": "Quel mot ne contient pas le son [o] ?", "choix": ["chaud", "rose", "porte"]}
    ]},
    "reponse": [1, 2, 2],
    "corrige": "1. rue : [y] s’écrit u. 2. [a] : « femme » se prononce [fam]. 3. porte : on y entend le o ouvert [ɔ] ; chaud et rose contiennent le o fermé [o].",
    "indice": "Prononce lentement chaque mot."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Trouve trois façons différentes d’écrire le son [o], puis trois façons d’écrire le son [ɛ], avec un mot pour chacune.",
    "donnees": null,
    "reponse": null,
    "corrige": "[o] : o (mot, vélo), au (chaud, auto), eau (seau, bateau), ô (côte). [ɛ] : è (mère), ê (fête), ai (lait, maison), ei (neige), e devant deux consonnes (belle). Toute réponse juste est acceptée.",
    "indice": "Pense à « bateau », « chaud » ; puis à « fête », « lait », « neige »."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « L’API : les sons voyelles ».
- Rédaction originale. La source se limite à une phrase (l’API, voyelles, consonnes, semi-voyelles) ; son tableau des voyelles est une image illisible. Les tableaux des voyelles orales et nasales sont donc rédigés sans source, d’après les signes usuels de l’API.

## Points à vérifier

```json
[
  "Le cahier distingue-t-il [e] et [ɛ], [o] et [ɔ], [ø] et [œ], ou seulement les sons les plus fréquents ?",
  "Le cahier présente-t-il [œ̃] (brun) séparément de [ɛ̃] (brin) ? Beaucoup de locuteurs ne les distinguent plus."
]
```
