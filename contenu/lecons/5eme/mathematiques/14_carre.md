# Carré (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 14 « Carré » (`chapitre_id` 639, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le carré, à la fois rectangle et losange

## Objectifs

- Connaître la définition et les propriétés du carré
- Démontrer qu’un quadrilatère est un carré
- Construire un carré à partir de son côté ou de sa diagonale
- Calculer le périmètre et l’aire d’un carré

## Introduction

Un carré a quatre angles droits, comme un rectangle, et quatre côtés égaux, comme un losange. C’est donc **à la fois un rectangle et un losange** : il réunit toutes leurs propriétés.

## Corps

## 1. Définition

> Un **carré** est un quadrilatère qui a **quatre angles droits** et **quatre côtés de même longueur**.

Un carré est donc un **parallélogramme**, un **rectangle** et un **losange**.

## 2. Propriétés

Si ABCD est un carré de centre O, alors :

- ses côtés opposés sont parallèles et ses côtés consécutifs sont **perpendiculaires** ;
- ses **diagonales** ont le **même milieu**, la **même longueur** et sont **perpendiculaires** ;
- chaque diagonale partage les angles droits en deux angles de **45°** ;
- il a **quatre axes de symétrie** (les deux diagonales et les deux médiatrices des côtés) et un **centre de symétrie** O.

*Exemple :* MATH est un carré de centre G. Les diagonales sont perpendiculaires, donc l’angle MGA mesure **90°** ; la diagonale [AH] partage l’angle droit MAT en deux, donc l’angle MAG mesure **45°**.

## 3. Reconnaître un carré

Un quadrilatère est un carré si :

- c’est un **rectangle** qui a **deux côtés consécutifs de même longueur** ;
- c’est un **rectangle** dont les **diagonales sont perpendiculaires** ;
- c’est un **losange** qui a **un angle droit** ;
- c’est un **losange** dont les **diagonales ont la même longueur** ;
- ses **diagonales** ont le **même milieu**, la **même longueur** et sont **perpendiculaires**.

## 4. Construire un carré

- **Avec son côté** : on trace [AB], les perpendiculaires à (AB) en A et en B, et on reporte la même longueur.
- **Avec sa diagonale** : on trace [AC] et sa médiatrice, qui coupe [AC] en O ; on place B et D sur la médiatrice avec OB = OD = OA.

## 5. Périmètre et aire

- **Périmètre** : P = 4 × c.
- **Aire** : A = c × c = c².
- Comme un carré est un losange, on peut aussi calculer son aire avec sa diagonale d : A = d × d ÷ 2.

*Exemple :* un carré de côté 6 cm a un périmètre de 24 cm et une aire de 36 cm². Un carré de diagonale 8 cm a une aire de 8 × 8 ÷ 2 = 32 cm².

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Quatre angles droits et quatre côtés égaux : c’est à la fois un rectangle et un losange"},
  {"notion": "Diagonales", "essentiel": "Même milieu, même longueur et perpendiculaires"},
  {"notion": "Symétries", "essentiel": "Quatre axes de symétrie et un centre de symétrie"},
  {"notion": "Reconnaître", "essentiel": "Rectangle avec deux côtés consécutifs égaux, ou losange avec un angle droit"},
  {"notion": "Mesures", "essentiel": "Périmètre = 4 × c ; aire = c × c"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "ABCD est un carré. Choisis la bonne affirmation.",
    "donnees": {"questions": [
      {"q": "Les droites :", "choix": ["(AB) et (AD) sont perpendiculaires", "(AB) et (DC) sont perpendiculaires", "(AB) et (BD) sont perpendiculaires"]},
      {"q": "On a :", "choix": ["AB = CD", "AC = AB", "AC = CD"]},
      {"q": "On a :", "choix": ["AC = BD", "[AC] et [AB] ont le même milieu", "(AB) et (AC) sont perpendiculaires"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Deux côtés consécutifs d’un carré sont perpendiculaires ; (AB) et (DC) sont parallèles. 2. Les côtés sont égaux ; la diagonale est plus longue qu’un côté. 3. Les diagonales d’un carré ont la même longueur.",
    "indice": "Fais une figure à main levée du carré ABCD avec ses diagonales."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un losange qui a un angle droit est un carré.",
      "Un rectangle dont les diagonales sont perpendiculaires est un carré.",
      "Un carré est un losange.",
      "Un rectangle est toujours un carré."
    ]},
    "reponse": [true, true, true, false],
    "corrige": "1. Vrai. 2. Vrai. 3. Vrai : ses quatre côtés sont égaux. 4. Faux : un rectangle n’a pas forcément ses quatre côtés égaux.",
    "indice": "Un carré est un rectangle et un losange, mais l’inverse n’est pas toujours vrai."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "MATH est un carré de centre G. Donne la mesure des angles MGA et MAG (en degrés).",
    "donnees": null,
    "reponse": {"MGA": 90, "MAG": 45},
    "corrige": "Les diagonales [MT] et [AH] se coupent en G et sont perpendiculaires : MGA = 90°. La diagonale [AH] partage l’angle droit MAT en deux angles égaux : MAG = 90 ÷ 2 = 45°.",
    "indice": "Les diagonales d’un carré sont perpendiculaires et partagent les angles droits en deux."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Un carré a un côté de 6 cm. Calcule son périmètre (en cm) et son aire (en cm²). 2. Un carré a une diagonale de 8 cm. Calcule son aire (en cm²).",
    "donnees": null,
    "reponse": {"périmètre": 24, "aire": 36, "aire du carré de diagonale 8 cm": 32},
    "corrige": "1. P = 4 × 6 = 24 cm ; A = 6 × 6 = 36 cm². 2. Le carré est un losange dont les deux diagonales mesurent 8 cm : A = 8 × 8 ÷ 2 = 32 cm².",
    "indice": "Pour la question 2, utilise la formule de l’aire du losange."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABD est un triangle rectangle et isocèle en A. Le cercle de centre D passant par A et le cercle de centre B passant par A se coupent en A et en C. Démontre que ABCD est un carré.",
    "donnees": null,
    "reponse": null,
    "corrige": "C est sur le cercle de centre D passant par A : DC = DA. C est sur le cercle de centre B passant par A : BC = BA. Le triangle ABD est isocèle en A : AB = AD. Donc AB = BC = CD = DA : le quadrilatère ABCD a quatre côtés égaux, c’est un losange. De plus, l’angle BAD est droit. Un losange qui a un angle droit est un carré : ABCD est un carré.",
    "indice": "Utilise les rayons des deux cercles pour comparer les côtés."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 65 à 67) ; Sunudaara, « Le quadrilatère, 5e ».
- Rédaction originale, aucun passage recopié. Le QCM sur le carré ABCD, le carré MATH de centre G et la construction aux deux cercles viennent des exercices 3, 11 et 12 du fascicule.

## Points à vérifier

```json
[
  "L’aire du carré à partir de sa diagonale (d × d ÷ 2) dépasse-t-elle le programme de 5ème ?",
  "Le cahier présente-t-il les quatre axes de symétrie du carré ?"
]
```
