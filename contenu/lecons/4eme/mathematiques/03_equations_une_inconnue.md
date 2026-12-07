# Équations à une inconnue (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 3 « Équations à une inconnue » (`chapitre_id` 3, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Résoudre une équation du premier degré à une inconnue

## Objectifs

- Reconnaître une équation et vérifier si un nombre en est solution
- Résoudre une équation du type ax + b = cx + d
- Résoudre une équation-produit (ax + b)(cx + d) = 0
- Mettre un problème en équation

## Introduction

« Moussa a 3 ans de plus que sa sœur ; à eux deux, ils ont 27 ans. Quel âge a chacun ? » Pour répondre, on appelle x l’âge de la sœur et on écrit x + (x + 3) = 27. C’est une **équation** : une égalité qui contient une lettre, l’**inconnue**. **Résoudre** l’équation, c’est trouver toutes les valeurs de x qui rendent l’égalité vraie.

## Corps

## 1. Vocabulaire

- Dans l’équation 2x + 5 = 11, **2x + 5** est le **premier membre** et **11** le **second membre**.
- Un nombre est **solution** s’il rend l’égalité vraie. *Exemple :* 3 est solution car 2 × 3 + 5 = 11 ; 4 ne l’est pas car 2 × 4 + 5 = 13.

## 2. Les règles de résolution

> **Règle 1.** On peut **ajouter** ou **retrancher** un même nombre aux deux membres.
>
> **Règle 2.** On peut **multiplier** ou **diviser** les deux membres par un même nombre **non nul**.

*Exemple 1 :* x − 7 = 12 ; on ajoute 7 : x = 19. **S = {19}**.

*Exemple 2 :* 4x = −20 ; on divise par 4 : x = −5. **S = {−5}**.

*Exemple 3 :* 5x − 3 = 2x + 9.

- On regroupe les x à gauche, les nombres à droite : 5x − 2x = 9 + 3.
- On réduit : 3x = 12.
- On divise par 3 : x = 4. **S = {4}**.
- **Vérification** : 5 × 4 − 3 = 17 et 2 × 4 + 9 = 17.

*Exemple 4 (avec parenthèses) :* 3(x − 2) = x + 4 ; 3x − 6 = x + 4 ; 2x = 10 ; x = 5.

*Exemple 5 (avec fractions) :* x/2 + 1 = 4 ; x/2 = 3 ; x = 6.

> **Cas particuliers.** Si l’on arrive à **0x = 5**, il n’y a **aucune solution** (S = ∅). Si l’on arrive à **0x = 0**, **tous les nombres** sont solutions.

## 3. L’équation-produit

> **Propriété.** Un produit est **nul** si et seulement si **l’un au moins** de ses facteurs est nul.
>
> (ax + b)(cx + d) = 0 équivaut à ax + b = 0 **ou** cx + d = 0.

*Exemple :* (x − 3)(2x + 8) = 0 ; x − 3 = 0 ou 2x + 8 = 0 ; x = 3 ou x = −4. **S = {−4 ; 3}**.

Pour résoudre x² − 25 = 0, on **factorise** d’abord : (x − 5)(x + 5) = 0, donc x = 5 ou x = −5.

## 4. Mettre un problème en équation

1. **Choisir l’inconnue** et dire ce qu’elle représente.
2. **Traduire** l’énoncé par une équation.
3. **Résoudre** l’équation.
4. **Vérifier** et **conclure** par une phrase.

*Reprenons l’introduction :* x + (x + 3) = 27 ; 2x + 3 = 27 ; 2x = 24 ; x = 12. La sœur a **12 ans** et Moussa **15 ans** (12 + 15 = 27).

## À retenir

```json
[
  {"notion": "Solution", "essentiel": "Nombre qui rend l’égalité vraie ; on le vérifie en remplaçant l’inconnue"},
  {"notion": "Règle 1", "essentiel": "Ajouter ou retrancher un même nombre aux deux membres"},
  {"notion": "Règle 2", "essentiel": "Multiplier ou diviser les deux membres par un même nombre non nul"},
  {"notion": "Équation-produit", "essentiel": "(ax + b)(cx + d) = 0 équivaut à ax + b = 0 ou cx + d = 0"},
  {"notion": "Problème", "essentiel": "Choisir l’inconnue, traduire, résoudre, vérifier, conclure"}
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
      "2 est solution de l’équation 3x + 1 = 7.",
      "On peut diviser les deux membres d’une équation par 0.",
      "Si (x + 1)(x − 6) = 0, alors x = −1 ou x = 6.",
      "L’équation 0x = 4 n’a aucune solution."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai : 3 × 2 + 1 = 7. 2. Faux : on divise seulement par un nombre non nul. 3. Vrai : un produit est nul si l’un des facteurs est nul. 4. Vrai : 0 × x vaut toujours 0, jamais 4.",
    "indice": "Relis les règles de résolution et la propriété de l’équation-produit."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous 7x − 4 = 3x + 16. Donne la solution x.",
    "donnees": null,
    "reponse": {"x": 5},
    "corrige": "7x − 3x = 16 + 4, donc 4x = 20, donc x = 5. Vérification : 7 × 5 − 4 = 31 et 3 × 5 + 16 = 31.",
    "indice": "Regroupe les termes en x dans le premier membre et les nombres dans le second."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous 2(x + 3) = 5x − 9. Donne la solution x.",
    "donnees": null,
    "reponse": {"x": 5},
    "corrige": "2x + 6 = 5x − 9 ; 2x − 5x = −9 − 6 ; −3x = −15 ; x = 5.",
    "indice": "Développe d’abord le premier membre."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’ensemble des solutions.",
    "donnees": {"questions": [
      {"q": "(x − 2)(x + 7) = 0", "choix": ["{2 ; 7}", "{−7 ; 2}", "{−2 ; 7}"]},
      {"q": "(3x − 9)(x + 1) = 0", "choix": ["{−1 ; 3}", "{1 ; −3}", "{−1 ; 9}"]},
      {"q": "x² − 36 = 0", "choix": ["{6}", "{−6 ; 6}", "{36}"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. x − 2 = 0 ou x + 7 = 0 : x = 2 ou x = −7. 2. 3x − 9 = 0 ou x + 1 = 0 : x = 3 ou x = −1. 3. (x − 6)(x + 6) = 0 : x = 6 ou x = −6.",
    "indice": "Pour la dernière, factorise avec a² − b² = (a − b)(a + b)."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un père a 41 ans et son fils 9 ans. Dans combien d’années l’âge du père sera-t-il le triple de celui du fils ? Écris l’équation, résous-la et conclus.",
    "donnees": null,
    "reponse": null,
    "corrige": "Soit x le nombre d’années. Dans x ans, le père aura 41 + x ans et le fils 9 + x ans. On veut 41 + x = 3(9 + x). Donc 41 + x = 27 + 3x ; 41 − 27 = 3x − x ; 14 = 2x ; x = 7. Dans 7 ans, le père aura 48 ans et le fils 16 ans, et 48 = 3 × 16.",
    "indice": "Ajoute x aux deux âges, puis traduis « le triple »."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 19) ; Sunudaara, « Équations à une inconnue dans Q, 4e » ; Nomad Education 4e Sénégal (« Équations à une inconnue »).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "L’équation x² − a = 0 (par factorisation) est-elle au programme de 4ème ou seulement de 3ème ?"
]
```
