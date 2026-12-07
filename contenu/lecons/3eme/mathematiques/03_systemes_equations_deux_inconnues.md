# Équations et systèmes d’équations à deux inconnues (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 3 « Équations et systèmes d’équations à deux inconnues » (`chapitre_id` 318, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Résoudre un système de deux équations à deux inconnues

## Objectifs

- Reconnaître si un couple est solution d’une équation à deux inconnues
- Résoudre un système par substitution, par combinaison et graphiquement
- Résoudre un problème qui se ramène à un système

## Introduction

Au théâtre, 110 spectateurs ont payé 170 000 F, avec des billets à 1 000 F et à 2 500 F. Combien de billets de chaque sorte ont été vendus ? Il y a **deux inconnues** et **deux informations** : on écrit un **système** de deux équations, puis on le résout.

## Corps

## 1. Équation du premier degré à deux inconnues

Une équation comme **2x + 3y = 12** a deux inconnues, x et y. Une **solution** est un **couple (x ; y)** qui vérifie l’égalité.

*Exemple :* (3 ; 2) est solution car 2 × 3 + 3 × 2 = 12 ; (1 ; 1) ne l’est pas car 2 + 3 = 5 ≠ 12.

Une telle équation a une **infinité** de solutions : dans un repère, leurs points forment une **droite**. Ici, 3y = 12 − 2x, soit y = −(2/3)x + 4.

## 2. Système de deux équations

Un **système** est formé de deux équations à résoudre **en même temps** :

{ x + y = 110
{ 1 000x + 2 500y = 170 000

Résoudre le système, c’est trouver le ou les couples qui vérifient **les deux** équations.

## 3. Méthode par substitution

1. Dans une équation, exprimer une inconnue en fonction de l’autre.
2. Remplacer (substituer) dans l’autre équation, et résoudre.
3. Calculer la seconde inconnue.

*Exemple :* { x + y = 7 ; 2x − y = 5 }.

De la première : y = 7 − x. Dans la seconde : 2x − (7 − x) = 5 ; 3x − 7 = 5 ; x = 4. Puis y = 7 − 4 = 3. **S = {(4 ; 3)}**.

## 4. Méthode par combinaison (addition)

1. Multiplier les équations par des nombres bien choisis pour que les coefficients d’une inconnue soient **opposés**.
2. **Additionner** membre à membre : cette inconnue disparaît.
3. Calculer l’autre inconnue, puis la première.

*Exemple :* { 3x + 2y = 16 ; 5x − 4y = 1 }.

On multiplie la première par 2 : 6x + 4y = 32. On additionne avec la seconde : 11x = 33, donc x = 3. Puis 3 × 3 + 2y = 16, donc y = 3,5. **S = {(3 ; 3,5)}**.

> **NB :** on **vérifie** toujours le couple trouvé dans les **deux** équations.

## 5. Méthode graphique

Chaque équation est représentée par une droite. La solution est le couple des **coordonnées du point d’intersection**.

- Droites **sécantes** : une seule solution.
- Droites **parallèles** distinctes : **aucune** solution.
- Droites **confondues** : une **infinité** de solutions.

La lecture graphique donne souvent une valeur **approchée** : on confirme par le calcul.

*[Schéma : deux droites sécantes dans un repère, point d’intersection (4 ; 3)]*

## 6. Résoudre un problème

*Exemple (introduction) :* soit x le nombre de billets à 1 000 F et y celui à 2 500 F.

{ x + y = 110 ; 1 000x + 2 500y = 170 000 }

De la première, x = 110 − y. Dans la seconde : 1 000(110 − y) + 2 500y = 170 000 ; 110 000 + 1 500y = 170 000 ; y = 40, puis x = 70.

**Conclusion :** 70 billets à 1 000 F et 40 billets à 2 500 F. Vérification : 70 000 + 100 000 = 170 000 F.

## À retenir

```json
[
  {"notion": "Solution", "essentiel": "Un couple (x ; y) qui vérifie les deux équations à la fois"},
  {"notion": "Substitution", "essentiel": "Exprimer une inconnue en fonction de l’autre, la remplacer dans l’autre équation"},
  {"notion": "Combinaison", "essentiel": "Rendre opposés les coefficients d’une inconnue, puis additionner les équations"},
  {"notion": "Méthode graphique", "essentiel": "Solution = coordonnées du point d’intersection des deux droites ; parallèles : aucune solution"},
  {"notion": "Problème", "essentiel": "Choisir les deux inconnues, écrire le système, résoudre, vérifier, conclure"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Le couple proposé est-il solution du système { x + y = 5 ; x − y = 1 } ?",
    "donnees": {"questions": [
      {"q": "(3 ; 2)", "choix": ["Oui", "Non"]},
      {"q": "(4 ; 1)", "choix": ["Oui", "Non"]},
      {"q": "(2 ; 3)", "choix": ["Oui", "Non"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. 3 + 2 = 5 et 3 − 2 = 1 : oui. 2. 4 + 1 = 5 mais 4 − 1 = 3 ≠ 1 : non. 3. 2 + 3 = 5 mais 2 − 3 = −1 ≠ 1 : non.",
    "indice": "Un couple est solution s’il vérifie les DEUX équations : remplace x et y dans chacune."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous le système { 2x + y = 11 ; x − y = 1 }. Donne x et y.",
    "donnees": null,
    "reponse": {"x": 4, "y": 3},
    "corrige": "En additionnant : 3x = 12, donc x = 4. Puis 4 − y = 1, donc y = 3. Vérification : 2 × 4 + 3 = 11.",
    "indice": "Les coefficients de y sont déjà opposés (+1 et −1) : additionne les deux équations."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous le système { 3x + 2y = 12 ; 2x + 5y = 19 }. Donne x et y.",
    "donnees": null,
    "reponse": {"x": 2, "y": 3},
    "corrige": "On multiplie la première par 2 et la seconde par −3 : 6x + 4y = 24 et −6x − 15y = −57. En additionnant : −11y = −33, donc y = 3. Puis 3x + 6 = 12, donc x = 2.",
    "indice": "Multiplie les équations pour obtenir 6x et −6x, puis additionne."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une équation à deux inconnues du premier degré a une seule solution.",
      "Si les deux droites d’un système sont parallèles et distinctes, le système n’a pas de solution.",
      "La lecture graphique donne toujours la solution exacte."
    ]},
    "reponse": [false, true, false],
    "corrige": "1. Faux : elle en a une infinité (les points d’une droite). 2. Vrai. 3. Faux : elle est souvent approchée, on confirme par le calcul.",
    "indice": "Relis « Méthode graphique » dans À retenir."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Au marché, Fatou paie 1 900 F pour 3 kg de riz et 2 kg de sucre. Ibrahima paie 1 750 F pour 2 kg de riz et 3 kg de sucre. Quel est le prix d’un kilogramme de riz et celui d’un kilogramme de sucre ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Soit x le prix du kg de riz et y celui du kg de sucre : 3x + 2y = 1 900 et 2x + 3y = 1 750. On multiplie la première par 3 et la seconde par −2 : 9x + 6y = 5 700 et −4x − 6y = −3 500 ; en additionnant, 5x = 2 200, donc x = 440. Puis 2y = 1 900 − 1 320 = 580, donc y = 290. Le riz coûte 440 F le kg et le sucre 290 F le kg.",
    "indice": "Écris une équation pour chaque achat, puis élimine y (ou x) par combinaison."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Équations et systèmes d’équations à deux inconnues ») ;
  [Sunudaara, Équations et inéquations du 1er degré à deux inconnues 3e](https://www.sunudaara.com/mathematiques/%C3%A9quations-et-in%C3%A9quations-du-1er-degr%C3%A9-%C3%A0-deux-inconnues-3e).
- Rédaction originale, aucun passage recopié. Exemple du théâtre repris de l’idée d’un exercice du fascicule, avec un calcul original.

## Points à vérifier

```json
[
  "Écriture des systèmes avec une accolade : l’application n’affiche pas de grande accolade ; la forme { … ; … } convient-elle ?",
  "Un schéma à dessiner (deux droites sécantes)."
]
```
