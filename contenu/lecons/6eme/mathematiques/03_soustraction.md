# Soustraction de deux nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 3 « Soustraction de deux nombres décimaux arithmétiques » (`chapitre_id` 851, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La soustraction des nombres décimaux

## Objectifs

- Connaître le vocabulaire de la soustraction : termes, différence
- Poser et effectuer une soustraction de nombres décimaux
- Trouver un terme manquant dans une égalité
- Vérifier une soustraction par une addition

## Introduction

Un tonneau contient 230 litres d’huile ; le boutiquier en vend 143 litres. Combien en reste-t-il ? Pour le savoir, on **soustrait** : 230 − 143 = 87 litres.

## Corps

## 1. Vocabulaire

Dans l’égalité **58,7 − 38,1 = 20,6** :
- l’opération est une **soustraction** (signe **−**) ;
- 58,7 et 38,1 sont les **termes** ;
- 20,6 est la **différence**.

On ne peut soustraire que si le premier terme est **supérieur ou égal** au second (pour l’instant, avec les nombres décimaux arithmétiques).

## 2. Poser une soustraction

Comme pour l’addition, on **aligne les virgules** et on complète par des zéros si besoin :

```
   1 6 9,7 1 0
 −     3,0 0 5
 -------------
   1 6 6,7 0 5
```

**Vérifier** : on additionne la différence et le second terme ; on doit retrouver le premier terme : 166,705 + 3,005 = 169,71. ✔

## 3. Propriétés

- La soustraction **n’est pas commutative** : 12,5 − 4,5 = 8, mais 4,5 − 12,5 n’est pas possible ici.
- Dans une suite de soustractions, on calcule **de gauche à droite** : 50 − 20 − 10 = 30 − 10 = 20 (et non 50 − 10 = 40).
- La différence **ne change pas** si on ajoute (ou retire) le même nombre aux deux termes : 12,5 − 4,5 = (12,5 + 7) − (4,5 + 7) = 19,5 − 11,5 = 8. C’est utile pour calculer de tête : 1 001,4 − 889 = 1 012,4 − 900 = 112,4.

## 4. Trouver un terme manquant

| Égalité | Le nombre manquant se calcule par | Exemple |
|---|---|---|
| a + … = b | b − a | 27 + … = 50 → 50 − 27 = **23** |
| … − a = b | b + a | … − 35,25 = 25,35 → 25,35 + 35,25 = **60,6** |
| a − … = b | a − b | 328,37 − … = 37 → 328,37 − 37 = **291,37** |

## 5. Ordre de grandeur

On peut estimer une différence en arrondissant les termes : 436 − 70,84 ≈ 440 − 70 = **370** (valeur exacte : 365,16).

## À retenir

```json
[
  {"notion": "Vocabulaire", "essentiel": "Dans a − b = c, a et b sont les termes, c est la différence"},
  {"notion": "Poser la soustraction", "essentiel": "Aligner les virgules et compléter par des zéros"},
  {"notion": "Vérification", "essentiel": "Différence + second terme = premier terme"},
  {"notion": "Propriétés", "essentiel": "Pas commutative ; on calcule de gauche à droite ; la différence ne change pas si on ajoute le même nombre aux deux termes"},
  {"notion": "Terme manquant", "essentiel": "a + … = b donne b − a ; … − a = b donne b + a ; a − … = b donne a − b"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Pose puis effectue : a. 2 008 − 30,1 ; b. 0,35 − 0,035 ; c. 5 896,007 − 3 047,1.",
    "donnees": null,
    "reponse": {"a": 1977.9, "b": 0.315, "c": 2848.907},
    "corrige": "a. 2 008,0 − 30,1 = 1 977,9. b. 0,350 − 0,035 = 0,315. c. 5 896,007 − 3 047,100 = 2 848,907.",
    "indice": "Aligne les virgules et complète avec des zéros."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Trouve le nombre qui manque : a. 42,5 + … = 82,5 ; b. … + 35,15 = 102,75 ; c. 328,37 − … = 37 ; d. … − 35,25 = 25,35.",
    "donnees": null,
    "reponse": {"a": 40, "b": 67.6, "c": 291.37, "d": 60.6},
    "corrige": "a. 82,5 − 42,5 = 40. b. 102,75 − 35,15 = 67,6. c. 328,37 − 37 = 291,37. d. 25,35 + 35,25 = 60,6.",
    "indice": "Regarde le tableau de la partie 4."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Un élève a écrit ces résultats. Contrôle-les : vrai ou faux ?",
    "donnees": {"affirmations": [
      "98,01 − 12,01 = 86",
      "453,45 − 0,123 = 312,34",
      "76 + 35,51 = 102,35",
      "812,33 + 19,52 = 831,85"
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai. 2. Faux : 453,45 − 0,123 = 453,327. 3. Faux : 76 + 35,51 = 111,51. 4. Vrai.",
    "indice": "Commence par un ordre de grandeur : 453 − 0,1 ne peut pas donner 312."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un rouleau de tissu mesure 27,25 m. On le partage en trois coupons. Le premier mesure 648 cm, le deuxième 13,4 m. Quelle est la longueur du troisième coupon, en mètres ?",
    "donnees": null,
    "reponse": {"troisième coupon en m": 7.37},
    "corrige": "648 cm = 6,48 m. Les deux premiers coupons : 6,48 + 13,4 = 19,88 m. Troisième coupon : 27,25 − 19,88 = 7,37 m.",
    "indice": "Convertis d’abord 648 cm en mètres."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "50 personnes prennent un bus. Au 1er arrêt, 20 descendent et 15 montent. Au 2e arrêt, 10 descendent et 8 montent. Au 3e arrêt, 12 descendent et 25 montent. Au 4e arrêt, le terminus, tout le monde descend. Combien de passagers descendent au terminus ?",
    "donnees": null,
    "reponse": {"passagers au terminus": 56},
    "corrige": "Après le 1er arrêt : 50 − 20 + 15 = 45. Après le 2e : 45 − 10 + 8 = 43. Après le 3e : 43 − 12 + 25 = 56. Au terminus, 56 personnes descendent.",
    "indice": "Calcule le nombre de passagers après chaque arrêt."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 11 à 13) ; Sunudaara, « Soustraction de deux nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Le tonneau d’huile, le contrôle des résultats d’un élève, le rouleau de tissu et le bus viennent des exercices 5, 7, 11 et 15 du fascicule.
- Erreurs de Sunudaara non reprises : « z − x = y ou z − x = y » (même égalité répétée) ; soustraction « possible si le premier terme est supérieur » (il faut « supérieur ou égal »).
- L’exercice 3 du fascicule propose « 812,33 + 19,52 = 916,32 » ; on l’a remplacé par le résultat juste pour avoir des affirmations vraies et fausses.

## Points à vérifier

```json
[
  "Le cahier présente-t-il la règle « la différence ne change pas si on ajoute le même nombre aux deux termes » ?"
]
```
