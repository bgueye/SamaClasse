# Multiplication de nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 5 « Multiplication de nombres décimaux arithmétiques » (`chapitre_id` 853, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La multiplication des nombres décimaux

## Objectifs

- Connaître le vocabulaire de la multiplication : facteurs, produit
- Effectuer une multiplication de nombres décimaux
- Multiplier rapidement par 10, 100, 1 000 et par 0,1, 0,01
- Utiliser les propriétés de la multiplication, dont la distributivité
- Calculer le carré et le cube d’un nombre

## Introduction

Le kilo de sucre coûte 650 F. Pour 2,5 kg, on paie 650 × 2,5 = 1 625 F. La **multiplication** sert partout : prix, aires, volumes… Dans ce chapitre, tu vas apprendre à multiplier des nombres décimaux et à calculer vite.

## Corps

## 1. Vocabulaire

Dans l’égalité **3 × 2,5 = 7,5** :
- l’opération est une **multiplication** (signe **×**) ;
- 3 et 2,5 sont les **facteurs** ;
- 7,5 est le **produit**.

## 2. Effectuer une multiplication

On multiplie **sans s’occuper des virgules**, puis on place la virgule : le produit a **autant de chiffres après la virgule que les deux facteurs réunis**.

> 7,81 × 9,6 : on calcule 781 × 96 = 74 976. Il y a 2 + 1 = 3 chiffres après la virgule : **7,81 × 9,6 = 74,976**.

**Multiplier par 10, 100, 1 000** : on déplace la virgule de 1, 2 ou 3 rangs vers la **droite**. 23,45 × 1 000 = 23 450.
**Multiplier par 0,1, 0,01, 0,001** : on déplace la virgule de 1, 2 ou 3 rangs vers la **gauche**. 308,2 × 0,01 = 3,082.

**Ordre de grandeur** : 15,8 × 7,3 ≈ 16 × 7 = 112 (valeur exacte : 115,34).

## 3. Propriétés de la multiplication

| Propriété | Écriture | Exemple |
|---|---|---|
| **Commutativité** | a × b = b × a | 42 × 0,9 = 0,9 × 42 = 37,8 |
| **Associativité** | (a × b) × c = a × (b × c) | (7,5 × 2) × 5 = 7,5 × (2 × 5) = 75 |
| **Un** ne change rien (élément neutre) | a × 1 = a | 9,7 × 1 = 9,7 |
| **Zéro** annule tout (élément absorbant) | a × 0 = 0 | 324,765 × 0 = 0 |

Pour calculer vite, on regroupe les facteurs qui donnent un nombre rond : 4 × 3,5 × 25 = (4 × 25) × 3,5 = 100 × 3,5 = **350**.

## 4. La distributivité

> **a × (b + c) = a × b + a × c** et **a × (b − c) = a × b − a × c**

- Développer : 5 × (7,5 + 8,5) = 5 × 7,5 + 5 × 8,5 = 37,5 + 42,5 = 80. On peut aussi calculer directement : 5 × 16 = 80.
- Factoriser pour calculer vite : 6,6 × 7 + 3,4 × 7 = (6,6 + 3,4) × 7 = 10 × 7 = **70** ; 141 × 60 − 140 × 60 = (141 − 140) × 60 = **60**.

## 5. Carré et cube

- Le **carré** de a est **a × a**, noté **a²** (« a au carré »). 12² = 144 ; 1,5² = 2,25.
- Le **cube** de a est **a × a × a**, noté **a³** (« a au cube »). 3³ = 27 ; 2³ = 8.
- Un bassin en forme de cube de 5 m d’arête : aire du fond 5² = 25 m² ; volume 5³ = 125 m³.

## À retenir

```json
[
  {"notion": "Vocabulaire", "essentiel": "Dans a × b = c, a et b sont les facteurs, c est le produit"},
  {"notion": "Virgule", "essentiel": "Le produit a autant de chiffres après la virgule que les deux facteurs réunis"},
  {"notion": "× 10, × 0,1", "essentiel": "× 10, 100, 1 000 : virgule vers la droite ; × 0,1, 0,01, 0,001 : virgule vers la gauche"},
  {"notion": "Propriétés", "essentiel": "Commutativité, associativité ; a × 1 = a ; a × 0 = 0"},
  {"notion": "Distributivité", "essentiel": "a × (b + c) = a × b + a × c ; a × (b − c) = a × b − a × c"},
  {"notion": "Carré et cube", "essentiel": "a² = a × a ; a³ = a × a × a"}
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
      {"q": "Dans 3 × 2,5 = 7,5, les nombres 3 et 2,5 sont :", "choix": ["les termes", "les facteurs", "les produits"]},
      {"q": "23,45 × 1 000 =", "choix": ["2 345", "23 450", "234,5"]},
      {"q": "308,2 × 0,01 =", "choix": ["3,082", "30,82", "30 820"]},
      {"q": "324,765 × 0 =", "choix": ["324,765", "0", "1"]}
    ]},
    "reponse": [1, 1, 0, 1],
    "corrige": "1. Les facteurs. 2. 23 450 (virgule de 3 rangs vers la droite). 3. 3,082 (virgule de 2 rangs vers la gauche). 4. 0 : zéro est absorbant.",
    "indice": "Relis les parties 1 à 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Effectue : a. 456 × 23 ; b. 7,81 × 9,6 ; c. 42 × 0,9 × 1,3.",
    "donnees": null,
    "reponse": {"a": 10488, "b": 74.976, "c": 49.14},
    "corrige": "a. 456 × 23 = 10 488. b. 781 × 96 = 74 976, avec 3 chiffres après la virgule : 74,976. c. 42 × 0,9 = 37,8 ; 37,8 × 1,3 = 49,14.",
    "indice": "Multiplie sans les virgules, puis compte les chiffres après la virgule."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule astucieusement avec la distributivité : A = 3,5 × (9,2 + 5,8) ; B = 141 × 60 − 140 × 60 ; C = 6,6 × 7 + 7 × 3,4.",
    "donnees": null,
    "reponse": {"A": 52.5, "B": 60, "C": 70},
    "corrige": "A = 3,5 × 15 = 52,5. B = (141 − 140) × 60 = 1 × 60 = 60. C = 7 × (6,6 + 3,4) = 7 × 10 = 70.",
    "indice": "Repère le facteur commun aux deux produits."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque nombre à son carré.",
    "donnees": {"gauche": ["4", "5", "1,5", "7"], "droite": ["49", "2,25", "25", "16"]},
    "reponse": {"4": "16", "5": "25", "1,5": "2,25", "7": "49"},
    "corrige": "4² = 16 ; 5² = 25 ; 1,5² = 1,5 × 1,5 = 2,25 ; 7² = 49.",
    "indice": "Le carré de a, c’est a × a (et non a × 2)."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Robert a 10 000 F. Il veut acheter 12 cahiers à 250 F l’un, 8 stylos à 100 F l’un et 5 livres à 950 F l’un. Calcule sa dépense. A-t-il assez d’argent ? Combien lui reste-t-il ?",
    "donnees": null,
    "reponse": {"dépense": 8550, "reste": 1450},
    "corrige": "Cahiers : 12 × 250 = 3 000 F. Stylos : 8 × 100 = 800 F. Livres : 5 × 950 = 4 750 F. Dépense : 3 000 + 800 + 4 750 = 8 550 F. C’est moins que 10 000 F : il a assez d’argent. Il lui reste 10 000 − 8 550 = 1 450 F.",
    "indice": "Calcule le prix de chaque sorte d’article, puis additionne."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 17 à 20) ; Sunudaara, « Multiplication des nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Les calculs et le problème de Robert viennent des exercices 2, 4, 9, 10, 11, 14 et 18 du fascicule ; le sucre et le bassin cubique viennent de Sunudaara.
- Erreurs de Sunudaara non reprises : « 625 F × 2,5 = 1 625 F » (le prix est 650 F) ; formule de distributivité avec un « (a × b) = » en trop.
- Erreur du fascicule écartée : l’exercice 17 (7 rouleaux de 50 m à 225 000 F, revendus 835 F le mètre) conduit à une grosse perte, pas à un bénéfice ; il n’est pas repris.

## Points à vérifier

```json
[
  "Les mots « élément neutre » et « élément absorbant » sont-ils employés en 6ème ?",
  "La distributivité dans le sens « factoriser » (exercice 3) est-elle au programme de 6ème ?"
]
```
