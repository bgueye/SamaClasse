# Projection orthogonale dans le plan (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 12 « Projection orthogonale dans le plan » (`chapitre_id` 12, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Projeter orthogonalement un point et un segment sur une droite

## Objectifs

- Construire le projeté orthogonal d’un point sur une droite
- Construire le projeté d’un segment
- Utiliser la conservation du milieu par projection orthogonale
- Calculer la longueur du projeté d’un segment avec le cosinus

## Introduction

À midi, quand le soleil est presque au-dessus de nos têtes, l’ombre d’un bâton planté de travers se dessine au sol juste « sous » le bâton. En géométrie, cette ombre obtenue avec des rayons **perpendiculaires** au sol s’appelle une **projection orthogonale**.

## Corps

## 1. Projeté orthogonal d’un point

> Soit (D) une droite et M un point. Le **projeté orthogonal** de M sur (D) est le point **H**, intersection de (D) et de la **perpendiculaire à (D) passant par M**.

- Si M est sur (D), son projeté est **M lui-même**.
- La distance MH est la **distance du point M à la droite (D)** : c’est la plus courte distance entre M et un point de (D).

*[Schéma : droite (D), point M, perpendiculaire à (D) passant par M, projeté H]*

## 2. Projeté d’un segment

Le projeté orthogonal du segment [AB] sur (D) est le segment **[A′B′]**, où A′ et B′ sont les projetés de A et de B.

- Si (AB) est **parallèle** à (D), alors **A′B′ = AB**.
- Si (AB) est **perpendiculaire** à (D), alors A′ et B′ sont **confondus** : le projeté est un point.
- Dans les autres cas, **A′B′ < AB**.

## 3. Conservation du milieu

> **Propriété.** La projection orthogonale **conserve le milieu** : si I est le milieu de [AB], alors son projeté I′ est le **milieu de [A′B′]**.

*Exemple :* A′B′ = 8 cm et I milieu de [AB] : alors A′I′ = I′B′ = 4 cm.

Plus généralement, la projection conserve les **rapports de longueurs sur une même droite** : si M est au tiers de [AB] à partir de A, son projeté M′ est au tiers de [A′B′] à partir de A′.

## 4. Longueur du projeté et cosinus

Si la droite (AB) fait un angle aigu **α** avec (D), alors :

> **A′B′ = AB × cos α**

*Exemple :* AB = 10 cm et α = 60° ; A′B′ = 10 × cos 60° = 10 × 0,5 = **5 cm**.

Cette relation vient du triangle rectangle formé par [AB], sa projection et une perpendiculaire à (D) (leçon « Triangle rectangle »).

## À retenir

```json
[
  {"notion": "Projeté d’un point", "essentiel": "Pied H de la perpendiculaire à (D) passant par M"},
  {"notion": "Distance d’un point à une droite", "essentiel": "MH, la plus courte distance de M à la droite"},
  {"notion": "Projeté d’un segment", "essentiel": "[A′B′] ; A′B′ = AB si (AB) // (D) ; un point si (AB) ⊥ (D)"},
  {"notion": "Milieu", "essentiel": "La projection orthogonale conserve le milieu"},
  {"notion": "Longueur", "essentiel": "A′B′ = AB × cos α, α angle aigu entre (AB) et (D)"}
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
      "Le projeté orthogonal d’un point M sur (D) est le pied de la perpendiculaire à (D) passant par M.",
      "Le projeté d’un point situé sur (D) est ce point lui-même.",
      "Le projeté d’un segment est toujours plus long que ce segment.",
      "La projection orthogonale conserve le milieu."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai. 2. Vrai. 3. Faux : il est plus court ou de même longueur (si le segment est parallèle à la droite). 4. Vrai.",
    "indice": "Pense à l’ombre d’un bâton à midi."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "[A′B′] est le projeté orthogonal de [AB] sur la droite (D). Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Si (AB) est parallèle à (D) et AB = 6 cm, alors A′B′ mesure :", "choix": ["6 cm", "3 cm", "0 cm"]},
      {"q": "Si (AB) est perpendiculaire à (D), le projeté de [AB] est :", "choix": ["un segment de même longueur", "un point", "une droite"]},
      {"q": "Si I est le milieu de [AB] et A′B′ = 9 cm, alors A′I′ mesure :", "choix": ["9 cm", "4,5 cm", "3 cm"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Segment parallèle : même longueur, 6 cm. 2. Segment perpendiculaire : A′ et B′ sont confondus, c’est un point. 3. I′ est le milieu de [A′B′] : 4,5 cm.",
    "indice": "Relis les parties 2 et 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un segment [AB] de 12 cm fait un angle de 60° avec la droite (D). Calcule la longueur de son projeté orthogonal A′B′ sur (D) (en cm). On rappelle que cos 60° = 0,5.",
    "donnees": null,
    "reponse": {"longueur": 6},
    "corrige": "A′B′ = AB × cos 60° = 12 × 0,5 = 6 cm.",
    "indice": "A′B′ = AB × cos α."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le point M est à 5 cm de la droite (D) et H est son projeté orthogonal. Un point P de (D) est à 12 cm de H. Calcule la distance MH, puis la distance MP (en cm).",
    "donnees": null,
    "reponse": {"MH": 5, "MP": 13},
    "corrige": "MH est la distance de M à (D) : 5 cm. Le triangle MHP est rectangle en H : MP² = 5² + 12² = 25 + 144 = 169, donc MP = 13 cm (plus grand que MH, comme prévu).",
    "indice": "MHP est un triangle rectangle en H : utilise Pythagore."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "A, B, C sont trois points alignés dans cet ordre, avec AB = 4 cm et BC = 8 cm. Leurs projetés orthogonaux sur une droite (D) sont A′, B′, C′, et A′C′ = 9 cm. Calcule A′B′ et B′C′ en justifiant.",
    "donnees": null,
    "reponse": null,
    "corrige": "La projection orthogonale conserve les rapports de longueurs sur une même droite. AC = 12 cm, et AB représente 4/12 = 1/3 de AC. Donc A′B′ = (1/3) × 9 = 3 cm et B′C′ = 9 − 3 = 6 cm. On vérifie : B′C′ / A′B′ = 2 = BC / AB.",
    "indice": "Quelle fraction de AC représente AB ? Cette fraction se conserve."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 54) ; Nomad Education 4e Sénégal (« Projection orthogonale »). Pas de cours Sunudaara repéré.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La relation A′B′ = AB × cos α et la conservation des rapports sont-elles au programme de 4ème ?",
  "Un schéma à dessiner (projeté orthogonal d’un point et d’un segment)."
]
```
