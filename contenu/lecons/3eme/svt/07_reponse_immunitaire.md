# L'immunité et la réponse immunitaire (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 7 « L'immunité et la réponse immunitaire » (`chapitre_id` 346, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Comment l'organisme se défend : inflammation, phagocytose et anticorps

## Objectifs

- Ordonner les étapes de la réaction inflammatoire
- Décrire la phagocytose
- Définir antigène et anticorps
- Interpréter une courbe de production d'anticorps : réponse primaire, réponse secondaire, mémoire immunitaire

## Introduction

Une épine pique le pied : quelques heures plus tard, la zone est rouge, chaude, gonflée et douloureuse. Des microbes sont entrés, et l'organisme réagit. L'**immunité** est l'ensemble des moyens par lesquels le corps se défend contre ce qui lui est **étranger**.

## Corps

## 1. Les barrières naturelles

La **peau** et les **muqueuses** (nez, bouche, intestin) forment une première barrière contre les microbes. Le mucus, les larmes, l'acidité de l'estomac les arrêtent aussi. Une **plaie** ouvre une porte d'entrée.

## 2. La réaction inflammatoire

Quand des microbes pénètrent, une **réaction inflammatoire** se déclenche rapidement. On reconnaît quatre signes : **rougeur**, **chaleur**, **gonflement** et **douleur**.

Étapes :

1. Les microbes entrent par une plaie et se multiplient.
2. Les vaisseaux sanguins de la zone se **dilatent** : plus de sang arrive (rougeur, chaleur).
3. Du plasma sort des vaisseaux (gonflement), ce qui comprime les nerfs (douleur).
4. Des **globules blancs** sortent des vaisseaux et se dirigent vers les microbes.
5. Ils détruisent les microbes par **phagocytose**. Le **pus** est formé de globules blancs morts et de débris.

## 3. La phagocytose

Certains globules blancs, les **phagocytes**, « mangent » les microbes en quatre étapes :

1. **Adhésion** : le phagocyte se colle au microbe.
2. **Ingestion** : il l'entoure et l'enferme dans une vésicule.
3. **Digestion** : le microbe est détruit à l'intérieur.
4. **Rejet** des débris.

*[Schéma : les quatre étapes de la phagocytose]*

Cette défense est **rapide** et **non spécifique** : elle agit contre n'importe quel microbe.

## 4. Antigènes et anticorps

Un **antigène** est une substance **étrangère** à l'organisme qui provoque une réaction immunitaire (un microbe, sa toxine).

En réponse, certains globules blancs (les **lymphocytes B**) produisent des **anticorps**. Un anticorps est **spécifique** : il se fixe uniquement sur l'antigène qui a provoqué sa production, comme une clé dans sa serrure. Il le neutralise, puis l'ensemble est détruit par phagocytose.

## 5. Réponse primaire, réponse secondaire et mémoire

On mesure la quantité d'anticorps dans le sang après deux contacts avec le même antigène :

- **1er contact** : la production d'anticorps est **lente** (plusieurs jours) et **faible** : c'est la **réponse primaire**.
- **2e contact** (même antigène) : la production est **rapide**, **forte** et **durable** : c'est la **réponse secondaire**.

L'organisme a gardé le souvenir du premier contact : c'est la **mémoire immunitaire**. C'est pourquoi on n'attrape souvent qu'une seule fois certaines maladies (rougeole, varicelle), et c'est le principe de la vaccination.

*[Graphique : quantité d'anticorps en fonction du temps, après un 1er puis un 2e contact]*

## À retenir

```json
[
  {"notion": "Réaction inflammatoire", "essentiel": "Rougeur, chaleur, gonflement, douleur ; les globules blancs arrivent sur place"},
  {"notion": "Phagocytose", "essentiel": "Adhésion, ingestion, digestion, rejet ; défense rapide et non spécifique"},
  {"notion": "Antigène", "essentiel": "Substance étrangère qui déclenche une réaction immunitaire"},
  {"notion": "Anticorps", "essentiel": "Produit par les lymphocytes B ; spécifique d’un antigène"},
  {"notion": "Mémoire immunitaire", "essentiel": "Réponse secondaire plus rapide, plus forte et plus durable que la réponse primaire"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range dans l’ordre les étapes de la phagocytose : digestion, adhésion, rejet des débris, ingestion.",
    "donnees": null,
    "reponse": ["adhésion", "ingestion", "digestion", "rejet des débris"],
    "corrige": "Adhésion → ingestion → digestion → rejet des débris.",
    "indice": "Le phagocyte doit d’abord toucher le microbe avant de l’avaler."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Un signe de la réaction inflammatoire :", "choix": ["la pâleur", "la rougeur", "le froid"]},
      {"q": "Un antigène est :", "choix": ["une substance étrangère à l’organisme", "un globule blanc", "un anticorps"]},
      {"q": "Un anticorps agit :", "choix": ["contre tous les microbes", "seulement contre l’antigène qui l’a fait produire", "seulement contre les virus"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. La rougeur (avec chaleur, gonflement, douleur). 2. Une substance étrangère. 3. L’anticorps est spécifique.",
    "indice": "Relis À retenir."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "On injecte deux fois le même antigène à un animal, à un mois d’intervalle. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Après la première injection, les anticorps apparaissent en quelques heures.",
      "Après la deuxième injection, les anticorps sont produits plus vite.",
      "Après la deuxième injection, la quantité d’anticorps est plus élevée.",
      "Si on injecte ensuite un antigène différent, la réponse est aussi rapide que la réponse secondaire."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : la réponse primaire est lente (plusieurs jours). 2. Vrai. 3. Vrai. 4. Faux : la mémoire est spécifique ; un nouvel antigène provoque une réponse primaire.",
    "indice": "Relis la partie 5 ; n’oublie pas que la mémoire est spécifique."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque signe de l’inflammation à sa cause.",
    "donnees": {
      "gauche": ["Rougeur", "Gonflement", "Douleur", "Pus"],
      "droite": ["Compression des nerfs", "Globules blancs morts et débris", "Afflux de sang", "Sortie de plasma des vaisseaux"]
    },
    "reponse": {"Rougeur": "Afflux de sang", "Gonflement": "Sortie de plasma des vaisseaux", "Douleur": "Compression des nerfs", "Pus": "Globules blancs morts et débris"},
    "corrige": "Rougeur : afflux de sang. Gonflement : sortie de plasma. Douleur : compression des nerfs. Pus : globules blancs morts et débris.",
    "indice": "Relis les étapes de la réaction inflammatoire."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Aminata a eu la rougeole à 5 ans. Ses petits frères l’ont attrapée cette année, mais elle n’est pas tombée malade. Explique pourquoi.",
    "donnees": null,
    "reponse": null,
    "corrige": "Lors de sa première rougeole, son organisme a produit des anticorps contre le virus et a gardé une mémoire immunitaire. Au nouveau contact avec le même virus, la réponse secondaire a été rapide et forte : les anticorps ont neutralisé le virus avant qu’elle ne tombe malade.",
    "indice": "Pense à la mémoire immunitaire et à la réponse secondaire."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 7, objectifs : réaction inflammatoire, phagocytose, production d’anticorps, courbe, réponses primaire et secondaire, mémoire) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les lymphocytes T et l’immunité cellulaire sont-ils vus dans cette leçon ou dans la suivante ?",
  "Deux schémas à dessiner (phagocytose, courbe des anticorps)."
]
```
