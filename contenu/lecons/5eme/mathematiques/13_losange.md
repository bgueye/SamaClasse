# Losange (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 13 « Losange » (`chapitre_id` 638, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le losange, un parallélogramme particulier

## Objectifs

- Connaître la définition et les propriétés du losange
- Démontrer qu’un quadrilatère est un losange
- Construire un losange à partir de ses côtés ou de ses diagonales
- Calculer le périmètre et l’aire d’un losange

## Introduction

Les motifs de nombreux tissus et paniers tressés sont faits de **losanges**. Comme le rectangle, le losange est un parallélogramme particulier ; mais sa particularité porte sur ses **côtés** et sur la **direction** de ses diagonales.

## Corps

## 1. Définition

> Un **losange** est un quadrilatère qui a **quatre côtés de même longueur**.

Un losange est un **parallélogramme** : ses côtés opposés ont la même longueur.

## 2. Propriétés

Si ABCD est un losange, alors :

- ses côtés opposés sont **parallèles** et ses angles opposés sont **égaux** ;
- ses **diagonales** se coupent en leur **milieu** et sont **perpendiculaires** ;
- chaque diagonale est un **axe de symétrie** et la **bissectrice** des deux angles qu’elle relie ;
- deux angles consécutifs sont supplémentaires.

*Exemple :* ABCD est un losange et l’angle DAB mesure 30°. Alors l’angle BCD mesure 30°, l’angle ABC mesure 180° − 30° = 150°, et la diagonale [AC] partage l’angle DAB en deux angles de 15°.

## 3. Reconnaître un losange

Un quadrilatère est un losange si :

- il a **quatre côtés de même longueur** ;
- c’est un **parallélogramme** qui a **deux côtés consécutifs de même longueur** ;
- c’est un **parallélogramme** dont les **diagonales sont perpendiculaires** ;
- ses **diagonales** ont le **même milieu** et sont **perpendiculaires**.

**Attention :** un quadrilatère dont les diagonales sont seulement perpendiculaires n’est pas forcément un losange.

## 4. Construire un losange

- **Avec ses diagonales** : on trace un segment [AC] et sa médiatrice ; on place B et D sur cette médiatrice, à la même distance du milieu O de [AC].
- **Avec un côté et un angle** : on trace l’angle Â, on reporte la longueur du côté sur ses deux côtés (points B et D), puis on trace au compas les arcs de centres B et D de même rayon ; ils se coupent en C.

## 5. Périmètre et aire

- **Périmètre** : P = 4 × côté.
- **Aire** : A = (grande diagonale × petite diagonale) ÷ 2.

*Exemple :* un losange a des diagonales de 6 cm et 4 cm : A = 6 × 4 ÷ 2 = **12 cm²**.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Quadrilatère qui a quatre côtés de même longueur ; c’est un parallélogramme particulier"},
  {"notion": "Diagonales", "essentiel": "Elles ont le même milieu et sont perpendiculaires ; ce sont des axes de symétrie"},
  {"notion": "Bissectrices", "essentiel": "Chaque diagonale partage en deux parties égales les angles qu’elle relie"},
  {"notion": "Reconnaître", "essentiel": "Parallélogramme avec deux côtés consécutifs égaux, ou avec des diagonales perpendiculaires"},
  {"notion": "Mesures", "essentiel": "Périmètre = 4 × côté ; aire = D × d ÷ 2"}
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
      "Les diagonales d’un losange sont perpendiculaires.",
      "Les diagonales d’un losange ont toujours la même longueur.",
      "Un quadrilatère dont les diagonales sont perpendiculaires est toujours un losange.",
      "Un parallélogramme qui a deux côtés consécutifs de même longueur est un losange."
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai. 2. Faux : seulement si c’est un carré. 3. Faux : il faut aussi que les diagonales aient le même milieu. 4. Vrai.",
    "indice": "Dessine un cerf-volant : ses diagonales sont perpendiculaires, mais est-ce un losange ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Un losange a des diagonales de 6 cm et de 4 cm. Calcule son aire (en cm²). 2. Le losange ANGE a un périmètre de 20 cm. Quelle est la longueur de son côté (en cm) ?",
    "donnees": null,
    "reponse": {"aire": 12, "côté": 5},
    "corrige": "1. Aire = 6 × 4 ÷ 2 = 12 cm². 2. Les quatre côtés sont égaux : 20 ÷ 4 = 5 cm.",
    "indice": "L’aire d’un losange est le produit des diagonales divisé par 2."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABCD est un losange et l’angle DAB mesure 30°. Calcule les angles ABC et BCD, puis l’angle DAC (en degrés).",
    "donnees": null,
    "reponse": {"ABC": 150, "BCD": 30, "DAC": 15},
    "corrige": "Angles consécutifs supplémentaires : ABC = 180 − 30 = 150°. Angles opposés égaux : BCD = DAB = 30°. La diagonale [AC] est la bissectrice de l’angle DAB : DAC = 30 ÷ 2 = 15°.",
    "indice": "La diagonale [AC] partage l’angle Â en deux angles égaux."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les diagonales d’un losange se coupent :", "choix": ["en leur milieu, à angle droit", "en leur milieu, sans angle droit", "en dehors du losange"]},
      {"q": "Un losange de côté 5 cm a des diagonales de 8 cm et 6 cm. Son aire est :", "choix": ["24 cm²", "48 cm²", "20 cm²"]},
      {"q": "Un parallélogramme dont les diagonales sont perpendiculaires est :", "choix": ["un losange", "un rectangle qui n’est pas un carré", "un trapèze qui n’est pas un parallélogramme"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Propriété des diagonales du losange. 2. 8 × 6 ÷ 2 = 24 cm² (20 cm serait son périmètre). 3. C’est une propriété caractéristique du losange.",
    "indice": "N’oublie pas de diviser par 2 pour l’aire."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "[AB] est un segment ; sa médiatrice (Δ) coupe (AB) en O. I est un point de (Δ) distinct de O, et I′ est le symétrique de I par rapport à O. Démontre que AIBI′ est un losange.",
    "donnees": null,
    "reponse": null,
    "corrige": "O est le milieu de [AB], car (Δ) est la médiatrice de [AB]. O est aussi le milieu de [II′], car I′ est le symétrique de I par rapport à O. Les diagonales [AB] et [II′] du quadrilatère AIBI′ ont donc le même milieu O. De plus, (II′) est la droite (Δ), perpendiculaire à (AB). Un quadrilatère dont les diagonales ont le même milieu et sont perpendiculaires est un losange : AIBI′ est un losange.",
    "indice": "Montre que les diagonales [AB] et [II′] ont le même milieu, puis qu’elles sont perpendiculaires."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 62 à 64) ; Sunudaara, « Le quadrilatère, 5e ».
- Rédaction originale, aucun passage recopié. Le losange ANGE, le losange à 30° et la construction AIBI′ viennent des exercices 4, 6 et 8 du fascicule.

## Points à vérifier

```json
[
  "L’aire du losange (D × d ÷ 2) est-elle au programme de 5ème ?",
  "La propriété « chaque diagonale est bissectrice » est-elle demandée en 5ème ? Sunudaara et le fascicule la citent."
]
```
