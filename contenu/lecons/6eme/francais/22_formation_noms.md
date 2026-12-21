# La formation des noms (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 22 « La formation des noms » (`chapitre_id` 901)
- Statut prévu : `a_verifier`

## Titre

La formation des noms

## Objectifs

- Distinguer radical, préfixe et suffixe
- Savoir ce qu’est la dérivation
- Former des noms à partir d’un verbe, d’un adjectif ou d’un autre nom
- Ne pas confondre les noms et les adverbes en -ment

## Introduction

« Laver » donne « le lavage » ; « beau » donne « la beauté » ; « pêche » donne « le pêcheur ». En ajoutant quelques lettres à un mot, on en fabrique un nouveau. Cette façon de former des mots s’appelle la **dérivation**.

## Corps

## 1. Radical, préfixe, suffixe

- Le **radical** est la partie principale du mot, qui porte son sens : *lav-* dans *laver, lavage, lavable*.
- Le **préfixe** se place **avant** le radical : ***re**faire, **dé**coudre*.
- Le **suffixe** se place **après** le radical : *lav**age**, beau**té***.

Les mots formés sur le même radical forment une **famille de mots** : *terre, terrain, enterrer, souterrain*.

## 2. Former un nom à partir d’un verbe

| Suffixe | Sens | Exemples |
| --- | --- | --- |
| -age | l’action | laver → le lavage ; convoyer → le convoyage |
| -ment | l’action ou son résultat | changer → le changement ; enseigner → l’enseignement |
| -tion, -sion | l’action | réparer → la réparation ; décider → la décision |
| -eur, -euse | celui ou celle qui fait l’action | pêcher → le pêcheur ; vendre → la vendeuse |
| -oir, -oire | l’instrument, le lieu | arroser → l’arrosoir ; dormir → le dortoir |

## 3. Former un nom à partir d’un adjectif

| Suffixe | Exemples |
| --- | --- |
| -té, -ité | beau → la beauté ; propre → la propreté ; rapide → la rapidité ; identique → l’identité |
| -esse | riche → la richesse ; sage → la sagesse ; jeune → la jeunesse |
| -eur | blanc → la blancheur ; grand → la grandeur ; doux → la douceur |
| -ise | gourmand → la gourmandise ; franc → la franchise |

Ces noms désignent souvent une **qualité** : ce sont des noms **abstraits**.

## 4. Former un nom à partir d’un autre nom

| Suffixe | Sens | Exemples |
| --- | --- | --- |
| -ier, -ière | le métier, l’arbre, le contenant | le jardin → le jardinier ; la banane → le bananier ; la salade → le saladier |
| -iste | le métier, l’activité | la dent → le dentiste ; le taxi → le taxiste |
| -ette, -on | le diminutif (plus petit) | la maison → la maisonnette ; le chat → le chaton |
| -ée | le contenu | la cuillère → la cuillerée ; la bouche → la bouchée |

## 5. Attention aux mots en -ment

Tous les mots en **-ment** ne sont pas des noms :
- formé sur un **verbe**, c’est un **nom** : *le changement* (de changer), *un logement* (de loger) ;
- formé sur un **adjectif**, c’est un **adverbe** : *lentement* (de lent), *rapidement* (de rapide).

Le nom peut être précédé d’un déterminant (*le changement*) ; l’adverbe, non.

## À retenir

```json
[
  {"notion": "Dérivation", "essentiel": "Former un mot en ajoutant un préfixe (avant) ou un suffixe (après) au radical"},
  {"notion": "Nom formé sur un verbe", "essentiel": "-age, -ment, -tion, -eur : lavage, changement, réparation, pêcheur"},
  {"notion": "Nom formé sur un adjectif", "essentiel": "-té, -esse, -eur, -ise : beauté, richesse, douceur, gourmandise"},
  {"notion": "Nom formé sur un nom", "essentiel": "-ier, -iste, -ette, -ée : jardinier, dentiste, maisonnette, cuillerée"},
  {"notion": "Mots en -ment", "essentiel": "Sur un verbe : nom (le changement) ; sur un adjectif : adverbe (lentement)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque verbe au nom qui en est dérivé.",
    "donnees": {"gauche": ["nager", "récolter", "arroser", "construire", "danser"], "droite": ["la construction", "le danseur", "l’arrosoir", "le nageur", "la récolte"]},
    "reponse": {"nager": "le nageur", "récolter": "la récolte", "arroser": "l’arrosoir", "construire": "la construction", "danser": "le danseur"},
    "corrige": "nager → le nageur ; récolter → la récolte ; arroser → l’arrosoir ; construire → la construction ; danser → le danseur.",
    "indice": "Cherche le mot qui a le même radical."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Forme un nom à partir de chaque adjectif, dans l’ordre : propre, sage, doux, gentil, fier.",
    "donnees": null,
    "reponse": ["la propreté", "la sagesse", "la douceur", "la gentillesse", "la fierté"],
    "corrige": "propre → la propreté (-té) ; sage → la sagesse (-esse) ; doux → la douceur (-eur) ; gentil → la gentillesse (-esse) ; fier → la fierté (-té).",
    "indice": "Utilise les suffixes -té, -esse, -eur."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots en -ment : le département, doucement, le battement, joyeusement, l’habillement, facilement.",
    "donnees": {"categories": {"nom": "Nom (formé sur un verbe ou un nom)", "adverbe": "Adverbe (formé sur un adjectif)"}},
    "reponse": {"nom": ["le département", "le battement", "l’habillement"], "adverbe": ["doucement", "joyeusement", "facilement"]},
    "corrige": "Noms (avec un déterminant) : le département, le battement (de battre), l’habillement (de habiller). Adverbes (sur un adjectif) : doucement (doux), joyeusement (joyeux), facilement (facile).",
    "indice": "Peut-on mettre « le » devant ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le nom formé correctement.",
    "donnees": {"questions": [
      {"q": "Celui qui conduit un taxi est un :", "choix": ["taxiste", "taxieur", "taxier"]},
      {"q": "L’arbre qui donne des oranges est un :", "choix": ["orangier", "oranger", "orangiste"]},
      {"q": "Le contenu d’une assiette est une :", "choix": ["assiettée", "assiettage", "assiettier"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. taxiste (-iste : le métier). 2. oranger (-er, comme le pommier ; on dit « un oranger »). 3. assiettée (-ée : le contenu).",
    "indice": "-iste pour le métier, -ée pour le contenu."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Trouve quatre mots de la famille de « terre » et souligne (en majuscules) le préfixe ou le suffixe de chacun. Dis ensuite lesquels sont des noms.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemples : terrAIN (nom), terrIER (nom), ENterrER (verbe, préfixe en- et terminaison -er), SOUterrAIN (adjectif ou nom ; préfixe sou-, de « sous »), atterrISSAGE (nom), terrASSE (nom). Toute réponse juste est acceptée ; le radical commun est « terr- ».",
    "indice": "Pense à un trou d’animal, à un champ de football, à un avion qui se pose."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « La formation des noms ».
- Rédaction originale, aucun passage recopié ; la dérivation, les suffixes -age, -tion, -ment, -eur, -té, -ité et l’avertissement sur les mots en -ment suivent la source.
- Les trois schémas de la source (nom formé sur un nom, un verbe, un adjectif) sont des images illisibles : les tableaux correspondants sont rédigés sans source.

## Points à vérifier

```json
[
  "Le cahier présente-t-il la famille de mots dans ce chapitre ?",
  "L’exercice 4 : « oranger » ou « orangier » ? Les deux existent, « oranger » est la forme usuelle."
]
```
