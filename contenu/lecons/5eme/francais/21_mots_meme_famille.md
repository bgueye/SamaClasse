# Les mots de la même famille (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 21 « Les mots de la même famille » (`chapitre_id` 673)
- Statut prévu : `a_verifier`

## Titre

Les mots de la même famille

## Objectifs

- Savoir ce qu’est une famille de mots et son radical
- Former des mots de la même famille par préfixe, suffixe ou les deux
- Reconnaître les radicaux qui changent de forme
- Se servir de la famille d’un mot pour l’écrire correctement

## Introduction

*Terre, terrain, terrasse, enterrer, terrestre, souterrain* : tous ces mots contiennent **terr-** et ont un rapport avec la terre. Ils forment une **famille de mots**. Connaître la famille d’un mot aide à comprendre son sens et souvent à bien l’écrire.

## Corps

## 1. La famille de mots et le radical

Des mots sont de la **même famille** quand ils sont formés sur le **même radical** et ont un **sens commun**.

Le **radical** est la partie du mot qui porte le sens principal. *chant-er, chant-eur, chant-onner, en-chant-é.*

Les mots d’une même famille peuvent être de **natures différentes** :

- *terre* (nom), *terrestre* (adjectif), *enterrer* (verbe) ;
- *définir* (verbe), *définition* (nom), *défini* (adjectif).

## 2. Comment se forment les mots d’une famille ?

À partir du mot de base, on ajoute :

- un **préfixe** (avant le radical) : *connexion → **inter**connexion ; faire → **dé**faire.*
- un **suffixe** (après le radical) : *pluie → pluv**ieux** ; jardin → jardin**ier**.*
- **les deux** : *peur → **a**peur**er** ; terre → **en**terr**er** ; cour → **dé**cour**ager**.*

## 3. Les radicaux qui changent de forme

Le radical n’a pas toujours la même forme dans toute la famille, souvent parce que certains mots viennent directement du latin.

| Mot de base | Autres mots de la famille |
| --- | --- |
| mer | marin, maritime, amerrir |
| eau | aquatique, aquarium |
| pied | piéton, pédestre |
| œil | oculiste, œillade |
| main | manuel, manier, manucure |
| lait | laitier, lactée |
| cheval | chevalier, équitation (latin equus) |
| pluie | pluvieux, pluvial |

## 4. La famille, une aide pour l’orthographe

Un mot de la famille peut indiquer une **lettre muette** :

- *le chant* → chanter (t) ; *un camp* → camper (p) ; *le bord* → border (d) ;
- *le galop* → galoper (p) ; *le sport* → sportif (t).
- *la forêt* → forestier : l’accent circonflexe rappelle le *s*.

**Attention aux faux amis** : des mots qui se ressemblent ne sont pas toujours de la même famille. *Lait* et *laid* n’ont rien en commun ; *marin* (de la mer) et *mari* (époux) non plus.

## À retenir

```json
[
  {"notion": "Famille de mots", "essentiel": "Mots formés sur le même radical, avec un sens commun"},
  {"notion": "Radical", "essentiel": "Partie qui porte le sens principal : chant- dans chanter, chanteur"},
  {"notion": "Formation", "essentiel": "Préfixe (défaire), suffixe (jardinier) ou les deux (apeurer, enterrer)"},
  {"notion": "Radical variable", "essentiel": "mer / marin, pied / piéton, eau / aquatique"},
  {"notion": "Orthographe", "essentiel": "La famille révèle les lettres muettes : chant / chanter, galop / galoper"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Dans chaque série, trouve le mot qui n’est pas de la même famille.",
    "donnees": {"questions": [
      {"q": "terre, terrasse, terrible, enterrer", "choix": ["terre", "terrasse", "terrible", "enterrer"]},
      {"q": "dent, dentiste, danse, dentaire", "choix": ["dent", "dentiste", "danse", "dentaire"]},
      {"q": "mer, marin, maritime, mairie", "choix": ["mer", "marin", "maritime", "mairie"]}
    ]},
    "reponse": [2, 2, 3],
    "corrige": "1. terrible vient de « terreur », pas de « terre ». 2. danse se prononce presque comme « dent », mais n’a ni le même radical ni le même sens. 3. mairie vient de « maire ».",
    "indice": "Les mots d’une famille ont le même radical et un sens commun."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque mot de base à un mot de sa famille dont le radical a changé.",
    "donnees": {"gauche": ["pied", "eau", "œil", "main", "pluie"], "droite": ["pluvieux", "manuel", "oculiste", "aquatique", "piéton"]},
    "reponse": {"pied": "piéton", "eau": "aquatique", "œil": "oculiste", "main": "manuel", "pluie": "pluvieux"},
    "corrige": "pied → piéton ; eau → aquatique ; œil → oculiste ; main → manuel ; pluie → pluvieux.",
    "indice": "Pense au sens : qu’est-ce qui se rapporte au pied, à l’eau, à l’œil… ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots de la famille de « terre » selon leur nature : « terrain », « terrestre », « enterrer », « terrasse », « atterrir », « souterrain ».",
    "donnees": {"categories": {"nom": "Nom", "verbe": "Verbe", "adjectif": "Adjectif"}},
    "reponse": {"nom": ["terrain", "terrasse"], "verbe": ["enterrer", "atterrir"], "adjectif": ["terrestre", "souterrain"]},
    "corrige": "Noms : terrain, terrasse. Verbes : enterrer, atterrir. Adjectifs : terrestre, souterrain (souterrain peut aussi être un nom : un souterrain).",
    "indice": "Un verbe se termine souvent par -er ou -ir à l’infinitif ; un adjectif peut qualifier un nom (une planète terrestre)."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Grâce à un mot de la même famille, trouve la lettre muette finale.",
    "donnees": {"questions": [
      {"q": "Un cham… de mil (pense à « champêtre »).", "choix": ["champ", "chant", "chan"]},
      {"q": "Le ga… du cheval (pense à « galoper »).", "choix": ["galot", "galop", "galo"]},
      {"q": "Le bor… du fleuve (pense à « border »).", "choix": ["bort", "bord", "bor"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. champ (champêtre). 2. galop (galoper). 3. bord (border).",
    "indice": "Prononce le mot de la famille : la lettre muette s’y entend."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Trouve au moins quatre mots de la famille de « jour » et quatre de la famille de « lait ». Pour chaque mot, indique sa nature et emploie deux d’entre eux dans une même phrase.",
    "donnees": null,
    "reponse": null,
    "corrige": "Famille de « jour » : journée (nom), journal (nom), journalier (adjectif), ajourner (verbe), séjour (nom), aujourd’hui (adverbe), journaliste (nom). Famille de « lait » : laitier (nom ou adjectif), laiterie (nom), laitage (nom), allaiter (verbe), lactée (adjectif : la Voie lactée). Phrase possible : « Chaque journée, le laitier passe devant notre maison. » Vérifie que chaque mot contient le radical et garde un sens lié au mot de base.",
    "indice": "Ajoute des préfixes et des suffixes au radical « jour- » ou « lait- » ; pense aussi à la forme latine « lact- »."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les mots de la même famille ».
- Rédaction originale, aucun passage recopié. Le tableau des radicaux qui changent de forme et l’aide à l’orthographe sont ajoutés.

## Points à vérifier

```json
[
  "Les radicaux savants (aqua-, ocul-, pédestre) sont-ils vus en 5ème ou en 4ème avec les affixes scientifiques ?"
]
```
