# Géométrie dans l’espace (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 10 « Géométrie dans l’espace » (`chapitre_id` 325, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Pyramides, cônes et sections planes

## Objectifs

- Décrire une pyramide et un cône de révolution
- Calculer l’aire latérale et le volume d’une pyramide et d’un cône
- Connaître la section d’une pyramide ou d’un cône par un plan parallèle à la base
- Utiliser l’agrandissement et la réduction pour les aires et les volumes

## Introduction

Les pyramides d’Égypte, un cornet de glace, le toit pointu d’une case : ces objets ont la forme d’une **pyramide** ou d’un **cône**. Cette leçon apprend à calculer leurs aires et leurs volumes, et à étudier ce qu’on obtient en les coupant par un plan.

## Corps

## 1. La pyramide

Une **pyramide** est un solide formé :

- d’une **base**, qui est un polygone (triangle, carré, rectangle…) ;
- de **faces latérales** triangulaires qui ont un sommet commun, le **sommet** S de la pyramide.

La **hauteur** est la distance du sommet S au plan de la base : c’est la longueur SH, où H est le **pied de la hauteur** (SH est perpendiculaire à la base).

Une pyramide est **régulière** si sa base est un polygone régulier (triangle équilatéral, carré…) et si le pied de la hauteur est le **centre** de la base. Ses faces latérales sont alors des triangles isocèles superposables. La hauteur d’une face latérale issue de S s’appelle l’**apothème**.

*[Schéma : pyramide régulière à base carrée, sommet S, hauteur [SH], apothème]*

## 2. Le cône de révolution

Un **cône de révolution** est le solide obtenu en faisant tourner un triangle rectangle SOA autour de l’un des côtés de l’angle droit, [SO].

- Sa **base** est un **disque** de centre O et de rayon r = OA ;
- sa **hauteur** est h = SO ;
- une **génératrice** est un segment [SA] qui joint le sommet à un point du cercle de base. Par Pythagore : **SA² = h² + r²**.

*[Schéma : cône de révolution, sommet S, centre O, rayon r, hauteur h, génératrice]*

## 3. Aires et volumes

| Solide | Aire latérale | Volume |
|---|---|---|
| Pyramide | somme des aires des faces latérales | **V = (aire de la base × hauteur) ÷ 3** |
| Cône de révolution | **π × r × génératrice** | **V = (π × r² × h) ÷ 3** |

L’**aire totale** est l’aire latérale plus l’aire de la base.

*Exemple (pyramide) :* base carrée de côté 6 cm, hauteur 4 cm. V = (6 × 6 × 4) ÷ 3 = **48 cm³**.

*Exemple (cône) :* rayon 3 cm, hauteur 4 cm. Génératrice = √(16 + 9) = 5 cm. Aire latérale = π × 3 × 5 = 15π ≈ **47,1 cm²**. Volume = (π × 9 × 4) ÷ 3 = 12π ≈ **37,7 cm³**.

## 4. Section par un plan parallèle à la base

> **Propriété.** La section d’une **pyramide** par un plan parallèle à sa base est un polygone de **même forme** que la base : c’est une **réduction** de la base. La section d’un **cône** par un plan parallèle à sa base est un **disque**.

Le plan coupe la pyramide en deux solides : en haut, une **petite pyramide**, réduction de la grande ; en bas, un **tronc de pyramide**.

## 5. Agrandissement et réduction

Si un solide est une réduction (ou un agrandissement) d’un autre de **coefficient k** :

- les **longueurs** sont multipliées par **k** ;
- les **aires** sont multipliées par **k²** ;
- les **volumes** sont multipliés par **k³**.

*Exemple :* une pyramide de hauteur 12 cm et de volume 400 cm³ est coupée par un plan parallèle à la base, à 3 cm du sommet. La petite pyramide est une réduction de coefficient k = 3/12 = 1/4. Son volume est 400 × (1/4)³ = 400 ÷ 64 = **6,25 cm³**.

## À retenir

```json
[
  {"notion": "Pyramide", "essentiel": "Base polygonale, faces latérales triangulaires ; régulière si base régulière et hauteur au centre"},
  {"notion": "Cône de révolution", "essentiel": "Base en disque de rayon r ; génératrice² = h² + r²"},
  {"notion": "Volumes", "essentiel": "Pyramide : (aire de la base × h) ÷ 3 ; cône : (π r² h) ÷ 3"},
  {"notion": "Aire latérale du cône", "essentiel": "π × r × génératrice"},
  {"notion": "Section parallèle à la base", "essentiel": "Réduction de la base (pyramide) ou disque (cône)"},
  {"notion": "Coefficient k", "essentiel": "Longueurs × k ; aires × k² ; volumes × k³"}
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
      "La section d’un cône par un plan parallèle à sa base est un disque.",
      "Le volume d’une pyramide est égal à l’aire de la base multipliée par la hauteur.",
      "Dans une réduction de coefficient 1/2, les volumes sont divisés par 8.",
      "Les faces latérales d’une pyramide régulière sont des triangles isocèles superposables."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : il faut encore diviser par 3. 3. Vrai : (1/2)³ = 1/8. 4. Vrai.",
    "indice": "Relis « Volumes » et « Coefficient k » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une pyramide a pour base un rectangle de 8 cm sur 5 cm et pour hauteur 9 cm. Calcule son volume (en cm³).",
    "donnees": null,
    "reponse": {"volume_cm3": 120},
    "corrige": "Aire de la base = 8 × 5 = 40 cm². V = (40 × 9) ÷ 3 = 120 cm³.",
    "indice": "Calcule l’aire du rectangle, multiplie par la hauteur, puis divise par 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un cône de révolution a pour rayon 6 cm et pour hauteur 8 cm. Calcule sa génératrice (cm), puis son volume en fonction de π : donne le nombre qui multiplie π.",
    "donnees": null,
    "reponse": {"generatrice_cm": 10, "volume_fois_pi": 96},
    "corrige": "Génératrice = √(8² + 6²) = √100 = 10 cm. V = (π × 6² × 8) ÷ 3 = (π × 288) ÷ 3 = 96π cm³.",
    "indice": "La génératrice se calcule avec Pythagore ; pour le volume, applique (π r² h) ÷ 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un cône a un volume de 540 cm³. On le coupe par un plan parallèle à la base, au tiers de sa hauteur à partir du sommet. Calcule le volume du petit cône obtenu (en cm³).",
    "donnees": null,
    "reponse": {"volume_cm3": 20},
    "corrige": "Le petit cône est une réduction de coefficient 1/3. Son volume est 540 × (1/3)³ = 540 ÷ 27 = 20 cm³.",
    "indice": "Les volumes sont multipliés par k³, avec k = 1/3."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un marchand vend de l’arachide grillée dans des cornets coniques. Un grand cornet a une hauteur double de celle du petit, avec la même forme. Le grand coûte 200 F et le petit 50 F. Lequel est le plus avantageux ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le grand cornet est un agrandissement de coefficient 2 du petit : son volume est multiplié par 2³ = 8. Il contient 8 fois plus d’arachide pour seulement 4 fois le prix (200 = 4 × 50). Le grand cornet est le plus avantageux.",
    "indice": "Si les longueurs sont multipliées par 2, par combien le volume est-il multiplié ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (activités géométriques ; pas de titre « Géométrie dans l’espace » repéré dans le fascicule, à vérifier) ;
  [Sunudaara, Géométrie dans l’espace 3e](https://www.sunudaara.com/mathematiques/g%C3%A9om%C3%A9trie-dans-lespace-3e).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Contenu exact du chapitre au programme sénégalais de 3ème (pyramide et cône, sections, agrandissement) : à confirmer avec un cahier ou un enseignant.",
  "Le patron du cône (angle du secteur) est-il demandé ?",
  "Deux schémas à dessiner (pyramide régulière, cône de révolution)."
]
```
