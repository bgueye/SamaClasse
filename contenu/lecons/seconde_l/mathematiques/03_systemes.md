# Systèmes d’équations et d’inéquations à deux inconnues (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 3 « Systèmes d’équations et d’inéquations à deux inconnues » (`chapitre_id` 114)
- Statut prévu : `a_verifier`

## Titre

Résoudre des systèmes à deux inconnues

## Objectifs

- Résoudre un système de deux équations du premier degré à deux inconnues par substitution, par combinaison ou par la méthode du déterminant
- Interpréter graphiquement un système (deux droites)
- Représenter l’ensemble des solutions d’une inéquation ou d’un système d’inéquations à deux inconnues
- Mettre un problème en équations

## Introduction

Au marché, Awa paie 650 F pour 3 mangues et 2 oranges ; Moussa paie 550 F pour 1 mangue et 4 oranges. Quel est le prix d’une mangue ? d’une orange ? Il y a **deux inconnues** et **deux informations** : on écrit un **système de deux équations**. Dans cette leçon, tu apprends à résoudre ce type de système et à représenter des **inéquations** à deux inconnues dans un repère.

## Corps

## 1. Équation du premier degré à deux inconnues

Une équation de la forme **ax + by = c** (a et b non tous les deux nuls) a **une infinité** de solutions : des couples (x ; y). Dans un repère, ces couples sont les coordonnées des points d’une **droite**.

*Exemple :* (1 ; 2) est solution de 2x + y = 4, car 2 × 1 + 2 = 4 ; (0 ; 4) aussi.

## 2. Résoudre un système de deux équations

On cherche les couples (x ; y) qui vérifient **les deux** équations à la fois. Exemple :

> x + y = 12 (1)
> 2x + 3y = 31 (2)

**Méthode par substitution.** De (1) : y = 12 − x. On remplace dans (2) : 2x + 3(12 − x) = 31, donc 2x + 36 − 3x = 31, d’où −x = −5 et **x = 5**. Puis y = 12 − 5 = **7**.

**Méthode par combinaison (addition).** On multiplie (1) par −2 : −2x − 2y = −24. On ajoute à (2) : y = 7. Puis x = 12 − 7 = 5.

**Méthode du déterminant.** Pour le système ax + by = c et a′x + b′y = c′ :

- **D = ab′ − a′b** (déterminant du système) ;
- **Dx = cb′ − c′b** et **Dy = ac′ − a′c**.

Si **D ≠ 0**, le système a **une seule solution** : **x = Dx ÷ D** et **y = Dy ÷ D**.

*Ici :* D = 1 × 3 − 2 × 1 = 1 ; Dx = 12 × 3 − 31 × 1 = 5 ; Dy = 1 × 31 − 2 × 12 = 7. Donc x = 5 et y = 7.

On écrit l’ensemble des solutions : **S = {(5 ; 7)}**. On vérifie toujours dans les deux équations : 5 + 7 = 12 et 10 + 21 = 31.

## 3. Interprétation graphique

Chaque équation est celle d’une droite. Résoudre le système, c’est chercher les points communs aux deux droites.

| Cas | Droites | Solutions |
|---|---|---|
| D ≠ 0 | sécantes | une seule solution (le point d’intersection) |
| D = 0, coefficients non proportionnels à c et c′ | parallèles distinctes | aucune solution |
| D = 0, équations proportionnelles | confondues | une infinité de solutions |

*Exemples :* x + 2y = 3 et 2x + 4y = 7 : D = 4 − 4 = 0, droites parallèles, aucune solution. x + 2y = 3 et 2x + 4y = 6 : la seconde est le double de la première, infinité de solutions.

## 4. Inéquations à deux inconnues

Une inéquation comme **x + y < 3** a pour solutions les coordonnées des points d’un **demi-plan**, limité par la droite d’équation x + y = 3 (la **frontière**).

**Méthode :**
1. tracer la droite frontière (en pointillé si l’inégalité est stricte, en trait plein sinon) ;
2. tester un point qui n’est pas sur la droite, souvent l’origine O(0 ; 0) : 0 + 0 < 3 est vrai, donc le demi-plan solution est celui qui contient O ;
3. **hachurer la partie qui ne convient pas** (convention la plus courante : la région solution reste blanche).

## 5. Systèmes d’inéquations

L’ensemble des solutions d’un système d’inéquations est l’**intersection** des demi-plans solutions de chaque inéquation.

*Exemple :* x ≥ 0, y ≥ 0 et x + y ≤ 4 : la région solution est le triangle de sommets (0 ; 0), (4 ; 0) et (0 ; 4), bords compris.

*[Schéma : dans un repère, la droite d’équation x + y = 4 et les axes ; le triangle de sommets (0 ; 0), (4 ; 0) et (0 ; 4) laissé blanc, le reste du plan hachuré]*

## 6. Mettre un problème en équations

Reprenons le marché. On appelle m le prix d’une mangue et o celui d’une orange (en F) :

> 3m + 2o = 650
> m + 4o = 550

De la seconde : m = 550 − 4o. Dans la première : 3(550 − 4o) + 2o = 650, donc 1 650 − 10o = 650 et o = 100. Puis m = 550 − 400 = 150. Une mangue coûte **150 F**, une orange **100 F**.

## À retenir

```json
[
  {"notion": "Système", "essentiel": "Deux équations, deux inconnues : on cherche les couples (x ; y) qui vérifient les deux"},
  {"notion": "Méthodes", "essentiel": "Substitution, combinaison (addition), déterminant ; toujours vérifier la solution"},
  {"notion": "Déterminant", "essentiel": "D = ab′ − a′b ; si D ≠ 0 : x = Dx ÷ D et y = Dy ÷ D, avec Dx = cb′ − c′b et Dy = ac′ − a′c"},
  {"notion": "Interprétation graphique", "essentiel": "Droites sécantes : une solution ; parallèles : aucune ; confondues : une infinité"},
  {"notion": "Inéquations", "essentiel": "Solutions d’une inéquation : un demi-plan ; d’un système : l’intersection des demi-plans"}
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
      {"q": "Le déterminant du système 2x + y = 5 et x − y = 1 vaut :", "choix": ["−3", "3", "1"]},
      {"q": "Si le déterminant D est différent de 0, le système a :", "choix": ["aucune solution", "une seule solution", "une infinité de solutions"]},
      {"q": "Le point O(0 ; 0) vérifie-t-il x + y < 3 ?", "choix": ["oui", "non"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. D = 2 × (−1) − 1 × 1 = −3. 2. Une seule solution (droites sécantes). 3. Oui : 0 + 0 = 0 < 3.",
    "indice": "D = ab′ − a′b."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous le système : 2x + y = 5 et x − y = 1.",
    "donnees": null,
    "reponse": {"x": 2, "y": 1},
    "corrige": "En additionnant les deux équations : 3x = 6, donc x = 2. Puis y = 5 − 2x = 1. Vérification : 2 × 2 + 1 = 5 et 2 − 1 = 1. S = {(2 ; 1)}.",
    "indice": "Additionne les deux équations : y disparaît."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Pour un match, 120 billets ont été vendus : des billets « tribune » à 1 500 F et des billets « pelouse » à 1 000 F. La recette est de 145 000 F. Combien de billets de chaque sorte ont été vendus ?",
    "donnees": null,
    "reponse": {"tribune": 50, "pelouse": 70},
    "corrige": "On note t et p les nombres de billets. t + p = 120 et 1 500t + 1 000p = 145 000. De la première : p = 120 − t. Dans la seconde : 1 500t + 120 000 − 1 000t = 145 000, donc 500t = 25 000 et t = 50. Puis p = 70. Vérification : 50 × 1 500 + 70 × 1 000 = 75 000 + 70 000 = 145 000 F.",
    "indice": "Écris une équation pour le nombre de billets et une pour la recette."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le système x + 2y = 3 et 2x + 4y = 6 a une infinité de solutions.",
      "Le système x + 2y = 3 et 2x + 4y = 7 a une seule solution.",
      "Le point (1 ; 1) vérifie l’inéquation 2x − y > 0.",
      "Quand D ≠ 0, les deux droites du système sont parallèles."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : la seconde équation est le double de la première (droites confondues). 2. Faux : D = 0 et les droites sont parallèles distinctes, aucune solution. 3. Vrai : 2 − 1 = 1 > 0. 4. Faux : elles sont sécantes.",
    "indice": "Calcule le déterminant et compare les équations."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Décris l’ensemble des points dont les coordonnées vérifient x ≥ 0, y ≥ 0 et x + y ≤ 4. Les points A(1 ; 2) et B(3 ; 2) en font-ils partie ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "x ≥ 0 : demi-plan à droite de l’axe des ordonnées ; y ≥ 0 : demi-plan au-dessus de l’axe des abscisses ; x + y ≤ 4 : demi-plan sous la droite x + y = 4 (il contient O, car 0 ≤ 4). L’intersection est le triangle de sommets (0 ; 0), (4 ; 0) et (0 ; 4), bords compris. A(1 ; 2) : 1 ≥ 0, 2 ≥ 0 et 1 + 2 = 3 ≤ 4, donc A est dans la région. B(3 ; 2) : 3 + 2 = 5 > 4, donc B n’y est pas.",
    "indice": "Vérifie les trois inégalités pour chaque point."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiches de TD de Seconde L (« Systèmes d’équations et d’inéquations ») ; Sunudaara, cours « Les systèmes d’équations et d’inéquations » (Seconde S, niveau plus exigeant). Notations du déterminant reprises de Sunudaara (D, Dx, Dy). Les fiches SunuMaths n’ont pas pu être ouvertes (protection du site).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La méthode du déterminant (Cramer) est-elle enseignée en Seconde L, ou seulement substitution et combinaison ?",
  "Convention de hachurage du cours : hachure-t-on la partie qui ne convient pas (choix retenu) ou la partie solution ?",
  "Un schéma à dessiner : la région solution du système x ≥ 0, y ≥ 0, x + y ≤ 4."
]
```
