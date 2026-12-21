# Le groupe nominal : le nom (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 7 « Le groupe nominal : le nom (classification et forme) » (`chapitre_id` 886)
- Statut prévu : `a_verifier`

## Titre

Le groupe nominal : le nom (classification et forme)

## Objectifs

- Distinguer le nom propre et le nom commun
- Classer les noms communs : concret ou abstrait, animé ou non animé, comptable ou non comptable, humain ou non humain
- Connaître le genre et le nombre des noms
- Former le féminin et le pluriel des noms courants

## Introduction

« Amadou habite au Sénégal. » « Un homme est monté sur un cocotier. » Amadou, Sénégal, homme, cocotier sont des **noms**. Le nom est le **noyau** du groupe nominal : c’est autour de lui que se placent le déterminant, l’adjectif ou le complément du nom.

## Corps

## 1. Nom propre et nom commun

| Nom propre | Nom commun |
| --- | --- |
| désigne une personne, un lieu, un peuple, un fleuve… en particulier | désigne une espèce, une catégorie (un homme, une ville, un fleuve) |
| prend toujours une **majuscule** | s’écrit en minuscule |
| s’emploie souvent sans déterminant : *Amadou, Dakar* | est presque toujours précédé d’un déterminant : *un homme, la ville* |
| exemples : Amadou, Thiès, le Sénégal, les Sérères, le fleuve Gambie | exemples : élève, cocotier, pigeon, marché |

Les noms de pays, de régions, de fleuves, de montagnes et de peuples ont souvent un déterminant : *le Sénégal, la Casamance, les Peuls.*

## 2. Les classes de noms communs

| Classe | Définition | Exemples |
| --- | --- | --- |
| concret / abstrait | on peut le voir ou le toucher / on ne peut pas le toucher (idée, sentiment, action) | le livre / la lecture, la joie |
| animé / non animé | être vivant capable de bouger seul / chose | le singe / la pierre |
| comptable / non comptable | on peut le compter (un, deux…) / on ne peut pas le compter | un livre, deux livres / l’eau, le sable |
| humain / non humain | on le remplace par qui, quelqu’un / par que, quoi, quelque chose | le maçon / le ciment |

## 3. Le genre du nom

Un nom est **masculin** ou **féminin**. Le déterminant permet de le savoir : *un* livre, *une* table.

Pour les êtres animés, on forme souvent le féminin :
- en ajoutant **-e** : un ami → une amie ; un cousin → une cousine ;
- en changeant la fin : un boulanger → une boulangère ; un chanteur → une chanteuse ; un acteur → une actrice ; un lion → une lionne ;
- avec un mot différent : un homme → une femme ; un coq → une poule ; un oncle → une tante.

## 4. Le nombre du nom

Un nom est au **singulier** (un seul) ou au **pluriel** (plusieurs).

| Règle | Exemples |
| --- | --- |
| en général, on ajoute **-s** | un livre → des livres |
| noms en -s, -x, -z : ils ne changent pas | un bras → des bras ; une noix → des noix ; un nez → des nez |
| noms en -eau, -au, -eu : on ajoute **-x** | un bateau → des bateaux ; un cheveu → des cheveux (mais des pneus, des bleus) |
| noms en -al : ils deviennent **-aux** | un cheval → des chevaux ; un journal → des journaux (mais des bals, des festivals) |
| sept noms en -ou prennent **-x** | bijou, caillou, chou, genou, hibou, joujou, pou → bijoux, cailloux… |

Le nom **œil** devient **yeux** au pluriel.

## À retenir

```json
[
  {"notion": "Nom propre", "essentiel": "Une personne, un lieu en particulier ; toujours une majuscule : Amadou, Thiès"},
  {"notion": "Nom commun", "essentiel": "Une espèce, une catégorie ; souvent un déterminant : un homme, la ville"},
  {"notion": "Classes", "essentiel": "Concret/abstrait, animé/non animé, comptable/non comptable, humain/non humain"},
  {"notion": "Genre", "essentiel": "Masculin ou féminin : ami/amie, chanteur/chanteuse, coq/poule"},
  {"notion": "Nombre", "essentiel": "Pluriel en -s ; -x pour -eau, -au, -eu ; -al → -aux ; bijou, caillou… → -oux"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces noms : Fatou, marché, Saint-Louis, pirogue, Casamance, baobab.",
    "donnees": {"categories": {"propre": "Nom propre", "commun": "Nom commun"}},
    "reponse": {"propre": ["Fatou", "Saint-Louis", "Casamance"], "commun": ["marché", "pirogue", "baobab"]},
    "corrige": "Noms propres (majuscule, une personne ou un lieu précis) : Fatou, Saint-Louis, Casamance. Noms communs : marché, pirogue, baobab.",
    "indice": "Le nom propre commence par une majuscule."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le nom « courage » est :", "choix": ["concret", "abstrait"]},
      {"q": "Le nom « farine » est :", "choix": ["comptable", "non comptable"]},
      {"q": "Le nom « chèvre » est :", "choix": ["animé", "non animé"]},
      {"q": "Le nom « pêcheur » est :", "choix": ["humain", "non humain"]}
    ]},
    "reponse": [1, 1, 0, 0],
    "corrige": "1. abstrait : on ne peut pas toucher le courage. 2. non comptable : on ne dit pas « deux farines ». 3. animé : un animal bouge seul. 4. humain : on peut le remplacer par « quelqu’un ».",
    "indice": "Peut-on le toucher ? le compter ? bouge-t-il seul ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Écris ces noms au pluriel, dans l’ordre : un cadeau, un journal, une souris, un caillou, un clou.",
    "donnees": null,
    "reponse": ["des cadeaux", "des journaux", "des souris", "des cailloux", "des clous"],
    "corrige": "des cadeaux (-eau → -eaux) ; des journaux (-al → -aux) ; des souris (nom en -s : il ne change pas) ; des cailloux (un des sept noms en -ou qui prennent -x) ; des clous (pluriel normal en -s).",
    "indice": "Retiens la liste : bijou, caillou, chou, genou, hibou, joujou, pou."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Écris le féminin de ces noms, dans l’ordre : un voisin, un danseur, un directeur, un chat, un roi.",
    "donnees": null,
    "reponse": ["une voisine", "une danseuse", "une directrice", "une chatte", "une reine"],
    "corrige": "une voisine (+ e) ; une danseuse (-eur → -euse) ; une directrice (-teur → -trice) ; une chatte (on double le t) ; une reine (mot différent).",
    "indice": "Danseur et directeur ne se terminent pas pareil au féminin."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Le berger de Linguère conduit ses moutons au puits avec patience. », relève les noms, dis s’ils sont propres ou communs, puis classe les noms communs en concrets et abstraits.",
    "donnees": null,
    "reponse": null,
    "corrige": "Noms : berger, Linguère, moutons, puits, patience. Nom propre : Linguère (une ville, majuscule). Noms communs concrets : berger, moutons, puits. Nom commun abstrait : patience (une qualité qu’on ne peut pas toucher).",
    "indice": "Cherche les mots précédés d’un déterminant, et le mot avec une majuscule."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le groupe nominal : le nom (classification et forme) ».
- Rédaction originale, aucun passage recopié ; le classement des noms communs suit la source.
- Erreurs de la source non reprises : « Le non est dit concret… » (pour « nom »), « peuvent être remplacé » (pour « remplacés »).
- Le titre du chapitre annonce la forme du nom, que la source ne traite pas : les parties sur le genre et le nombre sont rédigées sans source.

## Points à vérifier

```json
[
  "Le genre et le nombre du nom sont-ils bien traités dans ce chapitre en 6ème ?",
  "Le cahier présente-t-il la distinction humain / non humain ?"
]
```
