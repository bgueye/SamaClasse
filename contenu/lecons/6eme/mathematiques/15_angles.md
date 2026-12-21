# Angles (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 15 « Angles » (`chapitre_id` 863, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les angles

## Objectifs

- Nommer un angle, son sommet et ses côtés
- Mesurer et construire un angle avec le rapporteur
- Reconnaître un angle aigu, droit, obtus, plat ou nul
- Reconnaître des angles adjacents, complémentaires, supplémentaires
- Construire la bissectrice d’un angle

## Introduction

Quand tu ouvres un livre, ses deux couvertures forment un **angle** qui grandit à mesure que tu l’ouvres. Pour décrire précisément cette ouverture, on mesure l’angle en **degrés** avec un rapporteur.

## Corps

## 1. Définition et notation

> Un **angle** est formé par **deux demi-droites de même origine**. L’origine commune est le **sommet** ; les deux demi-droites sont les **côtés**.

- L’angle formé par [Ox) et [Oy) se note **xÔy** ; l’angle de sommet B formé par [BA) et [BC) se note **ABC** avec un chapeau sur B (on écrit ABC^ ou ∠ABC). La **lettre du sommet est toujours au milieu**.
- On mesure un angle en **degrés** (°) avec un **rapporteur** : on place le centre du rapporteur sur le sommet, on aligne le 0 sur un côté, et on lit la graduation sur l’autre côté.
- Il existe une autre unité, le **grade** (gr) : **90° = 100 gr**.

## 2. Les sortes d’angles

*[Schéma : cinq angles dessinés côte à côte avec leur nom et leur mesure : angle nul (0°), angle aigu (40°), angle droit (90°, avec le petit carré), angle obtus (130°), angle plat (180°)]*

| Angle | Mesure |
|---|---|
| **nul** | 0° |
| **aigu** | entre 0° et 90° |
| **droit** | 90° |
| **obtus** | entre 90° et 180° |
| **plat** | 180° (ses côtés forment une droite) |

## 3. Angles adjacents, complémentaires, supplémentaires

- Deux angles sont **adjacents** s’ils ont le **même sommet**, un **côté commun**, et s’ils sont **de part et d’autre** de ce côté commun.
- Deux angles sont **complémentaires** si la somme de leurs mesures est **90°** : 55° et 35°.
- Deux angles sont **supplémentaires** si la somme de leurs mesures est **180°** : 120° et 60°.

> Deux angles adjacents de 50° et 40° forment ensemble un angle droit : ils sont complémentaires.

## 4. La bissectrice

> La **bissectrice** d’un angle est la **demi-droite** qui partage cet angle en **deux angles de même mesure**.

- **Au rapporteur** : pour un angle de 130°, on trace la demi-droite à 65° d’un côté.
- **Au compas** : on trace un arc de centre O qui coupe les côtés en A et B ; de A et de B, avec une même ouverture, on trace deux arcs qui se coupent en C ; la demi-droite [OC) est la bissectrice.

## À retenir

```json
[
  {"notion": "Angle", "essentiel": "Deux demi-droites de même origine : le sommet ; la lettre du sommet est au milieu du nom"},
  {"notion": "Mesure", "essentiel": "En degrés avec le rapporteur ; 90° = 100 grades"},
  {"notion": "Sortes d’angles", "essentiel": "Nul 0°, aigu < 90°, droit 90°, obtus entre 90° et 180°, plat 180°"},
  {"notion": "Complémentaires / supplémentaires", "essentiel": "Somme 90° / somme 180°"},
  {"notion": "Bissectrice", "essentiel": "Demi-droite qui partage l’angle en deux angles égaux"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces angles : 40° ; 90° ; 120° ; 180° ; 75° ; 135°.",
    "donnees": {"categories": {"aigu": "Aigu", "droit": "Droit", "obtus": "Obtus", "plat": "Plat"}},
    "reponse": {"aigu": ["40°", "75°"], "droit": ["90°"], "obtus": ["120°", "135°"], "plat": ["180°"]},
    "corrige": "Aigus : 40° et 75°. Droit : 90°. Obtus : 120° et 135°. Plat : 180°.",
    "indice": "Compare chaque mesure avec 90° et 180°."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Dans l’angle ABC (chapeau sur B), le sommet est :", "choix": ["A", "B", "C"]},
      {"q": "Deux angles dont la somme fait 180° sont :", "choix": ["complémentaires", "supplémentaires", "adjacents"]},
      {"q": "La bissectrice d’un angle de 80° le partage en deux angles de :", "choix": ["40°", "80°", "160°"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. B, la lettre du milieu. 2. Supplémentaires. 3. 40° chacun.",
    "indice": "Relis les parties 1, 3 et 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Quelle est la mesure du complémentaire d’un angle de 55° ? 2. Du supplémentaire d’un angle de 120° ? 3. Convertis 45° et 180° en grades.",
    "donnees": null,
    "reponse": {"complémentaire de 55°": 35, "supplémentaire de 120°": 60, "45° en grades": 50, "180° en grades": 200},
    "corrige": "1. 90 − 55 = 35°. 2. 180 − 120 = 60°. 3. 90° = 100 gr, donc 45° = 50 gr et 180° = 200 gr.",
    "indice": "Complémentaires : somme 90° ; supplémentaires : somme 180°."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Deux angles adjacents ont le même sommet et un côté commun.",
      "Deux angles de 50° et 40° sont complémentaires.",
      "Un angle de 95° est aigu.",
      "Deux angles complémentaires sont forcément adjacents."
    ]},
    "reponse": [true, true, false, false],
    "corrige": "1. Vrai (et ils sont de part et d’autre du côté commun). 2. Vrai : 50 + 40 = 90. 3. Faux : il est obtus. 4. Faux : deux angles complémentaires peuvent être dessinés à des endroits différents.",
    "indice": "Complémentaire parle des mesures ; adjacent parle de la position."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "xOy est un angle plat. On trace une demi-droite [Oz) telle que l’angle xOz mesure 50°. Calcule la mesure de l’angle zOy. On trace ensuite la bissectrice [Ot) de l’angle zOy : calcule les angles zOt et xOt.",
    "donnees": null,
    "reponse": {"zOy": 130, "zOt": 65, "xOt": 115},
    "corrige": "xOz et zOy sont adjacents et forment un angle plat : zOy = 180 − 50 = 130°. La bissectrice partage zOy en deux : zOt = 130 ÷ 2 = 65°. xOt = xOz + zOt = 50 + 65 = 115°.",
    "indice": "Fais une figure : un angle plat, c’est une droite."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 58 à 63) ; Sunudaara, « Les angles 6e ».
- Rédaction originale, aucun passage recopié. Les constructions (40°, 55° et son complémentaire, 120° et son supplémentaire, angles adjacents de 50° et 40°) et la bissectrice d’un angle de 130° viennent des exercices 4, 5 et 7 du fascicule.
- Imprécisions de Sunudaara corrigées : la bissectrice est une **demi-droite** (et non une droite) ; dans le pliage, ce sont les **côtés** qui se superposent (pas « les deux sommets »).
- Repère de schéma : les cinq sortes d’angles.

## Points à vérifier

```json
[
  "Le grade est-il encore enseigné en 6ème ?",
  "Quelle notation de l’angle le cahier utilise-t-il (chapeau sur la lettre du milieu, ou autre) ?"
]
```
