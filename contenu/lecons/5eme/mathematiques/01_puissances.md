# Puissances dans D (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 1 « Puissances dans D » (`chapitre_id` 626, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les puissances d’un nombre décimal

## Objectifs

- Écrire un produit de facteurs égaux sous la forme d’une puissance
- Calculer une puissance d’un nombre décimal
- Utiliser les règles de calcul sur les puissances
- Respecter la priorité des puissances dans un calcul

## Introduction

Un commerçant a 5 caisses ; chaque caisse contient 5 cartons, chaque carton 5 paquets et chaque paquet 5 objets. Pour compter les objets, on calcule 5 × 5 × 5 × 5. Ce produit de **facteurs égaux** s’écrit plus simplement **5⁴** : c’est une **puissance**.

## Corps

## 1. Définition

> Si a est un nombre décimal et n un entier naturel supérieur ou égal à 2, la **puissance n-ième** de a, notée **aⁿ**, est le produit de **n facteurs égaux à a** :
> aⁿ = a × a × … × a (n facteurs).

- a est la **base**, n est l’**exposant**.
- a² se lit « a au carré » ; a³ se lit « a au cube ».
- Par convention : **a¹ = a** et, si a n’est pas nul, **a⁰ = 1**.

*Exemples :* 2³ = 2 × 2 × 2 = 8 ; 1,5² = 1,5 × 1,5 = 2,25 ; 10⁴ = 10 000.

**Attention :** 2³ n’est pas 2 × 3. Ici 2³ = 8 alors que 2 × 3 = 6.

## 2. Les puissances de 10

10ⁿ s’écrit avec un 1 suivi de **n zéros** : 10² = 100 ; 10⁵ = 100 000 ; 10⁰ = 1.

## 3. Produit de puissances d’un même nombre

> **aᵐ × aⁿ = aᵐ⁺ⁿ** : on **ajoute** les exposants.

*Exemple :* 7³ × 7⁶ = 7⁹, car on a 3 facteurs 7 puis 6 facteurs 7, soit 9 facteurs 7.

## 4. Puissance d’une puissance

> **(aᵐ)ⁿ = aᵐ×ⁿ** : on **multiplie** les exposants.

*Exemple :* (5⁴)² = 5⁴ × 5⁴ = 5⁸.

## 5. Puissance d’un produit

> **(a × b)ⁿ = aⁿ × bⁿ**

*Exemple :* (2 × 5)³ = 2³ × 5³ = 8 × 125 = 1 000, et on vérifie que 10³ = 1 000.

**Attention :** 2 × 7³ n’est pas égal à (2 × 7)³. 2 × 7³ = 2 × 343 = 686 alors que (2 × 7)³ = 14³ = 2 744.

## 6. Priorité des puissances

Dans un calcul sans parenthèses, on calcule d’abord les **puissances**, puis les multiplications et les divisions, enfin les additions et les soustractions.

*Exemple :* A = 50 − 2³ × 3 + 4²
A = 50 − 8 × 3 + 16
A = 50 − 24 + 16
**A = 42**

## À retenir

```json
[
  {"notion": "Puissance", "essentiel": "aⁿ est le produit de n facteurs égaux à a ; a est la base, n l’exposant"},
  {"notion": "Cas particuliers", "essentiel": "a¹ = a ; a⁰ = 1 si a n’est pas nul ; 10ⁿ = 1 suivi de n zéros"},
  {"notion": "Produit", "essentiel": "aᵐ × aⁿ = aᵐ⁺ⁿ : on ajoute les exposants"},
  {"notion": "Puissance d’une puissance", "essentiel": "(aᵐ)ⁿ = aᵐ×ⁿ : on multiplie les exposants"},
  {"notion": "Puissance d’un produit", "essentiel": "(a × b)ⁿ = aⁿ × bⁿ"},
  {"notion": "Priorité", "essentiel": "Les puissances se calculent avant les multiplications, les divisions, les additions et les soustractions"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "5 × 5 × 5 s’écrit :", "choix": ["5³", "3⁵", "15"]},
      {"q": "2⁴ est égal à :", "choix": ["8", "16", "6"]},
      {"q": "7⁰ est égal à :", "choix": ["0", "1", "7"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Trois facteurs égaux à 5 : 5³. 2. 2⁴ = 2 × 2 × 2 × 2 = 16. 3. Un nombre non nul à la puissance 0 vaut 1.",
    "indice": "L’exposant compte le nombre de facteurs égaux."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule : 3⁴ ; 0,5² ; 10⁵.",
    "donnees": null,
    "reponse": {"3⁴": 81, "0,5²": 0.25, "10⁵": 100000},
    "corrige": "3⁴ = 3 × 3 × 3 × 3 = 81. 0,5² = 0,5 × 0,5 = 0,25. 10⁵ = 100 000 (un 1 suivi de 5 zéros).",
    "indice": "Écris chaque puissance sous la forme d’un produit avant de calculer."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Écris chaque expression sous la forme d’une seule puissance et donne l’exposant obtenu : 7³ × 7⁶ = 7^? ; (5⁴)² = 5^? ; 2⁵ × 3⁵ = 6^?",
    "donnees": null,
    "reponse": {"7³ × 7⁶": 9, "(5⁴)²": 8, "2⁵ × 3⁵": 5},
    "corrige": "7³ × 7⁶ = 7³⁺⁶ = 7⁹. (5⁴)² = 5⁴×² = 5⁸. 2⁵ × 3⁵ = (2 × 3)⁵ = 6⁵.",
    "indice": "Produit de même base : on ajoute ; puissance d’une puissance : on multiplie."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Ton camarade a écrit les égalités suivantes. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "4² = 2⁴",
      "2 × 7³ = (2 × 7)³",
      "(7 × 5)⁶ = 7⁶ × 5⁶",
      "(11⁷)⁵ = 11¹²"
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : 4² = 16 et 2⁴ = 16 (c’est une coïncidence : 2³ = 8 mais 3² = 9). 2. Faux : 2 × 7³ = 686 et (2 × 7)³ = 2 744. 3. Vrai : puissance d’un produit. 4. Faux : (11⁷)⁵ = 11³⁵, on multiplie les exposants.",
    "indice": "Calcule les deux membres quand tu as un doute."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un commerçant possède 5 caisses contenant chacune 5 cartons ; chaque carton contient 5 paquets et chaque paquet 5 objets. Écris le nombre d’objets sous la forme d’une puissance de 5, puis calcule-le. Calcule ensuite B = 2 + 3 × 2³ − 4².",
    "donnees": null,
    "reponse": {"exposant": 4, "objets": 625, "B": 10},
    "corrige": "Nombre d’objets : 5 × 5 × 5 × 5 = 5⁴ = 625. B = 2 + 3 × 8 − 16 = 2 + 24 − 16 = 10.",
    "indice": "Pour B, calcule d’abord les puissances, puis la multiplication."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 8 à 10) ; Sunudaara, « La puissance dans D, 5e ».
- Rédaction originale, aucun passage recopié. Le commerçant et ses 5 caisses viennent de l’exercice 12 du fascicule.
- Erreur de Sunudaara non reprise : la règle de la puissance d’un produit y est écrite « aⁿ × bᵇ » au lieu de aⁿ × bⁿ.

## Points à vérifier

```json
[
  "La convention a⁰ = 1 est-elle vue dès la 5ème, ou seulement en 4ème ?",
  "« D » désigne-t-il ici les décimaux positifs seulement ? Les puissances de nombres négatifs, comme (−3)⁴, sont vues au chapitre des décimaux relatifs dans le fascicule.",
  "Les puissances de 10 (10ⁿ) sont-elles au programme de ce chapitre ?"
]
```
