# Inéquations et systèmes d’inéquations à deux inconnues (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 4 « Inéquations et systèmes d’inéquations à deux inconnues » (`chapitre_id` 319, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Résoudre graphiquement des inéquations à deux inconnues

## Objectifs

- Vérifier si un couple est solution d’une inéquation à deux inconnues
- Représenter les solutions d’une inéquation par un demi-plan
- Résoudre graphiquement un système d’inéquations

## Introduction

Une couturière veut fabriquer des robes et des chemises sans dépasser le tissu dont elle dispose. Les quantités possibles ne forment pas un seul couple, mais **toute une région** du plan. Les inéquations à deux inconnues permettent de décrire cette région et de la dessiner.

## Corps

## 1. Inéquation à deux inconnues

Une inéquation comme **−2x + 5y ≤ 3** a deux inconnues. Un couple **(x ; y)** est **solution** s’il vérifie l’inégalité.

*Exemple :* (2 ; 1) : −2 × 2 + 5 × 1 = 1 et 1 ≤ 3, donc (2 ; 1) est solution. (1 ; 1) : −2 + 5 = 3 et 3 ≤ 3, solution aussi. (0 ; 1) : 5 > 3, pas solution.

## 2. Droite frontière et demi-plans

Dans un repère, la droite (D) d’équation **ax + by = c** partage le plan en **deux demi-plans**. Les points de l’un vérifient ax + by < c, ceux de l’autre ax + by > c.

**Méthode pour résoudre graphiquement ax + by ≤ c :**

1. Tracer la **droite frontière** (D) : ax + by = c (deux points suffisent).
2. Choisir un **point test** qui n’est pas sur (D), souvent l’origine O(0 ; 0).
3. Si le point test vérifie l’inéquation, les solutions sont le demi-plan **qui le contient** ; sinon, c’est l’**autre** demi-plan.
4. **Hachurer** la partie qui **ne convient pas** (convention la plus courante) et indiquer si la droite fait partie des solutions.

> **Frontière :** avec **≤** ou **≥**, la droite **fait partie** des solutions (trait plein) ; avec **<** ou **>**, elle **n’en fait pas partie** (trait en pointillés).

*Exemple :* résoudre 3y < 6 − 2x, soit 2x + 3y < 6.

- Droite (D) : 2x + 3y = 6 passe par (0 ; 2) et (3 ; 0).
- Point test O : 2 × 0 + 3 × 0 = 0 et 0 < 6 : vrai.
- Les solutions sont le demi-plan **contenant O**, droite **exclue** (pointillés).

*[Schéma : droite 2x + 3y = 6 en pointillés, demi-plan au-dessus hachuré, O dans la partie non hachurée]*

## 3. Système d’inéquations

Les solutions d’un système sont les points qui vérifient **toutes** les inéquations : c’est la **partie commune** (l’intersection) des demi-plans.

*Exemple :* { x ≥ 0 ; y ≥ 0 ; x + y ≤ 4 }.

- x ≥ 0 : à droite de l’axe des ordonnées ;
- y ≥ 0 : au-dessus de l’axe des abscisses ;
- x + y ≤ 4 : du côté de O par rapport à la droite x + y = 4.

La partie non hachurée est le **triangle** de sommets O(0 ; 0), (4 ; 0) et (0 ; 4), côtés compris.

*[Schéma : triangle des solutions, les trois demi-plans exclus hachurés]*

> **Méthode :** une droite par inéquation, un point test pour chacune, on hachure ce qui ne convient pas ; la partie **restée blanche** est l’ensemble des solutions.

## 4. Un problème

Une couturière a 12 m de tissu. Une robe demande 3 m, une chemise 2 m. Soit x le nombre de robes et y le nombre de chemises :

{ x ≥ 0 ; y ≥ 0 ; 3x + 2y ≤ 12 }

Le couple (2 ; 3) convient : 3 × 2 + 2 × 3 = 12 et 12 ≤ 12 (2 robes et 3 chemises). Le couple (3 ; 2) ne convient pas : 3 × 3 + 2 × 2 = 13 et 13 > 12 (il manquerait 1 m de tissu).

## À retenir

```json
[
  {"notion": "Solution", "essentiel": "Un couple (x ; y) qui vérifie l’inégalité"},
  {"notion": "Droite frontière", "essentiel": "ax + by = c partage le plan en deux demi-plans ; trait plein pour ≤ ou ≥, pointillés pour < ou >"},
  {"notion": "Point test", "essentiel": "Souvent O(0 ; 0) : s’il vérifie l’inéquation, les solutions sont du côté de O"},
  {"notion": "Système", "essentiel": "Les solutions sont la partie commune des demi-plans ; on hachure ce qui ne convient pas"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Le couple est-il solution de l’inéquation 3y < 6 − 2x ?",
    "donnees": {"questions": [
      {"q": "(0 ; −2)", "choix": ["Oui", "Non"]},
      {"q": "(0 ; 0)", "choix": ["Oui", "Non"]},
      {"q": "(1 ; 3)", "choix": ["Oui", "Non"]},
      {"q": "(3 ; 0)", "choix": ["Oui", "Non"]}
    ]},
    "reponse": [0, 0, 1, 1],
    "corrige": "1. 3 × (−2) = −6 et 6 − 0 = 6 : −6 < 6, oui. 2. 0 < 6, oui. 3. 9 < 6 − 2 = 4 ? Non. 4. 0 < 6 − 6 = 0 ? Non (0 n’est pas strictement inférieur à 0).",
    "indice": "Calcule séparément les deux membres pour chaque couple, puis compare. Attention : < est strict."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Pour l’inéquation x + y ≤ 4, la droite x + y = 4 fait partie des solutions.",
      "Pour l’inéquation 2x − y > 1, la droite frontière se trace en trait plein.",
      "Les solutions d’un système d’inéquations sont la partie commune des demi-plans."
    ]},
    "reponse": [true, false, true],
    "corrige": "1. Vrai : avec ≤, les points de la droite conviennent. 2. Faux : avec >, la droite est exclue, en pointillés. 3. Vrai.",
    "indice": "Relis « Droite frontière » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Pour l’inéquation 2x + 5y ≤ 10, la droite frontière coupe les axes en deux points. Donne l’abscisse du point situé sur l’axe des abscisses, puis l’ordonnée du point situé sur l’axe des ordonnées.",
    "donnees": null,
    "reponse": {"abscisse": 5, "ordonnee": 2},
    "corrige": "Sur l’axe des abscisses, y = 0 : 2x = 10, x = 5, point (5 ; 0). Sur l’axe des ordonnées, x = 0 : 5y = 10, y = 2, point (0 ; 2).",
    "indice": "Remplace y par 0 pour le premier point, puis x par 0 pour le second, dans l’équation 2x + 5y = 10."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique comment savoir quel demi-plan hachurer pour l’inéquation x − 2y ≥ 4, en utilisant le point O(0 ; 0). Quelle partie est solution, et la droite en fait-elle partie ?",
    "donnees": null,
    "reponse": null,
    "corrige": "On trace la droite x − 2y = 4, qui passe par (4 ; 0) et (0 ; −2). Point test O : 0 − 0 = 0, et 0 ≥ 4 est faux. Les solutions sont donc le demi-plan qui ne contient pas O ; on hachure le demi-plan qui contient O. Avec ≥, la droite fait partie des solutions (trait plein).",
    "indice": "Remplace x et y par 0 : si l’inégalité est fausse, les solutions sont de l’autre côté de la droite."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Inéquations et systèmes d’inéquations à deux inconnues ») ;
  [Sunudaara, Équations et inéquations du 1er degré à deux inconnues 3e](https://www.sunudaara.com/mathematiques/%C3%A9quations-et-in%C3%A9quations-du-1er-degr%C3%A9-%C3%A0-deux-inconnues-3e).
- Rédaction originale, aucun passage recopié. Premier exercice repris des couples d’un exercice du fascicule.

## Points à vérifier

```json
[
  "Convention de hachurage : partie qui ne convient pas (la plus courante), ou partie solution ? À confirmer avec un cahier.",
  "Deux schémas à dessiner (demi-plan, triangle des solutions)."
]
```
