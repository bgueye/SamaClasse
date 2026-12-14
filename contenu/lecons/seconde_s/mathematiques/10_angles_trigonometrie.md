# Angles et trigonométrie (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 10 « Angles et trigonométrie » (`chapitre_id` 511)
- Statut prévu : `a_verifier`

## Titre

Angles orientés, radian et cercle trigonométrique

## Objectifs

- Convertir des degrés en radians et inversement
- Utiliser les angles inscrits et les angles au centre
- Déterminer la mesure principale d’un angle orienté
- Lire cosinus et sinus sur le cercle trigonométrique et utiliser les angles associés

## Introduction

Les aiguilles d’une montre tournent toujours dans le même sens ; une roue de charrette peut tourner dans les deux. Pour décrire une rotation, il faut une **mesure** et un **sens**. En Seconde S, on passe des angles géométriques du collège aux **angles orientés**, mesurés en **radians**, et au **cercle trigonométrique**, qui sert ensuite en physique pour les mouvements circulaires et les oscillations.

## Corps

## 1. Le radian

Le **radian** est l’angle au centre qui intercepte, sur un cercle de rayon r, un arc de longueur r. Un tour complet mesure **2π rad**, soit 360°.

**π rad = 180°**, donc pour convertir : **mesure en rad = mesure en degrés × π ÷ 180**.

| Degrés | 30° | 45° | 60° | 90° | 180° |
|---|---|---|---|---|---|
| Radians | π/6 | π/4 | π/3 | π/2 | π |

Sur un cercle de rayon r, un arc intercepté par un angle au centre de α radians mesure **ℓ = r × α**.

## 2. Angles géométriques

- Deux angles **alternes-internes** ou **correspondants** formés par deux parallèles et une sécante sont égaux.
- **Angle inscrit et angle au centre** : un angle inscrit dans un cercle mesure **la moitié** de l’angle au centre qui intercepte le même arc.
- Deux angles inscrits qui interceptent le même arc sont **égaux**.

## 3. Angles orientés de vecteurs

On **oriente** le plan : le sens **direct** (ou trigonométrique) est le sens **contraire des aiguilles d’une montre**.

Un angle orienté (u⃗, v⃗) a une infinité de mesures, qui diffèrent d’un multiple de 2π. Si α est une mesure, les autres sont α + 2kπ, k entier.

- La **mesure principale** est l’unique mesure dans **]−π ; π]**.
- **Chasles** : (u⃗, v⃗) + (v⃗, w⃗) = (u⃗, w⃗) (à 2π près).
- (v⃗, u⃗) = −(u⃗, v⃗) ; (−u⃗, v⃗) = (u⃗, v⃗) + π.

*Exemple :* mesure principale de 17π/4. 17π/4 = 4π + π/4 = 2 × 2π + π/4 : mesure principale **π/4**. Pour −7π/3 : −7π/3 = −2π − π/3, mesure principale **−π/3**.

## 4. Cercle trigonométrique

Dans un repère orthonormé, le **cercle trigonométrique** a pour centre O, pour rayon 1 et il est orienté dans le sens direct. À tout réel x correspond un point M du cercle tel que (i⃗, OM⃗) = x. Alors :

**M a pour coordonnées (cos x ; sin x)**.

*[Schéma : cercle trigonométrique de centre O et de rayon 1, avec un point M repéré par l’angle x, ses coordonnées cos x sur l’axe des abscisses et sin x sur l’axe des ordonnées, et les points des angles 0, π/2, π et −π/2]*

- −1 ≤ cos x ≤ 1 ; −1 ≤ sin x ≤ 1 ; **cos² x + sin² x = 1**.
- cos(x + 2π) = cos x et sin(x + 2π) = sin x.

| x | 0 | π/6 | π/4 | π/3 | π/2 |
|---|---|---|---|---|---|
| cos x | 1 | √3/2 | √2/2 | 1/2 | 0 |
| sin x | 0 | 1/2 | √2/2 | √3/2 | 1 |

## 5. Angles associés

- cos(−x) = cos x ; sin(−x) = −sin x ;
- cos(π − x) = −cos x ; sin(π − x) = sin x ;
- cos(π + x) = −cos x ; sin(π + x) = −sin x ;
- cos(π/2 − x) = sin x ; sin(π/2 − x) = cos x.

*Exemple :* cos(5π/6) = cos(π − π/6) = −cos(π/6) = **−√3/2**.

## À retenir

```json
[
  {"notion": "Radian", "essentiel": "π rad = 180° ; arc ℓ = r × α"},
  {"notion": "Angle inscrit", "essentiel": "Il mesure la moitié de l’angle au centre qui intercepte le même arc"},
  {"notion": "Angle orienté", "essentiel": "Mesures à 2π près ; mesure principale dans ]−π ; π]"},
  {"notion": "Cercle trigonométrique", "essentiel": "M(cos x ; sin x) ; cos² x + sin² x = 1"},
  {"notion": "Angles associés", "essentiel": "cos(−x) = cos x, sin(−x) = −sin x, cos(π − x) = −cos x, sin(π − x) = sin x"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque angle en degrés à sa mesure en radians.",
    "donnees": {
      "gauche": ["30°", "45°", "120°", "270°"],
      "droite": ["π/4", "3π/2", "π/6", "2π/3"]
    },
    "reponse": {"30°": "π/6", "45°": "π/4", "120°": "2π/3", "270°": "3π/2"},
    "corrige": "On multiplie par π/180 : 30 × π/180 = π/6 ; 45 × π/180 = π/4 ; 120 × π/180 = 2π/3 ; 270 × π/180 = 3π/2.",
    "indice": "π rad = 180°."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La mesure principale de 17π/4 est :", "choix": ["π/4", "−π/4", "3π/4"]},
      {"q": "cos(π/3) vaut :", "choix": ["1/2", "√3/2", "√2/2"]},
      {"q": "Un angle inscrit qui intercepte le même arc qu’un angle au centre de 100° mesure :", "choix": ["50°", "100°", "200°"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. 17π/4 = 4π + π/4, et 4π = 2 × 2π : mesure principale π/4. 2. cos(π/3) = 1/2. 3. L’angle inscrit vaut la moitié : 50°.",
    "indice": "Retire des multiples de 2π."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On sait que x ∈ [0 ; π] et cos x = 0,6. Calcule sin x. Puis calcule la longueur ℓ (en cm) d’un arc de cercle de rayon 10 cm intercepté par un angle au centre de 1,5 rad.",
    "donnees": null,
    "reponse": {"sin": 0.8, "l": 15},
    "corrige": "sin² x = 1 − cos² x = 1 − 0,36 = 0,64. Comme x ∈ [0 ; π], sin x ≥ 0, donc sin x = 0,8. Arc : ℓ = r × α = 10 × 1,5 = 15 cm.",
    "indice": "cos² x + sin² x = 1 ; sur [0 ; π], le sinus est positif."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "cos(5π/6) = −√3/2.",
      "sin(−x) = sin x pour tout réel x.",
      "La mesure principale de −7π/3 est −π/3.",
      "(v⃗, u⃗) = −(u⃗, v⃗) à 2π près."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : cos(π − π/6) = −cos(π/6). 2. Faux : sin(−x) = −sin x. 3. Vrai : −7π/3 = −2π − π/3. 4. Vrai.",
    "indice": "Utilise les formules des angles associés."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Calcule cos(2π/3) et sin(2π/3), puis cos(−3π/4) et sin(−3π/4), en expliquant les formules utilisées.",
    "donnees": null,
    "reponse": null,
    "corrige": "2π/3 = π − π/3. cos(2π/3) = −cos(π/3) = −1/2 et sin(2π/3) = sin(π/3) = √3/2. Pour −3π/4 : cos(−3π/4) = cos(3π/4) = cos(π − π/4) = −√2/2 ; sin(−3π/4) = −sin(3π/4) = −sin(π − π/4) = −sin(π/4) = −√2/2.",
    "indice": "Écris chaque angle sous la forme π − a ou −a."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Angles, trigonométrie » (Seconde) : secteurs angulaires et unités, angles géométriques (alternes, correspondants, inscrits, au centre), angles orientés, cercle trigonométrique, mesure principale, angles associés ; SunuMaths, fiche « Angle et trigo » de 2nde S.
- Rédaction originale, aucun passage recopié. Le grade, cité par certains cours, n’est pas repris.

## Points à vérifier

```json
[
  "La mesure principale est-elle prise dans ]−π ; π] dans le cours (convention la plus courante) ?",
  "Les formules d’addition (cos(a + b)…) sont-elles déjà vues en Seconde S ou seulement en Première ?"
]
```
