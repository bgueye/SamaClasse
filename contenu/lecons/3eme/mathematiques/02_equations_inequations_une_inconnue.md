# Équations et inéquations à une inconnue (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 2 « Équations et inéquations à une inconnue » (`chapitre_id` 317, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Résoudre des équations et des inéquations à une inconnue

## Objectifs

- Résoudre une équation du premier degré et une équation-produit
- Résoudre une équation avec une valeur absolue
- Résoudre une inéquation du premier degré et représenter ses solutions
- Mettre un problème en équation

## Introduction

« Le triple d’un nombre diminué de 4 vaut 11 : quel est ce nombre ? » Pour répondre, on traduit la phrase par une **équation** : 3x − 4 = 11. Résoudre une équation, c’est trouver **toutes** les valeurs de l’inconnue qui la vérifient. Avec une **inéquation** (signes <, >, ≤, ≥), les solutions forment souvent tout un **intervalle**.

## Corps

## 1. Équations du premier degré

On peut, sans changer les solutions :

- **ajouter ou retrancher** un même nombre aux deux membres ;
- **multiplier ou diviser** les deux membres par un même nombre **non nul**.

*Exemple :* résoudre 3x − 4 = 11.

3x − 4 + 4 = 11 + 4, donc 3x = 15, donc x = 15/3 = 5. **S = {5}**.

*Exemple :* résoudre 2(x − 3) = 5x + 3.

2x − 6 = 5x + 3 ; 2x − 5x = 3 + 6 ; −3x = 9 ; x = −3. **S = {−3}**.

> **NB :** une équation peut n’avoir **aucune solution** (0x = 5) ou avoir **tous les nombres** pour solutions (0x = 0).

## 2. Équation-produit

> **Propriété.** Un produit de facteurs est **nul** si et seulement si **l’un au moins** de ses facteurs est nul : A × B = 0 équivaut à A = 0 ou B = 0.

*Exemple :* (2x − 1)(x + 4) = 0 équivaut à 2x − 1 = 0 ou x + 4 = 0, soit x = 1/2 ou x = −4. **S = {−4 ; 1/2}**.

Pour une équation comme x² − 9 = 0, on **factorise** d’abord : (x − 3)(x + 3) = 0, donc **S = {−3 ; 3}**.

## 3. Équations avec une valeur absolue

Rappel : la valeur absolue |a| est la distance de a à zéro ; elle est **toujours positive** ou nulle.

- |X| = k avec **k > 0** : X = k **ou** X = −k ;
- |X| = 0 : X = 0 ;
- |X| = k avec **k < 0** : **aucune solution** ;
- |X| = |Y| : X = Y **ou** X = −Y.

*Exemples :*

- |2x + 3| = 5 : 2x + 3 = 5 ou 2x + 3 = −5, soit x = 1 ou x = −4. **S = {−4 ; 1}** ;
- |−3x + 1| = −1 : une valeur absolue n’est jamais négative, **S = ∅** ;
- |2x − 1| = |x + 4| : 2x − 1 = x + 4 ou 2x − 1 = −(x + 4), soit x = 5 ou x = −1. **S = {−1 ; 5}**.

## 4. Inéquations du premier degré

On résout comme une équation, avec une règle de plus :

> **Règle.** Quand on **multiplie ou divise** les deux membres d’une inéquation par un nombre **négatif**, on **change le sens** de l’inégalité.

*Exemple :* résoudre −2x + 3 ≤ 7.

−2x ≤ 7 − 3 ; −2x ≤ 4 ; on divise par −2 (négatif) : **x ≥ −2**. **S = [−2 ; +∞[**.

**Intervalles.**

| Inégalité | Intervalle | Sur la droite |
|---|---|---|
| x ≥ −2 | [−2 ; +∞[ | crochet tourné vers les solutions en −2, −2 compris |
| x < 3 | ]−∞ ; 3[ | crochet tourné vers l’extérieur en 3, 3 exclu |
| −1 ≤ x < 4 | [−1 ; 4[ | −1 compris, 4 exclu |

*[Schéma : représentation de [−2 ; +∞[ sur une droite graduée, partie hachurée pour les nombres exclus]*

## 5. Mettre un problème en équation

1. **Choisir l’inconnue** (et dire ce qu’elle représente).
2. **Traduire** l’énoncé par une équation ou une inéquation.
3. **Résoudre**.
4. **Vérifier** et **conclure** par une phrase.

*Exemple :* un taxi demande 500 F de prise en charge et 250 F par kilomètre. Avec 3 000 F, combien de kilomètres au plus peut-on faire ?

Soit x le nombre de kilomètres : 500 + 250x ≤ 3 000 ; 250x ≤ 2 500 ; x ≤ 10. On peut faire **10 km au plus**.

## À retenir

```json
[
  {"notion": "Équation du premier degré", "essentiel": "Ajouter, retrancher aux deux membres ; multiplier ou diviser par un nombre non nul"},
  {"notion": "Équation-produit", "essentiel": "A × B = 0 équivaut à A = 0 ou B = 0 ; factoriser d’abord si besoin"},
  {"notion": "Valeur absolue", "essentiel": "|X| = k (k > 0) : X = k ou X = −k ; |X| = k (k < 0) : aucune solution ; |X| = |Y| : X = Y ou X = −Y"},
  {"notion": "Inéquation", "essentiel": "Multiplier ou diviser par un nombre négatif change le sens de l’inégalité ; solutions en intervalle"},
  {"notion": "Problème", "essentiel": "Choisir l’inconnue, traduire, résoudre, vérifier, conclure par une phrase"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si (x − 2)(x + 5) = 0, alors x = 2 ou x = −5.",
      "L’équation |x − 1| = −3 a deux solutions.",
      "Si −3x > 6, alors x > −2.",
      "x ≤ 4 s’écrit aussi ]−∞ ; 4].",
      "L’équation 0x = 0 a une infinité de solutions."
    ]},
    "reponse": [true, false, false, true, true],
    "corrige": "1. Vrai : un produit est nul si l’un des facteurs est nul. 2. Faux : une valeur absolue n’est jamais négative, aucune solution. 3. Faux : on divise par −3, le sens change : x < −2. 4. Vrai. 5. Vrai : tout nombre convient.",
    "indice": "Relis « Valeur absolue » et « Inéquation » dans À retenir : attention au signe du nombre par lequel on divise."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous 5x − 7 = 2x + 8. Donne la solution x.",
    "donnees": null,
    "reponse": {"x": 5},
    "corrige": "5x − 2x = 8 + 7, donc 3x = 15, donc x = 5. Vérification : 5 × 5 − 7 = 18 et 2 × 5 + 8 = 18.",
    "indice": "Regroupe les termes en x dans un membre et les nombres dans l’autre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous |3x − 6| = 9. Donne la plus petite solution, puis la plus grande.",
    "donnees": null,
    "reponse": {"plus_petite": -1, "plus_grande": 5},
    "corrige": "3x − 6 = 9 ou 3x − 6 = −9 ; 3x = 15 ou 3x = −3 ; x = 5 ou x = −1. S = {−1 ; 5}.",
    "indice": "|X| = 9 équivaut à X = 9 ou X = −9 : écris deux équations du premier degré."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’ensemble des solutions.",
    "donnees": {"questions": [
      {"q": "−2x + 1 < 5", "choix": ["]−2 ; +∞[", "]−∞ ; −2[", "]2 ; +∞["]},
      {"q": "x² − 16 = 0", "choix": ["{4}", "{−4 ; 4}", "{16}"]},
      {"q": "(x + 1)(3x − 6) = 0", "choix": ["{−1 ; 2}", "{1 ; −2}", "{−1 ; 6}"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. −2x < 4, on divise par −2 et on change le sens : x > −2. 2. (x − 4)(x + 4) = 0 : x = 4 ou x = −4. 3. x + 1 = 0 ou 3x − 6 = 0 : x = −1 ou x = 2.",
    "indice": "Pour la 2, factorise avec a² − b² = (a − b)(a + b)."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Awa a 4 500 F. Elle achète un cahier à 750 F et veut acheter des stylos à 250 F l’un. Combien de stylos peut-elle acheter au plus ? Écris l’inéquation, résous-la et conclus.",
    "donnees": null,
    "reponse": null,
    "corrige": "Soit x le nombre de stylos : 750 + 250x ≤ 4 500 ; 250x ≤ 3 750 ; x ≤ 15. Awa peut acheter 15 stylos au plus.",
    "indice": "Le prix total (cahier + stylos) doit rester inférieur ou égal à 4 500 F."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Équations et inéquations à une inconnue » : valeur absolue, x² = a, inéquations) ;
  [Sunudaara, Équation et inéquation à une seule inconnue 3e](https://www.sunudaara.com/mathematiques/%C3%A9quation-et-in%C3%A9quation-%C3%A0-une-seule-inconnue-3e).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Convention des crochets sur la droite graduée (hachures des nombres exclus) : à confirmer avec un cahier.",
  "Un schéma à dessiner (intervalle sur une droite graduée)."
]
```
