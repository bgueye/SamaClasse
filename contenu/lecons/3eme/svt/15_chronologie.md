# La chronologie en géologie (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 15 « La chronologie en géologie » (`chapitre_id` 354, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Dater les roches et les événements géologiques

## Objectifs

- Énoncer les principes de la chronologie relative
- Expliquer le principe de la datation par la radioactivité (chronologie absolue)
- Citer les grandes divisions des temps géologiques et leurs événements marquants

## Introduction

La Terre a environ **4,6 milliards d’années**. Comment les géologues savent-ils qu’une couche de roche est plus ancienne qu’une autre, ou que les dinosaures ont disparu il y a 66 millions d’années ? Ils utilisent deux méthodes : la **chronologie relative** et la **chronologie absolue**.

## Corps

## 1. La chronologie relative

Elle permet de **classer** les événements **les uns par rapport aux autres** (avant, après), sans donner de date en années. Elle repose sur des principes :

- **Principe de superposition** : une couche sédimentaire est **plus récente** que celle qu’elle recouvre (si les couches n’ont pas été retournées).
- **Principe de continuité** : une même couche a le **même âge** sur toute son étendue.
- **Principe de recoupement** : une faille ou une roche qui en **traverse** d’autres est **plus récente** que les roches traversées.
- **Principe d’inclusion** : un morceau de roche **inclus** dans une autre est **plus ancien** que la roche qui le contient.
- **Principe d’identité paléontologique** : deux couches qui contiennent les **mêmes fossiles stratigraphiques** ont le même âge, même si elles sont éloignées.

*[Schéma : coupe de couches sédimentaires traversées par une faille et un filon]*

## 2. La chronologie absolue

Elle donne un **âge en années**. Elle utilise la **radioactivité** : certains éléments (atomes) contenus dans les roches se transforment spontanément en d’autres, à une vitesse constante.

La **période** (ou demi-vie) est le temps au bout duquel la moitié des atomes radioactifs s’est transformée.

*Exemple :* la période du **carbone 14** est d’environ **5 730 ans**. Après 5 730 ans, il reste la moitié du carbone 14 de départ ; après 11 460 ans, le quart ; etc.

En mesurant la quantité d’élément radioactif restant, on calcule l’âge. Le carbone 14 sert à dater les restes d’êtres vivants récents (jusqu’à environ 50 000 ans) ; d’autres éléments, à période très longue, datent les roches anciennes.

## 3. L’échelle des temps géologiques

| Ère | Période (environ) | Événements marquants |
|---|---|---|
| **Précambrien** | de 4,6 milliards à 541 millions d’années | formation de la Terre, premières formes de vie dans les océans |
| **Primaire** (Paléozoïque) | de 541 à 252 millions d’années | explosion de la vie marine (trilobites), premiers poissons, plantes et animaux sur la terre ferme |
| **Secondaire** (Mésozoïque) | de 252 à 66 millions d’années | règne des **dinosaures** (ammonites dans les mers), premiers mammifères et oiseaux |
| **Tertiaire** (Cénozoïque) | de 66 à 2,6 millions d’années | développement des **mammifères**, formation de l’Himalaya |
| **Quaternaire** | depuis 2,6 millions d’années | glaciations, développement du **genre humain** |

Les limites entre les ères correspondent à de grandes **crises biologiques** : par exemple, la disparition des dinosaures et des ammonites à la fin du Secondaire.

## À retenir

```json
[
  {"notion": "Chronologie relative", "essentiel": "Classe les événements (avant, après) sans date en années"},
  {"notion": "Principes", "essentiel": "Superposition, continuité, recoupement, inclusion, identité paléontologique"},
  {"notion": "Chronologie absolue", "essentiel": "Âge en années grâce à la radioactivité"},
  {"notion": "Période", "essentiel": "Temps pour que la moitié des atomes radioactifs se transforme ; carbone 14 : 5 730 ans"},
  {"notion": "Ères", "essentiel": "Précambrien, Primaire, Secondaire (dinosaures), Tertiaire, Quaternaire (genre humain)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque principe à son énoncé.",
    "donnees": {
      "gauche": ["Superposition", "Recoupement", "Inclusion", "Identité paléontologique"],
      "droite": ["Les mêmes fossiles indiquent le même âge", "Une couche est plus récente que celle qu’elle recouvre", "Un fragment inclus est plus ancien que la roche qui le contient", "Ce qui traverse une roche est plus récent qu’elle"]
    },
    "reponse": {"Superposition": "Une couche est plus récente que celle qu’elle recouvre", "Recoupement": "Ce qui traverse une roche est plus récent qu’elle", "Inclusion": "Un fragment inclus est plus ancien que la roche qui le contient", "Identité paléontologique": "Les mêmes fossiles indiquent le même âge"},
    "corrige": "Superposition : la couche du dessus est plus récente. Recoupement : ce qui traverse est plus récent. Inclusion : le fragment inclus est plus ancien. Identité paléontologique : mêmes fossiles, même âge.",
    "indice": "Relis la partie 1."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range ces ères de la plus ancienne à la plus récente : Tertiaire, Primaire, Quaternaire, Précambrien, Secondaire.",
    "donnees": null,
    "reponse": ["Précambrien", "Primaire", "Secondaire", "Tertiaire", "Quaternaire"],
    "corrige": "Précambrien → Primaire → Secondaire → Tertiaire → Quaternaire.",
    "indice": "Les noms Primaire, Secondaire, Tertiaire, Quaternaire suivent l’ordre des nombres."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "La période du carbone 14 est de 5 730 ans. Un os ne contient plus que le quart du carbone 14 qu’il avait à la mort de l’animal. Combien de périodes se sont écoulées ? Quel est l’âge de l’os (en années) ?",
    "donnees": null,
    "reponse": {"periodes": 2, "age_ans": 11460},
    "corrige": "Après une période, il reste la moitié ; après deux périodes, la moitié de la moitié, soit le quart. Âge : 2 × 5 730 = 11 460 ans.",
    "indice": "Le quart, c’est la moitié de la moitié."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Dans une falaise, on observe de bas en haut les couches A, B et C, toutes traversées par une faille F. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La couche la plus ancienne est :", "choix": ["A", "B", "C"]},
      {"q": "La faille F est :", "choix": ["plus ancienne que A", "plus récente que C", "du même âge que B"]},
      {"q": "Le principe utilisé pour la faille est celui de :", "choix": ["superposition", "recoupement", "continuité"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. A est en bas : c’est la plus ancienne (superposition). 2. La faille traverse les trois couches : elle est plus récente que C. 3. Principe de recoupement.",
    "indice": "Applique la superposition aux couches, puis le recoupement à la faille."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On trouve des fossiles d’ammonites dans une couche au Sénégal et dans une couche en Europe. Que peut-on en déduire ? Pourquoi ne trouve-t-on jamais d’ammonites dans les couches du Quaternaire ?",
    "donnees": null,
    "reponse": null,
    "corrige": "D’après le principe d’identité paléontologique, si ce sont les mêmes espèces d’ammonites, les deux couches ont le même âge, malgré la distance. On n’en trouve pas au Quaternaire car les ammonites ont disparu lors de la crise biologique de la fin du Secondaire, il y a 66 millions d’années.",
    "indice": "Pense au principe d’identité paléontologique, et à la date de disparition des ammonites."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 15, objectifs : principes de chronologie relative, radioactivité et chronologie absolue, grands événements, subdivisions du temps) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié. Dates : échelle internationale des temps géologiques, arrondies.

## Points à vérifier

```json
[
  "Le principe d’identité paléontologique est-il au programme de 3ème ?",
  "Les termes Paléozoïque, Mésozoïque, Cénozoïque sont-ils employés en classe ?",
  "Un schéma à dessiner (coupe géologique)."
]
```
