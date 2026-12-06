# Essai : Théorème de Thalès (3ème, mathématiques)

Brouillon de l’essai du 07/12/2026 : leçon rédigée **à partir des sources en
ligne, sans cahier** (changement de méthode à l’essai, voir D3). Rien en base.

- Chapitre : 3ème, mathématiques, n° 7 « Théorème de Thalès » (`chapitre_id` 322, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le théorème de Thalès et sa réciproque

## Objectifs

- Reconnaître deux triangles en position de Thalès
- Écrire l’égalité des rapports de Thalès et calculer une longueur
- Utiliser la réciproque pour démontrer que deux droites sont parallèles
- Utiliser la contraposée pour démontrer que deux droites ne sont pas parallèles
- Partager un segment dans un rapport donné

## Introduction

On raconte que Thalès de Milet, savant grec du VIᵉ siècle avant J.-C., a mesuré la hauteur d’une pyramide d’Égypte grâce à son ombre, sans y monter. Son idée : quand des droites sont parallèles, les longueurs qu’elles découpent sont **proportionnelles**. Ce résultat, le **théorème de Thalès**, permet de calculer des longueurs impossibles à mesurer directement. Sa **réciproque** permet de démontrer que deux droites sont parallèles.

## Corps

## 1. Triangles en position de Thalès

Soit un triangle ABC, un point M de la droite (AB) et un point N de la droite (AC), avec **(MN) parallèle à (BC)**. On dit que les triangles AMN et ABC sont **en position de Thalès**.

Deux cas de figure :

- **M et N sont sur les côtés** [AB] et [AC] : le petit triangle AMN est « dans » le grand triangle ABC ;
- **M et N sont sur les prolongements**, de l’autre côté de A : les deux triangles sont « tête-bêche », opposés par le sommet A (on parle de figure « papillon »).

*[Schéma : les deux configurations de Thalès, triangle emboîté et figure papillon]*

## 2. Le théorème de Thalès

> **Théorème.** Soit ABC un triangle, M un point de (AB) et N un point de (AC). Si les droites (MN) et (BC) sont parallèles, alors :
>
> **AM/AB = AN/AC = MN/BC**

Les longueurs du petit triangle AMN sont proportionnelles à celles du grand triangle ABC.

**Méthode pour écrire les rapports sans se tromper :** on écrit en haut les côtés du triangle AMN et en bas les côtés correspondants du triangle ABC, dans le même ordre (le sommet commun A d’abord).

*Exemple :* dans un triangle ABC, AB = 8 cm, AC = 6 cm et BC = 10 cm. M est sur [AB] avec AM = 2 cm, N est sur [AC] et (MN) // (BC). Calculons AN et MN.

Les droites (MN) et (BC) sont parallèles, M ∈ (AB) et N ∈ (AC). D’après le théorème de Thalès :

AM/AB = AN/AC = MN/BC, soit 2/8 = AN/6 = MN/10.

- AN = 6 × 2/8 = 1,5 cm ;
- MN = 10 × 2/8 = 2,5 cm.

## 3. Agrandissement et réduction

Si deux triangles sont en position de Thalès, l’un est une **réduction** (ou un **agrandissement**) de l’autre. Le rapport k = AM/AB s’appelle le **coefficient** de réduction (si k < 1) ou d’agrandissement (si k > 1).

- Les **longueurs** sont multipliées par k ;
- les **aires** sont multipliées par **k²**.

*Exemple :* dans l’exemple précédent, k = 2/8 = 1/4. L’aire du triangle AMN est (1/4)² = 1/16 de l’aire du triangle ABC.

## 4. La réciproque du théorème de Thalès

> **Réciproque.** Soit ABC un triangle, M un point de (AB) et N un point de (AC). Si **AM/AB = AN/AC** et si les points A, M, B sont **dans le même ordre** que les points A, N, C, alors les droites (MN) et (BC) sont parallèles.

La condition sur l’ordre des points est indispensable : il faut que M et N soient tous les deux sur les côtés, ou tous les deux sur les prolongements du même côté par rapport à A.

*Exemple :* A, M, B sont alignés dans cet ordre, ainsi que A, N, C. AM = 3 cm, AB = 7,5 cm, AN = 4 cm, AC = 10 cm.

AM/AB = 3/7,5 = 0,4 et AN/AC = 4/10 = 0,4. Les rapports sont égaux et les points sont dans le même ordre, donc d’après la réciproque du théorème de Thalès, (MN) // (BC).

## 5. Démontrer que deux droites ne sont pas parallèles

Si AM/AB et AN/AC **ne sont pas égaux**, alors les droites (MN) et (BC) **ne sont pas parallèles** : sinon, le théorème de Thalès donnerait des rapports égaux.

*Exemple :* AM = 2 cm, AB = 5 cm, AN = 3 cm, AC = 8 cm. AM/AB = 0,4 et AN/AC = 0,375. Les rapports sont différents, donc (MN) et (BC) ne sont pas parallèles.

> **NB :** pour comparer deux fractions, on peut calculer leurs valeurs décimales ou utiliser les produits en croix : AM × AC et AN × AB.

## 6. Partager un segment dans un rapport donné

Le théorème de Thalès permet de placer, **à la règle et au compas** (ou à l’équerre), le point M de [AB] tel que AM = 2/5 AB, même si la longueur AB ne se divise pas facilement.

1. Trace une demi-droite [Ax) qui ne porte pas [AB].
2. Avec le compas, reporte sur [Ax) cinq longueurs égales à partir de A : on obtient les points A₁, A₂, A₃, A₄, A₅.
3. Trace la droite (A₅B).
4. Trace la parallèle à (A₅B) passant par A₂ : elle coupe [AB] en M.

D’après le théorème de Thalès, AM/AB = AA₂/AA₅ = 2/5.

*[Schéma : partage du segment [AB] en cinq parts égales sur une demi-droite auxiliaire]*

## À retenir

```json
[
  {"notion": "Position de Thalès", "essentiel": "M ∈ (AB), N ∈ (AC) et (MN) // (BC) : les triangles AMN et ABC sont en position de Thalès (emboîtés ou en papillon)"},
  {"notion": "Théorème de Thalès", "essentiel": "Si (MN) // (BC), alors AM/AB = AN/AC = MN/BC"},
  {"notion": "Agrandissement et réduction", "essentiel": "Coefficient k = AM/AB : les longueurs sont multipliées par k, les aires par k²"},
  {"notion": "Réciproque", "essentiel": "Si AM/AB = AN/AC et si A, M, B sont dans le même ordre que A, N, C, alors (MN) // (BC)"},
  {"notion": "Droites non parallèles", "essentiel": "Si AM/AB ≠ AN/AC, alors (MN) et (BC) ne sont pas parallèles"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ? Dans chaque phrase, M est sur (AB) et N sur (AC).",
    "donnees": {"affirmations": [
      "Si (MN) // (BC), alors AM/AB = AN/AC.",
      "Si (MN) // (BC), alors AM/MB = MN/BC.",
      "Si AM/AB = AN/AC, alors (MN) // (BC), quel que soit l’ordre des points.",
      "Si un triangle est une réduction de coefficient 1/3 d’un autre, son aire est 1/9 de l’aire de l’autre.",
      "Si AM/AB ≠ AN/AC, alors (MN) et (BC) ne sont pas parallèles."
    ]},
    "reponse": [true, false, false, true, true],
    "corrige": "1. Vrai : c’est le théorème de Thalès. 2. Faux : le rapport qui va avec MN/BC est AM/AB, pas AM/MB. 3. Faux : il faut aussi que les points soient dans le même ordre. 4. Vrai : les aires sont multipliées par k² = (1/3)² = 1/9. 5. Vrai : sinon le théorème de Thalès donnerait des rapports égaux.",
    "indice": "Relis « Théorème de Thalès » et « Réciproque » dans À retenir : quelle condition la réciproque ajoute-t-elle ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un triangle ABC, AB = 9 cm, AC = 12 cm et BC = 15 cm. M est le point de [AB] tel que AM = 3 cm, N est un point de [AC] et (MN) // (BC). Calcule AN et MN (en cm).",
    "donnees": null,
    "reponse": {"AN_cm": 4, "MN_cm": 5},
    "corrige": "(MN) // (BC), M ∈ (AB), N ∈ (AC). D’après le théorème de Thalès : AM/AB = AN/AC = MN/BC, soit 3/9 = AN/12 = MN/15. AN = 12 × 3/9 = 4 cm ; MN = 15 × 3/9 = 5 cm.",
    "indice": "Écris les trois rapports avec le petit triangle AMN en haut et le grand triangle ABC en bas, puis utilise le rapport que tu connais entièrement : AM/AB."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Les points A, M, B sont alignés dans cet ordre, ainsi que A, N, C. Les droites (MN) et (BC) sont-elles parallèles ?",
    "donnees": {"questions": [
      {"q": "AM = 2 ; AB = 6 ; AN = 3 ; AC = 9", "choix": ["Oui, elles sont parallèles", "Non, elles ne sont pas parallèles"]},
      {"q": "AM = 4 ; AB = 10 ; AN = 5 ; AC = 12", "choix": ["Oui, elles sont parallèles", "Non, elles ne sont pas parallèles"]},
      {"q": "AM = 1,5 ; AB = 4,5 ; AN = 2,4 ; AC = 7,2", "choix": ["Oui, elles sont parallèles", "Non, elles ne sont pas parallèles"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. 2/6 = 1/3 et 3/9 = 1/3 : rapports égaux, points dans le même ordre, donc parallèles (réciproque). 2. 4/10 = 0,4 et 5/12 ≈ 0,417 : rapports différents, donc pas parallèles. 3. 1,5/4,5 = 1/3 et 2,4/7,2 = 1/3 : parallèles.",
    "indice": "Calcule AM/AB et AN/AC pour chaque ligne. Rapports égaux et points dans le même ordre : réciproque. Rapports différents : pas parallèles."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le triangle AMN est une réduction du triangle ABC de coefficient 2/5. L’aire du triangle ABC est 50 cm². Calcule l’aire du triangle AMN (en cm²).",
    "donnees": null,
    "reponse": {"aire_AMN_cm2": 8},
    "corrige": "Les aires sont multipliées par k² = (2/5)² = 4/25. Aire de AMN = 50 × 4/25 = 8 cm².",
    "indice": "Les longueurs sont multipliées par k, mais les aires par k²."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pour mesurer la hauteur d’un arbre, Moussa plante verticalement un bâton de 1,5 m. À la même heure, l’ombre du bâton mesure 2 m et l’ombre de l’arbre 12 m. Les rayons du soleil sont parallèles. Quelle est la hauteur de l’arbre ? Justifie avec le théorème de Thalès.",
    "donnees": null,
    "reponse": null,
    "corrige": "Les rayons du soleil qui passent par le haut du bâton et par le haut de l’arbre sont parallèles ; le bâton et l’arbre sont verticaux, donc parallèles entre eux. On obtient deux triangles en position de Thalès (une réduction l’un de l’autre) : hauteur de l’arbre / hauteur du bâton = ombre de l’arbre / ombre du bâton, soit h/1,5 = 12/2 = 6. Donc h = 1,5 × 6 = 9 m.",
    "indice": "Dessine les deux triangles formés par l’objet vertical, son ombre et le rayon de soleil. Ils ont les mêmes angles : leurs côtés sont proportionnels."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (sommaire, p. 31) ;
  [Sunudaara, Théorème de Thalès 3e](https://www.sunudaara.com/mathematiques/th%C3%A9or%C3%A8me-de-thal%C3%A8s-3e) (plan : énoncé,
  application aux triangles, agrandissement et réduction, réciproque, construction).
- Rédaction originale : aucun passage recopié. Les démonstrations
  de Sunudaara, qui contiennent des étapes non justifiées, ne sont pas reprises.
- Ajouts : contraposée (partie 5), construction détaillée (partie 6),
  exercice de l’ombre (classique).

## Points à vérifier

```json
[
  "Le programme sénégalais de 3ème demande-t-il la contraposée (partie 5) ?",
  "Notation attendue au BFEM : « position de Thalès » et figure « papillon », à confirmer avec un cahier ou un enseignant.",
  "Deux schémas à dessiner (configurations, partage d’un segment)."
]
```
