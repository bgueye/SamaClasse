# Symétrie centrale (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 7 « Symétrie centrale » (`chapitre_id` 632, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La symétrie par rapport à un point

## Objectifs

- Construire le symétrique d’un point par rapport à un point
- Connaître les propriétés de la symétrie centrale
- Construire le symétrique d’un segment, d’une droite, d’un cercle et d’un triangle
- Reconnaître un centre de symétrie

## Introduction

En 6ème, tu as vu la symétrie par rapport à une droite : la figure est « pliée » le long d’un axe. La **symétrie centrale** est différente : la figure fait un **demi-tour** autour d’un point. C’est ce qui se passe quand on tourne une carte à jouer tête en bas : elle reste identique.

## Corps

## 1. Définition

> Les points A et A′ sont **symétriques par rapport au point O** si **O est le milieu du segment [AA′]**.

- O est le **centre de symétrie** ; il est son propre symétrique.
- On peut écrire : A′ est l’image de A par la symétrie de centre O, noté S_O(A) = A′.

**Construction au compas :** on trace la demi-droite [AO), puis on reporte la longueur OA de l’autre côté de O. On obtient A′ avec OA′ = OA, et A, O, A′ alignés.

**Sur un quadrillage :** pour aller de A à O, on compte les carreaux (par exemple 3 à droite et 2 vers le haut) ; on refait le même déplacement à partir de O pour trouver A′.

## 2. Propriétés

La symétrie centrale **conserve** :

- l’**alignement** : les symétriques de points alignés sont alignés ;
- les **longueurs** : le symétrique d’un segment est un segment de **même longueur** ;
- les **angles** : le symétrique d’un angle est un angle de même mesure ;
- le **parallélisme** et la **perpendicularité** ;
- les **aires** et les **périmètres**.

## 3. Symétriques de figures

- **Segment** : un segment **parallèle** et de **même longueur**.
- **Droite** : une droite **parallèle**.
- **Demi-droite** : une demi-droite parallèle, de **sens opposé**.
- **Cercle** : un cercle de **même rayon**, dont le centre est le symétrique du centre.
- **Triangle** : un triangle **superposable**, de même nature (un triangle isocèle a pour symétrique un triangle isocèle).

*[Schéma : triangle ABC et son symétrique A′B′C′ par rapport au point O, avec les segments [AA′], [BB′] et [CC′] qui passent par O]*

## 4. Dans un repère

Le symétrique du point M(x ; y) par rapport à l’origine O est **M′(−x ; −y)**.

*Exemple :* le symétrique de A(3 ; −2) par rapport à O est A′(−3 ; 2).

## 5. Centre de symétrie d’une figure

Une figure a un **centre de symétrie** O si son symétrique par rapport à O est la figure elle-même.

- Un **segment** a pour centre de symétrie son **milieu**.
- Un **cercle** a pour centre de symétrie son **centre**.
- Un **parallélogramme** a pour centre de symétrie le point d’intersection de ses diagonales.
- Un triangle n’a **pas** de centre de symétrie.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "A et A′ sont symétriques par rapport à O si O est le milieu de [AA′]"},
  {"notion": "Propriétés", "essentiel": "La symétrie centrale conserve l’alignement, les longueurs, les angles, le parallélisme et les aires"},
  {"notion": "Segment, droite", "essentiel": "Le symétrique d’un segment ou d’une droite lui est parallèle (et de même longueur pour un segment)"},
  {"notion": "Cercle", "essentiel": "Un cercle de même rayon, de centre le symétrique du centre"},
  {"notion": "Repère", "essentiel": "Le symétrique de M(x ; y) par rapport à O est M′(−x ; −y)"},
  {"notion": "Centre de symétrie", "essentiel": "Le milieu d’un segment, le centre d’un cercle, le centre d’un parallélogramme"}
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
      "La symétrie centrale conserve les longueurs.",
      "La symétrie centrale conserve le parallélisme.",
      "Le symétrique d’une droite par rapport à un point lui est perpendiculaire.",
      "Le centre de symétrie est son propre symétrique."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai. 2. Vrai. 3. Faux : le symétrique d’une droite lui est parallèle. 4. Vrai : O est le milieu de [OO].",
    "indice": "Relis la liste de ce que la symétrie centrale conserve."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "A′ est le symétrique de A par rapport à O. Alors :", "choix": ["O est le milieu de [AA′]", "A est le milieu de [OA′]", "OA = 2 × OA′"]},
      {"q": "Le symétrique d’un cercle de rayon 3 cm par rapport à un point est :", "choix": ["un cercle de rayon 3 cm", "un cercle de rayon 6 cm", "une droite"]},
      {"q": "Quelle figure a un centre de symétrie ?", "choix": ["Un parallélogramme", "Un triangle équilatéral", "Un trapèze isocèle"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Définition de la symétrie centrale. 2. Les longueurs sont conservées, donc le rayon aussi. 3. Le parallélogramme a pour centre le point d’intersection de ses diagonales ; le triangle équilatéral et le trapèze isocèle ont des axes de symétrie mais pas de centre.",
    "indice": "Fais un dessin à main levée pour chaque figure."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un repère d’origine O, donne les coordonnées du symétrique A′ du point A(3 ; −2) par rapport à O.",
    "donnees": null,
    "reponse": {"abscisse": -3, "ordonnée": 2},
    "corrige": "On change le signe des deux coordonnées : A′(−3 ; 2). On vérifie que O est le milieu de [AA′].",
    "indice": "Le symétrique de M(x ; y) par rapport à O est M′(−x ; −y)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "EFG est un triangle tel que EF = 4 cm, FG = 6 cm et EG = 5 cm. F′ et G′ sont les symétriques de F et de G par rapport à E. Donne, sans mesurer, les longueurs EF′, EG′ et F′G′ (en cm).",
    "donnees": null,
    "reponse": {"EF′": 4, "EG′": 5, "F′G′": 6},
    "corrige": "E est le milieu de [FF′] et de [GG′] : EF′ = EF = 4 cm et EG′ = EG = 5 cm. [F′G′] est le symétrique de [FG] : la symétrie conserve les longueurs, donc F′G′ = FG = 6 cm.",
    "indice": "E est le centre de symétrie : il est le milieu de [FF′]."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABC est un triangle et O est le milieu de [BC]. A′ est le symétrique de A par rapport à O. Démontre que les droites (AB) et (A′C) sont parallèles et que AB = A′C.",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans la symétrie de centre O : A a pour symétrique A′ (par construction) et B a pour symétrique C (car O est le milieu de [BC]). Donc le segment [AB] a pour symétrique le segment [A′C]. Le symétrique d’un segment lui est parallèle et de même longueur : (AB) // (A′C) et AB = A′C.",
    "indice": "Cherche d’abord le symétrique de chacun des points A et B."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 33 à 39) ; Sunudaara, « La symétrie centrale, 5e ».
- Rédaction originale, aucun passage recopié. Le triangle EFG (4, 5 et 6 cm) vient de l’exercice 8 du fascicule.

## Points à vérifier

```json
[
  "La notation S_O(A) = A′ est-elle utilisée en 5ème ?",
  "Les coordonnées du symétrique par rapport à l’origine (−x ; −y) sont-elles au programme ? Le fascicule les demande (exercices 22 et 23).",
  "Un schéma à dessiner (triangle et son symétrique)."
]
```
