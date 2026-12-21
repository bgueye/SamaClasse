# Organisation d’un calcul (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 7 « Organisation d’un calcul » (`chapitre_id` 855, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Organiser un calcul : les priorités

## Objectifs

- Connaître les règles de priorité des opérations
- Calculer une expression avec ou sans parenthèses
- Traduire une phrase en écriture en ligne et en schéma de calcul
- Résoudre un problème en écrivant une seule expression

## Introduction

Combien font 12 + 5 × 9 ? Certains répondent 153, d’autres 57. Pour que tout le monde trouve le même résultat, les mathématiciens ont fixé des **règles de priorité**. La bonne réponse est **57**.

## Corps

## 1. Les règles de priorité

1. On calcule d’abord ce qui est **entre parenthèses**.
2. Puis les **multiplications** et les **divisions**.
3. Enfin les **additions** et les **soustractions**.

> 12 + 5 × 9 = 12 + 45 = **57** ; 3 × (4,5 + 7) = 3 × 11,5 = **34,5** ; 9 × 4 − 18 ÷ 3 + 7 = 36 − 6 + 7 = **37**

## 2. Les suites d’opérations de même niveau

- Une suite d’**additions** ou de **multiplications** se calcule dans l’ordre qu’on veut.
- Une suite de **soustractions** ou de **divisions** (ou un mélange d’additions et de soustractions) se calcule **de gauche à droite** : 13,5 − 3,5 + 10 − 15 = 10 + 10 − 15 = **5** ; 3 468 ÷ 6 ÷ 16 = 578 ÷ 16 = **36,125**.

## 3. Parenthèses et crochets

Quand il y a des parenthèses dans des parenthèses, on utilise des **crochets** [ ] et on commence par les parenthèses **les plus intérieures** :

> [13 + 5 ÷ 2 − (14 − 13) + 12 × 3] = [13 + 2,5 − 1 + 36] = **50,5**

## 4. Écriture en ligne et schéma de calcul

- « Le produit de 5 par la somme de 16 et 2 » s’écrit **5 × (16 + 2)** = 5 × 18 = 90.
- « La différence de 250 et du produit de 6 par la somme de 3 et 5 » s’écrit **250 − 6 × (3 + 5)** = 250 − 48 = 202.
- Un **schéma de calcul** (en arbre) montre l’ordre des opérations : on part des nombres en haut, chaque opération réunit deux résultats, et le résultat final est en bas. Pour 28 − (3 + 5) × 2 : on calcule 3 + 5 = 8, puis 8 × 2 = 16, puis 28 − 16 = 12.

## 5. Résoudre un problème en une expression

Une commerçante commande 5 cartons de 50 sachets d’huile ; il manque 3 sachets dans chaque carton, et on lui offre 13 sachets. Nombre de sachets reçus :

> 5 × (50 − 3) + 13 = 5 × 47 + 13 = 235 + 13 = **248 sachets**.

## À retenir

```json
[
  {"notion": "Priorités", "essentiel": "1. Parenthèses ; 2. multiplications et divisions ; 3. additions et soustractions"},
  {"notion": "Même niveau", "essentiel": "Additions ou multiplications seules : dans n’importe quel ordre ; soustractions, divisions ou mélanges : de gauche à droite"},
  {"notion": "Crochets", "essentiel": "On commence par les parenthèses les plus intérieures"},
  {"notion": "Traduire", "essentiel": "« Le produit de 5 par la somme de 16 et 2 » : 5 × (16 + 2)"},
  {"notion": "Schéma de calcul", "essentiel": "Un arbre qui montre l’ordre des opérations, du haut vers le résultat final"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle opération faut-il faire en premier ?",
    "donnees": {"questions": [
      {"q": "46 − 5,3 × 3 + 5", "choix": ["46 − 5,3", "5,3 × 3", "3 + 5"]},
      {"q": "28 − (3 + 5) × 2", "choix": ["28 − 3", "3 + 5", "5 × 2"]},
      {"q": "50 − 20 − 10", "choix": ["50 − 20", "20 − 10", "peu importe"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. La multiplication 5,3 × 3. 2. La parenthèse 3 + 5. 3. 50 − 20 : une suite de soustractions se calcule de gauche à droite.",
    "indice": "Parenthèses, puis × et ÷, puis + et −."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule en respectant les priorités : a. (18,8 − 2,5) × 6 + 10 ; b. 9 × 4 − 18 ÷ 3 + 7 ; c. (225 − 130) − (10 + 25) − 3 ; d. 27 + 4 + 56 ÷ 7 − 13.",
    "donnees": null,
    "reponse": {"a": 107.8, "b": 37, "c": 57, "d": 26},
    "corrige": "a. 16,3 × 6 + 10 = 97,8 + 10 = 107,8. b. 36 − 6 + 7 = 37. c. 95 − 35 − 3 = 57. d. 27 + 4 + 8 − 13 = 26.",
    "indice": "Écris une ligne de calcul par étape."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’écriture en ligne qui traduit la phrase.",
    "donnees": {"questions": [
      {"q": "Le produit de 5 par la somme de 16 et 2", "choix": ["5 × 16 + 2", "5 × (16 + 2)", "(5 × 16) + 2"]},
      {"q": "La somme de 7 et du produit de 5 par 8", "choix": ["7 + 5 × 8", "(7 + 5) × 8", "7 × 5 + 8"]},
      {"q": "Le quotient de 121 par la différence de 14 et 3", "choix": ["121 ÷ 14 − 3", "121 ÷ (14 − 3)", "(121 ÷ 14) − 3"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. 5 × (16 + 2) = 90. 2. 7 + 5 × 8 = 47 (la multiplication est prioritaire, pas besoin de parenthèses). 3. 121 ÷ (14 − 3) = 11.",
    "indice": "Le dernier mot de calcul de la phrase (« produit », « somme »…) est la dernière opération effectuée."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élève achète 3 stylos à 100 F l’un et 5 cahiers à 250 F l’un. Écris le calcul en une seule ligne, puis calcule sa dépense.",
    "donnees": null,
    "reponse": {"dépense": 1550},
    "corrige": "3 × 100 + 5 × 250 = 300 + 1 250 = 1 550 F.",
    "indice": "Deux produits, puis une somme."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un camion vide pèse 3,5 tonnes. Il transporte 26 sacs de ciment de 50 kg et 1 500 briques de 1,7 kg chacune. Calcule la masse du camion chargé en kg. Peut-il passer sur un pont interdit aux véhicules de plus de 10 tonnes ?",
    "donnees": null,
    "reponse": {"masse du camion chargé en kg": 7350},
    "corrige": "3,5 t = 3 500 kg. Masse : 3 500 + 26 × 50 + 1 500 × 1,7 = 3 500 + 1 300 + 2 550 = 7 350 kg, soit 7,35 t. C’est moins que 10 t : le camion peut passer.",
    "indice": "Convertis les tonnes en kilogrammes avant d’additionner."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 25 à 28) ; Sunudaara, « Organisation d’un calcul 6e ».
- Rédaction originale, aucun passage recopié. Les calculs, les traductions, les sachets d’huile, l’achat de stylos et de cahiers et le camion viennent des exercices 2, 3, 4, 5, 9, 11 et 14 du fascicule. Le prix du cahier (2 500 F dans le fascicule) a été ramené à 250 F, plus réaliste.
- Erreurs de Sunudaara non reprises : « 678 − 790 ÷ 10 = 670,1 » (c’est 599) ; « 34 × 1 690,26 = 54 468,84 » (c’est 57 468,84).

## Points à vérifier

```json
[
  "Le cahier utilise-t-il les crochets [ ] en 6ème ?",
  "Comment le cahier dessine-t-il les schémas de calcul (arbre de haut en bas ou de bas en haut) ?"
]
```
