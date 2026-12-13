# Hyperonymes et hyponymes (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 17 « Hyperonymes et hyponymes » (`chapitre_id` 56, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

Hyperonymes et hyponymes

## Objectifs

- Définir un hyperonyme et un hyponyme
- Classer des mots du plus général au plus particulier
- Utiliser l’hyperonyme pour éviter une répétition
- Choisir le mot précis pour mieux décrire

## Introduction

Le mil, le maïs, le riz et le sorgho sont des **céréales**. Le mot « céréale » est plus général : il englobe les autres. On dit que « céréale » est un **hyperonyme** et que « mil », « maïs », « riz » et « sorgho » sont ses **hyponymes**. Ces relations entre les mots aident à classer ses idées et à écrire sans répétition.

## Corps

## 1. Définitions

- Un **hyperonyme** est un mot de sens **général**, qui désigne une **catégorie** : *sport, fruit, outil, véhicule, instrument de musique*.
- Un **hyponyme** est un mot de sens **particulier**, qui désigne un **élément** de cette catégorie : *lutte, mangue, daba, charrette, kora*.

On peut dire : « La lutte **est un** sport », « La kora **est un** instrument de musique ». Si la phrase « X est un Y » est vraie, Y est un hyperonyme de X.

Les hyponymes d’un même hyperonyme sont **co-hyponymes** entre eux : *la mangue, la goyave, l’orange* sont des fruits.

## 2. Une chaîne de mots, du général au particulier

Un même mot peut être hyponyme d’un mot et hyperonyme d’un autre :

*animal → mammifère → félin → lion*
*être vivant → végétal → arbre → baobab*

« Mammifère » est un hyponyme de « animal » et un hyperonyme de « félin ».

## 3. À quoi cela sert ?

**Éviter les répétitions.** On reprend un nom déjà cité par son hyperonyme :
*Un **lion** est sorti de la brousse. **Le fauve** s’est approché du troupeau.*

**Résumer une énumération.** *Il a acheté des tomates, des oignons, des carottes et des aubergines* → *Il a acheté **des légumes**.*

**Être précis.** Dans une description, l’hyponyme est plus évocateur que l’hyperonyme : *un **arbre*** dit peu ; *un **fromager*** fait voir la scène.

> Attention : l’hyperonyme doit être **juste**. On ne peut pas reprendre « le chat » par « le fauve » : le chat n’est pas un fauve. On écrira « le félin » ou « l’animal ».

## À retenir

```json
[
  {"notion": "Hyperonyme", "essentiel": "Mot de sens général qui désigne une catégorie : fruit, sport, outil"},
  {"notion": "Hyponyme", "essentiel": "Mot de sens particulier, élément de la catégorie : mangue, lutte, daba"},
  {"notion": "Test", "essentiel": "« X est un Y » : si c’est vrai, Y est l’hyperonyme de X"},
  {"notion": "Chaîne", "essentiel": "Animal → mammifère → félin → lion : un mot peut être à la fois hyponyme et hyperonyme"},
  {"notion": "Usages", "essentiel": "Reprendre un nom sans répétition, résumer une énumération ; l’hyponyme rend une description précise"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque groupe d’hyponymes à son hyperonyme.",
    "donnees": {
      "gauche": ["kora, balafon, tama, xalam", "daba, hilaire, machette, hache", "thiof, capitaine, sardinelle, yeet", "car rapide, taxi, charrette, pirogue"],
      "droite": ["moyens de transport", "outils", "instruments de musique", "produits de la mer"]
    },
    "reponse": {
      "kora, balafon, tama, xalam": "instruments de musique",
      "daba, hilaire, machette, hache": "outils",
      "thiof, capitaine, sardinelle, yeet": "produits de la mer",
      "car rapide, taxi, charrette, pirogue": "moyens de transport"
    },
    "corrige": "Instruments de musique : kora, balafon, tama, xalam. Outils : daba, hilaire, machette, hache. Produits de la mer : thiof, capitaine, sardinelle, yeet (un coquillage). Moyens de transport : car rapide, taxi, charrette, pirogue.",
    "indice": "Fais le test « X est un Y » avec chaque mot du groupe."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Trouve l’intrus : le mot qui n’est pas un hyponyme de l’hyperonyme donné.",
    "donnees": {"questions": [
      {"q": "Céréales : mil, maïs, arachide, riz", "choix": ["mil", "maïs", "arachide", "riz"]},
      {"q": "Félins : lion, panthère, hyène, guépard", "choix": ["lion", "panthère", "hyène", "guépard"]},
      {"q": "Sports : lutte, football, basket, stade", "choix": ["lutte", "football", "basket", "stade"]}
    ]},
    "reponse": [2, 2, 3],
    "corrige": "1. L’arachide est une légumineuse (une graine oléagineuse), pas une céréale. 2. La hyène n’est pas un félin. 3. Le stade est un lieu, pas un sport.",
    "indice": "Fais le test « X est un Y » : une hyène est-elle un félin ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range ces mots du plus général au plus particulier : félin, être vivant, lion, animal, mammifère.",
    "donnees": null,
    "reponse": ["être vivant", "animal", "mammifère", "félin", "lion"],
    "corrige": "être vivant → animal → mammifère → félin → lion.",
    "indice": "Commence par le mot qui englobe tous les autres."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "« Fruit » est un hyperonyme de « goyave ».",
      "« Mangue » et « papaye » sont des co-hyponymes.",
      "On peut reprendre « le chat » par « le fauve ».",
      "Dans une description, un hyponyme est souvent plus précis qu’un hyperonyme."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : la goyave est un fruit. 2. Vrai : ce sont deux fruits. 3. Faux : le chat n’est pas un fauve ; on écrira « le félin » ou « l’animal ». 4. Vrai.",
    "indice": "L’hyperonyme qui reprend un nom doit être juste."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Réécris ce texte en remplaçant les répétitions par des hyperonymes ou des synonymes justes : « Un crocodile dormait au bord du fleuve. Un pêcheur s’approcha du crocodile. Le crocodile ouvrit un œil. Le pêcheur s’enfuit en laissant sa pirogue. La pirogue dériva lentement. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Un crocodile dormait au bord du fleuve. Un pêcheur s’approcha du reptile. L’animal ouvrit un œil. L’homme s’enfuit en laissant sa pirogue. L’embarcation dériva lentement. » Hyperonymes employés : reptile et animal (pour crocodile), homme (pour pêcheur), embarcation (pour pirogue).",
    "indice": "Demande-toi : un crocodile est un… ? une pirogue est une… ?"
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Hyperonymes et hyponymes ») ; exercices de vocabulaire du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. Exemples sénégalais choisis pour la rédaction (kora, daba, thiof, car rapide).

## Points à vérifier

```json
[
  "Le terme « co-hyponyme » est-il employé en 4ème ?",
  "« Yeet » (coquillage) est-il assez connu des élèves pour figurer dans un exercice, ou faut-il le remplacer par « crevette » ?"
]
```
