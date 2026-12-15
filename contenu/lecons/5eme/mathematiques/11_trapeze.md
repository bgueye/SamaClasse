# Trapèze (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 11 « Trapèze » (`chapitre_id` 636, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le trapèze et ses cas particuliers

## Objectifs

- Reconnaître un trapèze, un trapèze isocèle et un trapèze rectangle
- Connaître leurs propriétés
- Construire un trapèze à partir de données
- Calculer l’aire d’un trapèze

## Introduction

Coupe un triangle par une droite parallèle à l’un de ses côtés : la partie du bas a deux côtés parallèles, mais pas les deux autres. Cette forme, que l’on retrouve dans le profil d’un toit ou d’une digue, s’appelle un **trapèze**.

## Corps

## 1. Définition

> Un **trapèze** est un quadrilatère qui a **deux côtés parallèles**. Ces deux côtés sont les **bases** (la grande base et la petite base).

- La distance entre les deux bases est la **hauteur** du trapèze.
- Les deux angles adjacents à un même côté non parallèle sont **supplémentaires** (ce sont des angles placés entre deux parallèles, du même côté de la sécante).

*Exemple :* ABCD est un trapèze de bases [AB] et [CD], et l’angle BAD mesure 120°. Alors l’angle ADC mesure 180° − 120° = **60°**.

## 2. Le trapèze isocèle

> Un trapèze **isocèle** est un trapèze dont les **côtés non parallèles ont la même longueur**.

Dans un trapèze isocèle :

- les **angles à la base** sont égaux deux à deux ;
- les **diagonales** ont la **même longueur** ;
- la **médiatrice des bases** est un **axe de symétrie**.

## 3. Le trapèze rectangle

> Un trapèze **rectangle** est un trapèze qui a un **côté perpendiculaire aux bases**.

Il a **deux angles droits**, et ce côté perpendiculaire est aussi une hauteur.

*[Schéma : trois trapèzes côte à côte, un trapèze quelconque, un trapèze isocèle avec ses côtés égaux codés et son axe de symétrie, et un trapèze rectangle avec ses deux angles droits codés ; les bases parallèles sont repérées]*

## 4. Reconnaître et construire un trapèze

- **Reconnaître :** si un quadrilatère a deux côtés parallèles, c’est un trapèze. *Exemple :* dans un triangle ABC, la parallèle à (BC) passant par un point M de [AB] coupe [AC] en N ; le quadrilatère BMNC a deux côtés parallèles [MN] et [BC] : c’est un trapèze.
- **Construire :** on trace la grande base, puis une parallèle à cette base à la distance voulue (la hauteur) ou en utilisant un angle donné ; on place la petite base sur cette parallèle.

## 5. Aire du trapèze

> **Aire = (grande base + petite base) × hauteur ÷ 2**

*Exemple :* bases 7 cm et 5 cm, hauteur 3 cm : A = (7 + 5) × 3 ÷ 2 = **18 cm²**.

## À retenir

```json
[
  {"notion": "Trapèze", "essentiel": "Quadrilatère qui a deux côtés parallèles, appelés bases"},
  {"notion": "Angles", "essentiel": "Deux angles adjacents à un même côté non parallèle sont supplémentaires"},
  {"notion": "Trapèze isocèle", "essentiel": "Côtés non parallèles égaux, angles à la base égaux, diagonales égales, un axe de symétrie"},
  {"notion": "Trapèze rectangle", "essentiel": "Un côté perpendiculaire aux bases, deux angles droits"},
  {"notion": "Aire", "essentiel": "(grande base + petite base) × hauteur ÷ 2"}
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
      {"q": "Un trapèze a toujours :", "choix": ["deux côtés parallèles", "quatre angles droits", "des diagonales de même longueur"]},
      {"q": "Un trapèze isocèle a :", "choix": ["ses côtés non parallèles de même longueur", "ses quatre côtés de même longueur", "un seul angle droit"]},
      {"q": "Un trapèze rectangle a :", "choix": ["deux angles droits", "un seul angle droit", "aucun angle droit"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. C’est la définition. 2. Ce sont les côtés non parallèles qui sont égaux. 3. Le côté perpendiculaire aux bases forme un angle droit avec chacune d’elles.",
    "indice": "Relis les définitions des trois trapèzes."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. ABCD est un trapèze de bases [AB] et [CD] ; l’angle BAD mesure 120°. Calcule l’angle ADC. 2. EFGH est un trapèze isocèle de bases [EH] et [FG] ; l’angle EFG mesure 70°. Calcule l’angle FGH.",
    "donnees": null,
    "reponse": {"ADC": 60, "FGH": 70},
    "corrige": "1. Les angles BAD et ADC sont adjacents au côté [AD], entre les bases parallèles : ils sont supplémentaires. ADC = 180 − 120 = 60°. 2. Dans un trapèze isocèle, les angles à une même base sont égaux : FGH = EFG = 70°.",
    "indice": "Entre deux parallèles, deux angles du même côté de la sécante font 180° à eux deux."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un trapèze isocèle a ses diagonales de même longueur.",
      "Un trapèze isocèle a un axe de symétrie.",
      "Dans un trapèze, les deux bases ont toujours la même longueur.",
      "Dans un trapèze rectangle, la hauteur peut être un des côtés."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai. 2. Vrai : la médiatrice des bases. 3. Faux : si les bases avaient la même longueur, ce serait un parallélogramme. 4. Vrai : le côté perpendiculaire aux bases est une hauteur.",
    "indice": "Fais un dessin à main levée de chaque trapèze."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Calcule l’aire d’un trapèze de bases 7 cm et 5 cm et de hauteur 3 cm (en cm²). 2. Un champ de manioc a la forme d’un trapèze de bases 40 m et 25 m, de hauteur 20 m. Calcule son aire (en m²).",
    "donnees": null,
    "reponse": {"aire du trapèze": 18, "aire du champ": 650},
    "corrige": "1. (7 + 5) × 3 ÷ 2 = 12 × 3 ÷ 2 = 18 cm². 2. (40 + 25) × 20 ÷ 2 = 65 × 20 ÷ 2 = 650 m².",
    "indice": "Additionne d’abord les deux bases."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABC est un triangle quelconque. M est un point de [AB] ; la parallèle à (BC) passant par M coupe [AC] en N. Justifie que BMNC est un trapèze. Dans quel cas particulier serait-il un trapèze isocèle ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Par construction, (MN) // (BC) : le quadrilatère BMNC a deux côtés parallèles [MN] et [BC], c’est donc un trapèze de bases [MN] et [BC]. Si le triangle ABC est isocèle en A, les angles B̂ et Ĉ sont égaux ; les angles à la base [BC] du trapèze sont alors égaux, et BMNC est un trapèze isocèle (on a alors BM = CN).",
    "indice": "Regarde quels côtés de BMNC sont parallèles."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 57 et 58) ; Sunudaara, « Le quadrilatère, 5e » (pas de cours séparé sur le trapèze).
- Rédaction originale, aucun passage recopié. Le trapèze ABCD à 120° et le triangle coupé par une parallèle viennent des exercices 5 et 7 du fascicule ; le champ de manioc est ajouté.

## Points à vérifier

```json
[
  "L’aire du trapèze est-elle au programme de 5ème ?",
  "Le cahier compte-t-il le parallélogramme parmi les trapèzes (définition « au moins deux côtés parallèles ») ? Le texte ne tranche pas.",
  "Un schéma à dessiner (les trois sortes de trapèzes)."
]
```
