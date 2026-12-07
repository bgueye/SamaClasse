# Racine carrée (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 1 « Racine carrée » (`chapitre_id` 316, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Calculer avec les racines carrées

## Objectifs

- Connaître la définition et les propriétés de la racine carrée
- Simplifier une écriture comme √75 en a√b
- Développer et réduire des expressions avec des racines carrées
- Rendre rationnel le dénominateur d’une fraction
- Résoudre les équations du type x² = a

## Introduction

Un carré a une aire de 50 m². Quelle est la longueur de son côté ? C’est le nombre positif dont le carré vaut 50 : on l’écrit **√50** (« racine carrée de 50 »). Ce nombre n’est pas décimal, mais on peut l’écrire plus simplement, **5√2**, et calculer avec lui. Cette leçon apprend à manipuler les racines carrées sans calculatrice.

## Corps

## 1. Définition

> **Définition.** Soit a un nombre **positif**. La **racine carrée** de a est le nombre **positif** dont le carré est égal à a. On la note **√a**.

Pour tout nombre a ≥ 0 : **√a ≥ 0** et **(√a)² = a**.

*Exemples :* √49 = 7 car 7² = 49 et 7 ≥ 0 ; √0 = 0 ; √1 = 1 ; √(0,09) = 0,3.

> **NB :** √a n’existe pas si a est négatif : aucun carré n’est négatif. Par exemple, √(−4) n’existe pas.

**Racine carrée d’un carré.** Pour tout nombre a : **√(a²) = |a|** (valeur absolue de a).

*Exemples :* √(5²) = 5 ; √((−5)²) = √25 = 5 = |−5|.

## 2. Propriétés

Soit a et b deux nombres positifs.

| Propriété | Exemple |
|---|---|
| √(a × b) = √a × √b | √(4 × 7) = √4 × √7 = 2√7 |
| √(a / b) = √a / √b (b ≠ 0) | √(9/16) = √9 / √16 = 3/4 |

> **Attention :** en général, **√(a + b) ≠ √a + √b**. Par exemple, √(9 + 16) = √25 = 5, alors que √9 + √16 = 3 + 4 = 7.

## 3. Simplifier une racine carrée

Simplifier √n, c’est l’écrire sous la forme **a√b**, avec b entier le plus petit possible. On cherche dans n le **plus grand carré parfait** qui le divise (4, 9, 16, 25, 36, 49…).

*Exemples :*

- √75 = √(25 × 3) = √25 × √3 = 5√3 ;
- √48 = √(16 × 3) = 4√3 ;
- √200 = √(100 × 2) = 10√2.

**Réduire une somme.** On simplifie chaque racine, puis on regroupe les termes qui ont la même racine, comme des termes semblables :

√75 + 2√12 − √27 = 5√3 + 2 × 2√3 − 3√3 = 5√3 + 4√3 − 3√3 = **6√3**.

## 4. Développer avec les identités remarquables

Les identités remarquables s’utilisent comme d’habitude :

- (√2 + 3)² = (√2)² + 2 × √2 × 3 + 3² = 2 + 6√2 + 9 = **11 + 6√2** ;
- (3√2 − 5)² = 18 − 30√2 + 25 = **43 − 30√2** ;
- (3√2 + 5)(3√2 − 5) = (3√2)² − 5² = 18 − 25 = **−7**.

> **NB :** (3√2)² = 3² × (√2)² = 9 × 2 = 18.

## 5. Rendre rationnel le dénominateur

On préfère écrire une fraction sans racine carrée au dénominateur.

- **Dénominateur a√b :** on multiplie le numérateur et le dénominateur par √b.
  *Exemple :* 6/√3 = (6 × √3)/(√3 × √3) = 6√3/3 = **2√3**.
- **Dénominateur √a + b ou √a − b :** on multiplie par l’**expression conjuguée** (même expression, signe du milieu changé), pour utiliser (x + y)(x − y) = x² − y².
  *Exemple :* 1/(√2 − 1) = (√2 + 1)/((√2 − 1)(√2 + 1)) = (√2 + 1)/(2 − 1) = **√2 + 1**.

## 6. Équations du type x² = a

- Si **a > 0** : l’équation x² = a a **deux solutions**, **√a** et **−√a**.
- Si **a = 0** : une seule solution, **0**.
- Si **a < 0** : **aucune solution** (un carré n’est jamais négatif).

*Exemples :*

- x² = 7 : S = {−√7 ; √7} ;
- x² = 9 : S = {−3 ; 3} (et non seulement 3) ;
- x² + 7 = 0, soit x² = −7 : S = ∅.

## 7. Comparer des racines carrées

Pour deux nombres positifs a et b : si a < b, alors √a < √b. Pour comparer 3√5 et 4√3, on compare leurs carrés : (3√5)² = 45 et (4√3)² = 48 ; 45 < 48, donc **3√5 < 4√3**.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Pour a ≥ 0, √a est le nombre positif dont le carré vaut a : (√a)² = a ; √(a²) = |a|"},
  {"notion": "Propriétés", "essentiel": "√(ab) = √a × √b et √(a/b) = √a / √b ; mais √(a + b) ≠ √a + √b"},
  {"notion": "Simplifier", "essentiel": "Chercher le plus grand carré parfait : √75 = √(25 × 3) = 5√3"},
  {"notion": "Dénominateur rationnel", "essentiel": "Multiplier par √b, ou par l’expression conjuguée : 1/(√2 − 1) = √2 + 1"},
  {"notion": "Équation x² = a", "essentiel": "a > 0 : deux solutions √a et −√a ; a = 0 : une solution 0 ; a < 0 : aucune"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "√(9 + 16) = √9 + √16",
      "√(4 × 5) = 2√5",
      "√(−9) = −3",
      "(√7)² = 7",
      "L’équation x² = 9 a pour seule solution 3."
    ]},
    "reponse": [false, true, false, true, false],
    "corrige": "1. Faux : √25 = 5 alors que √9 + √16 = 7. 2. Vrai. 3. Faux : √(−9) n’existe pas. 4. Vrai. 5. Faux : les solutions sont −3 et 3.",
    "indice": "Relis « Propriétés » et « Équation x² = a » dans À retenir."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’écriture simplifiée.",
    "donnees": {"questions": [
      {"q": "√72 =", "choix": ["6√2", "8√3", "2√18"]},
      {"q": "√50 + √8 =", "choix": ["√58", "7√2", "9√2"]},
      {"q": "(√5 + 1)(√5 − 1) =", "choix": ["4", "6", "√5"]},
      {"q": "10/√5 =", "choix": ["2√5", "2", "5√2"]}
    ]},
    "reponse": [0, 1, 0, 0],
    "corrige": "1. √72 = √(36 × 2) = 6√2. 2. √50 + √8 = 5√2 + 2√2 = 7√2. 3. (√5)² − 1² = 5 − 1 = 4. 4. 10/√5 = 10√5/5 = 2√5.",
    "indice": "Cherche le plus grand carré parfait (36, 25, 4…) ; pour la 3, pense à (a + b)(a − b) = a² − b²."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On pose A = √300 + 2√3 − 4√75. Écris A sous la forme a√3 : donne la valeur de a.",
    "donnees": null,
    "reponse": {"a": -8},
    "corrige": "√300 = √(100 × 3) = 10√3 ; 4√75 = 4 × 5√3 = 20√3. A = 10√3 + 2√3 − 20√3 = −8√3, donc a = −8.",
    "indice": "Simplifie d’abord √300 et √75 (100 et 25 sont des carrés parfaits), puis regroupe les termes en √3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Développe et réduis B = (2√3 − 1)². Écris B sous la forme a + b√3 : donne a et b.",
    "donnees": null,
    "reponse": {"a": 13, "b": -4},
    "corrige": "B = (2√3)² − 2 × 2√3 × 1 + 1² = 12 − 4√3 + 1 = 13 − 4√3, donc a = 13 et b = −4.",
    "indice": "Utilise (x − y)² = x² − 2xy + y², avec x = 2√3 : (2√3)² = 4 × 3."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Moussa veut clôturer un terrain carré de 98 m². Il dit : « Le côté mesure √98 m, soit environ 49 m. » A-t-il raison ? Donne la valeur exacte du côté sous la forme a√2, puis une valeur approchée au dixième (√2 ≈ 1,414).",
    "donnees": null,
    "reponse": null,
    "corrige": "Non. √98 n’est pas la moitié de 98. √98 = √(49 × 2) = 7√2 ≈ 7 × 1,414 ≈ 9,9 m. Vérification : 9,9² ≈ 98.",
    "indice": "98 = 49 × 2, et 49 est un carré parfait. La racine carrée n’est pas une division par 2."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Racine carrée », exercices : simplification, identités, x² = a) ;
  [Sunudaara, Racine carrée 3e](https://www.sunudaara.com/mathematiques/racine-carr%C3%A9e-3e).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le rendu du dénominateur avec l’expression conjuguée est-il au programme de 3ème, ou seulement le cas a√b ?",
  "La comparaison de racines par leurs carrés (partie 7) est-elle attendue au BFEM ?"
]
```
