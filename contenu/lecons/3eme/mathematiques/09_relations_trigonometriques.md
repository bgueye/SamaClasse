# Relations trigonométriques dans un triangle rectangle (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 9 « Relations trigonométriques dans un triangle rectangle » (`chapitre_id` 324, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Cosinus, sinus et tangente dans un triangle rectangle

## Objectifs

- Connaître les définitions du cosinus, du sinus et de la tangente d’un angle aigu
- Calculer une longueur ou un angle dans un triangle rectangle
- Utiliser les relations cos² + sin² = 1 et tan = sin ÷ cos
- Connaître les valeurs remarquables (30°, 45°, 60°)

## Introduction

Comment connaître la hauteur d’un arbre sans y grimper ? On se place à 20 m de son pied et on mesure l’angle sous lequel on voit son sommet. Les **relations trigonométriques** relient les angles et les longueurs d’un triangle rectangle : elles permettent ce calcul.

## Corps

## 1. Vocabulaire

Dans un triangle ABC **rectangle en A**, pour l’angle aigu B :

- l’**hypoténuse** est le côté opposé à l’angle droit : [BC] ;
- le **côté opposé** à l’angle B est [AC] ;
- le **côté adjacent** à l’angle B (autre que l’hypoténuse) est [AB].

*[Schéma : triangle ABC rectangle en A, hypoténuse [BC], côtés opposé et adjacent à l’angle B]*

## 2. Définitions

> Pour un angle aigu B d’un triangle rectangle :
>
> **cos B = côté adjacent / hypoténuse = AB / BC**
>
> **sin B = côté opposé / hypoténuse = AC / BC**
>
> **tan B = côté opposé / côté adjacent = AC / AB**

*Moyen mnémotechnique :* **CAH SOH TOA** (Cosinus = Adjacent / Hypoténuse ; Sinus = Opposé / Hypoténuse ; Tangente = Opposé / Adjacent).

> **NB :** le cosinus et le sinus d’un angle aigu sont compris **entre 0 et 1** (l’hypoténuse est le plus grand côté) ; la tangente peut être plus grande que 1.

*Exemple :* ABC rectangle en C, CB = 4 cm, AC = 3 cm. Par Pythagore, AB = √(9 + 16) = 5 cm. Pour l’angle B : cos B = CB/AB = 4/5, sin B = AC/AB = 3/5, tan B = AC/CB = 3/4.

## 3. Calculer une longueur

On choisit la relation qui contient la longueur connue et la longueur cherchée.

*Exemple :* ABC rectangle en B, l’angle A mesure 30° et CB = 5 cm. Calculer AC.

[CB] est opposé à l’angle A, [AC] est l’hypoténuse : sin A = CB/AC, donc AC = CB / sin 30° = 5 / 0,5 = **10 cm**.

## 4. Calculer un angle

On calcule un cosinus, un sinus ou une tangente, puis on retrouve l’angle avec la calculatrice (touches cos⁻¹, sin⁻¹, tan⁻¹, en mode **degrés**).

*Exemple :* dans un triangle rectangle, tan B = 3/4 = 0,75 ; la calculatrice donne B ≈ **36,9°**.

## 5. Relations entre cosinus, sinus et tangente

Pour tout angle aigu x :

> **cos² x + sin² x = 1** et **tan x = sin x / cos x**

*Exemple :* si sin x = 3/5, alors cos² x = 1 − 9/25 = 16/25, et comme cos x > 0, **cos x = 4/5**, puis tan x = (3/5)/(4/5) = **3/4**.

**Angles complémentaires.** Dans un triangle rectangle en A, les angles B et C sont complémentaires (B + C = 90°) et :

> **cos B = sin C** et **sin B = cos C**

*Exemple :* dans ABC rectangle en B, sin A = 3/5, donc **cos C = 3/5**.

## 6. Valeurs remarquables

| Angle | 30° | 45° | 60° |
|---|---|---|---|
| cos | √3/2 | √2/2 | 1/2 |
| sin | 1/2 | √2/2 | √3/2 |
| tan | √3/3 | 1 | √3 |

## À retenir

```json
[
  {"notion": "Définitions", "essentiel": "cos = adjacent / hypoténuse ; sin = opposé / hypoténuse ; tan = opposé / adjacent (CAH SOH TOA)"},
  {"notion": "Valeurs", "essentiel": "0 < cos x < 1 et 0 < sin x < 1 pour un angle aigu"},
  {"notion": "Relations", "essentiel": "cos² x + sin² x = 1 ; tan x = sin x / cos x"},
  {"notion": "Angles complémentaires", "essentiel": "Si B + C = 90°, cos B = sin C et sin B = cos C"},
  {"notion": "Valeurs remarquables", "essentiel": "cos 60° = sin 30° = 1/2 ; cos 45° = sin 45° = √2/2 ; tan 45° = 1"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Le triangle ABC est rectangle en A. Relie chaque rapport à sa valeur pour l’angle B.",
    "donnees": {
      "gauche": ["cos B", "sin B", "tan B"],
      "droite": ["AC / AB", "AB / BC", "AC / BC"]
    },
    "reponse": {"cos B": "AB / BC", "sin B": "AC / BC", "tan B": "AC / AB"},
    "corrige": "Pour l’angle B : [AB] est adjacent, [AC] est opposé, [BC] est l’hypoténuse. cos B = AB/BC, sin B = AC/BC, tan B = AC/AB.",
    "indice": "Repère d’abord l’hypoténuse (en face de l’angle droit), puis le côté opposé à l’angle B."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le triangle HBA est rectangle en H, l’angle B mesure 60° et HB = 4 cm. Calcule BA, puis HA arrondi au dixième (√3 ≈ 1,732).",
    "donnees": null,
    "reponse": {"BA_cm": 8, "HA_cm": 6.9},
    "corrige": "cos B = HB/BA, donc BA = HB / cos 60° = 4 / 0,5 = 8 cm. tan B = HA/HB, donc HA = 4 × tan 60° = 4√3 ≈ 6,9 cm.",
    "indice": "[HB] est adjacent à l’angle B et [BA] est l’hypoténuse : utilise le cosinus, puis la tangente pour HA."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "x est un angle aigu tel que cos x = 0,6. Calcule sin x, puis tan x (valeurs décimales exactes).",
    "donnees": null,
    "reponse": {"sin_x": 0.8, "tan_x": 1.3333},
    "corrige": "sin² x = 1 − 0,36 = 0,64, et sin x > 0, donc sin x = 0,8. tan x = 0,8 / 0,6 = 4/3 ≈ 1,3333.",
    "indice": "Utilise cos² x + sin² x = 1, puis tan x = sin x / cos x."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le sinus d’un angle aigu peut valoir 1,2.",
      "cos 60° = sin 30°.",
      "tan 45° = 1.",
      "Si ABC est rectangle en A, alors sin B = cos C."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : le sinus d’un angle aigu est compris entre 0 et 1. 2. Vrai : les deux valent 1/2. 3. Vrai. 4. Vrai : B et C sont complémentaires.",
    "indice": "Relis « Valeurs », « Angles complémentaires » et « Valeurs remarquables » dans À retenir."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Moussa se tient à 20 m du pied d’un arbre. Il voit le sommet sous un angle de 35° par rapport à l’horizontale, ses yeux étant à 1,5 m du sol. Calcule la hauteur de l’arbre, arrondie au mètre (tan 35° ≈ 0,70).",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans le triangle rectangle formé par les yeux de Moussa, le point de l’arbre à hauteur des yeux et le sommet : tan 35° = h / 20, donc h ≈ 20 × 0,70 = 14 m au-dessus des yeux. Hauteur de l’arbre ≈ 14 + 1,5 = 15,5 m, soit environ 16 m.",
    "indice": "La hauteur au-dessus des yeux est le côté opposé à l’angle, la distance de 20 m le côté adjacent : utilise la tangente. N’oublie pas la taille de Moussa."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Relations trigonométriques dans un triangle rectangle ») ;
  [Sunudaara, Relations trigonométriques dans un triangle rectangle 3e](https://www.sunudaara.com/mathematiques/relations-trigonom%C3%A9triques-dans-un-triangle-rectangle-3e).
- Rédaction originale, aucun passage recopié. Exemples numériques repris d’exercices du fascicule.

## Points à vérifier

```json
[
  "Le moyen mnémotechnique CAH SOH TOA est-il utilisé au Sénégal ? À garder ou retirer.",
  "L’usage de la calculatrice (cos⁻¹…) pour trouver un angle est-il attendu au BFEM ?",
  "Un schéma à dessiner (triangle rectangle et noms des côtés)."
]
```
