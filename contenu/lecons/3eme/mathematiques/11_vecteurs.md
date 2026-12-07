# Vecteurs (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 11 « Vecteurs » (`chapitre_id` 326, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Somme de vecteurs et produit d’un vecteur par un réel

## Objectifs

- Construire la somme de deux vecteurs
- Utiliser la relation de Chasles et la règle du parallélogramme
- Construire le produit d’un vecteur par un nombre réel
- Reconnaître des vecteurs colinéaires et en déduire un alignement ou un parallélisme

## Introduction

Un piroguier traverse un fleuve : il rame droit vers l’autre rive, mais le courant l’entraîne. Son déplacement réel combine les deux mouvements. Les **vecteurs** décrivent ces déplacements, avec une **direction**, un **sens** et une **longueur**, et permettent de les additionner.

## Corps

Dans cette leçon, le vecteur AB s’écrit **→AB**.

## 1. Rappels

Un vecteur non nul →AB est défini par :

- sa **direction** : celle de la droite (AB) ;
- son **sens** : de A vers B ;
- sa **longueur** (ou norme) : la distance AB.

Deux vecteurs sont **égaux** s’ils ont même direction, même sens et même longueur. **→AB = →DC** équivaut à : **ABCD est un parallélogramme** (éventuellement aplati).

Le vecteur **nul** →AA se note →0. Le vecteur **opposé** à →AB est →BA : →AB + →BA = →0.

## 2. Somme de deux vecteurs

> **Relation de Chasles.** Pour tous points A, B et C : **→AB + →BC = →AC**.

Pour additionner deux vecteurs, on les place « bout à bout » : l’extrémité du premier est l’origine du second.

> **Règle du parallélogramme.** Si ABCD est un parallélogramme : **→AB + →AD = →AC**.

*Exemples :*

- →MN + →ND = →MD ;
- →BL + →LC + →CK = →BK ;
- →AH + →NA = →NA + →AH = →NH.

*[Schéma : somme de deux vecteurs bout à bout, et règle du parallélogramme]*

## 3. Produit d’un vecteur par un réel

Soit →u un vecteur non nul et k un nombre réel non nul. Le vecteur **k→u** a :

- la **même direction** que →u ;
- le **même sens** que →u si k > 0, le **sens contraire** si k < 0 ;
- une longueur égale à **|k| fois** celle de →u.

*Exemples :* 2→u a la même direction et le même sens que →u, et une longueur double ; −(2/3)→u est de sens contraire, et sa longueur vaut les deux tiers de celle de →u.

**Règles de calcul :** k(→u + →v) = k→u + k→v ; (k + k’)→u = k→u + k’→u ; k(k’→u) = (kk’)→u.

**Milieu.** I est le milieu de [AB] si et seulement si **→AI = ½ →AB**, ou encore **→IA + →IB = →0**.

## 4. Vecteurs colinéaires

> **Définition.** Deux vecteurs non nuls →u et →v sont **colinéaires** s’il existe un réel k tel que **→v = k→u** (ils ont la même direction).

**Applications :**

- **→AB et →AC colinéaires** équivaut à : **A, B et C alignés** ;
- **→AB et →CD colinéaires** équivaut à : **(AB) et (CD) parallèles**.

*Exemple :* A, B et C sont tels que →AB + 3→AC = →0. Alors →AB = −3→AC : les vecteurs sont colinéaires, donc **A, B et C sont alignés**.

On peut aussi exprimer →BA en fonction de →BC. Par Chasles, →AC = →AB + →BC, donc →AB + 3(→AB + →BC) = →0, soit 4→AB + 3→BC = →0. Ainsi →AB = −(3/4)→BC, et **→BA = (3/4)→BC**.

## À retenir

```json
[
  {"notion": "Vecteurs égaux", "essentiel": "→AB = →DC équivaut à ABCD parallélogramme"},
  {"notion": "Chasles", "essentiel": "→AB + →BC = →AC"},
  {"notion": "Parallélogramme", "essentiel": "ABCD parallélogramme : →AB + →AD = →AC"},
  {"notion": "Produit k→u", "essentiel": "Même direction ; même sens si k > 0, sens contraire si k < 0 ; longueur multipliée par |k|"},
  {"notion": "Milieu", "essentiel": "I milieu de [AB] : →AI = ½ →AB, ou →IA + →IB = →0"},
  {"notion": "Colinéaires", "essentiel": "→v = k→u ; →AB et →AC colinéaires : A, B, C alignés"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Complète avec la relation de Chasles.",
    "donnees": {"questions": [
      {"q": "→BA + →AC =", "choix": ["→BC", "→CB", "→AB"]},
      {"q": "→MN + … = →MD", "choix": ["→DN", "→ND", "→MN"]},
      {"q": "→BL + →LC + →CK =", "choix": ["→KB", "→BK", "→LK"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. →BA + →AC = →BC. 2. →MN + →ND = →MD. 3. →BL + →LC + →CK = →BK.",
    "indice": "Chasles : l’extrémité d’un vecteur doit être l’origine du suivant ; on garde la première origine et la dernière extrémité."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si →AB = →DC, alors ABCD est un parallélogramme (éventuellement aplati).",
      "Le vecteur −2→u a le même sens que →u.",
      "Si →AB et →AC sont colinéaires, alors A, B et C sont alignés.",
      "→AB + →BA = →0."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : k = −2 est négatif, le sens est contraire. 3. Vrai. 4. Vrai : →AB + →BA = →AA = →0.",
    "indice": "Relis « Produit k→u » et « Colinéaires » dans À retenir."
  },
  {
    "type": "question_cours",
    "niveau": "j_applique",
    "enonce": "ABCD est un parallélogramme. Démontre que →AB + →AD = →AC, puis que →DB = →AB − →AD.",
    "donnees": null,
    "reponse": null,
    "corrige": "ABCD est un parallélogramme, donc →AD = →BC. Alors →AB + →AD = →AB + →BC = →AC (Chasles). Ensuite, →DB = →DA + →AB = −→AD + →AB = →AB − →AD.",
    "indice": "Dans un parallélogramme ABCD, →AD = →BC ; utilise ensuite la relation de Chasles."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "A, B et C sont trois points tels que →AB + 3→AC = →0. Écris →AB = k→AC : donne k. Les points sont-ils alignés ? (réponds 1 pour oui, 0 pour non)",
    "donnees": null,
    "reponse": {"k": -3, "alignes": 1},
    "corrige": "→AB = −3→AC, donc k = −3. Les vecteurs →AB et →AC sont colinéaires : A, B et C sont alignés.",
    "indice": "Fais passer 3→AC dans l’autre membre."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "I est le milieu de [AB] et M un point quelconque. Montre que →MA + →MB = 2→MI.",
    "donnees": null,
    "reponse": null,
    "corrige": "Par Chasles : →MA = →MI + →IA et →MB = →MI + →IB. Donc →MA + →MB = 2→MI + (→IA + →IB). Comme I est le milieu de [AB], →IA + →IB = →0. Donc →MA + →MB = 2→MI.",
    "indice": "Décompose →MA et →MB en passant par I, puis utilise →IA + →IB = →0."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Vecteurs » : somme, Chasles, parallélogramme, produit par un réel, colinéarité) ;
  [Sunudaara, Vecteurs 3e](https://www.sunudaara.com/mathematiques/vecteurs-3e).
- Rédaction originale, aucun passage recopié. Exercices 1, 3 et 4 repris d’idées d’exercices du fascicule.

## Points à vérifier

```json
[
  "Notation →AB (pas de flèche au-dessus des lettres dans l’application) : acceptable pour les élèves ?",
  "Un schéma à dessiner (somme bout à bout, règle du parallélogramme)."
]
```
