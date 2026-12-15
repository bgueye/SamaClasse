# Nombres décimaux relatifs (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 5 « Nombres décimaux relatifs » (`chapitre_id` 630, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les nombres décimaux relatifs et leurs opérations

## Objectifs

- Placer un nombre relatif sur une droite graduée, donner son opposé et sa valeur absolue
- Comparer et ranger des nombres relatifs
- Additionner, soustraire, multiplier et diviser des nombres relatifs
- Résoudre des équations et des inéquations simples

## Introduction

Un matin d’harmattan, il fait 15 °C à Dakar ; la même nuit, il fait −20 °C au sommet d’une montagne d’Europe. Un plongeur descend à 12 m sous le niveau de la mer : on note sa position −12 m. Pour noter ces valeurs « sous zéro », on utilise des **nombres relatifs**.

## Corps

## 1. Les ensembles de nombres

- **ℕ** : les entiers naturels (0 ; 1 ; 2 ; 3 ; …).
- **ℤ** : les entiers relatifs, positifs ou négatifs (… ; −2 ; −1 ; 0 ; +1 ; +2 ; …).
- **𝔻** : les décimaux relatifs, comme −0,5 ; +10,4 ; −139,4.

Tout entier naturel est un entier relatif, et tout entier relatif est un décimal relatif : **ℕ ⊂ ℤ ⊂ 𝔻**.

## 2. Droite graduée, opposé, valeur absolue

- Sur une droite graduée d’origine O, chaque point est repéré par un nombre : son **abscisse**. On note A(+2) ou B(−3,5).
- Deux nombres sont **opposés** quand ils ne diffèrent que par leur signe : −6 et +6. Leurs points sont symétriques par rapport à l’origine.
- La **valeur absolue** d’un nombre est sa distance à l’origine ; elle est toujours **positive ou nulle**. |−2,5| = 2,5 ; |+4| = 4 ; |0| = 0.
- La distance entre deux points est la différence entre la plus grande et la plus petite abscisse : entre E(−5) et G(+2,5), EG = 2,5 − (−5) = 7,5.

## 3. Comparer

- Un nombre positif est plus grand qu’un nombre négatif : −5,2 < +2,4.
- Entre deux nombres **négatifs**, le plus grand est celui qui a la **plus petite valeur absolue** (le plus proche de 0) : −7,5 > −139,4.

*Ranger dans l’ordre croissant :* −102,5 < −15,2 < −2 < 0 < +3,4 < +4,6 < +7.

## 4. Addition et soustraction

- **Même signe** : on ajoute les valeurs absolues et on garde le signe. (−13,25) + (−10) = −23,25.
- **Signes contraires** : on soustrait les valeurs absolues et on prend le signe du nombre qui a la plus grande valeur absolue. (−13) + (+20) = +7.
- **Soustraire**, c’est **ajouter l’opposé** : (+7,5) − (−13,5) = (+7,5) + (+13,5) = +21.

**Écriture simplifiée :** (−13) + (−4) − (−7) − (+2) + (+8) = −13 − 4 + 7 − 2 + 8 = −4.

## 5. Multiplication et division

- Le produit (ou le quotient) de deux nombres de **même signe** est **positif** ; de **signes contraires**, il est **négatif**.
- Dans un produit de plusieurs facteurs, si le nombre de facteurs **négatifs** est **pair**, le produit est positif ; s’il est **impair**, il est négatif.

*Exemples :* (−5) × (−2) = +10 ; (−4,5) × (+8) = −36 ; (−3)⁴ = +81 ; (−0,4)³ = −0,064 ; (+18) ÷ (−3) = −6.

## 6. Équations et inéquations simples

- **x + a = b** donne **x = b − a**. *Exemple :* (−2,5) + x = −10 donne x = −10 + 2,5 = **−7,5**.
- **a × x = b** (a non nul) donne **x = b ÷ a**. *Exemple :* −5x = 15 donne x = **−3**.
- **x + a < b** donne **x < b − a**. *Exemple :* x + 1,2 < 0,2 donne **x < −1**.

## À retenir

```json
[
  {"notion": "Ensembles", "essentiel": "ℕ ⊂ ℤ ⊂ 𝔻"},
  {"notion": "Valeur absolue", "essentiel": "Distance à l’origine, toujours positive ou nulle ; deux opposés ont la même valeur absolue"},
  {"notion": "Comparer", "essentiel": "Entre deux négatifs, le plus grand a la plus petite valeur absolue"},
  {"notion": "Addition", "essentiel": "Même signe : on ajoute ; signes contraires : on soustrait et on garde le signe de la plus grande valeur absolue"},
  {"notion": "Soustraction", "essentiel": "Soustraire un nombre, c’est ajouter son opposé"},
  {"notion": "Règle des signes", "essentiel": "Même signe : positif ; signes contraires : négatif ; nombre pair de facteurs négatifs : positif"},
  {"notion": "Équations", "essentiel": "x + a = b donne x = b − a ; a × x = b donne x = b ÷ a"}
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
      {"q": "|−3,5| est égal à :", "choix": ["3,5", "−3,5", "0"]},
      {"q": "L’opposé de +4,7 est :", "choix": ["−4,7", "+4,7", "0,47"]},
      {"q": "Quel est le plus grand nombre ?", "choix": ["−4,35", "−4,5", "−5"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. La valeur absolue est une distance : 3,5. 2. On change le signe : −4,7. 3. Entre négatifs, le plus grand est le plus proche de 0 : −4,35.",
    "indice": "Entre deux nombres négatifs, regarde lequel est le plus proche de 0."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Sans tout calculer, classe ces résultats selon leur signe : (−3) × (+4) ; (−2) × (−6) ; (−7) + (+10) ; (−8) + (+3) ; (−1)⁴ ; (−2)³.",
    "donnees": {"categories": {"positif": "Positif", "negatif": "Négatif"}},
    "reponse": {"positif": ["(−2) × (−6)", "(−7) + (+10)", "(−1)⁴"], "negatif": ["(−3) × (+4)", "(−8) + (+3)", "(−2)³"]},
    "corrige": "(−3) × (+4) = −12 ; (−2) × (−6) = +12 ; (−7) + (+10) = +3 ; (−8) + (+3) = −5 ; (−1)⁴ = +1 (4 facteurs négatifs, nombre pair) ; (−2)³ = −8 (3 facteurs négatifs, nombre impair).",
    "indice": "Pour une puissance, compte les facteurs négatifs : pair ou impair ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule : A = (+7,5) + (−13,5) ; B = (−6,5) − (+13,5) ; C = (−4) × (−2,5) ; D = (−13) + (−4) − (−7) − (+2) + (+8).",
    "donnees": null,
    "reponse": {"A": -6, "B": -20, "C": 10, "D": -4},
    "corrige": "A : signes contraires, 13,5 − 7,5 = 6, signe de −13,5 : A = −6. B = (−6,5) + (−13,5) = −20. C : même signe, 4 × 2,5 = 10 : C = +10. D = −13 − 4 + 7 − 2 + 8 = −4.",
    "indice": "Transforme d’abord chaque soustraction en addition de l’opposé."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous : x + 5 = 7 ; −5y = 15 ; z + 12,3 = −18.",
    "donnees": null,
    "reponse": {"x": 2, "y": -3, "z": -30.3},
    "corrige": "x = 7 − 5 = 2. y = 15 ÷ (−5) = −3. z = −18 − 12,3 = −30,3.",
    "indice": "x + a = b donne x = b − a ; a × y = b donne y = b ÷ a."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un plongeur est à −12 m. Il remonte de 5 m, puis redescend de 8 m. À quelle profondeur est-il (donne sa position en mètres) ? Un jour d’hiver, il fait −18 °C dans une ville et −4 °C dans une autre : quel est l’écart de température, en °C ?",
    "donnees": null,
    "reponse": {"position": -15, "écart": 14},
    "corrige": "Position : −12 + 5 − 8 = −15 m, soit 15 m sous la surface. Écart : (−4) − (−18) = −4 + 18 = 14 °C.",
    "indice": "Monter, c’est ajouter ; descendre, c’est soustraire."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 20 à 30) ; Sunudaara, « Les nombres décimaux relatifs, 5e ».
- Rédaction originale, aucun passage recopié. Les calculs A, B, D, les équations et les températures d’hiver viennent des exercices du fascicule.
- Erreur de Sunudaara non reprise : la valeur absolue y est dite « toujours plus grande que 0 », alors que |0| = 0 ; elle est positive ou nulle.

## Points à vérifier

```json
[
  "Les inéquations (x + a < b) et leur représentation sur une droite graduée sont-elles traitées dans ce chapitre en 5ème ?",
  "Le développement et la factorisation simples (k(a + b) = ka + kb), présents dans le fascicule, sont-ils au programme de ce chapitre ?",
  "Le cahier note-t-il 𝔻 pour les décimaux relatifs et 𝔻⁺ (ou « décimaux arithmétiques ») pour les positifs ?"
]
```
