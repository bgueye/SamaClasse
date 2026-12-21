# Addition de deux nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 2 « Addition de deux nombres décimaux arithmétiques » (`chapitre_id` 850, statut `source`)
- Statut prévu : `a_verifier`

## Titre

L’addition des nombres décimaux

## Objectifs

- Connaître le vocabulaire de l’addition : termes, somme
- Poser et effectuer une addition de nombres décimaux
- Utiliser les propriétés de l’addition pour calculer vite
- Donner un ordre de grandeur d’une somme

## Introduction

Madame Diouf achète 45,5 m de bazin, 7,75 m de lagos et 32 m de voile. Pour savoir combien de tissu elle emporte, il faut **additionner** ces longueurs. Avant de calculer, on peut aussi **estimer** le résultat pour éviter les erreurs.

## Corps

## 1. Vocabulaire

Dans l’égalité **3,6 + 15 = 18,6** :
- l’opération est une **addition** (signe **+**) ;
- 3,6 et 15 sont les **termes** ;
- 18,6 est la **somme**.

## 2. Poser une addition

On écrit les nombres l’un sous l’autre en **alignant les virgules** (unités sous unités, dixièmes sous dixièmes…). On peut compléter par des zéros pour avoir le même nombre de chiffres après la virgule.

```
   4 5,5 0
 +   7,7 5
 + 3 2,0 0
 ---------
   8 5,2 5
```

Madame Diouf emporte **85,25 m** de tissu.

## 3. Propriétés de l’addition

| Propriété | Écriture | Exemple |
|---|---|---|
| **Commutativité** : on peut changer l’ordre des termes | a + b = b + a | 10 + 16,1 = 16,1 + 10 = 26,1 |
| **Associativité** : on peut regrouper les termes comme on veut | (a + b) + c = a + (b + c) | (10 + 16,1) + 3,4 = 10 + (16,1 + 3,4) = 29,5 |
| **Zéro** ne change pas la somme (élément neutre) | a + 0 = a | 10 + 0 = 10 |

Ces propriétés permettent de **calculer vite** en regroupant les termes qui « vont bien ensemble » :

> 4,5 + 7 + 5,5 + 3 = (4,5 + 5,5) + (7 + 3) = 10 + 10 = **20**

## 4. Ordre de grandeur

Pour **estimer** une somme, on remplace chaque terme par un nombre proche et facile (arrondi à la dizaine, à la centaine…), puis on additionne.

> Un pagne à 2 650 F, une chemise à 4 175 F, un pantalon à 6 200 F : à la centaine près, 2 700 + 4 200 + 6 200 = **13 100 F** environ. Le prix exact est 13 025 F.

L’ordre de grandeur permet de **vérifier** un résultat : si on trouve 1 302,5 F, on sait tout de suite qu’on s’est trompé de virgule.

## À retenir

```json
[
  {"notion": "Vocabulaire", "essentiel": "Dans a + b = c, a et b sont les termes, c est la somme"},
  {"notion": "Poser l’addition", "essentiel": "Aligner les virgules : unités sous unités, dixièmes sous dixièmes"},
  {"notion": "Commutativité et associativité", "essentiel": "On peut changer l’ordre des termes et les regrouper : a + b = b + a ; (a + b) + c = a + (b + c)"},
  {"notion": "Zéro", "essentiel": "a + 0 = a : zéro est l’élément neutre de l’addition"},
  {"notion": "Ordre de grandeur", "essentiel": "On arrondit chaque terme pour estimer la somme et vérifier son calcul"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Dans l’égalité 58,4 + 21,6 = 80, choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "58,4 et 21,6 sont :", "choix": ["les termes", "les facteurs", "les sommes"]},
      {"q": "80 est :", "choix": ["un terme", "la somme", "la différence"]},
      {"q": "L’égalité 21,6 + 58,4 = 58,4 + 21,6 illustre :", "choix": ["l’associativité", "la commutativité", "l’élément neutre"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Les termes. 2. La somme. 3. La commutativité : on a changé l’ordre des termes.",
    "indice": "Relis la partie 1 et le tableau des propriétés."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Pose puis effectue : a. 355,15 + 244,85 ; b. 4 703,05 + 295,9501 ; c. 88,779 + 288.",
    "donnees": null,
    "reponse": {"a": 600, "b": 4999.0001, "c": 376.779},
    "corrige": "a. 355,15 + 244,85 = 600,00 = 600. b. 4 703,0500 + 295,9501 = 4 999,0001. c. 88,779 + 288,000 = 376,779.",
    "indice": "Aligne les virgules et complète avec des zéros."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule le plus vite possible en regroupant les termes : A = 35 + 40 + 65 ; B = 83,5 + 16,5 + 3,5 + 6,5 + 100 ; C = 88,7 + 1,3 + 66,4 + 3,6.",
    "donnees": null,
    "reponse": {"A": 140, "B": 210, "C": 160},
    "corrige": "A = (35 + 65) + 40 = 100 + 40 = 140. B = (83,5 + 16,5) + (3,5 + 6,5) + 100 = 100 + 10 + 100 = 210. C = (88,7 + 1,3) + (66,4 + 3,6) = 90 + 70 = 160.",
    "indice": "Cherche les termes dont la somme est un nombre rond."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Madame Diouf commande 45,5 m de bazin, 7,75 m de lagos et 32 m de voile. 1. Donne un ordre de grandeur de la longueur totale en arrondissant chaque longueur à la dizaine. 2. Calcule la longueur exacte.",
    "donnees": null,
    "reponse": {"ordre de grandeur en m": 90, "longueur exacte en m": 85.25},
    "corrige": "1. 50 + 10 + 30 = 90 m environ. 2. 45,5 + 7,75 + 32 = 85,25 m. Le résultat exact est bien proche de l’estimation.",
    "indice": "45,5 est proche de 50 ; 7,75 est proche de 10 ; 32 est proche de 30."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Anta achète un livre de grammaire et un livre de mathématiques. Le livre de mathématiques coûte 830 F de plus que celui de grammaire. Elle paie avec un billet de 10 000 F et on lui rend 2 570 F. Quel est le prix de chaque livre ?",
    "donnees": null,
    "reponse": {"prix total": 7430, "livre de grammaire": 3300, "livre de mathématiques": 4130},
    "corrige": "Prix total : 10 000 − 2 570 = 7 430 F. Si on enlève les 830 F de plus, il reste 7 430 − 830 = 6 600 F pour deux livres au prix de la grammaire : 6 600 ÷ 2 = 3 300 F. Livre de mathématiques : 3 300 + 830 = 4 130 F. Vérification : 3 300 + 4 130 = 7 430.",
    "indice": "Calcule d’abord ce qu’Anta a dépensé en tout."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 9 et 10) ; Sunudaara, « Addition de deux nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Madame Diouf, le pagne, la chemise et le pantalon, et le problème d’Anta viennent des exercices 8, 9 et 12 du fascicule.
- Erreur de Sunudaara non reprise : dans l’exemple d’associativité, « 85,5 + 17 = 101,5 » au lieu de 85,5 + 16.
- L’exercice 4 utilise une division par 2 (déjà vue à l’école élémentaire).

## Points à vérifier

```json
[
  "Le cahier nomme-t-il zéro « élément neutre » en 6ème ?",
  "Le problème d’Anta (exercice 5) demande une division par 2 : est-il bien placé dans ce chapitre ?"
]
```
