# Géométrie dans l’espace (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 18 « Géométrie dans l’espace » (`chapitre_id` 866, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Pavé droit, cube, cylindre et sphère

## Objectifs

- Décrire un pavé droit et un cube : faces, arêtes, sommets
- Reconnaître des droites et des faces parallèles ou perpendiculaires dans un pavé droit
- Dessiner un patron de pavé droit
- Calculer l’aire et le volume d’un pavé droit et d’un cylindre
- Connaître la sphère et la boule

## Introduction

Une brique, une boîte de sucre, un puits, un ballon : ce sont des objets de l’**espace**, avec une longueur, une largeur et une hauteur. Pour les fabriquer ou savoir ce qu’ils contiennent, on calcule leurs **aires** et leurs **volumes**.

## Corps

## 1. Le pavé droit et le cube

Un **pavé droit** (ou parallélépipède rectangle) a :
- **6 faces** rectangulaires, égales deux à deux (les faces opposées sont **parallèles**) ;
- **12 arêtes** ;
- **8 sommets**.

Un **cube** est un pavé droit dont les six faces sont des **carrés** ; ses 12 arêtes ont la même longueur.

Dans le pavé ABCDEFGH : les arêtes [AE], [BF], [CG], [DH] sont **parallèles** ; l’arête [AE] est **perpendiculaire** aux arêtes [AB] et [AD] ; deux faces qui ont une arête commune, comme ABCD et ABFE, sont **perpendiculaires**.

## 2. Le patron d’un pavé droit

Un **patron** est une figure plane qui, une fois découpée et pliée, permet de fabriquer le solide. Le patron d’un pavé droit est formé de **6 rectangles**.

*[Schéma : un pavé droit ABCDEFGH dessiné en perspective cavalière (arêtes cachées en pointillés), de dimensions 10 cm, 7 cm et 5 cm, et à côté un de ses patrons en croix formé de six rectangles]*

## 3. Aires et volume du pavé droit

Pour un pavé droit de longueur L, de largeur l et de hauteur h :
- **aire latérale** (les 4 faces du tour) : 2 × (L + l) × h ;
- **aire totale** : l’aire latérale **plus les deux bases** : 2 × (L × l) + 2 × (L + l) × h ;
- **volume** : **V = L × l × h** (aire de la base × hauteur). Pour un cube d’arête c : V = c × c × c.

> Pavé de 10 cm, 7 cm et 5 cm : V = 10 × 7 × 5 = **350 cm³**.

Unités de volume : 1 m³ = 1 000 dm³ ; 1 dm³ = 1 000 cm³ ; **1 dm³ = 1 litre**.

## 4. Le cylindre

Un **cylindre droit** a deux **bases** qui sont des disques de même rayon r, et une **surface latérale** courbe ; sa **hauteur** h est la distance entre les deux bases. Son patron est formé d’un rectangle et de deux disques.
- **Aire latérale** : périmètre de la base × hauteur = 2 × π × r × h.
- **Volume** : aire de la base × hauteur = **π × r × r × h**.

> Un pot de lait de rayon 4 cm et de hauteur 10 cm : V = 3,14 × 4 × 4 × 10 = **502,4 cm³**, soit environ 0,5 litre.

## 5. La sphère et la boule

- La **sphère** de centre O et de rayon R est la **surface** formée des points situés à la distance R de O. Un ballon est une sphère.
- La **boule** est le **solide** limité par la sphère (la sphère et tout son intérieur).
- Aire de la sphère : **4 × π × R × R**. Volume de la boule : **4/3 × π × R × R × R**.

## À retenir

```json
[
  {"notion": "Pavé droit", "essentiel": "6 faces rectangulaires, 12 arêtes, 8 sommets ; le cube a 6 faces carrées"},
  {"notion": "Patron", "essentiel": "Figure plane qu’on plie pour fabriquer le solide ; 6 rectangles pour un pavé droit"},
  {"notion": "Volume du pavé", "essentiel": "V = L × l × h ; cube : c × c × c ; 1 dm³ = 1 litre"},
  {"notion": "Cylindre", "essentiel": "Aire latérale 2 × π × r × h ; volume π × r × r × h"},
  {"notion": "Sphère et boule", "essentiel": "La sphère est une surface, la boule un solide ; aire 4πR², volume 4/3 πR³"}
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
      {"q": "Un cube a :", "choix": ["6 faces carrées", "8 faces carrées", "6 faces rectangulaires quelconques"]},
      {"q": "Le volume d’un pavé droit de dimensions L, l, h est :", "choix": ["L + l + h", "L × l × h", "2 × (L + l) × h"]},
      {"q": "1 dm³ =", "choix": ["1 litre", "10 litres", "1 000 litres"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. 6 faces carrées. 2. L × l × h. 3. 1 litre.",
    "indice": "Relis les parties 1 et 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABCDEFGH est un pavé droit avec AB = 10 cm, BC = 7 cm et BF = 5 cm. Calcule l’aire de la face ABCD, l’aire de la face BFGC et le volume du pavé.",
    "donnees": null,
    "reponse": {"aire de ABCD en cm²": 70, "aire de BFGC en cm²": 35, "volume en cm³": 350},
    "corrige": "ABCD : 10 × 7 = 70 cm². BFGC : 7 × 5 = 35 cm². Volume : 10 × 7 × 5 = 350 cm³.",
    "indice": "Repère les deux dimensions de chaque face."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une boîte en forme de pavé droit mesure 20 cm de long, 15 cm de large et 8 cm de haut. Quelle surface de papier faut-il pour recouvrir entièrement la boîte ?",
    "donnees": null,
    "reponse": {"surface de papier en cm²": 1160},
    "corrige": "Il faut l’aire totale : 2 × (20 × 15) + 2 × (20 × 8) + 2 × (15 × 8) = 600 + 320 + 240 = 1 160 cm².",
    "indice": "La boîte a six faces, égales deux à deux."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un pot de lait est un cylindre de rayon 4 cm et de hauteur 10 cm. Prends π ≈ 3,14. Calcule le périmètre du couvercle, son aire, puis le volume du pot.",
    "donnees": null,
    "reponse": {"périmètre en cm": 25.12, "aire du couvercle en cm²": 50.24, "volume en cm³": 502.4},
    "corrige": "Périmètre : 2 × 3,14 × 4 = 25,12 cm. Aire : 3,14 × 4 × 4 = 50,24 cm². Volume : 50,24 × 10 = 502,4 cm³.",
    "indice": "Volume du cylindre = aire de la base × hauteur."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un puits cylindrique a 2 m de diamètre et 12 m de profondeur. On construit le long de la paroi un mur de béton de 25 cm d’épaisseur. Prends π ≈ 3,14. Calcule le volume du puits avant, puis après la construction du mur.",
    "donnees": null,
    "reponse": {"volume avant en m³": 37.68, "volume après en m³": 21.195},
    "corrige": "Avant : r = 1 m ; V = 3,14 × 1 × 1 × 12 = 37,68 m³. Après : le mur réduit le rayon de 0,25 m ; r = 0,75 m ; V = 3,14 × 0,75 × 0,75 × 12 = 3,14 × 0,5625 × 12 = 21,195 m³.",
    "indice": "Le mur est à l’intérieur : il diminue le rayon du puits."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 72 et 73) ; Nomad Education, 6e Sénégal, « Géométrie dans l’espace ».
- Rédaction originale, aucun passage recopié. Le pavé ABCDEFGH, la boîte à recouvrir, le pot de lait et le puits viennent des exercices 3, 4 et 5 du fascicule (et de l’exercice 14 du chapitre « Aires »).
- Erreurs de Nomad corrigées : l’aire totale est égale à l’aire latérale **plus deux** bases (Nomad écrit « + aire de base ») ; le volume de la boule est 4/3 πR³ (le texte de Nomad affiche « 4/3 πR² »).
- Repère de schéma : pavé droit en perspective et son patron.

## Points à vérifier

```json
[
  "Le cylindre (aire latérale et volume) est-il au programme de 6ème ?",
  "Faut-il garder les formules de l’aire de la sphère et du volume de la boule en 6ème ?"
]
```
