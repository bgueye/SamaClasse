# Les fonctions verbales : le sujet, le complément d’agent et le COD (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 3 « Les fonctions verbales : le sujet, le complément d’agent et le COD » (`chapitre_id` 357, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le sujet, le complément d’objet et le complément d’agent

## Objectifs

- Identifier le sujet du verbe, même inversé ou éloigné
- Reconnaître le complément d’objet direct, indirect et second
- Reconnaître le complément d’agent d’un verbe au passif
- Accorder le verbe avec son sujet

## Introduction

Le verbe est le cœur de la phrase. Autour de lui se placent des mots qui ont une **fonction verbale** : ils sont liés au verbe. Les plus importants sont le **sujet**, qui commande l’accord du verbe, et les **compléments d’objet**, qui en complètent le sens.

## Corps

## 1. Le sujet

Le **sujet** indique qui fait l’action ou qui est dans l’état exprimé par le verbe. Le verbe **s’accorde** avec lui.

Pour le trouver, on pose la question **« Qui est-ce qui ? »** ou **« Qu’est-ce qui ? »** devant le verbe, ou on l’encadre par **« C’est… qui »**.

- *Les enfants* jouent. → C’est *les enfants* qui jouent.

Le sujet peut être un nom, un pronom, un infinitif (*Lire* enrichit l’esprit) ou une proposition (*Qui veut voyager loin* ménage sa monture).

**Attention aux pièges :**

- sujet **inversé** : Dans la cour jouent *les enfants* ; — Que dit *le maître* ?
- sujet **éloigné** : *Les élèves* de la classe de troisième *préparent* le BFEM.
- un pronom COD devant le verbe n’est pas le sujet : Les mangues, ma mère *les* vend. (sujet : ma mère).

## 2. Le complément d’objet

Il complète le verbe et ne peut généralement **ni être supprimé ni être déplacé**.

- **COD** (complément d’objet direct) : relié au verbe **sans préposition**. On le trouve avec « quoi ? » ou « qui ? » après le verbe. — Awa prépare *le thiéboudiène*.
- **COI** (complément d’objet indirect) : relié au verbe **par une préposition** (à, de). — Il pense *à ses parents*. Elle parle *de son voyage*.
- **COS** (complément d’objet second) : deuxième complément d’objet, quand le verbe en a déjà un. — Moussa offre *un livre* (COD) *à sa sœur* (COS).

Les pronoms *le, la, les, me, te, nous, vous* sont souvent COD ; *lui, leur, en, y* sont souvent COI ou COS.

## 3. Le complément d’agent

À la **voix passive**, le **complément d’agent** désigne celui qui fait réellement l’action. Il est introduit par **par** (parfois **de**).

- Le ballon est lancé *par l’attaquant*. (À l’actif : *L’attaquant* lance le ballon.)
- Ce professeur est aimé *de ses élèves*.

Le complément d’agent de la phrase passive devient le **sujet** de la phrase active ; le sujet passif devient le **COD**.

## À retenir

```json
[
  {"notion": "Sujet", "essentiel": "Qui est-ce qui ? / C’est… qui ; le verbe s’accorde avec lui, même inversé ou éloigné"},
  {"notion": "COD", "essentiel": "Complément d’objet relié au verbe sans préposition"},
  {"notion": "COI", "essentiel": "Complément d’objet relié au verbe par une préposition (à, de)"},
  {"notion": "COS", "essentiel": "Second complément d’objet : offrir un livre (COD) à sa sœur (COS)"},
  {"notion": "Complément d’agent", "essentiel": "À la voix passive, celui qui fait l’action ; introduit par « par » ou « de »"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quel est le sujet du verbe entre guillemets ?",
    "donnees": {
      "questions": [
        {
          "q": "Sur la place du village « danse » une troupe de jeunes filles.",
          "choix": [
            "la place du village",
            "une troupe de jeunes filles",
            "jeunes filles"
          ]
        },
        {
          "q": "Les cahiers de mon frère « sont » déchirés.",
          "choix": [
            "mon frère",
            "les cahiers de mon frère",
            "déchirés"
          ]
        },
        {
          "q": "Ces fruits, le vendeur les « propose » à bas prix.",
          "choix": [
            "ces fruits",
            "le vendeur",
            "les"
          ]
        }
      ]
    },
    "reponse": [
      1,
      1,
      1
    ],
    "corrige": "1. « Une troupe de jeunes filles » (sujet inversé). 2. « Les cahiers de mon frère » : le noyau est « cahiers », d’où le pluriel « sont ». 3. « Le vendeur » ; « les » est COD.",
    "indice": "Encadre avec « C’est… qui » devant le verbe."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque groupe entre guillemets à sa fonction.",
    "donnees": {
      "gauche": [
        "Elle lit « un roman ».",
        "Il obéit « à son père ».",
        "Le champ est cultivé « par les paysans ».",
        "Je donne du pain « au mendiant »."
      ],
      "droite": [
        "Complément d’agent",
        "COS",
        "COD",
        "COI"
      ]
    },
    "reponse": {
      "Elle lit « un roman ».": "COD",
      "Il obéit « à son père ».": "COI",
      "Le champ est cultivé « par les paysans ».": "Complément d’agent",
      "Je donne du pain « au mendiant ».": "COS"
    },
    "corrige": "Un roman : COD. À son père : COI. Par les paysans : complément d’agent (voix passive). Au mendiant : COS (le verbe a déjà un COD, « du pain »).",
    "indice": "Regarde s’il y a une préposition, et si le verbe est au passif."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {
      "affirmations": [
        "Dans « Il se souvient de son enfance », « de son enfance » est COI.",
        "Dans « La lettre a été écrite par Aïda », « par Aïda » est COD.",
        "Un infinitif peut être sujet d’un verbe.",
        "Dans « Je lui parle », « lui » est COD."
      ]
    },
    "reponse": [
      true,
      false,
      true,
      false
    ],
    "corrige": "1. Vrai : introduit par « de ». 2. Faux : c’est le complément d’agent. 3. Vrai : « Nager est bon pour la santé ». 4. Faux : « lui » est COI (parler à quelqu’un).",
    "indice": "Remplace le pronom par un nom : je parle à…"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range dans l’ordre les étapes pour transformer « Le vent a déraciné l’arbre » en phrase passive : mettre le verbe au passif (a été déraciné), placer l’ancien COD en tête (l’arbre), ajouter l’ancien sujet en complément d’agent (par le vent).",
    "donnees": null,
    "reponse": [
      "placer l’ancien COD en tête (l’arbre)",
      "mettre le verbe au passif (a été déraciné)",
      "ajouter l’ancien sujet en complément d’agent (par le vent)"
    ],
    "corrige": "On obtient : « L’arbre a été déraciné par le vent. » L’ancien COD devient sujet, le verbe passe au passif au même temps, l’ancien sujet devient complément d’agent.",
    "indice": "La phrase passive commence par son nouveau sujet."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Les mangues que vend la vieille femme sont sucrées », trouve le sujet de « vend » et celui de « sont ». Explique pourquoi on écrit « vend » au singulier et « sont » au pluriel.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le sujet de « vend » est « la vieille femme », inversé : c’est elle qui vend ; donc singulier. « Que » est COD de « vend » (il remplace « les mangues »). Le sujet de « sont » est « les mangues » : c’est elles qui sont sucrées ; donc pluriel.",
    "indice": "Pose « Qui est-ce qui vend ? » puis « Qu’est-ce qui est sucré ? »."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les fonctions verbales ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le COS est-il désigné ainsi en classe, ou comme « complément d’attribution » ?",
  "Le chapitre parle seulement du COD : faut-il garder COI et COS ici ?"
]
```
