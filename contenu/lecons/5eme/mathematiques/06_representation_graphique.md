# Représentation graphique d’un tableau de correspondance (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 6 « Représentation graphique d’un tableau de correspondance » (`chapitre_id` 631, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Repérer des points dans le plan et représenter un tableau

## Objectifs

- Tracer un repère et y placer un point connaissant ses coordonnées
- Lire les coordonnées d’un point
- Représenter graphiquement un tableau de correspondance
- Reconnaître la représentation d’un tableau de proportionnalité

## Introduction

Au centre de santé, on pèse un bébé chaque mois. Pour voir d’un coup d’œil comment il grandit, on place un point pour chaque pesée : l’âge sur une ligne horizontale, le poids sur une ligne verticale. On obtient une **représentation graphique**. Pour la faire, il faut savoir repérer des points dans le plan.

## Corps

## 1. Le repère du plan

On trace deux droites graduées perpendiculaires qui se coupent en un point O, l’**origine**.

- L’axe horizontal (OI) est l’**axe des abscisses** ; l’unité est OI.
- L’axe vertical (OJ) est l’**axe des ordonnées** ; l’unité est OJ.
- On note ce repère **(O, I, J)**. Il est **orthonormal** si OI = OJ, **orthogonal** si les unités sont différentes.

## 2. Coordonnées d’un point

Tout point M du plan est repéré par deux nombres, ses **coordonnées**, écrites **M(x ; y)** :

- x est l’**abscisse** : on la lit sur l’axe horizontal ;
- y est l’**ordonnée** : on la lit sur l’axe vertical.

*Pour placer A(2 ; 3)* : on part de O, on avance de 2 unités vers la droite, puis on monte de 3 unités.

*[Schéma : repère orthonormal (O, I, J) avec les points A(2 ; 3), B(−3 ; 2), C(−3 ; −2), D(4 ; 0) et E(0 ; −2)]*

- Une abscisse négative place le point à **gauche** de l’axe des ordonnées ; une ordonnée négative le place **en dessous** de l’axe des abscisses.
- Un point de l’axe des abscisses a une ordonnée nulle : D(4 ; 0). Un point de l’axe des ordonnées a une abscisse nulle : E(0 ; −2).
- L’origine a pour coordonnées O(0 ; 0).

## 3. Représenter un tableau de correspondance

| Âge (mois) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Poids (kg) | 2,5 | 4,2 | 5,3 | 5 | 6,3 |

Chaque colonne donne un point : (1 ; 2,5), (2 ; 4,2), (3 ; 5,3)… On choisit une unité adaptée sur chaque axe (repère orthogonal), on place les points et on peut les relier pour lire l’évolution.

## 4. Cas d’un tableau de proportionnalité

| Temps (min) | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| Distance (km) | 15 | 20 | 25 | 30 |

Ce tableau est un tableau de proportionnalité (coefficient 5). Ses points sont **alignés avec l’origine O**.

> La représentation graphique d’un tableau de proportionnalité est formée de points **alignés avec l’origine** du repère.

On peut alors **lire** des valeurs sur la droite : pour 4 min 30 s, soit 4,5 min, on lit 22,5 km.

## À retenir

```json
[
  {"notion": "Repère", "essentiel": "Deux axes perpendiculaires de même origine O : axe des abscisses (horizontal) et axe des ordonnées (vertical)"},
  {"notion": "Coordonnées", "essentiel": "M(x ; y) : x est l’abscisse, lue horizontalement ; y est l’ordonnée, lue verticalement"},
  {"notion": "Points sur les axes", "essentiel": "Sur l’axe des abscisses, y = 0 ; sur l’axe des ordonnées, x = 0"},
  {"notion": "Tableau de correspondance", "essentiel": "Chaque colonne donne un point que l’on place dans le repère"},
  {"notion": "Proportionnalité", "essentiel": "Les points sont alignés avec l’origine"}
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
      {"q": "Pour le point A(2 ; −3), l’abscisse est :", "choix": ["2", "−3", "5"]},
      {"q": "Un point situé sur l’axe des ordonnées a toujours :", "choix": ["une abscisse égale à 0", "une ordonnée égale à 0", "des coordonnées égales"]},
      {"q": "Le point B(−3 ; 2) est situé :", "choix": ["à gauche de l’axe des ordonnées et au-dessus de l’axe des abscisses", "à droite de l’axe des ordonnées et en dessous de l’axe des abscisses", "sur un des axes"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. L’abscisse est le premier nombre : 2. 2. Sur l’axe des ordonnées, on n’avance ni à droite ni à gauche : x = 0. 3. x = −3 : à gauche ; y = 2 : au-dessus.",
    "indice": "L’abscisse s’écrit en premier, l’ordonnée en second."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère, un point P est situé 3 unités à gauche de l’axe des ordonnées et 2 unités en dessous de l’axe des abscisses. Donne ses coordonnées.",
    "donnees": null,
    "reponse": {"abscisse": -3, "ordonnée": -2},
    "corrige": "À gauche de l’axe des ordonnées : abscisse négative, −3. En dessous de l’axe des abscisses : ordonnée négative, −2. P(−3 ; −2).",
    "indice": "À gauche, l’abscisse est négative ; en dessous, l’ordonnée est négative."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans un repère orthonormal, les unités des deux axes sont égales.",
      "L’origine du repère a pour coordonnées (0 ; 0).",
      "Le point D(4 ; 0) est sur l’axe des ordonnées.",
      "Les points (1 ; 0,5), (2 ; 1) et (−3 ; −1,5) sont alignés avec l’origine."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : OI = OJ. 2. Vrai. 3. Faux : son ordonnée est nulle, il est sur l’axe des abscisses. 4. Vrai : pour chaque point, l’ordonnée est la moitié de l’abscisse ; c’est une situation de proportionnalité.",
    "indice": "Pour la dernière affirmation, compare l’ordonnée et l’abscisse de chaque point."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le tableau suivant est un tableau de proportionnalité : X = 1 ; 2 ; 4 ; 7 et Y = 2,6 ; … ; … ; …. Donne le coefficient qui permet d’obtenir Y à partir de X, puis la valeur de Y pour X = 4 et pour X = 7.",
    "donnees": null,
    "reponse": {"coefficient": 2.6, "Y pour X = 4": 10.4, "Y pour X = 7": 18.2},
    "corrige": "Pour X = 1, Y = 2,6 : le coefficient est 2,6. Pour X = 4 : 4 × 2,6 = 10,4. Pour X = 7 : 7 × 2,6 = 18,2. Placés dans un repère, les points (1 ; 2,6), (2 ; 5,2), (4 ; 10,4) et (7 ; 18,2) sont alignés avec l’origine.",
    "indice": "Le coefficient est la valeur de Y quand X vaut 1."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un automobiliste parcourt 15 km en 3 min, 20 km en 4 min, 25 km en 5 min et 30 km en 6 min. On représente la distance en fonction du temps. Quelle distance lit-on sur la droite pour un temps de 4 min 30 s ? Et pour 8 min ?",
    "donnees": null,
    "reponse": {"distance pour 4 min 30 s": 22.5, "distance pour 8 min": 40},
    "corrige": "La distance est proportionnelle au temps, coefficient 5 (5 km par minute) : les points sont alignés avec l’origine. 4 min 30 s = 4,5 min : 4,5 × 5 = 22,5 km. 8 min : 8 × 5 = 40 km.",
    "indice": "Convertis 4 min 30 s en minutes : 30 s, c’est une demi-minute."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 18, 19 et 31) ; Sunudaara, « Le repérage, 5e ».
- Rédaction originale, aucun passage recopié. Les pesées de bébés, l’automobiliste et le tableau de coefficient 2,6 viennent des exercices du fascicule.
- Remarque : dans le fascicule, le poids du bébé baisse à 4 mois (5,3 kg puis 5 kg) ; je l’ai gardé tel quel, c’est une donnée de l’exercice.

## Points à vérifier

```json
[
  "Le cahier écrit-il les coordonnées M(x ; y) ou M(x, y) ? Sunudaara les écrit aussi en colonne.",
  "Les mots « orthonormal » et « orthogonal » sont-ils utilisés en 5ème ?",
  "Un schéma à dessiner (repère avec cinq points)."
]
```
