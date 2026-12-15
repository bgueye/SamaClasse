# Multiples et diviseurs (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 2 « Multiples et diviseurs » (`chapitre_id` 627, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Multiples, diviseurs, PPCM et PGCD

## Objectifs

- Reconnaître une division euclidienne
- Reconnaître un multiple et un diviseur, utiliser les critères de divisibilité
- Reconnaître un nombre premier
- Décomposer un nombre en produit de facteurs premiers
- Calculer le PPCM et le PGCD de deux nombres

## Introduction

Deux cars quittent la gare routière en même temps : l’un repart toutes les 12 minutes, l’autre toutes les 18 minutes. Quand repartiront-ils de nouveau ensemble ? Pour répondre, il faut chercher les **multiples communs** à 12 et 18. Ce chapitre donne les outils pour le faire vite.

## Corps

## 1. La division euclidienne

Diviser 51 par 9, c’est trouver le **quotient** q et le **reste** r tels que :

> **51 = 9 × q + r** avec **r plus petit que 9**.

Ici 51 = 9 × 5 + 6 : le quotient est 5 et le reste est 6.

51 = 9 × 4 + 15 n’est **pas** une division euclidienne par 9, car 15 est plus grand que 9.

## 2. Multiples et diviseurs

Si **a = b × k** avec k entier naturel, on dit que :

- a est un **multiple** de b ;
- b est un **diviseur** de a ;
- a est **divisible** par b (le reste de la division de a par b est nul).

*Exemple :* 36 = 4 × 9 : 36 est un multiple de 4 et de 9 ; 4 et 9 sont des diviseurs de 36.

**À savoir :**

- 0 est un multiple de tout nombre (0 = b × 0).
- 1 est un diviseur de tout nombre ; tout nombre est multiple et diviseur de lui-même.
- On ne divise **jamais** par 0.

## 3. Critères de divisibilité

| Un nombre est divisible par… | si… | Exemple |
|---|---|---|
| 2 | son chiffre des unités est 0, 2, 4, 6 ou 8 | 1 358 |
| 5 | son chiffre des unités est 0 ou 5 | 2 745 |
| 10 | son chiffre des unités est 0 | 4 310 |
| 3 | la somme de ses chiffres est un multiple de 3 | 123 (1 + 2 + 3 = 6) |
| 9 | la somme de ses chiffres est un multiple de 9 | 819 (8 + 1 + 9 = 18) |

## 4. Les nombres premiers

> Un nombre est **premier** s’il a **exactement deux diviseurs** : 1 et lui-même.

- **1 n’est pas premier** : il n’a qu’un seul diviseur.
- Les nombres premiers plus petits que 50 : 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47.
- **Crible d’Ératosthène** : dans le tableau des nombres de 1 à 100, on barre 1, puis on garde 2 et on barre tous ses multiples, on garde 3 et on barre ses multiples, et ainsi de suite. Les nombres non barrés sont premiers.
- **Pour tester un nombre**, on le divise par 2, 3, 5, 7, 11… Si une division tombe juste, il n’est pas premier. *Exemple :* 91 = 7 × 13, donc 91 n’est pas premier.

## 5. Décomposition en produit de facteurs premiers

On divise le nombre par le plus petit nombre premier possible, puis on recommence avec le quotient, jusqu’à obtenir 1.

| 360 | 2 |
|---|---|
| 180 | 2 |
| 90 | 2 |
| 45 | 3 |
| 15 | 3 |
| 5 | 5 |
| 1 | |

Donc **360 = 2³ × 3² × 5**.

## 6. Le PPCM et le PGCD

On décompose chaque nombre en facteurs premiers.

- **PPCM** (plus petit commun multiple) : produit de **tous** les facteurs, communs ou non, chacun avec son **plus grand** exposant.
- **PGCD** (plus grand commun diviseur) : produit des facteurs **communs seulement**, chacun avec son **plus petit** exposant.

*Exemple :* 12 = 2² × 3 et 45 = 3² × 5.

- PPCM(12 ; 45) = 2² × 3² × 5 = **180**.
- PGCD(12 ; 45) = **3**.

*Retour aux cars :* 12 = 2² × 3 et 18 = 2 × 3², donc PPCM(12 ; 18) = 2² × 3² = 36. Les cars repartiront ensemble au bout de **36 minutes**.

## À retenir

```json
[
  {"notion": "Division euclidienne", "essentiel": "a = b × q + r avec r plus petit que b"},
  {"notion": "Multiple et diviseur", "essentiel": "Si a = b × k, a est un multiple de b et b est un diviseur de a"},
  {"notion": "Critères", "essentiel": "Par 2 : unités paires ; par 5 : 0 ou 5 ; par 3 ou 9 : somme des chiffres multiple de 3 ou de 9"},
  {"notion": "Nombre premier", "essentiel": "Exactement deux diviseurs, 1 et lui-même ; 1 n’est pas premier"},
  {"notion": "PPCM", "essentiel": "Tous les facteurs premiers, chacun avec son plus grand exposant"},
  {"notion": "PGCD", "essentiel": "Les facteurs premiers communs, chacun avec son plus petit exposant"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "1 est un nombre premier.",
      "0 est un multiple de 7.",
      "123 est divisible par 3.",
      "91 est un nombre premier."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : 1 n’a qu’un seul diviseur. 2. Vrai : 0 = 7 × 0. 3. Vrai : 1 + 2 + 3 = 6, multiple de 3. 4. Faux : 91 = 7 × 13.",
    "indice": "Un nombre premier a exactement deux diviseurs."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Quelle égalité traduit la division euclidienne de 51 par 9 ?", "choix": ["51 = 9 × 5 + 6", "51 = 9 × 4 + 15", "51 = 9 × 6 − 3"]},
      {"q": "Le reste de la division euclidienne de 250 par 13 est :", "choix": ["3", "16", "19"]},
      {"q": "Un nombre divisible par 9 est toujours divisible par :", "choix": ["3", "6", "18"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Le reste 6 est plus petit que 9. 2. 13 × 19 = 247 et 250 − 247 = 3. 3. 9 = 3 × 3, donc un multiple de 9 est aussi un multiple de 3.",
    "indice": "Dans une division euclidienne, le reste est toujours plus petit que le diviseur."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Décompose 84 en produit de facteurs premiers sous la forme 84 = 2ᵃ × 3ᵇ × 7ᶜ. Donne a, b et c.",
    "donnees": null,
    "reponse": {"a": 2, "b": 1, "c": 1},
    "corrige": "84 = 2 × 42 = 2 × 2 × 21 = 2 × 2 × 3 × 7. Donc 84 = 2² × 3 × 7 : a = 2, b = 1, c = 1.",
    "indice": "Divise par 2 tant que c’est possible, puis par 3, puis par 7."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule le PPCM et le PGCD de 18 et 42.",
    "donnees": null,
    "reponse": {"PPCM": 126, "PGCD": 6},
    "corrige": "18 = 2 × 3² et 42 = 2 × 3 × 7. PPCM = 2 × 3² × 7 = 126. PGCD = 2 × 3 = 6.",
    "indice": "Décompose d’abord chaque nombre en facteurs premiers."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "À la gare routière, un car pour Thiès part toutes les 12 minutes et un car pour Mbour toutes les 18 minutes. Les deux partent ensemble à 7 h. Au bout de combien de minutes repartiront-ils de nouveau ensemble ?",
    "donnees": null,
    "reponse": {"minutes": 36},
    "corrige": "Les cars repartent ensemble après un multiple commun de 12 et de 18 ; le premier est le PPCM. 12 = 2² × 3 et 18 = 2 × 3², donc PPCM(12 ; 18) = 2² × 3² = 36. Ils repartiront ensemble au bout de 36 minutes, à 7 h 36.",
    "indice": "On cherche le plus petit multiple commun à 12 et à 18."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 11 à 13) ; Sunudaara, « Multiples et diviseurs, 5e ».
- Rédaction originale, aucun passage recopié. Les égalités de division euclidienne et le PPCM(18 ; 42) viennent des exercices du fascicule.
- Erreur de Sunudaara non reprise : le cours cite 1 parmi les exemples de nombres premiers, alors que 1 n’est pas premier (et le crible du même cours le barre).

## Points à vérifier

```json
[
  "Les critères de divisibilité par 9, par 10 (et par 4 ?) sont-ils au programme de 5ème, ou seulement 2, 3 et 5 ?",
  "Le cahier écrit-il PGCD et PPCM, ou PGDC et PPMC comme certains exercices du fascicule ?"
]
```
