# Voix, formes et tournures de la phrase (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 5 « Voix, formes et tournures de la phrase » (`chapitre_id` 359, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Voix active et passive, formes et tournures de la phrase

## Objectifs

- Passer de la voix active à la voix passive, et inversement
- Distinguer la forme affirmative, la forme négative et la forme emphatique
- Distinguer la tournure personnelle et la tournure impersonnelle
- Choisir une construction selon ce que l’on veut mettre en valeur

## Introduction

« Le lion a attaqué le troupeau », « Le troupeau a été attaqué par le lion », « C’est le lion qui a attaqué le troupeau » : ces trois phrases racontent le même fait, mais ne mettent pas en valeur la même chose. La langue offre plusieurs **constructions** de la phrase.

## Corps

## 1. Voix active et voix passive

- À la **voix active**, le sujet **fait** l’action : *Le maçon construit le mur.*
- À la **voix passive**, le sujet **subit** l’action : *Le mur est construit par le maçon.*

**Transformation :**

1. le **COD** de la phrase active devient **sujet** ;
2. le verbe se construit avec **être + participe passé**, au **même temps** que le verbe actif ;
3. le **sujet** actif devient **complément d’agent** (introduit par *par* ou *de*), qu’on peut parfois omettre.

| Temps | Voix active | Voix passive |
|---|---|---|
| Présent | le maçon construit | le mur est construit |
| Passé composé | a construit | a été construit |
| Imparfait | construisait | était construit |
| Futur | construira | sera construit |

Seuls les verbes qui ont un **COD** peuvent passer au passif. Le participe passé s’accorde avec le sujet : *Les maisons sont construites.*

> **Voix pronominale :** le verbe est accompagné d’un pronom réfléchi (*se laver, se parler*). Elle a parfois un sens passif : *Ce plat se mange froid* (= est mangé froid).

## 2. Les formes de la phrase

- **Forme affirmative** : *Il vient.*
- **Forme négative** : on ajoute une négation, le plus souvent en deux mots : *ne… pas, ne… plus, ne… jamais, ne… rien, ne… personne, ne… guère, ne… point, ni… ni*. — *Il ne vient jamais.* À l’écrit, il ne faut pas oublier le « ne ».
- **Forme emphatique** : on met un élément en valeur.
  - par **extraction** : *C’est* Awa *qui* a gagné. — *C’est* demain *que* nous partons.
  - par **détachement** : Awa, *elle* a gagné. — Ce livre, je *l’*ai lu.

## 3. Tournure personnelle et tournure impersonnelle

- **Tournure personnelle** : le sujet désigne un être ou une chose réelle : *Un accident est arrivé.*
- **Tournure impersonnelle** : le verbe a pour sujet le pronom **il**, qui ne représente rien (sujet apparent) ; le sujet réel est placé après le verbe : *Il est arrivé un accident.*

Certains verbes sont **toujours impersonnels** : *il pleut, il neige, il faut, il s’agit de*.

## 4. Pourquoi changer de construction ?

- Le **passif** met en valeur celui qui subit l’action, ou permet de taire l’auteur : *La fenêtre a été cassée.*
- La **forme emphatique** insiste sur un élément.
- La **tournure impersonnelle** met en relief un événement : *Il était une fois…*

## À retenir

```json
[
  {"notion": "Voix passive", "essentiel": "COD actif → sujet ; être + participe passé au même temps ; sujet actif → complément d’agent"},
  {"notion": "Condition", "essentiel": "Seul un verbe qui a un COD peut passer à la voix passive"},
  {"notion": "Forme négative", "essentiel": "Ne… pas, ne… plus, ne… jamais, ne… rien, ne… personne ; ne pas oublier « ne »"},
  {"notion": "Forme emphatique", "essentiel": "C’est… qui / C’est… que, ou détachement avec reprise par un pronom"},
  {"notion": "Tournure impersonnelle", "essentiel": "Sujet apparent « il », sujet réel après le verbe : il est arrivé un accident"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la construction de chaque phrase ?",
    "donnees": {"questions": [
      {"q": "Le village a été inondé par le fleuve.", "choix": ["voix active", "voix passive", "voix pronominale"]},
      {"q": "C’est mon frère qui a réparé la radio.", "choix": ["forme emphatique", "forme négative", "tournure impersonnelle"]},
      {"q": "Il manque deux élèves aujourd’hui.", "choix": ["tournure personnelle", "tournure impersonnelle", "voix passive"]},
      {"q": "Personne n’a répondu.", "choix": ["forme affirmative", "forme négative", "forme emphatique"]}
    ]},
    "reponse": [1, 0, 1, 1],
    "corrige": "1. Voix passive (était + participe, complément d’agent « par le fleuve »). 2. Forme emphatique (C’est… qui). 3. Tournure impersonnelle (sujet réel : deux élèves). 4. Forme négative (personne… ne).",
    "indice": "Cherche être + participe, « c’est… qui », ou un « il » qui ne représente rien."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase active à sa transformation passive correcte.",
    "donnees": {
      "gauche": ["Le chat mange la souris.", "Le chat a mangé la souris.", "Le chat mangeait la souris.", "Le chat mangera la souris."],
      "droite": ["La souris sera mangée par le chat.", "La souris était mangée par le chat.", "La souris est mangée par le chat.", "La souris a été mangée par le chat."]
    },
    "reponse": {"Le chat mange la souris.": "La souris est mangée par le chat.", "Le chat a mangé la souris.": "La souris a été mangée par le chat.", "Le chat mangeait la souris.": "La souris était mangée par le chat.", "Le chat mangera la souris.": "La souris sera mangée par le chat."},
    "corrige": "Présent : est mangée. Passé composé : a été mangée. Imparfait : était mangée. Futur : sera mangée. Le verbe « être » est au temps du verbe actif.",
    "indice": "Conjugue « être » au temps du verbe de la phrase active."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La phrase « Il dort profondément » peut être mise à la voix passive.",
      "Dans « Il faut partir », le pronom « il » ne représente personne.",
      "« Je n’ai rien vu » est à la forme négative.",
      "À la voix passive, le participe passé s’accorde avec le sujet."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : « dormir » n’a pas de COD. 2. Vrai : « falloir » est toujours impersonnel. 3. Vrai : ne… rien. 4. Vrai : les tables sont nettoyées.",
    "indice": "Pour passer au passif, le verbe doit avoir un COD."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases : Le ballon, Modou l’a perdu. — Il est tombé beaucoup de pluie. — C’est à Joal que Senghor est né. — Il s’agit d’une erreur.",
    "donnees": {"categories": {"emphatique": "Forme emphatique", "impersonnelle": "Tournure impersonnelle"}},
    "reponse": {"emphatique": ["Le ballon, Modou l’a perdu.", "C’est à Joal que Senghor est né."], "impersonnelle": ["Il est tombé beaucoup de pluie.", "Il s’agit d’une erreur."]},
    "corrige": "Emphatiques : détachement (« Le ballon, Modou l’a perdu ») et extraction (« C’est à Joal que… »). Impersonnelles : « Il est tombé beaucoup de pluie » (sujet réel : beaucoup de pluie) et « Il s’agit d’une erreur » (verbe toujours impersonnel).",
    "indice": "Dans une tournure impersonnelle, « il » ne remplace aucun nom."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un journal titre : « Le marché central a été ravagé par un incendie ». Un autre écrit : « Un incendie ravage le marché central ». Quelle construction chaque journal a-t-il choisie ? Quel élément chacun met-il en valeur ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Le premier titre est à la voix passive : il place en tête « le marché central », qui subit les dégâts ; le lecteur pense d’abord au lieu touché. Le second est à la voix active : il commence par « un incendie », l’auteur de l’action ; il insiste sur l’événement lui-même. Le choix de la voix permet de mettre en valeur ce qui compte le plus pour le rédacteur.",
    "indice": "Le mot placé en tête de phrase est celui que le lecteur retient d’abord."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Voix, formes et tournures de la phrase ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les types de phrases (déclarative, interrogative, exclamative, impérative) sont-ils aussi vus dans ce chapitre ?",
  "La voix pronominale est-elle au programme de 3ème ?"
]
```
