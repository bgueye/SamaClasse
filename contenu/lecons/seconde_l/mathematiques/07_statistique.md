# Statistique (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 7 « Statistique » (`chapitre_id` 118)
- Statut prévu : `a_verifier`

## Titre

Organiser une série statistique et calculer ses paramètres

## Objectifs

- Connaître le vocabulaire de la statistique et distinguer caractère discret et caractère continu
- Calculer effectifs, fréquences et effectifs cumulés, et regrouper des données en classes
- Représenter une série par un diagramme ou un histogramme
- Calculer le mode, la moyenne, la médiane et l’étendue, et les interpréter

## Introduction

Le proviseur veut comparer les résultats de deux classes, l’Agence nationale de la statistique (ANSD) recense la population du Sénégal, un club mesure la taille de ses joueurs. Dans chaque cas, on recueille beaucoup de données. La **statistique** permet de les organiser, de les représenter et de les résumer par quelques nombres faciles à comparer.

## Corps

## 1. Vocabulaire

- **Population** : l’ensemble étudié ; **individu** : chaque élément ; **effectif total** : le nombre d’individus.
- **Caractère** : ce que l’on étudie.
  - **qualitatif** : il ne se mesure pas (groupe sanguin, région de naissance) ;
  - **quantitatif discret** : il prend des valeurs isolées, souvent entières (nombre de frères et sœurs, note entière) ;
  - **quantitatif continu** : il peut prendre toutes les valeurs d’un intervalle (taille, masse, durée).

## 2. Effectifs et fréquences

- **Effectif** d’une valeur : nombre d’individus qui ont cette valeur.
- **Fréquence** = effectif ÷ effectif total (souvent en %). La somme des fréquences vaut 1 (100 %).
- **Effectif cumulé croissant** d’une valeur : nombre d’individus dont la valeur est **inférieure ou égale**.

*Exemple : notes de 20 élèves.*

| Note | 6 | 8 | 10 | 12 | 14 | 16 | Total |
|---|---|---|---|---|---|---|---|
| Effectif | 1 | 3 | 5 | 6 | 3 | 2 | 20 |
| Effectif cumulé croissant | 1 | 4 | 9 | 15 | 18 | 20 | |
| Fréquence (%) | 5 | 15 | 25 | 30 | 15 | 10 | 100 |

## 3. Regroupement en classes

Pour un caractère continu, on regroupe les valeurs en **classes** [a ; b[. L’**amplitude** de la classe est b − a ; son **centre** est (a + b) ÷ 2.

*Exemple : tailles de 40 élèves (en cm).*

| Taille | [150 ; 155[ | [155 ; 160[ | [160 ; 165[ | [165 ; 170[ | [170 ; 175[ | Total |
|---|---|---|---|---|---|---|
| Effectif | 4 | 10 | 14 | 8 | 4 | 40 |
| Centre | 152,5 | 157,5 | 162,5 | 167,5 | 172,5 | |

## 4. Représentations

- **Diagramme en bâtons** : caractère discret ; hauteur des bâtons proportionnelle aux effectifs.
- **Diagramme circulaire** : angle d’un secteur = fréquence × 360°.
- **Histogramme** : caractère continu regroupé en classes ; des rectangles accolés. Quand les classes ont la même amplitude, la hauteur de chaque rectangle est proportionnelle à l’effectif.
- **Polygone des effectifs cumulés croissants** : on place les points (borne supérieure de chaque classe ; effectif cumulé) et on les relie.

*[Schéma : histogramme des tailles des 40 élèves, cinq rectangles accolés de 150 à 175 cm, de hauteurs 4, 10, 14, 8 et 4]*

## 5. Paramètres de position

- **Mode** : la valeur de plus grand effectif (pour des classes : la **classe modale**). *Notes :* 12. *Tailles :* [160 ; 165[.
- **Moyenne** : x̄ = (somme des valeurs × effectifs) ÷ effectif total. Pour des classes, on utilise les **centres**.
  - *Notes :* (6 + 24 + 50 + 72 + 42 + 32) ÷ 20 = 226 ÷ 20 = **11,3**.
  - *Tailles :* (4 × 152,5 + 10 × 157,5 + 14 × 162,5 + 8 × 167,5 + 4 × 172,5) ÷ 40 = 6 490 ÷ 40 = **162,25 cm**.
- **Médiane** : la valeur qui partage la série **rangée dans l’ordre croissant** en deux groupes de même effectif. Pour 20 valeurs, c’est la moyenne de la 10ᵉ et de la 11ᵉ. *Notes :* d’après les effectifs cumulés, la 10ᵉ et la 11ᵉ note valent 12 : médiane **12**.

## 6. Paramètre de dispersion : l’étendue

L’**étendue** est la différence entre la plus grande et la plus petite valeur. *Notes :* 16 − 6 = **10**.

Deux séries peuvent avoir la même moyenne et des étendues très différentes : l’étendue indique si les valeurs sont **regroupées** ou **dispersées**.

## À retenir

```json
[
  {"notion": "Caractère", "essentiel": "Qualitatif, quantitatif discret (valeurs isolées) ou continu (regroupé en classes)"},
  {"notion": "Fréquence", "essentiel": "Effectif ÷ effectif total ; somme des fréquences = 100 %"},
  {"notion": "Moyenne", "essentiel": "Somme des valeurs × effectifs ÷ effectif total ; centres des classes pour des données groupées"},
  {"notion": "Médiane", "essentiel": "Valeur qui partage la série rangée en deux groupes de même effectif"},
  {"notion": "Mode et étendue", "essentiel": "Mode : valeur (ou classe) de plus grand effectif ; étendue : plus grande valeur − plus petite"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces caractères : nombre de frères et sœurs, taille, groupe sanguin, temps de parcours jusqu’au lycée, nombre de buts marqués, région de naissance.",
    "donnees": {"categories": {"discret": "Quantitatif discret", "continu": "Quantitatif continu", "qualitatif": "Qualitatif"}},
    "reponse": {"discret": ["nombre de frères et sœurs", "nombre de buts marqués"], "continu": ["taille", "temps de parcours jusqu’au lycée"], "qualitatif": ["groupe sanguin", "région de naissance"]},
    "corrige": "Discrets (valeurs isolées) : nombre de frères et sœurs, nombre de buts. Continus (toutes les valeurs d’un intervalle) : taille, temps de parcours. Qualitatifs : groupe sanguin, région de naissance.",
    "indice": "Un caractère continu peut prendre n’importe quelle valeur, même décimale."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Notes d’un devoir : 8 (effectif 2), 10 (effectif 4), 12 (effectif 7), 14 (effectif 5), 16 (effectif 2). Calcule l’effectif total et la moyenne.",
    "donnees": null,
    "reponse": {"effectif_total": 20, "moyenne": 12.1},
    "corrige": "Effectif total : 2 + 4 + 7 + 5 + 2 = 20. Somme : 16 + 40 + 84 + 70 + 32 = 242. Moyenne : 242 ÷ 20 = 12,1.",
    "indice": "Multiplie chaque note par son effectif."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Pour la même série (8 : 2 ; 10 : 4 ; 12 : 7 ; 14 : 5 ; 16 : 2), calcule la médiane et l’étendue.",
    "donnees": null,
    "reponse": {"mediane": 12, "etendue": 8},
    "corrige": "Effectifs cumulés : 2, 6, 13, 18, 20. Il y a 20 notes : la médiane est la moyenne de la 10ᵉ et de la 11ᵉ, qui valent toutes deux 12 (de la 7ᵉ à la 13ᵉ, les notes valent 12). Médiane : 12. Étendue : 16 − 8 = 8.",
    "indice": "Utilise les effectifs cumulés croissants pour trouver la 10ᵉ et la 11ᵉ valeur."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Durées de trajet de 25 élèves (en minutes) : [0 ; 10[ : 5 élèves ; [10 ; 20[ : 12 élèves ; [20 ; 30[ : 8 élèves. Calcule la durée moyenne (avec les centres des classes) et la fréquence en % de la classe [10 ; 20[.",
    "donnees": null,
    "reponse": {"moyenne": 16.2, "frequence_pourcent": 48},
    "corrige": "Centres : 5, 15 et 25. Somme : 5 × 5 + 15 × 12 + 25 × 8 = 25 + 180 + 200 = 405. Moyenne : 405 ÷ 25 = 16,2 minutes. Fréquence de [10 ; 20[ : 12 ÷ 25 = 0,48, soit 48 %.",
    "indice": "Le centre de [a ; b[ est (a + b) ÷ 2."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la classe A, les quatre notes d’un élève sont 10, 10, 10, 10 ; dans la classe B, celles d’un autre élève sont 4, 8, 12, 16. Calcule la moyenne et l’étendue de chaque série. Que montre cette comparaison ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Série A : moyenne 40 ÷ 4 = 10, étendue 10 − 10 = 0. Série B : moyenne (4 + 8 + 12 + 16) ÷ 4 = 40 ÷ 4 = 10, étendue 16 − 4 = 12. Les deux élèves ont la même moyenne, mais le premier est très régulier alors que les notes du second sont très dispersées. La moyenne seule ne suffit pas pour décrire une série : il faut aussi un paramètre de dispersion comme l’étendue.",
    "indice": "Compare d’abord les moyennes, puis les étendues."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiche de TD de Seconde L « Statistique » ; Sunudaara, cours de Seconde. La fiche n’a pas pu être ouverte.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La variance et l’écart type sont-ils au programme de Seconde L ? Je me suis limité à l’étendue comme paramètre de dispersion.",
  "Le polygone des effectifs cumulés et la médiane d’une série groupée en classes sont-ils attendus ?",
  "Un schéma à dessiner : l’histogramme des tailles des 40 élèves."
]
```
