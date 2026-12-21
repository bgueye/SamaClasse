# Repérage sur la droite et le plan (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 10 « Repérage sur la droite et le plan » (`chapitre_id` 858, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Se repérer sur une droite et dans le plan

## Objectifs

- Lire et placer un point sur une droite graduée
- Calculer la distance entre deux points d’une droite graduée
- Connaître le vocabulaire d’un repère du plan
- Lire et placer un point à partir de ses coordonnées

## Introduction

Au cinéma, ton billet indique « rangée F, siège 12 » : deux informations suffisent pour trouver ta place. En mathématiques, on repère un point sur une droite avec **un** nombre, et dans le plan avec **deux** nombres.

## Corps

## 1. La droite graduée

Une **droite graduée** a une **origine** O (le point d’abscisse 0), un sens et une **unité** de longueur que l’on reporte régulièrement.

- Chaque point a une **abscisse** : à droite de O, elle est positive ; à gauche, négative. On écrit **A(+3)** et **B(−1,5)**.
- **Distance** entre deux points : on soustrait la plus petite abscisse de la plus grande.
  > AB = (+3) − (−1,5) = 3 + 1,5 = **4,5** unités.

## 2. Le repère du plan

Un **repère du plan** (O, I, J) est formé de deux droites graduées qui se coupent en **O**, l’**origine** :
- la droite horizontale (OI), ou (x′x), est l’**axe des abscisses** ;
- la droite verticale (OJ), ou (y′y), est l’**axe des ordonnées**.

Si les deux axes sont **perpendiculaires** et que **OI = OJ**, le repère est **orthonormal** (ou orthonormé).

*[Schéma : repère orthonormal (O, I, J) gradué de −5 à 5 sur chaque axe, avec les points A(2 ; 4), B(−1 ; −3), S(0 ; 5) et R(−4 ; 0), et des pointillés montrant comment lire les coordonnées de A]*

## 3. Les coordonnées d’un point

Chaque point M du plan a **deux coordonnées**, écrites entre parenthèses et séparées par un point-virgule : **M(abscisse ; ordonnée)**.

- Pour **placer** A(2 ; 4) : on part de O, on avance de 2 sur l’axe des abscisses, puis on monte de 4 parallèlement à l’axe des ordonnées.
- Pour **lire** les coordonnées d’un point, on trace les parallèles aux axes passant par ce point.
- L’origine O a pour coordonnées **(0 ; 0)**.
- Un point de l’**axe des abscisses** a une ordonnée nulle : R(−4 ; 0). Un point de l’**axe des ordonnées** a une abscisse nulle : S(0 ; 5).
- Attention à l’ordre : A(2 ; 4) et D(4 ; 2) ne sont pas le même point !

## 4. Utiliser un repère

Dans un repère orthonormal, on peut construire des figures : un carré GRAS avec G(−3 ; −1), R(2 ; −1) et A(2 ; 4) a son quatrième sommet en **S(−3 ; 4)**. Le milieu du segment qui joint A(1 ; 3) et B(7 ; 1) est le point **M(4 ; 2)**.

## À retenir

```json
[
  {"notion": "Droite graduée", "essentiel": "Origine O, unité ; chaque point a une abscisse, positive à droite, négative à gauche"},
  {"notion": "Distance", "essentiel": "Plus grande abscisse moins plus petite : A(+3), B(−1,5) donnent AB = 4,5"},
  {"notion": "Repère orthonormal", "essentiel": "Axes perpendiculaires en O, avec OI = OJ"},
  {"notion": "Coordonnées", "essentiel": "M(abscisse ; ordonnée) : d’abord l’axe horizontal, puis l’axe vertical"},
  {"notion": "Points sur les axes", "essentiel": "Sur l’axe des abscisses, ordonnée 0 ; sur l’axe des ordonnées, abscisse 0"}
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
      {"q": "Dans A(+3 ; +2), le nombre +3 est :", "choix": ["l’abscisse", "l’ordonnée", "l’origine"]},
      {"q": "L’axe vertical d’un repère s’appelle :", "choix": ["l’axe des abscisses", "l’axe des ordonnées", "l’unité"]},
      {"q": "Un repère dont les axes sont perpendiculaires et où OI = OJ est :", "choix": ["orthonormal", "gradué", "parallèle"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. L’abscisse (le premier nombre). 2. L’axe des ordonnées. 3. Orthonormal.",
    "indice": "Relis la partie 2."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le point S(0 ; 5) est sur l’axe des ordonnées.",
      "Le point R(−4 ; 0) est sur l’axe des abscisses.",
      "Les points A(2 ; 4) et D(4 ; 2) sont confondus.",
      "L’origine du repère a pour coordonnées (0 ; 0)."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : son abscisse est 0. 2. Vrai : son ordonnée est 0. 3. Faux : l’ordre des coordonnées compte. 4. Vrai.",
    "indice": "Un point sur un axe a une de ses coordonnées égale à 0."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Sur une droite graduée, on place A(+3), B(−1,5) et N(+2,5). 1. Calcule la distance AB. 2. Encadre l’abscisse de N par deux entiers consécutifs.",
    "donnees": null,
    "reponse": {"AB": 4.5, "entier inférieur": 2, "entier supérieur": 3},
    "corrige": "1. AB = 3 − (−1,5) = 3 + 1,5 = 4,5. 2. 2 < 2,5 < 3.",
    "indice": "Distance = plus grande abscisse moins plus petite."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère orthonormal, on place G(−3 ; −1), R(2 ; −1) et A(2 ; 4). On veut que GRAS soit un carré, avec S(… ; 4). 1. Quelle est l’abscisse de S ? 2. Quelle est la longueur du côté du carré, en unités ?",
    "donnees": null,
    "reponse": {"abscisse de S": -3, "côté du carré": 5},
    "corrige": "1. S est au-dessus de G (même abscisse) et à la hauteur de A (ordonnée 4) : S(−3 ; 4). 2. GR = 2 − (−3) = 5 unités ; RA = 4 − (−1) = 5 unités.",
    "indice": "Fais la figure sur ton cahier."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Dans un repère orthonormal, on place B(2 ; 5) et E(4 ; 3). On veut construire le carré BLEU tel que L ait la même abscisse que B et U la même abscisse que E. Donne les coordonnées de L et de U.",
    "donnees": null,
    "reponse": {"abscisse de L": 2, "ordonnée de L": 3, "abscisse de U": 4, "ordonnée de U": 5},
    "corrige": "L est sous B (abscisse 2) et à la hauteur de E (ordonnée 3) : L(2 ; 3). U est au-dessus de E (abscisse 4) et à la hauteur de B (ordonnée 5) : U(4 ; 5). Les côtés mesurent 2 unités.",
    "indice": "Place B et E sur ton cahier, puis dessine le carré dans l’ordre B, L, E, U."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 35 à 38) ; Nomad Education, 6e Sénégal, « Repérage sur la droite et le plan ». Sunudaara n’a pas de cours pour ce chapitre.
- Rédaction originale, aucun passage recopié. Les points A(+3) et B(−1,5) viennent de Nomad ; N(+2,5), A(+3 ; +2), les points A, B, S, R, les carrés GRAS et BLEU et le milieu de [AB] viennent des exercices 1, 4, 6, 11, 12 et 13 du fascicule.
- Coquille de Nomad non reprise : « placer la valeur 11 » (pour 1).
- Repère de schéma : repère orthonormal avec quatre points.

## Points à vérifier

```json
[
  "Le cahier dit-il « orthonormal » ou « orthonormé » ?",
  "Le milieu d’un segment dans un repère (exemple de la partie 4) est-il au programme de 6ème ?"
]
```
