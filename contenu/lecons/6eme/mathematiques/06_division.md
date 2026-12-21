# Division des nombres décimaux arithmétiques (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 6 « Division des nombres décimaux arithmétiques » (`chapitre_id` 854, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La division des nombres décimaux

## Objectifs

- Effectuer une division euclidienne et connaître son vocabulaire
- Calculer un quotient exact ou approché (par défaut, par excès)
- Diviser rapidement par 10, 100, 1 000
- Reconnaître un nombre divisible par 2, 3, 5 ou 9
- Utiliser l’écriture fractionnaire d’un quotient

## Introduction

Une piste d’athlétisme mesure 400 m. Combien de tours fait un coureur de 5 000 m ? On cherche combien de fois 400 « va » dans 5 000 : c’est une **division**. 5 000 ÷ 400 = 12,5 tours.

## Corps

## 1. La division euclidienne

On partage 69 billes entre 5 enfants : chacun en reçoit 13 et il en reste 4.

```
 69 | 5
 19 |----
  4 | 13
```

- 69 est le **dividende**, 5 le **diviseur**, 13 le **quotient**, 4 le **reste**.
- On a toujours : **dividende = diviseur × quotient + reste**, avec **reste < diviseur**. 69 = 5 × 13 + 4.
- Si le reste est nul, la division « tombe juste » : 375 ÷ 3 = 125 (reste 0). On dit que 375 est **divisible** par 3.

## 2. Quotient exact, quotient approché

- On peut continuer la division après la virgule : 125,4 ÷ 4 = **31,35** (quotient **exact**).
- Parfois la division ne s’arrête jamais : 125 ÷ 7 = 17,857 1… On donne alors un **quotient approché** :

| 125 ÷ 7 = 17,857… | par défaut (en dessous) | par excès (au-dessus) |
|---|---|---|
| à l’unité | 17 | 18 |
| au dixième | 17,8 | 17,9 |
| au centième | 17,85 | 17,86 |

- **Diviser par 10, 100, 1 000** : on déplace la virgule de 1, 2 ou 3 rangs vers la **gauche**. 2 009 ÷ 100 = 20,09.
- Le quotient ne change pas si on multiplie le dividende et le diviseur par le même nombre : 734,32 ÷ 26,3 = 7 343,2 ÷ 263. C’est ainsi qu’on se ramène à un **diviseur entier**.

## 3. Critères de divisibilité

Un nombre entier est divisible :
- par **2** si son chiffre des unités est 0, 2, 4, 6 ou 8 ;
- par **5** si son chiffre des unités est 0 ou 5 ;
- par **3** si la **somme de ses chiffres** est divisible par 3 ;
- par **9** si la **somme de ses chiffres** est divisible par 9.

> 810 : unités 0, donc divisible par 2 et par 5 ; 8 + 1 + 0 = 9, donc divisible par 3 et par 9.

## 4. L’écriture fractionnaire

Le quotient de a par b (b ≠ 0) peut s’écrire **a/b**. a est le **numérateur**, b le **dénominateur**.

- 3/4 = 3 ÷ 4 = **0,75** ; 23/8 = 2,875.
- Un décimal peut s’écrire en fraction : 7,25 = 725/100 ; 0,045 = 45/1 000.
- Prendre une fraction d’un nombre : les 3/4 de 4 200 F, c’est 4 200 ÷ 4 × 3 = **3 150 F**.

## À retenir

```json
[
  {"notion": "Division euclidienne", "essentiel": "Dividende = diviseur × quotient + reste, avec reste < diviseur"},
  {"notion": "Quotient approché", "essentiel": "Par défaut : en dessous ; par excès : au-dessus ; à l’unité, au dixième, au centième"},
  {"notion": "÷ 10, 100, 1 000", "essentiel": "On déplace la virgule de 1, 2 ou 3 rangs vers la gauche"},
  {"notion": "Divisibilité", "essentiel": "Par 2 : unités paires ; par 5 : unités 0 ou 5 ; par 3 ou 9 : somme des chiffres divisible par 3 ou 9"},
  {"notion": "Écriture fractionnaire", "essentiel": "a/b = a ÷ b ; a est le numérateur, b le dénominateur"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Dans la division euclidienne 69 = 5 × 13 + 4, choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le diviseur est :", "choix": ["69", "5", "13"]},
      {"q": "Le reste est :", "choix": ["4", "13", "5"]},
      {"q": "2 009 ÷ 100 =", "choix": ["200,9", "20,09", "2,009"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Le diviseur est 5. 2. Le reste est 4 (il est bien plus petit que 5). 3. 20,09 : la virgule recule de 2 rangs.",
    "indice": "Dividende = diviseur × quotient + reste."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "810 est divisible par 2, par 3, par 5 et par 9.",
      "31 est divisible par 3.",
      "45 est divisible par 5 et par 9.",
      "312 est divisible par 2 et par 3."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : unités 0 et 8 + 1 + 0 = 9. 2. Faux : 3 + 1 = 4. 3. Vrai : unités 5 et 4 + 5 = 9. 4. Vrai : unités 2 et 3 + 1 + 2 = 6.",
    "indice": "Pour 3 et 9, additionne les chiffres."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Effectue 6 110 ÷ 235. 2. Donne le quotient de 96,4 par 34 au dixième près par défaut. 3. Donne le quotient de 117 par 17 au centième près par excès.",
    "donnees": null,
    "reponse": {"6 110 ÷ 235": 26, "96,4 ÷ 34 par défaut au dixième": 2.8, "117 ÷ 17 par excès au centième": 6.89},
    "corrige": "1. 235 × 26 = 6 110 : le quotient est 26, reste 0. 2. 96,4 ÷ 34 = 2,835… ; par défaut au dixième : 2,8. 3. 117 ÷ 17 = 6,882… ; par excès au centième : 6,89.",
    "indice": "Par excès, on prend la valeur juste au-dessus."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. Donne l’écriture décimale de 23/8. 2. Encadre 23/8 par deux entiers consécutifs. 3. Calcule les 3/4 de 4 200 F.",
    "donnees": null,
    "reponse": {"23/8": 2.875, "entier inférieur": 2, "entier supérieur": 3, "3/4 de 4 200 F": 3150},
    "corrige": "1. 23 ÷ 8 = 2,875. 2. 2 < 23/8 < 3. 3. 4 200 ÷ 4 = 1 050 ; 1 050 × 3 = 3 150 F.",
    "indice": "Une fraction, c’est une division : numérateur ÷ dénominateur."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "1. Une piste mesure 400 m. Combien de tours font les coureurs du 5 000 m ? Et ceux du 10 000 m ? 2. Un rallye de 4 620 km est découpé en étapes de 140 km. Combien y a-t-il d’étapes ?",
    "donnees": null,
    "reponse": {"tours pour 5 000 m": 12.5, "tours pour 10 000 m": 25, "étapes": 33},
    "corrige": "1. 5 000 ÷ 400 = 12,5 tours ; 10 000 ÷ 400 = 25 tours. 2. 4 620 ÷ 140 = 33 étapes (140 × 33 = 4 620).",
    "indice": "Cherche combien de fois la longueur d’un tour entre dans la distance."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 21 à 24) ; Sunudaara, « Division des nombres décimaux arithmétiques 6e ».
- Rédaction originale, aucun passage recopié. Les calculs, la divisibilité, la facture de 4 200 F, la piste et le rallye viennent des exercices 1, 4, 7, 10, 15, 19 et 21 du fascicule ; les 69 billes et 125 ÷ 7 viennent de Sunudaara.
- Erreurs de Sunudaara corrigées : les quotients approchés par défaut de 125 ÷ 7 (17,8 ; 17,85 ; 17,857, et non 17,7 ; 17,84 ; 17,856) ; plusieurs arrondis faux dans son tableau ; « 12 × 4/56 = 48/5 » (c’est 48/56).
- Le fascicule donne des fractions illisibles pour la facture (exercice 15) : on a gardé seulement « les 3/4 de 4 200 F ».

## Points à vérifier

```json
[
  "Les critères de divisibilité par 3 et par 9 sont-ils au programme de 6ème, ou seulement en 5ème (multiples et diviseurs) ?",
  "Le cahier traite-t-il la « fraction d’un nombre » dans ce chapitre ?"
]
```
