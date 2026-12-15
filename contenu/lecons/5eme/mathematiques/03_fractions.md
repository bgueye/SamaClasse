# Fractions (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 3 « Fractions » (`chapitre_id` 628, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Simplifier, comparer et calculer avec des fractions

## Objectifs

- Rendre une fraction irréductible avec le PGCD
- Comparer des fractions
- Additionner et soustraire des fractions avec le PPCM des dénominateurs
- Multiplier et diviser des fractions
- Encadrer une fraction par des nombres décimaux

## Introduction

Moussa gagne 90 000 F par mois. Pendant la première quinzaine, il dépense les 2/3 de son salaire. Combien a-t-il dépensé ? Pour répondre, on calcule une **fraction d’une quantité**. Ce chapitre reprend les fractions et utilise le PGCD et le PPCM vus au chapitre précédent.

## Corps

## 1. Fractions égales et simplification

On ne change pas une fraction en **multipliant** ou en **divisant** son numérateur et son dénominateur par un **même nombre non nul**.

> Une fraction est **irréductible** quand on ne peut plus la simplifier : le PGCD de son numérateur et de son dénominateur vaut 1.

Pour rendre une fraction irréductible, on divise son numérateur et son dénominateur par leur **PGCD**.

*Exemple :* 56 = 2³ × 7 et 63 = 3² × 7, donc PGCD(56 ; 63) = 7 et **56/63 = 8/9**.

## 2. Comparer des fractions

- **Même dénominateur** : la plus grande est celle qui a le plus grand numérateur. 13/22 < 20/22.
- **Même numérateur** : la plus grande est celle qui a le plus petit dénominateur. 4/7 > 4/9.
- **Comparer à 1** : si le numérateur est plus petit que le dénominateur, la fraction est plus petite que 1 ; s’il est plus grand, elle est plus grande que 1. 7/9 < 1 < 9/7.
- **Cas général** : on réduit d’abord au même dénominateur.

## 3. Additionner et soustraire

- **Même dénominateur** : on ajoute (ou on soustrait) les numérateurs et on garde le dénominateur. 2/5 + 6/5 = 8/5.
- **Dénominateurs différents** : on réduit au même dénominateur ; le plus simple est de prendre le **PPCM** des dénominateurs.

*Exemple :* 5/6 + 3/4. PPCM(6 ; 4) = 12.
5/6 = 10/12 et 3/4 = 9/12, donc **5/6 + 3/4 = 19/12**.

*Avec un entier :* 5 − 12/60 = 300/60 − 12/60 = 288/60 = **24/5**.

## 4. Multiplier

> On multiplie les numérateurs entre eux et les dénominateurs entre eux : **a/b × c/d = (a × c)/(b × d)**.

On simplifie dès que possible. *Exemple :* 3/4 × 8/9 = 24/36 = **2/3**.

**Fraction d’une quantité :** prendre les 2/3 de 90 000 F, c’est calculer 2/3 × 90 000 = 180 000 / 3 = **60 000 F**.

## 5. Diviser

- **Par un entier** : on multiplie le dénominateur par cet entier. (3/5) ÷ 2 = 3/10.
- **Par une fraction** : on multiplie par la fraction **inverse**. 2/3 ÷ 5/7 = 2/3 × 7/5 = **14/15**.

## 6. Écrire et encadrer une fraction

- Une fraction plus grande que 1 peut s’écrire comme un entier plus une fraction plus petite que 1 : 27/8 = 3 + 3/8, car 27 = 8 × 3 + 3.
- **Encadrer** : 19/6 ≈ 3,1666… donc 3 < 19/6 < 4 (à l’unité près), 3,1 < 19/6 < 3,2 (au dixième près) et 3,16 < 19/6 < 3,17 (au centième près).

## À retenir

```json
[
  {"notion": "Irréductible", "essentiel": "On divise le numérateur et le dénominateur par leur PGCD"},
  {"notion": "Comparer", "essentiel": "Même dénominateur : plus grand numérateur ; même numérateur : plus petit dénominateur ; sinon, même dénominateur"},
  {"notion": "Addition, soustraction", "essentiel": "On réduit au même dénominateur (le PPCM), puis on ajoute ou on soustrait les numérateurs"},
  {"notion": "Multiplication", "essentiel": "a/b × c/d = (a × c)/(b × d) ; prendre a/b d’une quantité, c’est la multiplier par a/b"},
  {"notion": "Division", "essentiel": "Diviser par une fraction, c’est multiplier par son inverse"},
  {"notion": "Encadrement", "essentiel": "On encadre une fraction par deux décimaux à l’unité, au dixième ou au centième près"}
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
      {"q": "La forme irréductible de 36/54 est :", "choix": ["2/3", "3/4", "6/9"]},
      {"q": "Quelle fraction est plus grande que 1 ?", "choix": ["7/9", "9/7", "9/9"]},
      {"q": "Compare 4/7 et 4/9 :", "choix": ["4/7 > 4/9", "4/7 < 4/9", "elles sont égales"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. PGCD(36 ; 54) = 18 : 36/54 = 2/3. 2. 9 est plus grand que 7. 3. Même numérateur : la plus grande a le plus petit dénominateur.",
    "indice": "Pour comparer à 1, compare le numérateur au dénominateur."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule A = 5/6 + 3/4 et donne le résultat sous forme irréductible : écris son numérateur et son dénominateur.",
    "donnees": null,
    "reponse": {"numérateur": 19, "dénominateur": 12},
    "corrige": "PPCM(6 ; 4) = 12. 5/6 = 10/12 et 3/4 = 9/12. A = 10/12 + 9/12 = 19/12, fraction irréductible car 19 est premier et ne divise pas 12.",
    "indice": "Réduis au même dénominateur en prenant le PPCM de 6 et 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule B = 3/4 × 8/9 et C = 2/3 ÷ 5/7. Donne chaque résultat sous forme irréductible (numérateur et dénominateur).",
    "donnees": null,
    "reponse": {"B numérateur": 2, "B dénominateur": 3, "C numérateur": 14, "C dénominateur": 15},
    "corrige": "B = (3 × 8)/(4 × 9) = 24/36 = 2/3. C = 2/3 × 7/5 = 14/15.",
    "indice": "Diviser par 5/7, c’est multiplier par 7/5."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Moussa a un salaire de 90 000 F par mois. Pendant la première quinzaine, il dépense les 2/3 de son salaire. Combien a-t-il dépensé (en F) ? Combien lui reste-t-il (en F) ?",
    "donnees": null,
    "reponse": {"dépensé": 60000, "reste": 30000},
    "corrige": "2/3 × 90 000 = 180 000 / 3 = 60 000 F dépensés. Il reste 90 000 − 60 000 = 30 000 F.",
    "indice": "Prendre les 2/3 d’une somme, c’est la multiplier par 2/3."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Djibril possède une rizière de 6,3 ha. Il repique les 2/3 de cette rizière et irrigue les 5/7 de la surface repiquée. Calcule l’aire repiquée et l’aire irriguée, en m² (1 ha = 10 000 m²). Quelle fraction de la rizière est irriguée ? Donne-la sous forme irréductible.",
    "donnees": null,
    "reponse": {"repiquée m²": 42000, "irriguée m²": 30000, "fraction numérateur": 10, "fraction dénominateur": 21},
    "corrige": "6,3 ha = 63 000 m². Aire repiquée : 2/3 × 63 000 = 42 000 m². Aire irriguée : 5/7 × 42 000 = 30 000 m². Fraction irriguée : 5/7 × 2/3 = 10/21 de la rizière (vérification : 10/21 × 63 000 = 30 000).",
    "indice": "La fraction irriguée de la rizière est le produit 5/7 × 2/3."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 14 à 16) ; Sunudaara, « Les fractions, 5e ».
- Rédaction originale, aucun passage recopié. Moussa et la rizière de Djibril viennent des exercices 13 et 15 du fascicule.
- Erreurs de Sunudaara non reprises : 28 × 7 y est calculé égal à 193 au lieu de 196 (d’où un résultat faux de 56/35 + 28/45, qui vaut 20/9) ; 28 × 35 y est donné égal à 900 au lieu de 980 ; la décomposition de 420 y est notée « 840 » ; l’encadrement de 22/7 y conclut « 3 < π < 4 » comme si 22/7 était égal à π.

## Points à vérifier

```json
[
  "La division par une fraction (multiplier par l’inverse) est-elle au programme de 5ème, ou seulement la division par un entier ?",
  "Le cahier impose-t-il de passer par le PPCM pour réduire au même dénominateur, ou accepte-t-il le produit des dénominateurs ?"
]
```
