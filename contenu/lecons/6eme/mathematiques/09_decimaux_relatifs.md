# Nombres décimaux relatifs (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 9 « Nombres décimaux relatifs » (`chapitre_id` 857, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les nombres décimaux relatifs

## Objectifs

- Reconnaître un nombre relatif positif ou négatif
- Trouver l’opposé et la valeur absolue d’un nombre relatif
- Additionner deux nombres relatifs
- Soustraire un nombre relatif

## Introduction

En janvier, à Dakar, la température ne descend presque jamais sous zéro. Mais dans certains pays, le thermomètre affiche −10 °C. Pour noter les températures sous zéro, les gains et les pertes, on utilise des nombres avec un **signe** : ce sont les **nombres relatifs**.

## Corps

## 1. Nombres positifs, nombres négatifs

- Un nombre précédé du signe **+** est **positif** : +3 ; +7,5. On peut omettre le signe + : +3 = 3.
- Un nombre précédé du signe **−** est **négatif** : −2 ; −10,5.
- **Zéro** est à la fois positif et négatif ; on écrit 0, sans signe.
- Les **entiers relatifs** (…, −2, −1, 0, +1, +2, …) forment l’ensemble **ℤ** ; les **décimaux relatifs** forment l’ensemble **𝔻**. On a ℕ ⊂ ℤ ⊂ 𝔻.

## 2. Opposé et valeur absolue

- Deux nombres sont **opposés** s’ils ont la même partie numérique et des signes contraires : l’opposé de −6 est +6 ; l’opposé de +14,2 est −14,2.
- La **valeur absolue** d’un nombre relatif est ce nombre **sans son signe**. On la note entre deux barres : |−6| = 6 ; |+3| = 3 ; |0| = 0.

## 3. Additionner deux nombres relatifs

**Même signe** : on additionne les valeurs absolues et on garde le signe commun.
> (+3,5) + (+1,5) = **+5** ; (−4,3) + (−7,7) = **−12**

**Signes contraires** : on soustrait la plus petite valeur absolue de la plus grande, et on prend le signe du nombre qui a la plus grande valeur absolue.
> (−12) + (+15) = **+3** (15 − 12 = 3, et 15 l’emporte) ; (+17,8) + (−42,2) = **−24,4**

- La somme de deux nombres opposés est nulle : (−3) + (+3) = 0.
- Billes : Maury gagne 7 billes (+7) puis en perd 9 (−9) : (+7) + (−9) = **−2**. Il a perdu 2 billes.

## 4. Soustraire un nombre relatif

> Soustraire un nombre, c’est **ajouter son opposé**.

- (−4) − (−12) = (−4) + (+12) = **+8**
- (+3,5) − (+7,5) = (+3,5) + (−7,5) = **−4**
- (−31) − (+10) = (−31) + (−10) = **−41**

Pour une longue suite, on peut regrouper les positifs et les négatifs : 5 + 18 − 14 + 3 − 9 = (5 + 18 + 3) − (14 + 9) = 26 − 23 = **3**.

## À retenir

```json
[
  {"notion": "Relatifs", "essentiel": "Positifs (+), négatifs (−) ; zéro est les deux ; ℕ ⊂ ℤ ⊂ 𝔻"},
  {"notion": "Opposé", "essentiel": "Même partie numérique, signe contraire : l’opposé de −6 est +6"},
  {"notion": "Valeur absolue", "essentiel": "Le nombre sans son signe : |−6| = 6"},
  {"notion": "Addition", "essentiel": "Même signe : on additionne et on garde le signe ; signes contraires : on soustrait et on prend le signe du plus grand en valeur absolue"},
  {"notion": "Soustraction", "essentiel": "Soustraire un nombre, c’est ajouter son opposé"}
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
      {"q": "L’opposé de −99,85 est :", "choix": ["−99,85", "+99,85", "0"]},
      {"q": "|−48,5| =", "choix": ["−48,5", "48,5", "0"]},
      {"q": "Lequel de ces nombres est un entier relatif négatif ?", "choix": ["−7", "−10,5", "+4"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. +99,85. 2. 48,5 (la valeur absolue n’a pas de signe). 3. −7 (−10,5 est négatif mais pas entier).",
    "indice": "Relis les parties 1 et 2."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Un élève a écrit ces résultats. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "(−12) + (+15) = (−3)",
      "(+24) + (−27) = (+3)",
      "(−19) + (−11) = (−30)",
      "(−31) − (+10) = (−41)"
    ]},
    "reponse": [false, false, true, true],
    "corrige": "1. Faux : +3 (15 l’emporte). 2. Faux : −3 (27 l’emporte). 3. Vrai. 4. Vrai : (−31) + (−10) = −41.",
    "indice": "Avec des signes contraires, le résultat prend le signe du nombre le plus grand en valeur absolue."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule : a. (+3,5) + (+1,5) ; b. (−4,3) + (−7,7) ; c. (+17,8) + (−42,2) ; d. (−27,3) + (+18,5).",
    "donnees": null,
    "reponse": {"a": 5, "b": -12, "c": -24.4, "d": -8.8},
    "corrige": "a. +5. b. −12. c. 42,2 − 17,8 = 24,4 ; signe − : −24,4. d. 27,3 − 18,5 = 8,8 ; signe − : −8,8.",
    "indice": "Regarde d’abord si les deux nombres ont le même signe."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule en ajoutant l’opposé : a. (−4) − (−12) ; b. (+3,5) − (+7,5) ; c. (−3,75) − (+7,25) ; d. (+27) − (−48).",
    "donnees": null,
    "reponse": {"a": 8, "b": -4, "c": -11, "d": 75},
    "corrige": "a. (−4) + (+12) = +8. b. (+3,5) + (−7,5) = −4. c. (−3,75) + (−7,25) = −11. d. (+27) + (+48) = +75.",
    "indice": "Change la soustraction en addition et le nombre en son opposé."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Le matin, il fait −3 °C dans une ville d’Europe. À midi, la température a monté de 8 °C ; le soir, elle a baissé de 6 °C. Quelle est la température à midi ? le soir ? Calcule aussi A = 5 + 18 − 14 + 3 − 9.",
    "donnees": null,
    "reponse": {"température à midi": 5, "température le soir": -1, "A": 3},
    "corrige": "Midi : (−3) + (+8) = +5 °C. Soir : (+5) + (−6) = −1 °C. A = (5 + 18 + 3) − (14 + 9) = 26 − 23 = 3.",
    "indice": "Une hausse se note +, une baisse se note −."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 32 à 34) ; Sunudaara, « Les nombres décimaux relatifs 6e ».
- Rédaction originale, aucun passage recopié. Les opposés, valeurs absolues, erreurs d’élève, sommes, différences et les billes de Maury viennent des exercices 4 à 14 du fascicule ; A = 5 + 18 − 14 + 3 − 9 vient de Sunudaara. Les températures sont inventées.
- Imprécisions de Sunudaara non reprises : « précédés d’un signe − sont des nombres décimaux relatifs » (il manque « négatifs ») ; deux symboles différents pour l’ensemble des décimaux.

## Points à vérifier

```json
[
  "Le cahier note-t-il l’ensemble des décimaux relatifs 𝔻 (comme ici) ou autrement ?",
  "La comparaison des nombres relatifs est-elle traitée en 6ème ? Elle n’apparaît ni chez Sunudaara ni dans le fascicule."
]
```
