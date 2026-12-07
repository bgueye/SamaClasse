# Géométrie dans l’espace (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 14 « Géométrie dans l’espace » (`chapitre_id` 14, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La pyramide et le cône de révolution

## Objectifs

- Décrire une pyramide et un cône de révolution (sommet, base, hauteur, faces)
- Dessiner un patron de pyramide
- Calculer l’aire latérale d’une pyramide régulière et d’un cône
- Calculer le volume d’une pyramide et d’un cône

## Introduction

Les pyramides d’Égypte, le toit pointu d’une case ou un cornet de glace ont une forme commune : ils se terminent par une **pointe**, le **sommet**, au-dessus d’une **base**. Ce sont des **pyramides** (base polygonale) et des **cônes** (base circulaire).

## Corps

## 1. La pyramide

Une **pyramide** est un solide formé :

- d’une **base** : un polygone (triangle, carré, rectangle…) ;
- de **faces latérales** : des **triangles** qui ont un sommet commun, le **sommet** S de la pyramide ;
- d’**arêtes latérales** : les segments qui joignent S aux sommets de la base.

La **hauteur** est le segment [SH] perpendiculaire à la base, H étant sur la base.

> Une **pyramide régulière** a pour base un **polygone régulier** (triangle équilatéral, carré…) et sa hauteur passe par le **centre** de la base. Ses faces latérales sont des triangles **isocèles superposables**.

Un **tétraèdre** est une pyramide à base triangulaire (4 faces triangulaires).

*Exemple :* une pyramide à base carrée a 5 faces (1 carré et 4 triangles), 5 sommets et 8 arêtes.

## 2. Le patron d’une pyramide

Le **patron** est la figure plane qu’on découpe et qu’on plie pour fabriquer le solide. Pour une pyramide régulière à base carrée : un carré et quatre triangles isocèles identiques posés sur ses côtés.

*[Schéma : patron d’une pyramide régulière à base carrée]*

## 3. Le cône de révolution

Un **cône de révolution** est obtenu en faisant tourner un **triangle rectangle** autour d’un des côtés de l’angle droit.

- Sa **base** est un **disque** de rayon r ;
- son **sommet** S est relié à tous les points du cercle de base par des **génératrices** de même longueur g ;
- sa **hauteur** h joint S au centre O de la base.

Le triangle SOA (A sur le cercle de base) est rectangle en O : **g² = h² + r²**.

## 4. Aires latérales

- **Pyramide régulière** : aire latérale = somme des aires des faces latérales, soit **(périmètre de la base × apothème) ÷ 2**, l’**apothème** étant la hauteur d’une face latérale issue du sommet.
- **Cône de révolution** : aire latérale = **π × r × g**.

*Exemple :* pyramide régulière à base carrée de côté 6 cm, apothème 5 cm : aire latérale = (24 × 5) ÷ 2 = 60 cm².

## 5. Volumes

> **Volume d’une pyramide** = (aire de la base × hauteur) ÷ 3
>
> **Volume d’un cône** = (π × r² × h) ÷ 3

Le volume d’une pyramide est le **tiers** de celui du prisme de même base et de même hauteur ; de même, le cône est le tiers du cylindre.

*Exemple 1 :* pyramide à base carrée de côté 6 cm et de hauteur 4 cm : V = (36 × 4) ÷ 3 = **48 cm³**.

*Exemple 2 :* cône de rayon 3 cm et de hauteur 10 cm : V = (π × 9 × 10) ÷ 3 = 30π ≈ **94,2 cm³**.

## À retenir

```json
[
  {"notion": "Pyramide", "essentiel": "Base polygonale, faces latérales triangulaires, sommet, hauteur perpendiculaire à la base"},
  {"notion": "Pyramide régulière", "essentiel": "Base polygone régulier, faces latérales isocèles superposables"},
  {"notion": "Cône de révolution", "essentiel": "Base disque ; génératrice g, hauteur h, rayon r avec g² = h² + r²"},
  {"notion": "Aires latérales", "essentiel": "Pyramide régulière : périmètre de base × apothème ÷ 2 ; cône : π × r × g"},
  {"notion": "Volumes", "essentiel": "Pyramide : aire de base × hauteur ÷ 3 ; cône : π × r² × h ÷ 3"}
]
```

## Exercices

```json
[
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Une pyramide a pour base un carré. Donne son nombre de faces, de sommets et d’arêtes.",
    "donnees": null,
    "reponse": {"faces": 5, "sommets": 5, "aretes": 8},
    "corrige": "Faces : la base carrée et 4 triangles, soit 5. Sommets : les 4 sommets du carré et le sommet de la pyramide, soit 5. Arêtes : 4 côtés de la base et 4 arêtes latérales, soit 8.",
    "indice": "Compte séparément ce qui appartient à la base et ce qui part du sommet."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une pyramide a pour base un rectangle de 8 cm sur 6 cm et une hauteur de 10 cm. Calcule l’aire de la base (cm²), puis le volume (cm³).",
    "donnees": null,
    "reponse": {"aire_base": 48, "volume": 160},
    "corrige": "Aire de la base : 8 × 6 = 48 cm². Volume : (48 × 10) ÷ 3 = 160 cm³.",
    "indice": "Volume = aire de la base × hauteur ÷ 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un cône de révolution a un rayon de base de 6 cm et une hauteur de 8 cm. Calcule la longueur de sa génératrice (cm). Puis calcule son volume en prenant π = 3 (cm³).",
    "donnees": null,
    "reponse": {"generatrice": 10, "volume": 288},
    "corrige": "g² = h² + r² = 64 + 36 = 100, donc g = 10 cm. V = (π × r² × h) ÷ 3 = (3 × 36 × 8) ÷ 3 = 288 cm³ (avec π = 3).",
    "indice": "La hauteur, le rayon et la génératrice forment un triangle rectangle."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les faces latérales d’une pyramide régulière sont des triangles :", "choix": ["rectangles", "isocèles superposables", "quelconques"]},
      {"q": "Le volume d’un cône est égal à celui du cylindre de même base et de même hauteur :", "choix": ["divisé par 3", "divisé par 2", "multiplié par 3"]},
      {"q": "Un tétraèdre a :", "choix": ["4 faces", "5 faces", "6 faces"]}
    ]},
    "reponse": [1, 0, 0],
    "corrige": "1. Isocèles superposables. 2. Divisé par 3. 3. 4 faces triangulaires.",
    "indice": "Relis les parties 1 et 5."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un artisan fabrique un toit de case en forme de cône de révolution : rayon de base 3 m, génératrice 5 m. Calcule la hauteur du toit, puis la surface de paille nécessaire pour le couvrir (aire latérale, avec π ≈ 3,14).",
    "donnees": null,
    "reponse": null,
    "corrige": "Hauteur : g² = h² + r², donc h² = 25 − 9 = 16 et h = 4 m. Aire latérale : π × r × g ≈ 3,14 × 3 × 5 = 47,1 m². Il faut environ 47,1 m² de paille.",
    "indice": "Pythagore pour la hauteur, puis aire latérale = π × r × g."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 61) ; Sunudaara, « Les pyramides, 4e » (partiel) ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le cône de révolution est-il au programme de 4ème, ou seulement la pyramide ?",
  "L’aire latérale (apothème) est-elle exigée en 4ème ?",
  "Un schéma à dessiner (patron de pyramide, cône avec h, r, g)."
]
```
