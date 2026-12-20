# Les accords dans le groupe nominal (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 15 « Les accords dans le groupe nominal » (`chapitre_id` 667)
- Statut prévu : `a_verifier`

## Titre

Les accords dans le groupe nominal

## Objectifs

- Accorder le déterminant et l’adjectif avec le nom noyau
- Accorder un adjectif qui qualifie plusieurs noms
- Connaître les adjectifs de couleur invariables
- Savoir quand le complément du nom se met au pluriel

## Introduction

« Des pagnes **bleu clair** », « des robes **orange** », « une boîte **d’allumettes** », « un jus **de mangue** » : pourquoi « bleu clair » et « orange » ne prennent-ils pas de *s* ? Pourquoi « allumettes » est-il au pluriel et « mangue » au singulier ? Dans le groupe nominal, presque tout s’accorde avec le **nom noyau**, mais il y a des cas à connaître.

## Corps

## 1. La règle générale

Dans le groupe nominal, le **déterminant** et l’**adjectif** s’accordent en **genre** (masculin / féminin) et en **nombre** (singulier / pluriel) avec le **nom noyau**.

*un arbre fruitier → des arbres fruitiers ; une traversée fluviale → des traversées fluviales.*

Pour trouver le nom noyau, demande-toi : de quoi parle-t-on ? Dans *les cahiers de mon frère, neufs*, c’est « cahiers » qui est neuf, donc *neufs* au masculin pluriel.

## 2. Un adjectif pour plusieurs noms

- Il se met au **pluriel** : *une jupe et une chemise **propres**.*
- Si les noms sont de genres différents, il se met au **masculin pluriel** : *un pantalon et une chemise **propres**, un garçon et une fille **sérieux**.*

## 3. Les adjectifs de couleur

- Un adjectif de couleur **simple** s’accorde : *des boubous blancs, des robes vertes.*
- Il reste **invariable** :
  - s’il est **composé** de deux mots : *des pagnes **bleu clair**, des yeux **vert foncé**, des tissus **rouge vif***;
  - s’il vient d’un **nom** (fruit, fleur, pierre…) : *des robes **orange**, des sacs **marron**, des chemises **kaki**, des foulards **crème**.*
- **Exceptions** : *rose, mauve, pourpre, écarlate, fauve* (et *violet*, qui est un vrai adjectif) s’accordent : *des fleurs **roses**, des tissus **mauves**.*

## 4. Le complément du nom : singulier ou pluriel ?

On se demande ce que le sens impose.

- **Singulier** quand il désigne une **matière**, une **espèce**, une chose qu’on ne compte pas : *des bagues **en or**, des jus **de mangue**, des toits **de paille**, des seaux **d’eau**.*
- **Pluriel** quand il désigne des **choses qu’on compte**, forcément plusieurs : *une boîte **d’allumettes**, un marchand **de voitures**, une série **d’exercices**, un groupe **d’élèves**.*

## À retenir

```json
[
  {"notion": "Règle générale", "essentiel": "Déterminant et adjectif s’accordent en genre et en nombre avec le nom noyau"},
  {"notion": "Plusieurs noms", "essentiel": "Adjectif au pluriel ; masculin pluriel si les genres sont mêlés"},
  {"notion": "Couleurs invariables", "essentiel": "Composées (bleu clair) ou venant d’un nom (orange, marron, kaki)"},
  {"notion": "Exceptions", "essentiel": "Rose, mauve, pourpre, écarlate, fauve s’accordent : des fleurs roses"},
  {"notion": "Complément du nom", "essentiel": "Singulier pour une matière (bagues en or) ; pluriel pour des choses qu’on compte (boîte d’allumettes)"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Des robes (orange).", "choix": ["orange", "oranges"]},
      {"q": "Des pagnes (bleu clair).", "choix": ["bleu clair", "bleus clairs"]},
      {"q": "Des fleurs (rose).", "choix": ["rose", "roses"]},
      {"q": "Des boubous (blanc).", "choix": ["blanc", "blancs"]}
    ]},
    "reponse": [0, 0, 1, 1],
    "corrige": "1. orange : couleur venant d’un nom (le fruit), invariable. 2. bleu clair : couleur composée, invariable. 3. roses : exception, rose s’accorde. 4. blancs : couleur simple, accord.",
    "indice": "La couleur est-elle simple, composée, ou vient-elle d’un nom ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’accord correct de l’adjectif.",
    "donnees": {"questions": [
      {"q": "Un garçon et une fille (poli).", "choix": ["polies", "polis", "poli"]},
      {"q": "Une jupe et une chemise (neuf).", "choix": ["neufs", "neuves", "neuve"]},
      {"q": "Les sacs de ma tante, (usé), sont à jeter.", "choix": ["usée", "usés", "usées"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. polis : genres mêlés, masculin pluriel. 2. neuves : deux noms féminins. 3. usés : ce sont les sacs qui sont usés (masculin pluriel), pas la tante.",
    "indice": "Cherche le ou les noms que l’adjectif qualifie vraiment."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces groupes selon que le complément du nom est au singulier ou au pluriel : « des bracelets en argent », « un paquet de biscuits », « des jus de bissap », « une équipe de joueurs », « des toits de paille », « un sac de billes ».",
    "donnees": {"categories": {"singulier": "Complément au singulier", "pluriel": "Complément au pluriel"}},
    "reponse": {"singulier": ["des bracelets en argent", "des jus de bissap", "des toits de paille"], "pluriel": ["un paquet de biscuits", "une équipe de joueurs", "un sac de billes"]},
    "corrige": "Singulier : argent, bissap, paille sont des matières qu’on ne compte pas. Pluriel : biscuits, joueurs, billes sont forcément plusieurs.",
    "indice": "Le complément désigne-t-il une matière ou des choses qu’on peut compter ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "On écrit « des chemises marron ».",
      "On écrit « des yeux vert foncés ».",
      "On écrit « une série d’exercices ».",
      "On écrit « des tissus mauve »."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : marron vient d’un nom (le fruit), invariable. 2. Faux : couleur composée, invariable : « vert foncé ». 3. Vrai : une série contient plusieurs exercices. 4. Faux : mauve est une exception, il s’accorde : « mauves ».",
    "indice": "Relis la règle des adjectifs de couleur et ses exceptions."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Corrige les erreurs d’accord de cette phrase et justifie chaque correction : « Au marché, Awa a acheté des tissus jaunes clairs, des sandales marrons, un panier de mangue et deux pagne et un foulard brodé. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Phrase corrigée : « Au marché, Awa a acheté des tissus jaune clair, des sandales marron, un panier de mangues et deux pagnes et un foulard brodés. » Justifications : « jaune clair » est une couleur composée, donc invariable ; « marron » vient d’un nom, donc invariable ; un panier contient plusieurs mangues, donc pluriel ; « deux » demande le pluriel « pagnes » ; « brodés » qualifie les pagnes et le foulard, deux noms masculins, donc masculin pluriel (si seul le foulard est brodé, on garde « brodé »).",
    "indice": "Vérifie chaque adjectif de couleur, puis chaque complément du nom, puis les noms précédés d’un nombre."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les accords dans le groupe nominal ».
- Rédaction originale, aucun passage recopié. Nomad range « violet » parmi les exceptions de couleurs venant d’un nom ; la leçon le présente comme un vrai adjectif qui s’accorde. L’accord de l’adjectif qui qualifie plusieurs noms est ajouté.

## Points à vérifier

```json
[
  "L’accord de l’adjectif avec plusieurs noms de genres différents est-il vu en 5ème ou en 4ème (chapitre des adjectifs de couleur) ?",
  "La dernière correction (« brodés ») dépend du sens : faut-il simplifier la phrase de l’exercice 5 ?"
]
```
