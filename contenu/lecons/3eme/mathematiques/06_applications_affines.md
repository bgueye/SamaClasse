# Applications affines et applications affines par intervalles (3ème, mathématiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, mathématiques, n° 6 « Applications affines et applications affines par intervalles » (`chapitre_id` 321, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Applications affines et applications affines par intervalles

## Objectifs

- Reconnaître une application affine et son coefficient
- Calculer une image et un antécédent
- Déterminer une application affine à partir de deux nombres et de leurs images
- Représenter graphiquement une application affine et connaître son sens de variation
- Étudier une application affine par intervalles

## Introduction

Un taxi demande 500 F de prise en charge, puis 250 F par kilomètre. Le prix à payer pour x kilomètres est **250x + 500**. On dit que le prix est une **application affine** de la distance. Les applications affines décrivent beaucoup de situations de la vie courante : tarifs, salaires, consommations.

## Corps

## 1. Définition

> **Définition.** Une application f de ℝ dans ℝ est **affine** s’il existe deux nombres réels a et b tels que, pour tout x : **f(x) = ax + b**. Le nombre **a** est le **coefficient** de f.

*Exemples :*

- f(x) = 2x + 1 est affine, de coefficient 2 ;
- g(x) = 6 est affine (a = 0) : c’est une application **constante** ;
- h(x) = √3 x est affine (b = 0) : c’est une application **linéaire** ;
- l(x) = 3x² et m(x) = (x + 1)/x **ne sont pas** affines.

## 2. Image et antécédent

Soit f(x) = −5x + 3.

- **Image** de −3 : f(−3) = −5 × (−3) + 3 = **18**.
- **Antécédent** de −2 : on résout f(x) = −2, soit −5x + 3 = −2, donc x = **1**.

## 3. Déterminer une application affine

**Connaissant a et une image.** f a pour coefficient −2 et f(3) = −4. Alors f(x) = −2x + b et −2 × 3 + b = −4, donc b = 2 : **f(x) = −2x + 2**.

**Connaissant deux images.** g(2) = 1 et g(1) = 5. Le coefficient est :

> **a = (g(x₂) − g(x₁)) / (x₂ − x₁)**

a = (5 − 1)/(1 − 2) = −4. Puis g(2) = −4 × 2 + b = 1, donc b = 9 : **g(x) = −4x + 9**.

## 4. Représentation graphique et sens de variation

La représentation graphique de f(x) = ax + b dans un repère est une **droite** d’équation **y = ax + b**.

- **b** est l’**ordonnée à l’origine** : la droite passe par (0 ; b).
- **a** est le **coefficient directeur** (la pente).

Pour la tracer, on calcule deux points (trois pour vérifier).

| Signe de a | Sens de variation |
|---|---|
| a > 0 | f est **croissante** (la droite « monte ») |
| a < 0 | f est **décroissante** (la droite « descend ») |
| a = 0 | f est **constante** (droite parallèle à l’axe des abscisses) |

*[Schéma : droites y = 2x − 5 (croissante) et y = −x + 3 (décroissante) dans un repère]*

## 5. Applications affines par intervalles

Une **application affine par intervalles** est une application dont l’expression est affine sur chaque intervalle, mais **change** d’un intervalle à l’autre. Sa représentation est une **ligne brisée**.

*Exemple : la valeur absolue.* f(x) = |x − 2|.

- Si x ≥ 2 : x − 2 ≥ 0, donc f(x) = **x − 2** ;
- si x < 2 : x − 2 < 0, donc f(x) = −(x − 2) = **−x + 2**.

Sa représentation est formée de deux demi-droites qui se rejoignent au point (2 ; 0).

*Exemple : un tarif.* Un forfait d’eau coûte 2 000 F pour les 10 premiers m³, puis 300 F par m³ au-delà.

- Si 0 ≤ x ≤ 10 : P(x) = **2 000** ;
- si x > 10 : P(x) = 2 000 + 300(x − 10) = **300x − 1 000**.

*[Schéma : représentation de |x − 2| en forme de V]*

## À retenir

```json
[
  {"notion": "Application affine", "essentiel": "f(x) = ax + b ; a est le coefficient ; b = 0 : linéaire ; a = 0 : constante"},
  {"notion": "Coefficient", "essentiel": "a = (f(x₂) − f(x₁)) / (x₂ − x₁)"},
  {"notion": "Représentation", "essentiel": "Une droite d’équation y = ax + b, qui passe par (0 ; b)"},
  {"notion": "Sens de variation", "essentiel": "a > 0 : croissante ; a < 0 : décroissante ; a = 0 : constante"},
  {"notion": "Affine par intervalles", "essentiel": "Expression affine différente sur chaque intervalle ; représentation en ligne brisée ; |x − 2| = x − 2 si x ≥ 2, −x + 2 si x < 2"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "L’application est-elle affine ?",
    "donnees": {"questions": [
      {"q": "f(x) = (1/2)(x − 3/4)", "choix": ["Oui", "Non"]},
      {"q": "g(x) = 3x²", "choix": ["Oui", "Non"]},
      {"q": "h(x) = 6", "choix": ["Oui", "Non"]},
      {"q": "k(x) = −5/x", "choix": ["Oui", "Non"]}
    ]},
    "reponse": [0, 1, 0, 1],
    "corrige": "1. Oui : f(x) = (1/2)x − 3/8. 2. Non : x est au carré. 3. Oui : constante (a = 0). 4. Non : x est au dénominateur.",
    "indice": "Une application affine s’écrit ax + b : pas de x², pas de x au dénominateur."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Soit f(x) = −5x + 3. Calcule l’image de 1/2, puis l’antécédent de 0.",
    "donnees": null,
    "reponse": {"image_de_un_demi": 0.5, "antecedent_de_zero": 0.6},
    "corrige": "f(1/2) = −5/2 + 3 = 1/2 = 0,5. Antécédent de 0 : −5x + 3 = 0, donc x = 3/5 = 0,6.",
    "indice": "L’image se calcule en remplaçant x ; l’antécédent s’obtient en résolvant f(x) = 0."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "g est une application affine telle que g(1) = 1 et g(3) = 7. Détermine son coefficient a et le nombre b, avec g(x) = ax + b.",
    "donnees": null,
    "reponse": {"a": 3, "b": -2},
    "corrige": "a = (7 − 1)/(3 − 1) = 6/2 = 3. Puis g(1) = 3 × 1 + b = 1, donc b = −2 : g(x) = 3x − 2.",
    "indice": "Calcule d’abord a avec le quotient des différences, puis b avec g(1) = 1."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "L’application f(x) = −2x + 7 est croissante.",
      "La droite d’équation y = 4x − 1 passe par le point (0 ; −1).",
      "Pour x < 3, |x − 3| = −x + 3."
    ]},
    "reponse": [false, true, true],
    "corrige": "1. Faux : a = −2 < 0, elle est décroissante. 2. Vrai : b = −1 est l’ordonnée à l’origine. 3. Vrai : x − 3 < 0, donc |x − 3| = −(x − 3).",
    "indice": "Relis « Sens de variation » et « Affine par intervalles » dans À retenir."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Deux opérateurs proposent : A, 2 000 F par mois et 25 F la minute ; B, 50 F la minute sans abonnement. À partir de combien de minutes par mois l’offre A devient-elle la moins chère ? Justifie avec deux applications affines.",
    "donnees": null,
    "reponse": null,
    "corrige": "Pour x minutes : A(x) = 25x + 2 000 et B(x) = 50x. A est moins chère quand 25x + 2 000 < 50x, soit 2 000 < 25x, soit x > 80. Au-delà de 80 minutes par mois, l’offre A est la moins chère (à 80 minutes, les deux coûtent 4 000 F).",
    "indice": "Écris le prix de chaque offre en fonction du nombre x de minutes, puis résous l’inéquation A(x) < B(x)."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 3ème (chapitre « Applications affines et applications affines par intervalles ») ;
  [Sunudaara, Application affine, application affine par intervalle 3e](https://www.sunudaara.com/mathematiques/application-affine-application-affine-par-intervalle-3e).
- Rédaction originale, aucun passage recopié. Premiers exemples repris d’un exercice du fascicule.

## Points à vérifier

```json
[
  "Le mot « coefficient directeur » est-il employé en 3ème, ou seulement « coefficient » ?",
  "Deux schémas à dessiner (droites, représentation de |x − 2|)."
]
```
