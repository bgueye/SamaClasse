# Rangement des nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 4 « Rangement des nombres décimaux arithmétiques » (`chapitre_id` 852, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Comparer, ranger et encadrer des nombres décimaux

## Objectifs

- Comparer deux nombres décimaux
- Utiliser les symboles <, >, ≤ et ≥
- Ranger des nombres dans l’ordre croissant ou décroissant
- Encadrer un nombre décimal

## Introduction

Trois coureurs font 1 km : Daouda en 4,52 min, Samba en 4,67 min, Moussa en 4,5 min. Qui a gagné ? Pour répondre, il faut savoir **comparer** des nombres décimaux… sans se laisser piéger par le nombre de chiffres !

## Corps

## 1. Comparer deux nombres décimaux

1. On compare d’abord les **parties entières** : le plus grand nombre est celui qui a la plus grande partie entière. 12,9 < 13,01.
2. Si les parties entières sont égales, on compare les chiffres de la partie décimale **rang par rang** : les dixièmes, puis les centièmes, puis les millièmes.

> Comparer 0,235 et 0,25 : on écrit 0,235 et 0,250. Les dixièmes sont égaux (2). Les centièmes : 3 < 5. Donc **0,235 < 0,25**.

Astuce : on peut ajouter des zéros à la fin de la partie décimale pour que les deux nombres aient le même nombre de chiffres après la virgule.

Pour les coureurs : 4,50 < 4,52 < 4,67. **Moussa** a gagné.

## 2. Les symboles

| Symbole | Se lit | Exemple |
|---|---|---|
| < | est inférieur à (plus petit que) | 1,4 < 1,9 |
| > | est supérieur à (plus grand que) | 11,91 > 11,905 |
| ≤ | est inférieur ou égal à | 5,41 ≤ 5,410 |
| ≥ | est supérieur ou égal à | x ≥ 3 |

## 3. Ranger des nombres

- **Ordre croissant** : du plus petit au plus grand, avec <. 12 < 12,01 < 13,45 < 13,9 < 14,07.
- **Ordre décroissant** : du plus grand au plus petit, avec >. 0,8 > 0,69 > 0,45 > 0,30 > 0,27.
- Pour ranger des **longueurs**, on les convertit d’abord dans la **même unité**.

## 4. Sur une droite graduée

Sur une demi-droite graduée, plus un point est loin de l’origine, plus son abscisse est grande. Entre 7 et 8, on place 7,2, puis 7,3, puis 7,6 de gauche à droite.

## 5. Encadrer un nombre

Encadrer un nombre, c’est le placer entre deux nombres plus simples.

| Encadrement de 457,362 | |
|---|---|
| à l’unité près | 457 < 457,362 < 458 |
| au dixième près | 457,3 < 457,362 < 457,4 |
| au centième près | 457,36 < 457,362 < 457,37 |

## À retenir

```json
[
  {"notion": "Comparer", "essentiel": "On compare les parties entières, puis les chiffres après la virgule rang par rang"},
  {"notion": "Zéros ajoutés", "essentiel": "On peut écrire 0,25 = 0,250 pour comparer avec 0,235"},
  {"notion": "Ordre croissant / décroissant", "essentiel": "Croissant : du plus petit au plus grand (<) ; décroissant : du plus grand au plus petit (>)"},
  {"notion": "Même unité", "essentiel": "Pour ranger des mesures, on les convertit dans la même unité"},
  {"notion": "Encadrer", "essentiel": "457 < 457,362 < 458 (unité) ; 457,3 < 457,362 < 457,4 (dixième)"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis le symbole qui convient.",
    "donnees": {"questions": [
      {"q": "0,235 … 0,25", "choix": ["<", ">", "="]},
      {"q": "11,905 … 11,91", "choix": ["<", ">", "="]},
      {"q": "5,41 … 5,410", "choix": ["<", ">", "="]},
      {"q": "1,9 … 1,4", "choix": ["<", ">", "="]}
    ]},
    "reponse": [0, 0, 2, 1],
    "corrige": "1. 0,235 < 0,250. 2. 11,905 < 11,910. 3. 5,41 = 5,410. 4. 1,9 > 1,4.",
    "indice": "Ajoute des zéros pour avoir autant de chiffres après la virgule."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range dans l’ordre croissant : 5,667 ; 5,66 ; 5,6 ; 5,65 ; 5,655 ; 5,689.",
    "donnees": null,
    "reponse": ["5,6", "5,65", "5,655", "5,66", "5,667", "5,689"],
    "corrige": "5,6 < 5,65 < 5,655 < 5,66 < 5,667 < 5,689 (en écrivant 5,600 ; 5,650 ; 5,655 ; 5,660 ; 5,667 ; 5,689).",
    "indice": "Écris tous les nombres avec trois chiffres après la virgule."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range ces longueurs dans l’ordre décroissant : 2 dm ; 21 cm ; 2 401 mm ; 10,42 m ; 0,075 km.",
    "donnees": null,
    "reponse": ["0,075 km", "10,42 m", "2 401 mm", "21 cm", "2 dm"],
    "corrige": "En mètres : 2 dm = 0,2 m ; 21 cm = 0,21 m ; 2 401 mm = 2,401 m ; 10,42 m ; 0,075 km = 75 m. Ordre décroissant : 75 > 10,42 > 2,401 > 0,21 > 0,2.",
    "indice": "Convertis toutes les longueurs en mètres."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Encadre 38,126 par deux entiers consécutifs. 2. Encadre 78,715 au centième près.",
    "donnees": null,
    "reponse": {"entier inférieur": 38, "entier supérieur": 39, "centième inférieur": 78.71, "centième supérieur": 78.72},
    "corrige": "1. 38 < 38,126 < 39. 2. 78,71 < 78,715 < 78,72.",
    "indice": "Au centième près, on garde deux chiffres après la virgule."
  },
  {
    "type": "relier",
    "niveau": "je_reflechis",
    "enonce": "Anta, Malick et Satou ont 150 F, 135 F et 145 F. Malick est moins riche que Satou mais plus riche qu’Anta. Relie chaque enfant à sa somme.",
    "donnees": {"gauche": ["Anta", "Malick", "Satou"], "droite": ["150 F", "145 F", "135 F"]},
    "reponse": {"Anta": "135 F", "Malick": "145 F", "Satou": "150 F"},
    "corrige": "On a Anta < Malick < Satou. En rangeant les sommes : 135 < 145 < 150. Anta a 135 F, Malick 145 F, Satou 150 F.",
    "indice": "Range d’abord les enfants, puis les sommes, dans l’ordre croissant."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 14 à 16) ; Sunudaara, « Rangement des nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Les comparaisons, les rangements, les longueurs, les encadrements et le problème d’Anta, Malick et Satou viennent des exercices 1, 6, 7, 9, 10 et 17 du fascicule. Les temps des coureurs sont inventés.
- Erreurs de Sunudaara non reprises : la correction de l’activité « 4,7 ; 47,1 ; 46,1 » range d’autres nombres (46,9 ; 47 ; 47,1) ; légende « un chiffre après la virgule » pour un encadrement au centième.

## Points à vérifier

```json
[
  "Le cahier utilise-t-il les symboles ≤ et ≥ en 6ème ?",
  "Les conversions de longueurs (exercice 3) sont-elles déjà revues à ce moment de l’année ?"
]
```
