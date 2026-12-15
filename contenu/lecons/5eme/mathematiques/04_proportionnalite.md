# Proportionnalité (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 4 « Proportionnalité » (`chapitre_id` 629, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Proportionnalité, pourcentages et échelles

## Objectifs

- Reconnaître une situation et un tableau de proportionnalité
- Calculer et utiliser un coefficient de proportionnalité
- Partager une somme proportionnellement à des nombres
- Calculer un pourcentage
- Utiliser l’échelle d’une carte ou d’un plan

## Introduction

Un litre de gasoil coûte 590 F. Deux litres coûtent 1 180 F, dix litres 5 900 F : le prix payé est **proportionnel** au nombre de litres. Beaucoup de situations de la vie courante se traitent ainsi : prix, recettes, cartes, remises.

## Corps

## 1. Grandeurs proportionnelles

> Deux grandeurs sont **proportionnelles** quand on obtient les valeurs de l’une en **multipliant** les valeurs de l’autre par un **même nombre**, appelé **coefficient de proportionnalité**.

- Le périmètre d’un carré est proportionnel à son côté : P = 4 × c (coefficient 4).
- L’aire d’un carré n’est **pas** proportionnelle à son côté : un côté de 2 donne une aire de 4, un côté de 10 une aire de 100 ; on ne multiplie pas toujours par le même nombre.

## 2. Tableau de proportionnalité

| Litres de gasoil | 1 | 3 | 6 | 10 |
|---|---|---|---|---|
| Prix (F) | 590 | 1 770 | 3 540 | 5 900 |

On passe de la première ligne à la deuxième en multipliant par **590** : c’est le coefficient.

**Reconnaître un tableau de proportionnalité :** on divise chaque nombre de la deuxième ligne par celui de la première. Si on trouve toujours le même quotient, le tableau est un tableau de proportionnalité.

**Compléter un tableau :** on multiplie par le coefficient ou, pour revenir à la première ligne, on divise. Combien de litres pour 6 785 F ? 6 785 ÷ 590 = **11,5 litres**.

## 3. Partage proportionnel

Un entrepreneur partage une prime de 110 000 F entre trois employés, proportionnellement à leurs salaires : 50 000 F, 80 000 F et 90 000 F.

- Somme des salaires : 220 000 F. Chaque employé reçoit 110 000 / 220 000 = **0,5 F par franc de salaire**.
- Parts : 25 000 F, 40 000 F et 45 000 F (total 110 000 F).

## 4. Pourcentages

> **x %** signifie **x pour 100**, c’est-à-dire x/100.

- Prendre 15 % de 8 000 F : 15/100 × 8 000 = **1 200 F**.
- Calculer un pourcentage : sur 40 élèves, 6 sont absents ; 6/40 = 0,15 = 15/100, soit **15 %** d’absents et donc 85 % de présents.
- Une baisse de 25 F sur un prix de 400 F représente 25/400 = 0,0625, soit **6,25 %**.

## 5. Échelles

Sur une carte ou un plan, les longueurs sont proportionnelles aux longueurs réelles. Le coefficient est l’**échelle** :

> **échelle = distance sur le plan ÷ distance réelle** (les deux dans la même unité).

- Une échelle de 1/50 000 signifie que 1 cm sur la carte représente 50 000 cm, soit 500 m, dans la réalité.
- Sur une carte, 15 km sont représentés par 6 cm : 15 km = 1 500 000 cm et 6 / 1 500 000 = **1/250 000**.

## À retenir

```json
[
  {"notion": "Proportionnalité", "essentiel": "On passe d’une grandeur à l’autre en multipliant toujours par le même nombre, le coefficient"},
  {"notion": "Tableau", "essentiel": "Tous les quotients deuxième ligne ÷ première ligne sont égaux"},
  {"notion": "Partage proportionnel", "essentiel": "On divise la somme à partager par le total des nombres, puis on multiplie par chacun"},
  {"notion": "Pourcentage", "essentiel": "x % = x/100 ; prendre x % d’une quantité, c’est la multiplier par x/100"},
  {"notion": "Échelle", "essentiel": "Échelle = distance sur le plan ÷ distance réelle, dans la même unité"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Ces situations sont-elles des situations de proportionnalité ?",
    "donnees": {"affirmations": [
      "Le prix payé et le nombre de litres de gasoil achetés.",
      "Le périmètre d’un carré et la longueur de son côté.",
      "L’aire d’un carré et la longueur de son côté.",
      "La taille d’un enfant et son âge."
    ]},
    "reponse": [true, true, false, false],
    "corrige": "1. Oui : prix = 590 × litres. 2. Oui : P = 4 × c. 3. Non : l’aire vaut c × c. 4. Non : un enfant ne grandit pas toujours de la même façon chaque année.",
    "indice": "Demande-toi si l’on multiplie toujours par le même nombre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un litre de gasoil coûte 590 F. Calcule le prix de 3,4 litres, puis le nombre de litres achetés avec 20 650 F.",
    "donnees": null,
    "reponse": {"prix de 3,4 L": 2006, "litres pour 20 650 F": 35},
    "corrige": "3,4 × 590 = 2 006 F. 20 650 ÷ 590 = 35 litres.",
    "indice": "Pour revenir au nombre de litres, divise par le prix d’un litre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un entrepreneur partage une prime de 110 000 F entre trois employés proportionnellement à leurs salaires : 50 000 F, 80 000 F et 90 000 F. Combien reçoit chacun ?",
    "donnees": null,
    "reponse": {"premier": 25000, "deuxième": 40000, "troisième": 45000},
    "corrige": "Total des salaires : 220 000 F. Coefficient : 110 000 / 220 000 = 0,5. Parts : 0,5 × 50 000 = 25 000 F ; 0,5 × 80 000 = 40 000 F ; 0,5 × 90 000 = 45 000 F. Vérification : 25 000 + 40 000 + 45 000 = 110 000.",
    "indice": "Divise d’abord la prime par le total des salaires."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. La piste entre deux villages mesure 1 850 m. Quelle est sa longueur en cm sur une carte à l’échelle 1/50 000 ? 2. Un hamburger de 140 g contient 36,4 g de protides. Quel pourcentage de protides contient-il ?",
    "donnees": null,
    "reponse": {"longueur sur la carte cm": 3.7, "pourcentage de protides": 26},
    "corrige": "1. 1 850 m = 185 000 cm ; 185 000 / 50 000 = 3,7 cm. 2. 36,4 / 140 = 0,26 = 26/100, soit 26 %.",
    "indice": "Convertis d’abord la distance réelle en centimètres."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Une boutique de Sandaga baisse de 20 % le prix d’un pagne de 7 500 F. Calcule le montant de la remise, puis le nouveau prix. Sur un autre pagne, le prix passe de 6 000 F à 4 800 F : quel est le pourcentage de baisse ?",
    "donnees": null,
    "reponse": {"remise": 1500, "nouveau prix": 6000, "pourcentage de baisse": 20},
    "corrige": "Remise : 20/100 × 7 500 = 1 500 F. Nouveau prix : 7 500 − 1 500 = 6 000 F. Deuxième pagne : baisse de 1 200 F ; 1 200 / 6 000 = 0,20, soit 20 %.",
    "indice": "Le pourcentage de baisse se calcule par rapport au prix de départ."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 17 à 19) ; Sunudaara, « Proportionnalité, 5e ».
- Rédaction originale, aucun passage recopié. Le gasoil à 590 F, la prime de 110 000 F, la piste de 1 850 m et le hamburger viennent des exercices du fascicule.
- Erreurs de Sunudaara non reprises : dans le tableau de la masse volumique (0,9 kg/dm³), 1,5 dm³ y correspond à « 13,5 kg » au lieu de 1,35 kg ; le pourcentage 50/850 y est arrondi tantôt à 5,8824 %, tantôt à « 5,8825 % ».

## Points à vérifier

```json
[
  "La représentation graphique d’un tableau de proportionnalité (points alignés avec l’origine) est-elle traitée ici, ou au chapitre 6 ?",
  "Le partage proportionnel est-il au programme de 5ème ? Il figure dans le fascicule (exercice 1).",
  "Faut-il parler de vitesse (distance proportionnelle au temps) dès ce chapitre ?"
]
```
