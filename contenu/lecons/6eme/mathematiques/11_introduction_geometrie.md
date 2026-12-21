# Introduction à la géométrie (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 11 « Introduction à la géométrie » (`chapitre_id` 859, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Premiers pas en géométrie : solides, droites et segments

## Objectifs

- Reconnaître quelques solides : pavé droit, cube, cylindre, sphère
- Distinguer droite, demi-droite et segment, et les noter correctement
- Utiliser les symboles ∈ et ∉ et reconnaître des points alignés
- Placer le milieu d’un segment
- Savoir si un point appartient à un segment grâce aux longueurs

## Introduction

Une boîte d’allumettes, un dé, une boîte de lait, un ballon : ces objets ont des formes que la géométrie sait décrire. Pour les dessiner sur une feuille, on utilise des points, des droites et des segments. C’est le vocabulaire de base de toute la géométrie.

## Corps

## 1. Quelques solides

| Solide | Exemple | Faces | Arêtes | Sommets |
|---|---|---|---|---|
| **Pavé droit** (parallélépipède rectangle) | boîte d’allumettes | 6 rectangles | 12 | 8 |
| **Cube** | dé | 6 carrés | 12, toutes de même longueur | 8 |
| **Cylindre** | boîte de lait | 2 disques et une surface courbe | — | — |
| **Sphère** | ballon | une surface courbe | — | — |

## 2. Points, droites, demi-droites, segments

*[Schéma : trois tracés côte à côte avec deux points A et B : la droite (AB) qui dépasse des deux côtés, la demi-droite [AB) qui part de A et dépasse du côté de B, le segment [AB] qui s’arrête en A et en B]*

| Figure | Notation | Description |
|---|---|---|
| **Droite** | (AB), (d) ou (xy) | illimitée des deux côtés |
| **Demi-droite** | [AB) ou [Ax) | a une **origine** A, illimitée de l’autre côté |
| **Segment** | [AB] | a deux **extrémités** A et B |

- Par **un** point passent une infinité de droites ; par **deux** points distincts passe **une seule** droite.
- Un point A est **sur** la droite (d) : **A ∈ (d)**. Un point B n’est pas sur (d) : **B ∉ (d)**.
- Des points sont **alignés** quand ils sont sur une même droite.
- Deux droites qui ont un seul point commun sont **sécantes** ; ce point est leur **point d’intersection**.

## 3. Longueur et milieu

- La **longueur** du segment [AB] se note **AB** (sans crochets) : AB = 5 cm.
- Sur une figure, on marque les segments de même longueur par le même **codage** (petits traits).
- Le **milieu** I de [AB] est le point de [AB] tel que **AI = IB**. Si AB = 7 cm, alors AI = IB = 3,5 cm.

## 4. Un point sur un segment ?

- Si M est **sur** le segment [AB], alors **AM + MB = AB**. Si AB = 5 cm et AM = 2 cm, alors MB = 3 cm.
- Si M n’est **pas** sur [AB], alors **AM + MB > AB**.
- Exemple : AF = 10 cm, FG = 9,6 cm et AG = 19,6 cm. Comme 10 + 9,6 = 19,6, le point F est sur le segment [AG].

## 5. Le périmètre

Le **périmètre** d’une figure fermée est la longueur de son contour. Pour un polygone, c’est la **somme des longueurs de ses côtés**.

## À retenir

```json
[
  {"notion": "Solides", "essentiel": "Pavé droit et cube : 6 faces, 12 arêtes, 8 sommets ; cylindre ; sphère"},
  {"notion": "Notations", "essentiel": "Droite (AB), demi-droite [AB) d’origine A, segment [AB] d’extrémités A et B ; longueur AB"},
  {"notion": "Droites et points", "essentiel": "Par deux points passe une seule droite ; A ∈ (d) : A est sur (d)"},
  {"notion": "Milieu", "essentiel": "I milieu de [AB] : I est sur [AB] et AI = IB"},
  {"notion": "Point sur un segment", "essentiel": "M ∈ [AB] si et seulement si AM + MB = AB ; sinon AM + MB > AB"}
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
      {"q": "Le nombre d’arêtes d’un pavé droit est :", "choix": ["6", "8", "12"]},
      {"q": "Le nombre de sommets d’un cube est :", "choix": ["6", "8", "12"]},
      {"q": "Les faces d’un pavé droit sont des :", "choix": ["carrés", "losanges", "rectangles"]}
    ]},
    "reponse": [2, 1, 2],
    "corrige": "1. 12 arêtes. 2. 8 sommets. 3. Des rectangles (le cube est le cas où ce sont des carrés).",
    "indice": "Prends une boîte d’allumettes et compte."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces notations : (AB), [CD], [EF), (xy), [Ox), [MN].",
    "donnees": {"categories": {"droite": "Droite", "demi_droite": "Demi-droite", "segment": "Segment"}},
    "reponse": {"droite": ["(AB)", "(xy)"], "demi_droite": ["[EF)", "[Ox)"], "segment": ["[CD]", "[MN]"]},
    "corrige": "Droites : (AB), (xy). Demi-droites : [EF), [Ox). Segments : [CD], [MN].",
    "indice": "Un crochet marque une extrémité ; une parenthèse, un côté illimité."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si I est le milieu de [MN], alors MI = MN.",
      "Si I est le milieu de [MN], alors MI = IN.",
      "Si MI = IN, alors I est forcément le milieu de [MN].",
      "Par deux points distincts, il passe une seule droite."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : MI est la moitié de MN. 2. Vrai. 3. Faux : I doit aussi être sur le segment [MN] (sinon I est seulement à égale distance de M et N). 4. Vrai.",
    "indice": "Le milieu doit être à égale distance des extrémités ET sur le segment."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Le point F est-il sur le segment [AG] ?",
    "donnees": {"questions": [
      {"q": "AF = 10 cm ; FG = 9,6 cm ; AG = 19,6 cm", "choix": ["oui", "non"]},
      {"q": "AF = 5,7 cm ; FG = 18,6 cm ; AG = 21 cm", "choix": ["oui", "non"]},
      {"q": "AF = 17,2 cm ; FG = 18,7 cm ; AG = 11,5 cm", "choix": ["oui", "non"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. 10 + 9,6 = 19,6 = AG : oui. 2. 5,7 + 18,6 = 24,3 > 21 : non. 3. 17,2 + 18,7 = 35,9 > 11,5 : non.",
    "indice": "Calcule AF + FG et compare avec AG."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "On trace un segment [RT] de 7 cm et on place son milieu K. On construit ensuite un segment [GJ] deux fois plus long que [KR]. Calcule KR et GJ. Le point K est-il sur [RT] ? Vérifie avec les longueurs.",
    "donnees": null,
    "reponse": {"KR en cm": 3.5, "GJ en cm": 7},
    "corrige": "KR = 7 ÷ 2 = 3,5 cm. GJ = 2 × 3,5 = 7 cm. K est sur [RT] car RK + KT = 3,5 + 3,5 = 7 = RT.",
    "indice": "Le milieu partage le segment en deux longueurs égales."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 40 à 46) ; Sunudaara, « Introduction à la géométrie 6e ».
- Rédaction originale, aucun passage recopié. Les questions sur les solides, le milieu, la position de F et le segment [RT] viennent des exercices 3, 24, 27, 28 et 32 du fascicule.
- Erreurs de Sunudaara non reprises : « [AB) et [BC) ont la même origine » ; « (D) ∩ (D′) = {∅} » ; la sphère confondue avec la boule. Les formules d’aire et de volume de la sphère données par Sunudaara sont gardées pour le chapitre 18.
- Repère de schéma : droite, demi-droite et segment.

## Points à vérifier

```json
[
  "Le cahier présente-t-il les solides dans ce chapitre ou seulement au chapitre « Géométrie dans l’espace » ?",
  "La propriété « AM + MB = AB si et seulement si M ∈ [AB] » est-elle au programme de 6ème ?"
]
```
