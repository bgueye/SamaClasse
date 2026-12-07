# Statistique (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 5 « Statistique » (`chapitre_id` 320, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Organiser et résumer une série statistique

## Objectifs

- Regrouper des données en classes et calculer effectifs et fréquences
- Calculer des effectifs cumulés et des fréquences cumulées
- Calculer la moyenne d’une série regroupée en classes
- Déterminer la classe modale
- Représenter une série par un histogramme ou un diagramme

## Introduction

Une enquête relève la taille de 18 élèves : 1,41 m ; 1,93 m ; 1,72 m… Une longue liste de nombres est difficile à lire. La **statistique** apprend à **ranger** ces données dans un tableau, à les **représenter** par un graphique et à les **résumer** par quelques nombres, comme la moyenne.

## Corps

## 1. Vocabulaire

- **Population** : l’ensemble étudié (les élèves d’une classe) ; chaque élément est un **individu**.
- **Caractère** : ce que l’on étudie (la taille, la note, la couleur préférée). Il est **quantitatif** s’il se mesure par un nombre, **qualitatif** sinon.
- **Effectif** d’une valeur : le nombre d’individus qui ont cette valeur. **Effectif total** N : le nombre d’individus.
- **Fréquence** d’une valeur : effectif de la valeur ÷ effectif total. On l’écrit en fraction, en décimal ou en **pourcentage** (× 100).

## 2. Regroupement en classes

Quand les valeurs sont nombreuses et différentes, on les regroupe en **classes** (intervalles) de même amplitude.

- La classe **[1,50 ; 1,70[** contient les tailles t telles que 1,50 ≤ t < 1,70.
- Son **amplitude** est 1,70 − 1,50 = 0,20.
- Son **centre** est (1,50 + 1,70)/2 = **1,60**.

*Exemple :* tailles de 18 élèves.

| Classe (m) | [1,30 ; 1,50[ | [1,50 ; 1,70[ | [1,70 ; 1,90[ | [1,90 ; 2,10[ |
|---|---|---|---|---|
| Effectif | 1 | 9 | 7 | 1 |
| Fréquence (%) | 5,6 | 50 | 38,9 | 5,6 |

## 3. Effectifs et fréquences cumulés

L’**effectif cumulé croissant** d’une classe est la somme des effectifs de cette classe et de toutes les classes **précédentes**.

| Classe | [1,30 ; 1,50[ | [1,50 ; 1,70[ | [1,70 ; 1,90[ | [1,90 ; 2,10[ |
|---|---|---|---|---|
| Effectif cumulé croissant | 1 | 10 | 17 | 18 |

*Lecture :* 10 élèves mesurent moins de 1,70 m. Le dernier effectif cumulé est toujours l’**effectif total**.

## 4. Moyenne et classe modale

**Moyenne d’une série regroupée en classes :** on remplace chaque classe par son **centre** :

> **Moyenne = (n₁ × c₁ + n₂ × c₂ + … + nₚ × cₚ) ÷ N**

où les nᵢ sont les effectifs, les cᵢ les centres et N l’effectif total.

*Exemple :* (1 × 1,40 + 9 × 1,60 + 7 × 1,80 + 1 × 2,00) ÷ 18 = 30,4 ÷ 18 ≈ **1,69 m**.

> **NB :** c’est une **valeur approchée** : on suppose que les valeurs de chaque classe sont réparties autour du centre.

La **classe modale** est la classe qui a le **plus grand effectif** : ici **[1,50 ; 1,70[**.

## 5. Représentations graphiques

- **Histogramme** (série en classes) : des rectangles accolés, un par classe ; pour des classes de même amplitude, la **hauteur** est proportionnelle à l’effectif.
- **Diagramme en bâtons** (valeurs isolées) : un bâton par valeur, de hauteur égale à l’effectif.
- **Diagramme circulaire** : chaque secteur a un **angle** proportionnel à l’effectif : angle = fréquence × 360°.

*Exemple :* une classe de fréquence 25 % est représentée par un secteur de 0,25 × 360° = **90°**.

*[Schéma : histogramme des tailles, quatre rectangles accolés]*

## À retenir

```json
[
  {"notion": "Fréquence", "essentiel": "Effectif de la valeur ÷ effectif total ; en pourcentage, × 100"},
  {"notion": "Classe", "essentiel": "[a ; b[ : amplitude b − a, centre (a + b)/2"},
  {"notion": "Effectif cumulé croissant", "essentiel": "Somme des effectifs de la classe et des classes précédentes ; le dernier vaut N"},
  {"notion": "Moyenne", "essentiel": "Somme des produits effectif × centre, divisée par l’effectif total"},
  {"notion": "Classe modale", "essentiel": "La classe qui a le plus grand effectif"},
  {"notion": "Diagramme circulaire", "essentiel": "Angle du secteur = fréquence × 360°"}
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
      {"q": "Le centre de la classe [22 ; 30[ est :", "choix": ["11", "26", "23,5"]},
      {"q": "Une classe de fréquence 20 % correspond à un secteur de :", "choix": ["20°", "72°", "180°"]},
      {"q": "Le dernier effectif cumulé croissant est égal à :", "choix": ["l’effectif total", "la moyenne", "l’effectif de la classe modale"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. (22 + 30)/2 = 26. 2. 0,20 × 360° = 72°. 3. Il additionne tous les effectifs : c’est l’effectif total.",
    "indice": "Relis « Classe » et « Diagramme circulaire » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Notes de 25 élèves : de 1 à 4 : 0 élève ; de 5 à 9 : 9 élèves ; de 10 à 14 : 10 élèves ; de 15 à 20 : 6 élèves. Calcule le pourcentage d’élèves qui ont entre 5 et 9.",
    "donnees": null,
    "reponse": {"pourcentage": 36},
    "corrige": "Fréquence = 9 ÷ 25 = 0,36, soit 36 %.",
    "indice": "Divise l’effectif de la classe par l’effectif total, puis multiplie par 100."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Effectifs de quatre classes d’âge : 4 ; 7 ; 6 ; 3. Donne, dans l’ordre, les quatre effectifs cumulés croissants.",
    "donnees": null,
    "reponse": ["4", "11", "17", "20"],
    "corrige": "4 ; 4 + 7 = 11 ; 11 + 6 = 17 ; 17 + 3 = 20 (l’effectif total).",
    "indice": "Ajoute à chaque fois l’effectif de la classe au total précédent."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Masses de 20 sacs : [40 ; 44[ : 5 sacs ; [44 ; 48[ : 8 sacs ; [48 ; 52[ : 7 sacs. Calcule la masse moyenne (en kg) à partir des centres des classes.",
    "donnees": null,
    "reponse": {"moyenne_kg": 46.4},
    "corrige": "Centres : 42, 46 et 50. Moyenne = (5 × 42 + 8 × 46 + 7 × 50) ÷ 20 = (210 + 368 + 350) ÷ 20 = 928 ÷ 20 = 46,4 kg.",
    "indice": "Calcule le centre de chaque classe, multiplie par l’effectif, additionne, puis divise par 20."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans une série de notes, la classe modale est [10 ; 14[ et la moyenne vaut 11,5. Awa dit : « La moitié de la classe a au moins 11,5. » A-t-elle raison ? Explique.",
    "donnees": null,
    "reponse": null,
    "corrige": "Pas forcément. La moyenne ne dit pas combien d’élèves sont au-dessus ou en dessous d’elle : quelques notes très faibles ou très fortes la déplacent. Pour savoir combien d’élèves ont au moins une note, on utilise les effectifs cumulés.",
    "indice": "La moyenne résume la série en un nombre, mais ne partage pas forcément les élèves en deux moitiés."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Statistique » : classes, centres, pourcentages, moyenne, classe modale) ;
  [Sunudaara, Statistique 3e](https://www.sunudaara.com/mathematiques/statistique-3e).
- Rédaction originale, aucun passage recopié. Données des tailles et des notes reprises d’exercices du fascicule.

## Points à vérifier

```json
[
  "Le programme de 3ème demande-t-il les effectifs cumulés décroissants et la médiane ?",
  "Un schéma à dessiner (histogramme)."
]
```
