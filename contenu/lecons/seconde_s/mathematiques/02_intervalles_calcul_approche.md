# Intervalles et calcul approché (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 2 « Intervalles et calcul approché » (`chapitre_id` 519)
- Statut prévu : `a_verifier`

## Titre

Intervalles, encadrements et valeurs approchées

## Objectifs

- Écrire un ensemble de réels sous forme d’intervalle, d’inégalité ou de valeur absolue
- Calculer l’intersection et la réunion de deux intervalles
- Donner une valeur approchée par défaut, par excès, un arrondi, une troncature
- Encadrer le résultat d’un calcul à partir d’encadrements des données

## Introduction

Le diamètre d’un tube à essai mesure « entre 2,4 cm et 2,5 cm » ; un cycliste roule « entre 20 et 50 km/h ». En sciences comme dans la vie, les mesures ne sont jamais exactes : on les connaît par un **encadrement**. Ce chapitre donne les outils pour écrire ces encadrements, les combiner et dire avec quelle **précision** on connaît un résultat.

## Corps

## 1. Les intervalles de ℝ

| Intervalle | Inégalité | Représentation |
|---|---|---|
| [a ; b] | a ≤ x ≤ b | segment fermé aux deux bouts |
| ]a ; b[ | a < x < b | ouvert aux deux bouts |
| [a ; b[ | a ≤ x < b | semi-ouvert |
| [a ; +∞[ | x ≥ a | demi-droite fermée |
| ]−∞ ; b[ | x < b | demi-droite ouverte |

Le crochet est toujours **ouvert** du côté de +∞ et de −∞. ℝ = ]−∞ ; +∞[.

- **Intersection** A ∩ B : les réels qui sont dans A **et** dans B. *Exemple :* [−2 ; 5] ∩ [1 ; 8] = [1 ; 5].
- **Réunion** A ∪ B : les réels qui sont dans A **ou** dans B. *Exemple :* [−2 ; 5] ∪ [1 ; 8] = [−2 ; 8].

## 2. Intervalles et valeur absolue

Pour r > 0, **|x − a| ≤ r ⇔ x ∈ [a − r ; a + r]** : la distance de x à a est au plus r. Le point a est le **centre** de l’intervalle, r son **rayon**.

- |x − 3| < 2 ⇔ x ∈ ]1 ; 5[ ;
- |x + 1| ≤ 3 ⇔ |x − (−1)| ≤ 3 ⇔ x ∈ [−4 ; 2] ;
- |x − 2| ≥ 1 ⇔ x ∈ ]−∞ ; 1] ∪ [3 ; +∞[.

Inversement, l’intervalle [a ; b] a pour centre (a + b)/2 et pour rayon (b − a)/2.

## 3. Encadrements et valeurs approchées

- Un **encadrement** de x est une double inégalité a ≤ x ≤ b ; son **amplitude** est b − a.
- Si a ≤ x ≤ a + ε, a est une **valeur approchée de x à ε près par défaut**, a + ε une valeur approchée **par excès**.
- La **troncature** à 10⁻ⁿ garde n décimales sans arrondir ; l’**arrondi** à 10⁻ⁿ choisit la valeur la plus proche.

*Exemple :* x = 2,718 3. Troncature à 10⁻² : 2,71. Arrondi à 10⁻² : 2,72. Encadrement à 10⁻² : 2,71 ≤ x ≤ 2,72.

## 4. Calcul avec des encadrements

On applique les règles de l’ordre (chapitre « Calcul dans ℝ ») :

- on **additionne** des encadrements de même sens ;
- pour une **différence**, on encadre d’abord −y ;
- pour un **produit** de nombres **positifs**, on multiplie membre à membre ;
- pour un **inverse** de nombres positifs, on inverse et on **change le sens**.

*Exemple du tube.* Diamètre entre 2,4 et 2,5 cm, donc rayon r entre 1,2 et 1,25 cm ; hauteur h entre 6,2 et 6,3 cm ; on prend π ≈ 3,14. V = π r² h. Alors 3,14 × 1,44 × 6,2 ≤ V ≤ 3,14 × 1,562 5 × 6,3, soit **28,03 ≤ V ≤ 30,91** (en cm³, au centième). L’amplitude, environ 2,88 cm³, montre que le volume est connu de façon assez imprécise.

*Exemple du cycliste.* 50 km à une vitesse comprise entre 20 et 50 km/h : la durée t = 50/v vérifie 50/50 ≤ t ≤ 50/20, soit 1 h ≤ t ≤ 2,5 h. Parti à 8 h, il arrive entre **9 h et 10 h 30**.

## À retenir

```json
[
  {"notion": "Intervalles", "essentiel": "[a ; b] fermé, ]a ; b[ ouvert ; crochet toujours ouvert en +∞ et −∞"},
  {"notion": "Intersection, réunion", "essentiel": "A ∩ B : dans A et dans B ; A ∪ B : dans A ou dans B"},
  {"notion": "Valeur absolue", "essentiel": "|x − a| ≤ r ⇔ x ∈ [a − r ; a + r] (centre a, rayon r)"},
  {"notion": "Approximations", "essentiel": "Par défaut, par excès ; la troncature coupe, l’arrondi prend la valeur la plus proche"},
  {"notion": "Calcul", "essentiel": "Encadrer une somme, une différence (via −y), un produit de positifs, un inverse (sens changé)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque condition à l’ensemble des réels x qui la vérifient.",
    "donnees": {
      "gauche": ["|x − 3| < 2", "|x + 1| ≤ 3", "|x| ≤ 3", "|x − 2| ≥ 1"],
      "droite": ["[−4 ; 2]", "]−∞ ; 1] ∪ [3 ; +∞[", "]1 ; 5[", "[−3 ; 3]"]
    },
    "reponse": {"|x − 3| < 2": "]1 ; 5[", "|x + 1| ≤ 3": "[−4 ; 2]", "|x| ≤ 3": "[−3 ; 3]", "|x − 2| ≥ 1": "]−∞ ; 1] ∪ [3 ; +∞["},
    "corrige": "|x − 3| < 2 : centre 3, rayon 2, inégalité stricte : ]1 ; 5[. |x + 1| ≤ 3 : centre −1, rayon 3 : [−4 ; 2]. |x| ≤ 3 : [−3 ; 3]. |x − 2| ≥ 1 : x est à au moins 1 de 2 : ]−∞ ; 1] ∪ [3 ; +∞[.",
    "indice": "|x − a| est la distance de x à a."
  },
  {
    "type": "calcul",
    "niveau": "je_connais",
    "enonce": "Écris [−2 ; 5] ∩ [1 ; 8] sous la forme [p ; q]. Donne p et q.",
    "donnees": null,
    "reponse": {"p": 1, "q": 5},
    "corrige": "Les réels communs aux deux intervalles vont de 1 à 5 : [−2 ; 5] ∩ [1 ; 8] = [1 ; 5].",
    "indice": "Représente les deux intervalles sur une même droite."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un tube cylindrique a un diamètre compris entre 2,4 cm et 2,5 cm ; la hauteur de l’acide est comprise entre 6,2 cm et 6,3 cm. Avec π ≈ 3,14, encadre le volume V de l’acide (en cm³, au centième) : Vmin ≤ V ≤ Vmax.",
    "donnees": null,
    "reponse": {"Vmin": 28.03, "Vmax": 30.91},
    "corrige": "Le rayon est compris entre 1,2 et 1,25 cm. V = π r² h. Vmin = 3,14 × 1,2² × 6,2 = 3,14 × 1,44 × 6,2 ≈ 28,03 cm³. Vmax = 3,14 × 1,25² × 6,3 = 3,14 × 1,562 5 × 6,3 ≈ 30,91 cm³.",
    "indice": "Le rayon est la moitié du diamètre ; tous les nombres sont positifs."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La troncature à 10⁻² de 2,718 est 2,71.",
      "L’arrondi à 10⁻² de 2,718 est 2,72.",
      "[1 ; 3] ∪ [2 ; 5] = [1 ; 5].",
      "x ∈ ]−1 ; 1[ équivaut à |x| ≤ 1."
    ]},
    "reponse": [true, true, true, false],
    "corrige": "1. Vrai : on coupe après la 2e décimale. 2. Vrai : 2,718 est plus proche de 2,72 que de 2,71. 3. Vrai. 4. Faux : x ∈ ]−1 ; 1[ équivaut à |x| < 1 (inégalité stricte).",
    "indice": "Attention aux crochets ouverts et fermés."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un cycliste parcourt 50 km à une vitesse comprise entre 20 km/h et 50 km/h. Il part à 8 h. Entre quelles heures arrive-t-il ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "La durée est t = 50/v. On a 20 ≤ v ≤ 50 ; les nombres sont positifs, donc en passant à l’inverse le sens change : 1/50 ≤ 1/v ≤ 1/20. En multipliant par 50 : 1 ≤ t ≤ 2,5. La durée est comprise entre 1 h et 2 h 30. Parti à 8 h, le cycliste arrive entre 9 h et 10 h 30.",
    "indice": "Exprime la durée en fonction de la vitesse, puis encadre 1/v."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiche de TD « Intervalles et calcul approché » du lycée de Louga (2nde S, 2012-2013), dont viennent les situations du tube et du cycliste ; Sunudaara, cours « Calcul dans ℝ » (partie distance et intervalles). Aucun cours rédigé trouvé pour ce chapitre : plan et contenu d’après le programme et les connaissances usuelles.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le chapitre est-il traité à part en classe ou fusionné avec « Calcul dans ℝ » ?",
  "Les notions de centre et de rayon d’un intervalle, et de précision d’un calcul approché, sont-elles exigées ?"
]
```
