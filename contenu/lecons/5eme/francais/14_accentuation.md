# L’accentuation (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 14 « L’accentuation » (`chapitre_id` 666)
- Statut prévu : `a_verifier`

## Titre

L’accentuation

## Objectifs

- Connaître les trois accents et le tréma, et leur rôle
- Choisir entre é et è selon la syllabe
- Savoir quand on ne met pas d’accent sur le e
- Distinguer les homonymes grâce à l’accent : a / à, ou / où, du / dû, la / là

## Introduction

« Il a été à la mer. » Sur cinq petits mots, trois portent ou non un accent qui change tout : *a* et *à*, *la* et *là*… En français, les accents ne sont pas une décoration : ils indiquent une **prononciation** ou permettent de **distinguer deux mots**.

## Corps

## 1. L’accent aigu ( ´ )

Il se met **seulement sur le e**. Il note le son **[e] fermé** : *été, élève, éviter, bébé.*

## 2. L’accent grave ( ` )

- Sur le **e**, il note le son **[ɛ] ouvert** : *père, très, chèvre.*
- Sur le **a** et le **u**, il ne change pas le son mais **distingue deux mots** :
  - *a* (verbe avoir : il **a**) / *à* (préposition : il va **à** Thiès) ;
  - *la* (article : **la** case) / *là* (lieu : reste **là**) ;
  - *ou* (= ou bien : riz **ou** mil) / *où* (lieu ou question : **où** vas-tu ?).

**Astuce** : si on peut remplacer par *avait*, on écrit *a* ; sinon *à*. Si on peut remplacer par *ou bien*, on écrit *ou* ; sinon *où*.

## 3. L’accent circonflexe ( ^ )

Il peut se mettre sur **a, e, i, o, u**.

- Il rappelle souvent une **lettre disparue**, le plus souvent un *s* : *forêt* (forestier), *hôpital* (hospitalier), *fête* (festival), *tête*, *château*.
- Il distingue certains mots : *du* (article) / *dû* (participe de devoir) ; *sur* (préposition) / *sûr* (certain) ; *mur* / *mûr* (fruit mûr).
- Sur le e, il note généralement un [ɛ] ouvert : *fête, rêve.*

## 4. Le tréma ( ¨ )

Il se met sur **e, i, u** pour indiquer que la voyelle se prononce **séparément** de celle qui la précède : *maïs, naïf, Noël, héroïne, aïeul.* Sans tréma, *mais* et *maïs* se confondraient.

## 5. Quand ne pas mettre d’accent sur le e

On ne met **pas d’accent** sur le e, même s’il se prononce [e] ou [ɛ] :

- devant une **consonne double** : *lettre, terre, belle, effort* ;
- devant **x** : *exercice, examen* ;
- quand le e est suivi d’une **consonne prononcée dans la même syllabe** : *mer, merci, sel, cher, ses-ter*.

**Comment choisir entre é et è ?** On découpe le mot en syllabes :

- syllabe qui **se termine par le e** : *é* (é-té, cé-lé-brer) ;
- e suivi d’un **e muet** dans la syllabe suivante : *è* (pè-re, chè-vre, il sè-me).

## À retenir

```json
[
  {"notion": "Accent aigu", "essentiel": "Seulement sur e, son [e] fermé : été, élève"},
  {"notion": "Accent grave", "essentiel": "Sur e : son [ɛ] (père) ; sur a et u : distingue a / à, la / là, ou / où"},
  {"notion": "Accent circonflexe", "essentiel": "Souvent un s disparu (forêt, hôpital) ; distingue du / dû, sur / sûr"},
  {"notion": "Tréma", "essentiel": "La voyelle se prononce séparément : maïs, naïf, Noël"},
  {"notion": "Pas d’accent", "essentiel": "Devant une consonne double, devant x, ou une consonne prononcée dans la même syllabe : lettre, examen, merci"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque signe à son rôle.",
    "donnees": {"gauche": ["accent aigu", "accent grave sur a", "accent circonflexe", "tréma"], "droite": ["prononcer une voyelle séparément", "rappelle souvent un s disparu", "distinguer à de a", "note le son [e] fermé"]},
    "reponse": {"accent aigu": "note le son [e] fermé", "accent grave sur a": "distinguer à de a", "accent circonflexe": "rappelle souvent un s disparu", "tréma": "prononcer une voyelle séparément"},
    "corrige": "Aigu : [e] fermé (été). Grave sur a : distingue la préposition à du verbe a. Circonflexe : souvent un s disparu (forêt, forestier). Tréma : maïs se prononce ma-ïs.",
    "indice": "Relis les quatre premières parties de la leçon."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Mon frère (…) acheté un vélo.", "choix": ["a", "à"]},
      {"q": "Nous allons (…) Kaolack.", "choix": ["a", "à"]},
      {"q": "Veux-tu du thé (…) du café ?", "choix": ["ou", "où"]},
      {"q": "(…) as-tu rangé mon cahier ?", "choix": ["Ou", "Où"]},
      {"q": "Pose le sac (…), près de la porte.", "choix": ["la", "là"]}
    ]},
    "reponse": [0, 1, 0, 1, 1],
    "corrige": "1. a : on peut dire « avait acheté ». 2. à : préposition. 3. ou : ou bien. 4. Où : question sur le lieu. 5. là : indique un lieu.",
    "indice": "Remplace par « avait » ou par « ou bien » pour vérifier."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots selon qu’ils prennent un accent sur le premier e ou non : « lettre », « élève », « merci », « été », « exercice », « terre ».",
    "donnees": {"categories": {"accent": "Avec accent", "sans": "Sans accent"}},
    "reponse": {"accent": ["élève", "été"], "sans": ["lettre", "merci", "exercice", "terre"]},
    "corrige": "Avec accent : élève, été (le e termine la syllabe). Sans accent : lettre et terre (consonne double), merci (consonne r prononcée dans la même syllabe : mer-ci), exercice (devant x).",
    "indice": "Regarde la lettre qui suit le e : une consonne double, un x, ou une consonne dans la même syllabe ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "L’accent circonflexe de « hôpital » rappelle un s, comme dans « hospitalier ».",
      "On écrit « Il a payé tout ce qu’il a du ».",
      "Le mot « maïs » prend un tréma pour qu’on ne le lise pas comme « mais ».",
      "L’accent aigu peut se placer sur le a."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai. 2. Faux : participe passé de devoir, on écrit « dû ». 3. Vrai. 4. Faux : l’accent aigu ne se place que sur le e.",
    "indice": "« Du » sans accent est un article ; le participe passé de « devoir » en prend un."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Recopie cette phrase en ajoutant les accents et le tréma qui manquent, puis justifie trois de tes choix : « La foret ou mon pere a ete chercher du bois est la-bas, a cote du lac ; il est sur que le mais y pousse bien. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Phrase corrigée : « La forêt où mon père a été chercher du bois est là-bas, à côté du lac ; il est sûr que le maïs y pousse bien. » Justifications possibles : forêt, circonflexe d’un s disparu (forestier) ; où, lieu, pas « ou bien » ; père, è devant une syllabe avec e muet ; a été : « a » verbe avoir (avait été), « été » é en fin de syllabe ; là-bas, lieu ; à côté, préposition et circonflexe ; sûr, certain, différent de « sur » ; maïs, tréma pour prononcer ma-ïs et ne pas lire « mais ».",
    "indice": "Pour chaque mot, demande-toi : quel son ? quel mot de la même famille ? quel homonyme ?"
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « L’accentuation ».
- Rédaction originale, aucun passage recopié. Nomad écrit que l’accent aigu ne se place jamais devant une suite de consonnes ; la leçon donne la règle plus précise de la syllabe. La règle é / è par la syllabe et les homonymes ou / où, sur / sûr sont ajoutés.

## Points à vérifier

```json
[
  "Le cahier donne-t-il la règle de la syllabe (é en fin de syllabe, è devant un e muet) en 5ème ?"
]
```
