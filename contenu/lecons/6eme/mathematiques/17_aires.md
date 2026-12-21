# Aires (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 17 « Aires » (`chapitre_id` 865, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les aires des figures usuelles

## Objectifs

- Distinguer surface, aire et périmètre
- Convertir des unités d’aire
- Calculer l’aire d’un carré, d’un rectangle, d’un triangle, d’un trapèze, d’un losange et d’un disque
- Résoudre un problème d’aire

## Introduction

Le grand-père de Moussa veut savoir combien de mètres de grillage entourent son champ : c’est un **périmètre**. Il veut aussi savoir combien de sacs d’engrais il faut pour le couvrir : cela dépend de son **aire**. Il ne faut pas confondre les deux !

## Corps

## 1. Surface et aire

- La **surface** d’une figure est la partie située à l’intérieur de son contour.
- L’**aire** est la **mesure** de cette surface, dans une unité d’aire. On compte combien de carrés-unités elle contient.
- L’unité officielle est le **mètre carré (m²)** : l’aire d’un carré de 1 m de côté.

## 2. Les unités d’aire

| km² | hm² | dam² | m² | dm² | cm² | mm² |
|---|---|---|---|---|---|---|
| | **ha** (hectare) | **a** (are) | | | | |

- On passe d’une unité à l’unité voisine plus petite en **multipliant par 100** : 1 m² = 100 dm² = 10 000 cm².
- Pour les terrains : 1 **are** = 1 dam² = **100 m²** ; 1 **hectare** = 1 hm² = **10 000 m²**.

## 3. Les formules

| Figure | Aire |
|---|---|
| **Carré** de côté c | c × c |
| **Rectangle** de longueur L et de largeur l | L × l |
| **Triangle** de base b et de hauteur h | (b × h) ÷ 2 |
| **Triangle rectangle** de côtés de l’angle droit a et b | (a × b) ÷ 2 |
| **Parallélogramme** de base b et de hauteur h | b × h |
| **Losange** de diagonales D et d | (D × d) ÷ 2 |
| **Trapèze** de bases B et b et de hauteur h | (B + b) × h ÷ 2 |
| **Disque** de rayon r | π × r × r (π ≈ 3,14) |

> Un trapèze de bases 6 cm et 8 cm et de hauteur 4 cm : A = (8 + 6) × 4 ÷ 2 = **28 cm²**.

Attention : les longueurs doivent être dans la **même unité** avant de calculer.

## 4. Aire d’une figure composée

Pour une figure plus compliquée, on la **découpe** en figures simples dont on additionne les aires, ou on calcule l’aire d’une grande figure et on **retire** les morceaux en trop.

> Un carré ABCD de 12 cm de côté ; E, F, G, H sont les milieux des côtés. EFGH est un carré dont l’aire est la **moitié** de celle de ABCD : 144 ÷ 2 = **72 cm²** (on retire 4 triangles rectangles de 6 × 6 ÷ 2 = 18 cm² chacun : 144 − 72 = 72).

## À retenir

```json
[
  {"notion": "Aire et périmètre", "essentiel": "Le périmètre est la longueur du contour ; l’aire mesure la surface intérieure"},
  {"notion": "Unités", "essentiel": "1 m² = 100 dm² ; on multiplie par 100 d’une unité à la suivante ; 1 a = 100 m² ; 1 ha = 10 000 m²"},
  {"notion": "Carré, rectangle", "essentiel": "Carré : c × c ; rectangle : L × l"},
  {"notion": "Triangle, losange, trapèze", "essentiel": "Triangle : b × h ÷ 2 ; losange : D × d ÷ 2 ; trapèze : (B + b) × h ÷ 2"},
  {"notion": "Disque", "essentiel": "π × r × r, avec π ≈ 3,14"}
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
      {"q": "1 m² =", "choix": ["10 dm²", "100 dm²", "1 000 dm²"]},
      {"q": "1 hectare =", "choix": ["100 m²", "1 000 m²", "10 000 m²"]},
      {"q": "L’aire d’un triangle de base b et de hauteur h est :", "choix": ["b × h", "(b × h) ÷ 2", "b + h"]}
    ]},
    "reponse": [1, 2, 1],
    "corrige": "1. 100 dm². 2. 10 000 m². 3. (b × h) ÷ 2.",
    "indice": "Relis les parties 2 et 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule l’aire : a. d’un carré de 4 cm de côté ; b. d’un rectangle de 5,5 cm sur 4 cm ; c. d’un trapèze de bases 8 cm et 6 cm et de hauteur 4 cm ; d. d’un disque de rayon 4 cm (π ≈ 3,14).",
    "donnees": null,
    "reponse": {"carré en cm²": 16, "rectangle en cm²": 22, "trapèze en cm²": 28, "disque en cm²": 50.24},
    "corrige": "a. 4 × 4 = 16 cm². b. 5,5 × 4 = 22 cm². c. (8 + 6) × 4 ÷ 2 = 28 cm². d. 3,14 × 4 × 4 = 50,24 cm².",
    "indice": "Utilise le tableau des formules."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le périmètre d’un jardin carré est 72 m. Calcule la longueur de son côté, puis son aire.",
    "donnees": null,
    "reponse": {"côté en m": 18, "aire en m²": 324},
    "corrige": "Côté : 72 ÷ 4 = 18 m. Aire : 18 × 18 = 324 m².",
    "indice": "Un carré a quatre côtés égaux."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un champ a la forme d’un trapèze rectangle de bases 150 m et 220 m, et de hauteur 80 m. Calcule son aire en m², puis en hectares.",
    "donnees": null,
    "reponse": {"aire en m²": 14800, "aire en ha": 1.48},
    "corrige": "A = (220 + 150) × 80 ÷ 2 = 370 × 80 ÷ 2 = 14 800 m². 1 ha = 10 000 m², donc 14 800 m² = 1,48 ha.",
    "indice": "Aire du trapèze : (B + b) × h ÷ 2."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un terrain rectangulaire a un périmètre de 72 m, et sa longueur dépasse sa largeur de 11 m. Calcule sa largeur, sa longueur et son aire.",
    "donnees": null,
    "reponse": {"largeur en m": 12.5, "longueur en m": 23.5, "aire en m²": 293.75},
    "corrige": "Longueur + largeur = 72 ÷ 2 = 36 m. Si on enlève les 11 m de plus : 36 − 11 = 25 m pour deux largeurs, donc largeur = 12,5 m. Longueur = 12,5 + 11 = 23,5 m. Aire = 23,5 × 12,5 = 293,75 m².",
    "indice": "Le demi-périmètre est la somme de la longueur et de la largeur."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 69 à 71) ; Nomad Education, 6e Sénégal, « Aires ». Sunudaara n’a pas de cours pour ce chapitre.
- Rédaction originale, aucun passage recopié. Le carré, le rectangle, le trapèze, le disque, le champ en trapèze, le carré EFGH, le jardin et le terrain rectangulaire viennent des exercices 1, 2, 6, 7, 9, 10, 11 et 12 du fascicule.
- Nomad donne le tableau des unités et les formules sous forme d’images illisibles : ils ont été rédigés ici sans pouvoir être comparés.
- Le fascicule donne pour le champ « AD = 80 m, DH = 150 m, DC = 220 m » ; on en a tiré un trapèze de bases 150 m et 220 m et de hauteur 80 m.

## Points à vérifier

```json
[
  "Les formules du losange, du parallélogramme et du trapèze sont-elles au programme de 6ème ?",
  "Le tableau des unités d’aire et les unités agraires (are, hectare) sont-ils vus en 6ème ?",
  "Le cahier utilise-t-il l’aire du disque ici ou au chapitre « Le cercle » ?"
]
```
