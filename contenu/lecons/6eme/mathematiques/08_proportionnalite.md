# Proportionnalité (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 8 « Proportionnalité » (`chapitre_id` 856, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La proportionnalité

## Objectifs

- Reconnaître une situation de proportionnalité
- Compléter un tableau de proportionnalité
- Calculer un pourcentage simple
- Utiliser l’échelle d’une carte

## Introduction

Pour faire de la confiture, la recette indique 2 kg de sucre pour 3 kg de fruits. Avec 6 kg de fruits, il faut donc 4 kg de sucre : quand la quantité de fruits est multipliée par 2, celle du sucre aussi. On dit que les deux quantités sont **proportionnelles**.

## Corps

## 1. Grandeurs proportionnelles

> Deux grandeurs sont **proportionnelles** quand on passe de l’une à l’autre en **multipliant toujours par le même nombre**. Ce nombre est le **coefficient de proportionnalité**.

- Le périmètre d’un cercle est proportionnel à son diamètre : on multiplie toujours par 3,14.
- La taille d’un enfant n’est **pas** proportionnelle à son âge : à 2 ans il ne mesure pas deux fois sa taille d’1 an.

## 2. Le tableau de proportionnalité

| Diamètre (cm) | 2 | 5 | 7 |
|---|---|---|---|
| Périmètre (cm) | 6,28 | 15,7 | 21,98 |

On passe de la 1re ligne à la 2e en multipliant par **3,14** : c’est le coefficient.

**Reconnaître** un tableau de proportionnalité : on divise chaque nombre de la 2e ligne par celui de la 1re. Si on trouve **toujours le même quotient**, c’est un tableau de proportionnalité.

**Compléter** un tableau :
- en multipliant par le coefficient (et en divisant pour revenir à la 1re ligne) ;
- ou en passant par l’**unité** : 2 kg de sucre pour 3 kg d’abricots, donc pour **1 kg** de sucre il faut 3 ÷ 2 = 1,5 kg d’abricots, et pour 3 kg de sucre, 3 × 1,5 = **4,5 kg** d’abricots ;
- ou en cherchant « combien de fois plus » : 7,5 kg d’abricots, c’est 2,5 fois 3 kg ; il faut donc 2,5 × 2 = **5 kg** de sucre.

## 3. Les pourcentages

> **x %** se lit « x pour cent » et signifie **x pour 100**, c’est-à-dire x/100.

- Prendre 40 % de 60 : 40/100 × 60 = 2 400/100 = **24**.
- Dans un collège de 1 200 élèves, 60 % sont des filles : 60/100 × 1 200 = **720 filles**, donc 480 garçons.

## 4. L’échelle d’une carte

Sur une carte, les distances sont proportionnelles aux distances réelles. L’**échelle** donne le coefficient.

> Une échelle de **1/25 000** signifie que **1 cm** sur la carte représente **25 000 cm**, soit **250 m**, sur le terrain.

- 12 cm sur la carte : 12 × 25 000 = 300 000 cm = **3 km**.
- 1,8 km sur le terrain : 1,8 km = 180 000 cm ; 180 000 ÷ 25 000 = **7,2 cm** sur la carte.

## À retenir

```json
[
  {"notion": "Proportionnalité", "essentiel": "On passe d’une grandeur à l’autre en multipliant toujours par le même nombre : le coefficient"},
  {"notion": "Reconnaître un tableau", "essentiel": "Tous les quotients 2e ligne ÷ 1re ligne sont égaux"},
  {"notion": "Compléter un tableau", "essentiel": "Multiplier par le coefficient, ou passer par l’unité"},
  {"notion": "Pourcentage", "essentiel": "x % de A = x/100 × A ; 40 % de 60 = 24"},
  {"notion": "Échelle", "essentiel": "1/25 000 : 1 cm sur la carte représente 25 000 cm (250 m) sur le terrain"}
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
      "Le prix payé et le nombre de kilos de riz achetés au même prix.",
      "La taille d’un enfant et son âge.",
      "Le périmètre d’un cercle et son diamètre.",
      "Le tableau : 1 → 3 ; 2 → 6 ; 5 → 16."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Oui : on multiplie toujours par le prix d’un kilo. 2. Non. 3. Oui : coefficient 3,14. 4. Non : 3 ÷ 1 = 3 et 6 ÷ 2 = 3, mais 16 ÷ 5 = 3,2.",
    "indice": "Calcule les quotients 2e ligne ÷ 1re ligne."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une recette indique 2 kg de sucre pour 3 kg d’abricots. 1. Quelle quantité d’abricots faut-il pour 3 kg de sucre ? 2. Quelle quantité de sucre faut-il pour 7,5 kg d’abricots ?",
    "donnees": null,
    "reponse": {"abricots pour 3 kg de sucre": 4.5, "sucre pour 7,5 kg d’abricots": 5},
    "corrige": "1. Pour 1 kg de sucre : 3 ÷ 2 = 1,5 kg d’abricots ; pour 3 kg de sucre : 1,5 × 3 = 4,5 kg. 2. 7,5 kg, c’est 2,5 fois 3 kg : il faut 2,5 × 2 = 5 kg de sucre.",
    "indice": "Passe par 1 kg de sucre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Calcule 40 % de 60. 2. Dans un collège de 1 200 élèves, 60 % sont des filles. Combien y a-t-il de filles ? de garçons ?",
    "donnees": null,
    "reponse": {"40 % de 60": 24, "filles": 720, "garçons": 480},
    "corrige": "1. 40/100 × 60 = 24. 2. 60/100 × 1 200 = 720 filles ; 1 200 − 720 = 480 garçons.",
    "indice": "x % d’un nombre, c’est x/100 de ce nombre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une carte est à l’échelle 1/25 000. 1. À quelle distance réelle, en km, correspondent 12 cm sur la carte ? 2. À combien de cm sur la carte correspondent 1,8 km sur le terrain ?",
    "donnees": null,
    "reponse": {"distance réelle en km": 3, "distance sur la carte en cm": 7.2},
    "corrige": "1. 12 × 25 000 = 300 000 cm = 3 000 m = 3 km. 2. 1,8 km = 180 000 cm ; 180 000 ÷ 25 000 = 7,2 cm.",
    "indice": "Travaille en centimètres, puis convertis."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Père Boucar partage de l’argent entre ses trois enfants proportionnellement à leur âge. Modou a 5 ans et reçoit 1 500 F ; Abdou reçoit 2 400 F. La somme des trois âges est 23 ans. Trouve l’âge d’Abdou, l’âge d’Oumou et la somme reçue par Oumou.",
    "donnees": null,
    "reponse": {"âge d’Abdou": 8, "âge d’Oumou": 10, "somme d’Oumou": 3000},
    "corrige": "Pour 1 an : 1 500 ÷ 5 = 300 F. Abdou : 2 400 ÷ 300 = 8 ans. Oumou : 23 − 5 − 8 = 10 ans. Elle reçoit 10 × 300 = 3 000 F. Somme totale : 1 500 + 2 400 + 3 000 = 6 900 F.",
    "indice": "Cherche d’abord combien Père Boucar donne pour une année d’âge."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 29 à 31) ; Nomad Education, 6e Sénégal, « Proportionnalité ». Sunudaara n’a pas de cours pour ce chapitre.
- Rédaction originale, aucun passage recopié. Le tableau diamètre-périmètre, la confiture, le collège de 1 200 élèves, l’échelle 1/25 000 et le partage de Père Boucar viennent des exercices 1, 3, 5, 6 et 9 du fascicule ; 40 % de 60 vient de Nomad.
- Dans le fascicule, l’exercice 3 (« 60 % des élèves qui sont des filles étudient l’allemand ») est ambigu ; il est simplifié ici.

## Points à vérifier

```json
[
  "Les pourcentages et les échelles sont-ils traités en 6ème, ou seulement en 5ème ?",
  "Le cahier traite-t-il la représentation graphique d’une situation de proportionnalité en 6ème (exercices 7 et 8 du fascicule) ?"
]
```
