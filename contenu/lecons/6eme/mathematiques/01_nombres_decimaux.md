# Nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 1 « Nombres décimaux arithmétiques » (`chapitre_id` 849, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les nombres décimaux arithmétiques

## Objectifs

- Lire et écrire un nombre entier en chiffres et en lettres
- Connaître le rang de chaque chiffre d’un nombre
- Reconnaître la partie entière et la partie décimale d’un nombre décimal
- Utiliser les ensembles ℕ et 𝔻 et les symboles ∈, ∉ et ⊂

## Introduction

Au marché, un kilo de riz coûte 450 F ; à la boutique, Awa mesure 2,75 m de tissu. Le premier nombre est un **entier naturel**, le second un **nombre décimal**. Dans ce chapitre, tu vas apprendre à lire, écrire et décomposer ces nombres.

## Corps

## 1. Chiffres et nombres entiers naturels

- On écrit tous les nombres avec dix **chiffres** : 0, 1, 2, 3, 4, 5, 6, 7, 8, 9.
- Les nombres 0, 1, 2, 3, … 450, … 1 000 000 … sont les **entiers naturels**. Leur ensemble se note **ℕ**.
- Chaque entier naturel a un **suivant** (on ajoute 1) ; chaque entier naturel sauf 0 a un **précédent** (on enlève 1). Le suivant de 900 900 est 900 901 ; son précédent est 900 899.

## 2. Le rang des chiffres

La valeur d’un chiffre dépend de sa **place** (son **rang**) dans le nombre. Pour bien lire un grand nombre, on regroupe les chiffres **par trois** à partir de la droite.

| Milliards | Millions | Milliers | Unités simples |
|---|---|---|---|
| c d u | c d u | c d u | c d u |
| | 1 | 353 | 287 |

(c = centaines, d = dizaines, u = unités)

- Dans 1 353 287 : 1 est le chiffre des **millions**, 7 le chiffre des **unités**, 8 celui des **dizaines**, 2 celui des **centaines**.
- On lit : « un million trois cent cinquante-trois mille deux cent quatre-vingt-sept ».
- Règles d’écriture en lettres : **mille** est invariable (trois mille) ; **vingt** et **cent** prennent un **s** quand ils sont multipliés et terminent le nombre (quatre-vingts, deux cents), mais pas sinon (quatre-vingt-sept, deux cent cinq). On met un trait d’union entre les dizaines et les unités : vingt-trois, soixante-dix-huit.

## 3. Les nombres décimaux

> Un **nombre décimal** s’écrit avec une **virgule** : à gauche, la **partie entière** ; à droite, la **partie décimale**.

Dans **147,12** : la partie entière est **147**, la partie décimale est **0,12**. On peut écrire 147,12 = 147 + 0,12.

Après la virgule, les rangs sont les **dixièmes**, les **centièmes**, les **millièmes** :

| centaines | dizaines | unités | , | dixièmes | centièmes | millièmes |
|---|---|---|---|---|---|---|
| 1 | 4 | 7 | , | 1 | 2 | |

- 1 dixième = 0,1 ; 1 centième = 0,01 ; 1 millième = 0,001.
- Les zéros placés à la fin de la partie décimale ne changent pas le nombre : **300,120 = 300,12** ; 15,80 = 15,8. Mais 15,08 n’est pas égal à 15,8 !
- Un entier est aussi un nombre décimal : 1 500 = 1 500,0.

## 4. Les ensembles ℕ et 𝔻

- L’ensemble des nombres décimaux arithmétiques se note **𝔻**.
- On écrit **7 ∈ ℕ** (« 7 appartient à ℕ ») et **7,5 ∉ ℕ** (« 7,5 n’appartient pas à ℕ »), mais 7,5 ∈ 𝔻.
- Tout entier naturel est un décimal : on dit que ℕ est **inclus** dans 𝔻 et on écrit **ℕ ⊂ 𝔻**.
- On écrit un ensemble entre accolades : A = {0 ; 7 ; 9}. L’ensemble des chiffres de 900 900 est {0 ; 9}.
- Avec deux ensembles A et B : **A ∩ B** (« A inter B ») contient les éléments communs ; **A ∪ B** (« A union B ») contient tous les éléments des deux. Un ensemble sans élément est l’**ensemble vide**, noté ∅.

## À retenir

```json
[
  {"notion": "Rang d’un chiffre", "essentiel": "La valeur d’un chiffre dépend de sa place : unités, dizaines, centaines, milliers, millions…"},
  {"notion": "Nombre décimal", "essentiel": "Partie entière à gauche de la virgule, partie décimale à droite : 147,12 = 147 + 0,12"},
  {"notion": "Rangs après la virgule", "essentiel": "Dixièmes (0,1), centièmes (0,01), millièmes (0,001)"},
  {"notion": "Zéros inutiles", "essentiel": "Les zéros à la fin de la partie décimale ne changent pas le nombre : 15,80 = 15,8"},
  {"notion": "Ensembles", "essentiel": "ℕ : entiers naturels ; 𝔻 : décimaux ; ℕ ⊂ 𝔻 ; ∈ appartient, ∉ n’appartient pas"}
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
      {"q": "Dans 4 527,36, le chiffre 2 est le chiffre des :", "choix": ["unités", "dizaines", "centaines"]},
      {"q": "Dans 4 527,36, le chiffre 6 est le chiffre des :", "choix": ["dixièmes", "centièmes", "millièmes"]},
      {"q": "« Deux mille vingt » s’écrit :", "choix": ["2 200", "2 020", "20 020"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. Dizaines (4 milliers, 5 centaines, 2 dizaines, 7 unités). 2. Centièmes (3 dixièmes, 6 centièmes). 3. 2 020.",
    "indice": "Écris le nombre dans le tableau des rangs."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque nombre à sa partie décimale.",
    "donnees": {"gauche": ["17,35", "701,03", "140,001", "15,08"], "droite": ["0,08", "0,001", "0,35", "0,03"]},
    "reponse": {"17,35": "0,35", "701,03": "0,03", "140,001": "0,001", "15,08": "0,08"},
    "corrige": "17,35 → 0,35 ; 701,03 → 0,03 ; 140,001 → 0,001 ; 15,08 → 0,08.",
    "indice": "La partie décimale, c’est ce qui est à droite de la virgule, précédé de « 0, »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "15,8 et 15,80 sont deux écritures du même nombre.",
      "15,8 et 15,08 sont deux écritures du même nombre.",
      "7,5 ∈ ℕ",
      "ℕ ⊂ 𝔻"
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai : le zéro final ne change rien. 2. Faux : 15,08 a 0 dixième et 8 centièmes. 3. Faux : 7,5 n’est pas un entier. 4. Vrai : tout entier naturel est un décimal.",
    "indice": "Compare les chiffres rang par rang."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Avec les chiffres 0, 7 et 6, utilisés chacun une seule fois, écris le plus grand et le plus petit nombre de trois chiffres. 2. Donne le suivant et le précédent de 900 900.",
    "donnees": null,
    "reponse": {"plus grand": 760, "plus petit": 607, "suivant de 900 900": 900901, "précédent de 900 900": 900899},
    "corrige": "1. Plus grand : 760. Plus petit : 607 (« 067 » n’est pas un nombre de trois chiffres). 2. Suivant : 900 901 ; précédent : 900 899.",
    "indice": "Un nombre de trois chiffres ne commence pas par 0."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Trouve le nombre mystère : il a deux chiffres après la virgule ; il a la même partie entière que 1 890,893 ; son chiffre des centièmes est celui de 320,815 ; son chiffre des dixièmes est la moitié de celui de 798,635.",
    "donnees": null,
    "reponse": {"nombre mystère": 1890.31},
    "corrige": "Partie entière : 1 890. Chiffre des centièmes de 320,815 : 1. Chiffre des dixièmes de 798,635 : 6, dont la moitié est 3. Le nombre est 1 890,31.",
    "indice": "Trouve d’abord la partie entière, puis le chiffre des dixièmes, puis celui des centièmes."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 7 et 8) ; Sunudaara, « Les nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Le nombre 900 900, les chiffres 0, 7, 6 et le nombre mystère viennent des exercices 2, 3 et 15 (chapitre « Rangement ») du fascicule.
- Erreurs de Sunudaara non reprises : un nombre écrit « 2 946 97 » pour 294 797 ; un chiffre 6 en double dans l’ensemble des chiffres ; « neuf cent-un » ; décimaux écrits avec un point au lieu de la virgule.

## Points à vérifier

```json
[
  "Le cahier introduit-il les ensembles ℕ et 𝔻 et les symboles ∪ et ∩ dès ce chapitre ?",
  "Quelle orthographe des nombres en lettres le cahier suit-il (traits d’union partout ou non) ?"
]
```
