# Droites des milieux (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 8 « Droites des milieux » (`chapitre_id` 8, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les théorèmes de la droite des milieux

## Objectifs

- Énoncer et utiliser le théorème de la droite des milieux
- Calculer la longueur du segment qui joint les milieux de deux côtés
- Utiliser la réciproque pour démontrer qu’un point est un milieu
- Appliquer ces théorèmes dans un trapèze

## Introduction

Trace un triangle quelconque, marque les milieux de deux de ses côtés et relie-les. Le segment obtenu semble **parallèle** au troisième côté et **deux fois plus court**. Ce n’est pas un hasard : c’est le **théorème de la droite des milieux**, qui permet de démontrer des parallélismes et de calculer des longueurs.

## Corps

## 1. Le théorème de la droite des milieux

> **Théorème 1.** Dans un triangle, la droite qui passe par les **milieux de deux côtés** est **parallèle au troisième côté**.

*Figure :* ABC est un triangle, I est le milieu de [AB], J le milieu de [AC]. Alors **(IJ) // (BC)**.

*[Schéma : triangle ABC, I milieu de [AB], J milieu de [AC], segment [IJ] parallèle à [BC]]*

## 2. La longueur du segment des milieux

> **Théorème 2.** Dans un triangle, le segment qui joint les **milieux de deux côtés** a pour longueur la **moitié** de celle du troisième côté.

*Avec la même figure :* **IJ = BC / 2**.

*Exemple :* si BC = 9 cm, alors IJ = 4,5 cm.

## 3. La réciproque

> **Théorème 3.** Dans un triangle, la droite qui passe par le **milieu d’un côté** et qui est **parallèle à un deuxième côté** coupe le **troisième côté en son milieu**.

*Figure :* ABC est un triangle, I est le milieu de [AB] ; la parallèle à (BC) passant par I coupe [AC] en J. Alors **J est le milieu de [AC]**.

## 4. Rédiger une démonstration

*Exemple :* ABC est un triangle ; I est le milieu de [AB] et J le milieu de [AC] ; BC = 12 cm. Montre que (IJ) // (BC) et calcule IJ.

- **Données** : I milieu de [AB], J milieu de [AC].
- **Propriété** : dans un triangle, la droite qui passe par les milieux de deux côtés est parallèle au troisième côté, et le segment des milieux mesure la moitié du troisième côté.
- **Conclusion** : (IJ) // (BC) et IJ = 12 / 2 = **6 cm**.

## 5. Application au trapèze

Dans un trapèze ABCD de bases [AB] et [CD], la droite qui joint les **milieux des côtés non parallèles** [AD] et [BC] est **parallèle aux bases**, et sa longueur est la **demi-somme des bases** :

> **MN = (AB + CD) / 2**

*Exemple :* AB = 6 cm et CD = 10 cm ; MN = (6 + 10) / 2 = 8 cm.

On le démontre en traçant une diagonale et en appliquant deux fois le théorème dans les deux triangles obtenus.

## À retenir

```json
[
  {"notion": "Théorème 1", "essentiel": "La droite qui passe par les milieux de deux côtés d’un triangle est parallèle au troisième côté"},
  {"notion": "Théorème 2", "essentiel": "Le segment des milieux mesure la moitié du troisième côté : IJ = BC / 2"},
  {"notion": "Théorème 3 (réciproque)", "essentiel": "La parallèle à un côté passant par le milieu d’un autre côté coupe le troisième en son milieu"},
  {"notion": "Démonstration", "essentiel": "Données, propriété utilisée, conclusion"},
  {"notion": "Trapèze", "essentiel": "Segment des milieux des côtés non parallèles = demi-somme des bases"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "ABC est un triangle, I est le milieu de [AB] et J le milieu de [AC]. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "(IJ) est parallèle à (BC).",
      "IJ = 2 × BC.",
      "IJ = BC / 2.",
      "(IJ) est perpendiculaire à (BC)."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai (théorème 1). 2. Faux. 3. Vrai (théorème 2). 4. Faux : elles sont parallèles.",
    "indice": "Relis les théorèmes 1 et 2."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABC est un triangle ; M, N et P sont les milieux respectifs de [AB], [AC] et [BC]. On sait que BC = 14 cm et AB = 10 cm. Calcule MN, puis NP (en cm).",
    "donnees": null,
    "reponse": {"MN": 7, "NP": 5},
    "corrige": "MN = BC / 2 = 14 / 2 = 7 cm. N et P sont les milieux de [AC] et [BC] : NP = AB / 2 = 10 / 2 = 5 cm.",
    "indice": "Le segment des milieux mesure la moitié du côté qu’il ne touche pas."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Dans le triangle EFG, I est le milieu de [EF] et la parallèle à (FG) passant par I coupe [EG] en K. Alors :", "choix": ["K est le milieu de [EG]", "K est le milieu de [FG]", "IK = FG"]},
      {"q": "Dans un trapèze de bases 8 cm et 12 cm, le segment des milieux des côtés non parallèles mesure :", "choix": ["20 cm", "10 cm", "4 cm"]},
      {"q": "Pour montrer que deux droites sont parallèles avec ce chapitre, il faut connaître :", "choix": ["deux milieux de côtés d’un triangle", "deux angles droits", "la longueur des trois côtés"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Théorème 3 : K est le milieu de [EG]. 2. (8 + 12) / 2 = 10 cm. 3. Il faut les milieux de deux côtés d’un triangle.",
    "indice": "Pour le trapèze, calcule la demi-somme des bases."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque situation au théorème qui permet de conclure.",
    "donnees": {
      "gauche": ["Je connais deux milieux et je veux un parallélisme", "Je connais deux milieux et je veux une longueur", "Je connais un milieu et une parallèle et je veux un milieu"],
      "droite": ["Théorème 3 (réciproque)", "Théorème 1", "Théorème 2"]
    },
    "reponse": {"Je connais deux milieux et je veux un parallélisme": "Théorème 1", "Je connais deux milieux et je veux une longueur": "Théorème 2", "Je connais un milieu et une parallèle et je veux un milieu": "Théorème 3 (réciproque)"},
    "corrige": "Deux milieux → parallélisme : théorème 1. Deux milieux → longueur : théorème 2. Un milieu et une parallèle → milieu : théorème 3.",
    "indice": "Regarde ce que tu connais et ce que tu cherches."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABCD est un quadrilatère quelconque. I, J, K et L sont les milieux respectifs de [AB], [BC], [CD] et [DA]. Démontre que IJKL est un parallélogramme.",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans le triangle ABC, I et J sont les milieux de [AB] et [BC] : donc (IJ) // (AC) et IJ = AC / 2. Dans le triangle ADC, L et K sont les milieux de [AD] et [DC] : donc (LK) // (AC) et LK = AC / 2. Ainsi (IJ) // (LK) et IJ = LK. Un quadrilatère qui a deux côtés opposés parallèles et de même longueur est un parallélogramme : IJKL est un parallélogramme.",
    "indice": "Trace la diagonale [AC] et utilise deux triangles."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 36) ; Sunudaara, « Théorèmes de la droite des milieux, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La propriété du trapèze est-elle au programme de 4ème ?",
  "Un schéma à dessiner (triangle et segment des milieux)."
]
```
