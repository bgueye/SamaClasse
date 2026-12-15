# Géométrie dans l’espace (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 15 « Géométrie dans l’espace » (`chapitre_id` 640, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le prisme droit : patron, aire et volume

## Objectifs

- Reconnaître et représenter un prisme droit, un pavé droit et un cube
- Nommer les faces, les arêtes et les sommets d’un solide
- Reconnaître des positions de droites et de plans dans un prisme
- Dessiner un patron de prisme droit
- Calculer l’aire latérale, l’aire totale et le volume d’un prisme droit

## Introduction

Une boîte d’allumettes, un morceau de sucre, une tente de camping ou un container : ces objets ont la forme d’un **prisme droit**. Savoir calculer leur volume permet, par exemple, de savoir combien de cartons on peut charger dans un container.

## Corps

## 1. Le prisme droit

> Un **prisme droit** est un solide qui a :
> - deux **bases** parallèles et superposables, qui sont des polygones (triangles, rectangles, trapèzes…) ;
> - des **faces latérales** qui sont des **rectangles**.

La **hauteur** du prisme est la longueur d’une **arête latérale** (distance entre les deux bases).

- Un **pavé droit** (ou parallélépipède rectangle) est un prisme droit dont les bases sont des rectangles : il a 6 faces, 12 arêtes et 8 sommets.
- Un **cube** est un pavé droit dont les 6 faces sont des carrés.

## 2. Représentation en perspective cavalière

On dessine les faces de devant en vraie grandeur, les arêtes parallèles restent parallèles, et les **arêtes cachées** sont tracées en **pointillés**.

*Exemple :* le prisme NEKHAL a pour bases les triangles NEK et HAL, et pour faces latérales trois rectangles.

## 3. Droites et plans dans un prisme

Dans le pavé droit ABCDEFGH :

- les arêtes (AB) et (EF) sont **parallèles** ;
- les arêtes (AB) et (AE) sont **perpendiculaires** ;
- les droites (AB) et (CG) ne sont **ni parallèles ni sécantes** : elles ne sont pas dans un même plan ;
- l’arête (AE) est **perpendiculaire** au plan de la base (ABC) ;
- les plans des deux bases sont **parallèles** ; une face latérale est **perpendiculaire** aux bases.

## 4. Le patron

Un **patron** est une figure plane qui, une fois découpée et pliée, permet de fabriquer le solide sans recouvrement.

Le patron d’un prisme droit est formé des **deux bases** et d’un **grand rectangle** fait des faces latérales mises bout à bout. Ce grand rectangle a pour longueur le **périmètre de la base** et pour largeur la **hauteur** du prisme.

*[Schéma : un prisme droit à base triangulaire (triangle rectangle de côtés 3 cm et 4 cm, hypoténuse 5 cm, hauteur 6 cm) en perspective cavalière, avec les arêtes cachées en pointillés, et à côté son patron : un rectangle de 12 cm sur 6 cm formé de trois faces et les deux triangles accolés]*

## 5. Aires et volume

- **Aire latérale** = périmètre de la base × hauteur.
- **Aire totale** = aire latérale + 2 × aire d’une base.
- **Volume** = aire de la base × hauteur.

*Exemple :* prisme droit à base triangle rectangle de côtés 3 cm et 4 cm (hypoténuse 5 cm), de hauteur 6 cm.
- Aire de la base : 3 × 4 ÷ 2 = 6 cm².
- Aire latérale : (3 + 4 + 5) × 6 = 72 cm².
- Aire totale : 72 + 2 × 6 = 84 cm².
- Volume : 6 × 6 = **36 cm³**.

*Pour un pavé droit* de longueur L, de largeur ℓ et de hauteur h : V = L × ℓ × h.

## À retenir

```json
[
  {"notion": "Prisme droit", "essentiel": "Deux bases polygonales parallèles et superposables, des faces latérales rectangulaires"},
  {"notion": "Pavé droit, cube", "essentiel": "Pavé droit : bases rectangulaires, 6 faces, 12 arêtes, 8 sommets ; cube : 6 faces carrées"},
  {"notion": "Patron", "essentiel": "Les deux bases et un rectangle de longueur le périmètre de la base et de largeur la hauteur"},
  {"notion": "Aire latérale", "essentiel": "Périmètre de la base × hauteur"},
  {"notion": "Volume", "essentiel": "Aire de la base × hauteur"}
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
      "Les faces latérales d’un prisme droit sont des rectangles.",
      "Les bases d’un prisme droit sont toujours des triangles.",
      "Un cube est un prisme droit.",
      "Un pavé droit a 6 faces, 12 arêtes et 8 sommets."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : les bases peuvent être des triangles, des rectangles, des trapèzes… 3. Vrai : c’est un prisme droit à bases carrées. 4. Vrai.",
    "indice": "Pense à une boîte de sucre : compte ses faces, ses arêtes et ses sommets."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "L’aire d’une base d’un prisme droit est 15 cm² et sa hauteur est 10 cm. 1. Calcule son volume (en cm³). 2. Son aire totale est 75 cm² : calcule son aire latérale (en cm²).",
    "donnees": null,
    "reponse": {"volume": 150, "aire latérale": 45},
    "corrige": "1. V = 15 × 10 = 150 cm³. 2. Aire latérale = aire totale − 2 × aire de base = 75 − 30 = 45 cm².",
    "indice": "L’aire totale comprend l’aire latérale et les deux bases."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABCDEFGH est un pavé droit avec AB = 6 cm, BC = 4 cm et CG = 7 cm. Calcule son volume (en cm³), son aire latérale et son aire totale (en cm²).",
    "donnees": null,
    "reponse": {"volume": 168, "aire latérale": 140, "aire totale": 188},
    "corrige": "Volume : 6 × 4 × 7 = 168 cm³. Périmètre de la base ABCD : 2 × (6 + 4) = 20 cm ; aire latérale : 20 × 7 = 140 cm². Aire d’une base : 6 × 4 = 24 cm² ; aire totale : 140 + 2 × 24 = 188 cm².",
    "indice": "La hauteur du pavé est l’arête [CG]."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un prisme droit a pour base un triangle rectangle dont les côtés de l’angle droit mesurent 3 cm et 4 cm (l’hypoténuse mesure 5 cm). Sa hauteur est 10 cm. Calcule l’aire de la base (en cm²), l’aire latérale (en cm²) et le volume (en cm³).",
    "donnees": null,
    "reponse": {"aire de la base": 6, "aire latérale": 120, "volume": 60},
    "corrige": "Aire de la base : 3 × 4 ÷ 2 = 6 cm². Aire latérale : (3 + 4 + 5) × 10 = 120 cm². Volume : 6 × 10 = 60 cm³.",
    "indice": "L’aire d’un triangle rectangle est le produit des côtés de l’angle droit divisé par 2."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un container a la forme d’un pavé droit de 4 m de long, 3 m de large et 2,5 m de haut. On veut y charger des cartons cubiques de 0,5 m de côté. Calcule le volume du container (en m³), le volume d’un carton (en m³) et le nombre de cartons que l’on peut charger.",
    "donnees": null,
    "reponse": {"volume du container": 30, "volume d’un carton": 0.125, "nombre de cartons": 240},
    "corrige": "Volume du container : 4 × 3 × 2,5 = 30 m³. Volume d’un carton : 0,5 × 0,5 × 0,5 = 0,125 m³. Nombre de cartons : 30 ÷ 0,125 = 240. On le vérifie en rangées : 8 cartons sur la longueur (4 ÷ 0,5), 6 sur la largeur (3 ÷ 0,5) et 5 en hauteur (2,5 ÷ 0,5), soit 8 × 6 × 5 = 240 cartons.",
    "indice": "Compte combien de cartons tiennent sur la longueur, la largeur et la hauteur."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 68 à 73) ; Sunudaara, « Géométrie dans l’espace, 5e ».
- Rédaction originale, aucun passage recopié. Le prisme d’aire de base 15 cm², le pavé 6 × 4 × 7 et le container viennent des exercices 8, 11 et 13 du fascicule. Le fascicule donne seulement l’aire de base du container (12 m²) ; j’ai fixé ses dimensions (4 m × 3 m) pour que les cartons tiennent exactement.
- Erreurs de Sunudaara non reprises : les bases d’un prisme droit y sont dites « polygones réguliers », alors que ce sont des polygones quelconques superposables ; une aire de base y est écrite « 10 cm » au lieu de 10 cm².

## Points à vérifier

```json
[
  "Le programme de 5ème traite-t-il d’autres solides que le prisme droit (cylindre, pyramide) dans ce chapitre ?",
  "Les positions relatives de droites et de plans (droites non coplanaires, droite perpendiculaire à un plan) sont-elles au programme de 5ème ? Le fascicule les demande (exercices 6 et 10).",
  "Un schéma à dessiner (prisme à base triangulaire et son patron)."
]
```
