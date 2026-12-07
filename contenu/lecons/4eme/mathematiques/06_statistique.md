# Statistique (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 6 « Statistique » (`chapitre_id` 6, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Organiser et représenter des données statistiques

## Objectifs

- Connaître le vocabulaire de la statistique (population, caractère, modalité)
- Calculer des effectifs, des fréquences et des effectifs cumulés
- Calculer le mode et la moyenne d’une série
- Représenter une série par un diagramme en bâtons ou un diagramme circulaire

## Introduction

Le professeur principal veut connaître le nombre de frères et sœurs des 30 élèves de la classe. Il pose la question à chacun et note les réponses. Pour lire ces résultats facilement, il les **range dans un tableau**, les **représente** par un diagramme et calcule une **moyenne** : c’est le travail de la **statistique**.

## Corps

## 1. Vocabulaire

- **Population** : l’ensemble étudié (les 30 élèves de la classe).
- **Individu** : chaque élément de la population (un élève).
- **Caractère** : ce que l’on étudie (le nombre de frères et sœurs).
  - **quantitatif** s’il se mesure par un nombre (âge, taille, note) ;
  - **qualitatif** sinon (couleur préférée, sport pratiqué).
- **Modalités** (ou valeurs) : les différents résultats possibles (0, 1, 2, 3…).

## 2. Effectifs et fréquences

- L’**effectif** d’une modalité est le nombre d’individus qui ont cette modalité.
- L’**effectif total** est le nombre d’individus de la population.
- La **fréquence** d’une modalité est : **effectif de la modalité ÷ effectif total**. On l’écrit souvent en pourcentage.

*Exemple :*

| Nombre de frères et sœurs | 0 | 1 | 2 | 3 | 4 | Total |
|---|---|---|---|---|---|---|
| Effectif | 3 | 6 | 9 | 7 | 5 | 30 |
| Fréquence (%) | 10 | 20 | 30 | ≈ 23,3 | ≈ 16,7 | 100 |
| Effectif cumulé croissant | 3 | 9 | 18 | 25 | 30 | |

La somme des fréquences vaut toujours **1**, soit **100 %**.

## 3. Effectifs cumulés

L’**effectif cumulé croissant** d’une valeur est la somme des effectifs des valeurs **inférieures ou égales**. *Dans l’exemple :* 18 élèves ont **au plus** 2 frères et sœurs.

## 4. Mode et moyenne

- Le **mode** est la modalité qui a le **plus grand effectif**. *Ici :* 2.
- La **moyenne** d’une série quantitative est :

> **moyenne = (somme des produits valeur × effectif) ÷ effectif total**

*Ici :* (0 × 3 + 1 × 6 + 2 × 9 + 3 × 7 + 4 × 5) ÷ 30 = (0 + 6 + 18 + 21 + 20) ÷ 30 = 65 ÷ 30 ≈ 2,2.

## 5. Les diagrammes

- **Diagramme en bâtons** : pour un caractère quantitatif ; la hauteur de chaque bâton est proportionnelle à l’effectif.
- **Diagramme circulaire** (ou semi-circulaire) : chaque secteur a un angle proportionnel à l’effectif. Pour un cercle entier :

> **angle (en degrés) = fréquence × 360°**

*Ici :* la modalité 2 a la fréquence 30 % : angle = 0,30 × 360 = 108°.

- **Histogramme** : pour des données regroupées en **classes** (par exemple des tailles de 140 à 150 cm, de 150 à 160 cm…).

*[Schéma : diagramme en bâtons et diagramme circulaire de l’exemple]*

## À retenir

```json
[
  {"notion": "Vocabulaire", "essentiel": "Population, individu, caractère (quantitatif ou qualitatif), modalités"},
  {"notion": "Fréquence", "essentiel": "Effectif de la modalité ÷ effectif total ; somme des fréquences = 100 %"},
  {"notion": "Effectif cumulé croissant", "essentiel": "Somme des effectifs des valeurs inférieures ou égales"},
  {"notion": "Mode et moyenne", "essentiel": "Mode : valeur de plus grand effectif ; moyenne : somme des valeur × effectif ÷ effectif total"},
  {"notion": "Diagramme circulaire", "essentiel": "Angle = fréquence × 360°"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces caractères : âge, sport préféré, taille, couleur des yeux, note en mathématiques, quartier d’habitation.",
    "donnees": {"categories": {"quantitatif": "Quantitatif", "qualitatif": "Qualitatif"}},
    "reponse": {"quantitatif": ["âge", "taille", "note en mathématiques"], "qualitatif": ["sport préféré", "couleur des yeux", "quartier d’habitation"]},
    "corrige": "Quantitatifs (mesurés par un nombre) : âge, taille, note. Qualitatifs : sport préféré, couleur des yeux, quartier.",
    "indice": "Peut-on mesurer ce caractère par un nombre ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Notes d’un devoir : 8 (effectif 2), 10 (effectif 5), 12 (effectif 8), 14 (effectif 4), 16 (effectif 1). Calcule l’effectif total, puis la moyenne.",
    "donnees": null,
    "reponse": {"effectif_total": 20, "moyenne": 11.7},
    "corrige": "Effectif total : 2 + 5 + 8 + 4 + 1 = 20. Somme : 8 × 2 + 10 × 5 + 12 × 8 + 14 × 4 + 16 × 1 = 16 + 50 + 96 + 56 + 16 = 234. Moyenne : 234 ÷ 20 = 11,7.",
    "indice": "Multiplie chaque note par son effectif, additionne, puis divise par l’effectif total."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Dans une classe de 40 élèves, 10 pratiquent le football. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La fréquence des footballeurs est :", "choix": ["10 %", "25 %", "40 %"]},
      {"q": "Dans un diagramme circulaire, l’angle du secteur « football » mesure :", "choix": ["90°", "36°", "100°"]},
      {"q": "Le mode d’une série est :", "choix": ["la valeur la plus grande", "la valeur de plus grand effectif", "la moyenne"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. 10 ÷ 40 = 0,25 = 25 %. 2. 0,25 × 360° = 90°. 3. Le mode est la valeur de plus grand effectif.",
    "indice": "Angle = fréquence × 360°."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Âges des joueurs d’une équipe : 13 ans (effectif 4), 14 ans (effectif 6), 15 ans (effectif 7), 16 ans (effectif 3). Donne l’effectif cumulé croissant de 14 ans, puis celui de 15 ans.",
    "donnees": null,
    "reponse": {"cumule_14": 10, "cumule_15": 17},
    "corrige": "Effectif cumulé de 14 ans : 4 + 6 = 10. Effectif cumulé de 15 ans : 4 + 6 + 7 = 17.",
    "indice": "Additionne les effectifs des âges inférieurs ou égaux."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la série des âges de l’exercice précédent (13 ans : 4 ; 14 ans : 6 ; 15 ans : 7 ; 16 ans : 3), donne le mode, calcule l’âge moyen, et dis combien de joueurs ont au plus 15 ans.",
    "donnees": null,
    "reponse": null,
    "corrige": "Mode : 15 ans (effectif 7, le plus grand). Effectif total : 20. Somme : 13 × 4 + 14 × 6 + 15 × 7 + 16 × 3 = 52 + 84 + 105 + 48 = 289. Âge moyen : 289 ÷ 20 = 14,45 ans. Joueurs d’au plus 15 ans : effectif cumulé de 15 ans, soit 17.",
    "indice": "Mode, moyenne pondérée, puis effectif cumulé croissant."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 26) ; Sunudaara, « Statistique, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les classes et l’histogramme sont-ils au programme de 4ème ou seulement de 3ème ?",
  "Un schéma à dessiner (diagramme en bâtons et diagramme circulaire)."
]
```
