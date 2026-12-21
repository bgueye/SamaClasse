# L’API : les sons consonnes (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 2 « L’API : les sons consonnes » (`chapitre_id` 881)
- Statut prévu : `a_verifier`

## Titre

L’alphabet phonétique : les sons consonnes

## Objectifs

- Reconnaître et noter les sons consonnes du français avec l’API
- Distinguer les consonnes sourdes et sonores qui vont par paires
- Repérer les différentes graphies d’un même son consonne
- Connaître les trois semi-voyelles

## Introduction

« Cinéma », « sac », « leçon », « poisson » et « attention » : dans ces cinq mots, on entend le même son [s], écrit de cinq façons différentes. Et la lettre « g » ne se prononce pas pareil dans « gare » et dans « girafe ». L’API permet de noter chaque son consonne sans hésiter.

## Corps

## 1. Les sons consonnes

Pour prononcer une consonne, l’air rencontre un **obstacle** : les lèvres, la langue, les dents.

| Son | Exemples | Graphies fréquentes |
| --- | --- | --- |
| [p] | pain, nappe | p, pp |
| [b] | bol, abbé | b, bb |
| [t] | table, patte, thé | t, tt, th |
| [d] | dent, addition | d, dd |
| [k] | car, quatre, kilo, chorale | c, qu, k, ch |
| [g] | gare, guerre, bague | g, gu |
| [f] | feu, photo, effort | f, ph, ff |
| [v] | vélo, wagon | v, w |
| [s] | sac, cinéma, leçon, poisson, attention | s, ss, c (devant e, i), ç, t (devant ion) |
| [z] | zèbre, rose, deuxième | z, s entre deux voyelles, x |
| [ʃ] | chat, short | ch, sh |
| [ʒ] | jardin, girafe, pigeon | j, g (devant e, i), ge |
| [l] | lune, aller | l, ll |
| [r] | rat, terre | r, rr |
| [m] | maman, homme | m, mm |
| [n] | nez, année | n, nn |
| [ɲ] | montagne, oignon | gn |

## 2. Les paires sourde et sonore

Certaines consonnes vont par **paires** : elles se prononcent de la même façon, sauf que les cordes vocales **vibrent** pour la sonore. Pose la main sur ta gorge et dis [f] puis [v] : tu sens la vibration pour [v].

| Sourde | Sonore |
| --- | --- |
| [p] pain | [b] bain |
| [t] tôt | [d] dos |
| [k] car | [g] gare |
| [f] fer | [v] ver |
| [s] poisson | [z] poison |
| [ʃ] chou | [ʒ] joue |

Confondre les deux change le sens du mot : **poisson** [pwasɔ̃] n’est pas **poison** [pwazɔ̃].

## 3. La lettre c et la lettre g

- **c** se prononce [k] devant a, o, u (car, col, cube) et [s] devant e, i, y (cerise, cinéma). Pour avoir [s] devant a, o, u, on ajoute une cédille : **ç** (leçon, garçon, reçu).
- **g** se prononce [g] devant a, o, u (gare, gomme, légume) et [ʒ] devant e, i, y (genou, girafe). Pour avoir [g] devant e ou i, on ajoute un **u** : guerre, guide. Pour avoir [ʒ] devant a ou o, on ajoute un **e** : pigeon, il mangeait.

## 4. Les semi-voyelles

Trois sons sont entre la voyelle et la consonne :

| Son | Exemples |
| --- | --- |
| [j] | yeux, pied, fille, travail |
| [w] | oui, roi (oi se prononce [wa]) |
| [ɥ] | nuit, huile |

## À retenir

```json
[
  {"notion": "Son consonne", "essentiel": "L’air rencontre un obstacle : [p], [t], [k], [s], [ʃ], [ʒ]…"},
  {"notion": "Plusieurs graphies", "essentiel": "[s] : s, ss, c, ç, t ; [k] : c, qu, k ; [f] : f, ph"},
  {"notion": "Sourde et sonore", "essentiel": "[p]/[b], [t]/[d], [k]/[g], [f]/[v], [s]/[z], [ʃ]/[ʒ] : la sonore fait vibrer la gorge"},
  {"notion": "c et g", "essentiel": "Devant e, i : c = [s], g = [ʒ] ; ç et ge, gu pour changer le son"},
  {"notion": "Semi-voyelles", "essentiel": "[j] (yeux), [w] (oui), [ɥ] (nuit)"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces mots selon le son que l’on entend : cinéma, rose, leçon, zèbre, poisson, deuxième.",
    "donnees": {"categories": {"s": "On entend [s]", "z": "On entend [z]"}},
    "reponse": {"s": ["cinéma", "leçon", "poisson"], "z": ["rose", "zèbre", "deuxième"]},
    "corrige": "[s] : cinéma (c devant i), leçon (ç), poisson (ss). [z] : rose (s entre deux voyelles), zèbre (z), deuxième (x).",
    "indice": "Un seul s entre deux voyelles se prononce [z]."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque consonne sourde à la consonne sonore qui forme une paire avec elle.",
    "donnees": {"gauche": ["[p]", "[t]", "[f]", "[k]", "[ʃ]"], "droite": ["[g]", "[v]", "[ʒ]", "[b]", "[d]"]},
    "reponse": {"[p]": "[b]", "[t]": "[d]", "[f]": "[v]", "[k]": "[g]", "[ʃ]": "[ʒ]"},
    "corrige": "[p]/[b] (pain, bain), [t]/[d] (tôt, dos), [f]/[v] (fer, ver), [k]/[g] (car, gare), [ʃ]/[ʒ] (chou, joue).",
    "indice": "Dis les deux sons en posant la main sur ta gorge."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’orthographe correcte.",
    "donnees": {"questions": [
      {"q": "Le petit ... joue dans la cour.", "choix": ["garcon", "garçon", "garsson"]},
      {"q": "Il porte une ... à son doigt.", "choix": ["bage", "bague", "bagge"]},
      {"q": "Nous ... du riz chaque jour.", "choix": ["mangons", "mangeons", "manjons"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. garçon : la cédille donne [s] devant o. 2. bague : le u garde le son [g] devant e. 3. mangeons : le e garde le son [ʒ] devant o.",
    "indice": "Pense à la cédille et aux lettres u ou e ajoutées après g."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Dans « photo », le son [f] s’écrit ph.", "Dans « girafe », la lettre g se prononce [g].", "« Poisson » et « poison » se prononcent de la même façon.", "Dans « montagne », on entend le son [ɲ].", "Dans « quatre », le son [k] s’écrit qu."]},
    "reponse": [true, false, false, true, true],
    "corrige": "1. Vrai. 2. Faux : devant i, g se prononce [ʒ]. 3. Faux : [s] dans poisson, [z] dans poison. 4. Vrai : gn note [ɲ]. 5. Vrai.",
    "indice": "Regarde la lettre qui suit c ou g."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un élève a écrit : « Le poison nage dans la rivière » et « Mon frère a cagné le match ». Explique ses deux erreurs à l’aide des sons sourds et sonores, puis corrige les phrases.",
    "donnees": null,
    "reponse": null,
    "corrige": "1. « poison » contient [z] ; l’animal qui nage est le poisson, avec [s] (ss). 2. « cagné » contient [k] ; le verbe est « gagner », avec [g]. L’élève a confondu des consonnes d’une même paire ([s]/[z], [k]/[g]). Phrases corrigées : « Le poisson nage dans la rivière. » « Mon frère a gagné le match. »",
    "indice": "Cherche les paires [s]/[z] et [k]/[g]."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « L’API : les sons consonnes ».
- Rédaction originale. La page de la source n’a aucun texte lisible : son cours est une image. Toute la leçon est donc rédigée sans source, d’après les signes usuels de l’API.

## Points à vérifier

```json
[
  "Le cahier présente-t-il les semi-voyelles dans ce chapitre ou dans celui des voyelles ?",
  "La notion de consonnes sourdes et sonores est-elle vue en 6ème ?"
]
```
