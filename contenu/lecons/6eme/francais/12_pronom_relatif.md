# Le pronom relatif : rôle et fonction (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 12 « Le pronom relatif : rôle et fonction » (`chapitre_id` 891)
- Statut prévu : `a_verifier`

## Titre

Le pronom relatif : rôle et fonction

## Objectifs

- Connaître les trois rôles du pronom relatif
- Reconnaître les formes simples et composées du pronom relatif
- Trouver l’antécédent d’un pronom relatif
- Trouver la fonction du pronom relatif dans la subordonnée

## Introduction

« Le garçon **a planté ces arbres**. Le garçon est horticulteur. » On peut réunir ces deux phrases en une seule : « Le garçon **qui** a planté ces arbres est horticulteur. » Le petit mot **qui** évite de répéter « le garçon » et relie les deux idées : c’est un **pronom relatif**.

## Corps

## 1. Les trois rôles du pronom relatif

Le pronom relatif :
1. **relie** une proposition subordonnée (la relative) à un nom de la principale ;
2. **remplace** ce nom, qu’on appelle l’**antécédent** ;
3. a une **fonction** dans la subordonnée.

*Le vélo **dont** je te parle appartient à notre voisin.* → antécédent : le vélo.

## 2. Les formes du pronom relatif

**Formes simples** : **qui, que, quoi, dont, où**.

**Formes composées** : elles s’accordent avec l’antécédent.

| | Masculin singulier | Féminin singulier | Masculin pluriel | Féminin pluriel |
| --- | --- | --- | --- | --- |
| forme de base | lequel | laquelle | lesquels | lesquelles |
| avec à | auquel | à laquelle | auxquels | auxquelles |
| avec de | duquel | de laquelle | desquels | desquelles |

*Le mur **contre lequel** il s’est appuyé est tombé.*

**Attention** : lequel, laquelle… peuvent aussi être **interrogatifs** : *Laquelle des deux préfères-tu ?* Il n’y a alors pas d’antécédent.

## 3. La fonction du pronom relatif

Pour trouver la fonction, on **remplace le pronom par son antécédent** dans la subordonnée.

| Pronom | Fonction habituelle | Exemple | Avec l’antécédent |
| --- | --- | --- | --- |
| qui | sujet | Le garçon **qui** a planté ces arbres… | le garçon a planté ces arbres |
| que | COD | Les nouvelles **que** j’ai reçues… | j’ai reçu les nouvelles |
| dont | complément du nom ou COI | L’arbre **dont** les feuilles jaunissent… | les feuilles de l’arbre |
| où | complément circonstanciel de lieu ou de temps | La ville **où** je suis né… ; le jour **où** il est parti… | je suis né dans la ville |

**Attention** : **que** devant une voyelle devient **qu’** : *le livre **qu’**il lit.*

## À retenir

```json
[
  {"notion": "Pronom relatif", "essentiel": "Relie la relative à un nom, remplace ce nom (l’antécédent), a une fonction"},
  {"notion": "Formes simples", "essentiel": "Qui, que, quoi, dont, où"},
  {"notion": "Formes composées", "essentiel": "Lequel, laquelle, lesquels, lesquelles ; auquel, duquel…"},
  {"notion": "Antécédent", "essentiel": "Le nom que le pronom relatif remplace, placé juste avant lui"},
  {"notion": "Fonction", "essentiel": "Qui : sujet ; que : COD ; dont : complément du nom ; où : lieu ou temps"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quel est l’antécédent du pronom relatif ?",
    "donnees": {"questions": [
      {"q": "La pirogue que tu vois appartient à mon oncle.", "choix": ["tu", "La pirogue", "mon oncle"]},
      {"q": "J’ai lu le conte dont tu m’as parlé.", "choix": ["le conte", "J’", "tu"]},
      {"q": "Voici le village où ma mère est née.", "choix": ["ma mère", "Voici", "le village"]}
    ]},
    "reponse": [1, 0, 2],
    "corrige": "1. La pirogue (que = la pirogue). 2. le conte (dont = du conte). 3. le village (où = dans le village). L’antécédent est le nom placé juste avant le pronom relatif.",
    "indice": "Regarde le nom placé juste avant le pronom."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le pronom relatif qui convient.",
    "donnees": {"questions": [
      {"q": "Le lutteur ... a gagné est de Fatick.", "choix": ["que", "qui", "dont"]},
      {"q": "La robe ... ma sœur porte est neuve.", "choix": ["que", "qui", "où"]},
      {"q": "C’est l’ami ... je t’ai parlé.", "choix": ["que", "dont", "qui"]},
      {"q": "La maison ... nous habitons est grande.", "choix": ["où", "que", "dont"]}
    ]},
    "reponse": [1, 0, 1, 0],
    "corrige": "1. qui : sujet de « a gagné ». 2. que : COD de « porte » (ma sœur porte la robe). 3. dont : parler de l’ami. 4. où : lieu (nous habitons dans la maison).",
    "indice": "Remplace le pronom par l’antécédent pour trouver sa fonction."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque pronom relatif souligné (en majuscules) à sa fonction.",
    "donnees": {"gauche": ["L’enfant QUI pleure a faim.", "Le mil QUE nous avons récolté est sec.", "Le puits DONT l’eau est salée est fermé.", "Le marché OÙ je vais est loin."], "droite": ["complément circonstanciel de lieu", "complément du nom", "COD", "sujet"]},
    "reponse": {"L’enfant QUI pleure a faim.": "sujet", "Le mil QUE nous avons récolté est sec.": "COD", "Le puits DONT l’eau est salée est fermé.": "complément du nom", "Le marché OÙ je vais est loin.": "complément circonstanciel de lieu"},
    "corrige": "qui : sujet (l’enfant pleure). que : COD (nous avons récolté le mil). dont : complément du nom (l’eau du puits). où : CC de lieu (je vais au marché).",
    "indice": "Récris la subordonnée avec l’antécédent à la place du pronom."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Réunis chaque paire de phrases avec un pronom relatif, dans l’ordre : J’ai un chat. Ce chat est noir. — Voici le livre. J’ai acheté ce livre hier.",
    "donnees": null,
    "reponse": ["J’ai un chat qui est noir.", "Voici le livre que j’ai acheté hier."],
    "corrige": "« J’ai un chat qui est noir. » (qui : sujet de « est ») ; « Voici le livre que j’ai acheté hier. » (que : COD de « ai acheté »).",
    "indice": "Le nom répété devient qui (sujet) ou que (COD)."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique pourquoi « laquelle » est un pronom relatif dans « La table sur laquelle j’écris est bancale », mais pas dans « Laquelle de ces tables préfères-tu ? ».",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans la première phrase, « laquelle » remplace un antécédent (la table) et relie la subordonnée « sur laquelle j’écris » à ce nom : c’est un pronom relatif. Dans la seconde, il n’y a pas d’antécédent ni de subordonnée ; « laquelle » sert à poser une question : c’est un pronom interrogatif.",
    "indice": "Y a-t-il un antécédent ?"
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le pronom relatif : rôle et fonction ».
- Rédaction originale, aucun passage recopié ; les trois rôles, le tableau des formes composées et la méthode pour trouver la fonction suivent la source.
- Ajouts sans source : « qu’ » devant une voyelle, « où » complément de temps. Aucune erreur notable dans la source.

## Points à vérifier

```json
[
  "Les formes composées (auquel, duquel…) sont-elles demandées en 6ème ?",
  "Le cahier traite-t-il la fonction COI de « dont » ?"
]
```
