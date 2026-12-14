# Systèmes d’équations et d’inéquations (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 3 « Systèmes d’équations et d’inéquations » (`chapitre_id` 518)
- Statut prévu : `a_verifier`

## Titre

Systèmes de deux équations à deux inconnues, systèmes d’inéquations et programmation linéaire

## Objectifs

- Résoudre un système de deux équations par substitution, combinaison ou déterminant
- Interpréter un système en termes de droites du plan
- Représenter l’ensemble des solutions d’un système d’inéquations
- Résoudre un petit problème de programmation linéaire

## Introduction

Au marché de Sandaga, 2 kg de riz et 3 litres d’huile coûtent 4 700 F ; 3 kg de riz et 1 litre d’huile coûtent 2 500 F. Quel est le prix de chaque produit ? Deux inconnues, deux conditions : c’est un **système**. En Seconde S, on apprend plusieurs méthodes pour le résoudre, on l’interprète avec des droites, puis on passe aux **inéquations**, qui servent à chercher la meilleure solution parmi toutes les possibles.

## Corps

## 1. Système de deux équations à deux inconnues

Un système **(S) : ax + by = c ; a′x + b′y = c′** a pour solutions les couples (x ; y) qui vérifient **les deux** équations.

**Substitution.** On exprime une inconnue en fonction de l’autre dans une équation, puis on remplace dans l’autre.

**Combinaison (addition).** On multiplie les équations pour que les coefficients d’une inconnue soient opposés, puis on additionne.

*Exemple du marché (substitution) :* 2x + 3y = 4 700 et 3x + y = 2 500. La 2e donne y = 2 500 − 3x. Dans la 1re : 2x + 3(2 500 − 3x) = 4 700, soit −7x = −2 800, donc **x = 400**, puis y = 2 500 − 1 200 = **1 300**. Le riz coûte 400 F le kilo, l’huile 1 300 F le litre. Vérification : 800 + 3 900 = 4 700 et 1 200 + 1 300 = 2 500.

*Exemple simple :* x + y = 5 et x − y = 1. En additionnant : 2x = 6, donc x = 3, puis y = 2. **S = {(3 ; 2)}**.

## 2. Méthode du déterminant (Cramer)

Le **déterminant** du système est **D = ab′ − a′b**.

- Si **D ≠ 0**, le système a **une seule solution** : x = (cb′ − c′b) ÷ D et y = (ac′ − a′c) ÷ D.
- Si **D = 0**, le système a **aucune** solution ou **une infinité**.

*Exemple :* 2x + y = 7 et x − 3y = 0. D = 2 × (−3) − 1 × 1 = −7. x = (7 × (−3) − 0 × 1) ÷ (−7) = 3 ; y = (2 × 0 − 1 × 7) ÷ (−7) = 1. **S = {(3 ; 1)}**. Vérification : 6 + 1 = 7 et 3 − 3 = 0.

## 3. Interprétation géométrique

Chaque équation ax + by = c est celle d’une **droite**. Résoudre le système, c’est chercher les points communs aux deux droites :
- D ≠ 0 : droites **sécantes**, un seul point commun ;
- D = 0 : droites **parallèles** (aucune solution) ou **confondues** (infinité de solutions).

## 4. Systèmes d’inéquations

L’inéquation ax + by + c ≥ 0 a pour solutions un **demi-plan** limité par la droite ax + by + c = 0. Pour savoir quel demi-plan convient, on teste un point qui n’est pas sur la droite, souvent l’origine O(0 ; 0).

Pour un système d’inéquations, on trace chaque droite, on **hachure la partie qui ne convient pas**, et la partie non hachurée est l’ensemble des solutions.

*[Schéma : région du plan solution du système x ≥ 0, y ≥ 0, x + y ≤ 6, x + 2y ≤ 8, avec les quatre sommets (0 ; 0), (6 ; 0), (4 ; 2) et (0 ; 4)]*

## 5. Programmation linéaire

Un artisan de Thiès fabrique des tabourets (x) et des tables (y). Contraintes : x ≥ 0, y ≥ 0, x + y ≤ 6 (bois), x + 2y ≤ 8 (temps). Le bénéfice est B = 3 000x + 5 000y francs.

- La région des solutions est un polygone dont les **sommets** sont (0 ; 0), (6 ; 0), (4 ; 2) et (0 ; 4).
- Le bénéfice maximal est atteint en un **sommet** : B(6 ; 0) = 18 000 ; B(4 ; 2) = 22 000 ; B(0 ; 4) = 20 000.
- Le meilleur choix est **4 tabourets et 2 tables**, pour 22 000 F.

## À retenir

```json
[
  {"notion": "Système", "essentiel": "Ses solutions vérifient les deux équations à la fois"},
  {"notion": "Méthodes", "essentiel": "Substitution, combinaison, déterminant ; toujours vérifier la solution"},
  {"notion": "Déterminant", "essentiel": "D = ab′ − a′b ; D ≠ 0 : une solution unique ; D = 0 : aucune ou une infinité"},
  {"notion": "Géométrie", "essentiel": "Deux droites sécantes, parallèles ou confondues"},
  {"notion": "Inéquations", "essentiel": "Une inéquation définit un demi-plan ; on teste un point, souvent l’origine"},
  {"notion": "Programmation linéaire", "essentiel": "L’optimum est atteint en un sommet de la région des solutions"}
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
      {"q": "Le déterminant du système 2x + y = 7 ; x − 3y = 0 vaut :", "choix": ["−7", "5", "7"]},
      {"q": "Si D = 0, les deux droites sont :", "choix": ["sécantes", "parallèles ou confondues", "perpendiculaires"]},
      {"q": "Le point O(0 ; 0) vérifie-t-il x + y ≤ 6 ?", "choix": ["oui", "non"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. D = 2 × (−3) − 1 × 1 = −7. 2. D = 0 : droites parallèles (aucune solution) ou confondues (infinité). 3. 0 + 0 = 0 ≤ 6 : oui.",
    "indice": "D = ab′ − a′b."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous le système 3x + 2y = 12 ; x − y = −1. Donne x et y.",
    "donnees": null,
    "reponse": {"x": 2, "y": 3},
    "corrige": "Par substitution : x = y − 1. Alors 3(y − 1) + 2y = 12, soit 5y = 15, y = 3, puis x = 2. Vérification : 6 + 6 = 12 et 2 − 3 = −1.",
    "indice": "La 2e équation donne facilement x en fonction de y."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "À la boutique, 2 kg de sucre et 1 boîte de lait en poudre coûtent 3 600 F ; 1 kg de sucre et 2 boîtes de lait coûtent 5 700 F. Calcule le prix d’un kilo de sucre et d’une boîte de lait.",
    "donnees": null,
    "reponse": {"sucre": 500, "lait": 2600},
    "corrige": "2x + y = 3 600 et x + 2y = 5 700. On multiplie la 1re par 2 : 4x + 2y = 7 200. On soustrait la 2e : 3x = 1 500, x = 500. Puis y = 3 600 − 1 000 = 2 600. Le sucre coûte 500 F le kilo, le lait 2 600 F la boîte. Vérification : 500 + 5 200 = 5 700.",
    "indice": "Appelle x le prix du sucre, y celui du lait."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le système x + y = 2 ; 2x + 2y = 5 n’a aucune solution.",
      "Le système x + y = 2 ; 2x + 2y = 4 a une infinité de solutions.",
      "Le point (1 ; 1) est solution du système x ≥ 0 ; y ≥ 0 ; x + 2y ≤ 8.",
      "Dans un problème de programmation linéaire, l’optimum est toujours au centre de la région."
    ]},
    "reponse": [true, true, true, false],
    "corrige": "1. Vrai : 2x + 2y vaudrait 4 et non 5, droites parallèles. 2. Vrai : la 2e équation est la 1re multipliée par 2, droites confondues. 3. Vrai : 1 ≥ 0, 1 ≥ 0 et 1 + 2 = 3 ≤ 8. 4. Faux : il est atteint en un sommet.",
    "indice": "Compare les coefficients des deux équations."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un artisan fabrique x tabourets et y tables avec les contraintes x ≥ 0, y ≥ 0, x + y ≤ 6 et x + 2y ≤ 8. Le bénéfice est B = 3 000x + 5 000y francs. Trouve les sommets de la région des solutions et la production la plus rentable.",
    "donnees": null,
    "reponse": null,
    "corrige": "Les droites x + y = 6 et x + 2y = 8 se coupent en résolvant le système : en soustrayant, y = 2, puis x = 4. Les sommets sont (0 ; 0), (6 ; 0), (4 ; 2) et (0 ; 4) (la droite x + 2y = 8 coupe l’axe des ordonnées en 4, la droite x + y = 6 coupe l’axe des abscisses en 6). B(0 ; 0) = 0, B(6 ; 0) = 18 000, B(4 ; 2) = 12 000 + 10 000 = 22 000, B(0 ; 4) = 20 000. Le maximum est 22 000 F pour 4 tabourets et 2 tables.",
    "indice": "Calcule le bénéfice en chaque sommet."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Les systèmes d’équations et d’inéquations » (Seconde) : méthodes d’addition, de substitution, de comparaison et de Cramer, interprétation géométrique, programmation linéaire ; SunuMaths, fiche d’exercices « Équations et inéquations » de 2nde S.
- Rédaction originale, aucun passage recopié. Les situations (marché, artisan de Thiès) sont inventées.

## Points à vérifier

```json
[
  "La méthode de comparaison est-elle enseignée en plus de la substitution et de la combinaison ?",
  "La convention de hachurage (on hachure la partie qui ne convient pas) est-elle celle du cours ?",
  "La programmation linéaire est-elle vraiment au programme de Seconde S ou réservée à la Première ?"
]
```
