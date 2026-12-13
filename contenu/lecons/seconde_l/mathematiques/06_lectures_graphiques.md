# Lectures graphiques et tracé de courbes (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 6 « Lectures graphiques et tracé de courbes » (`chapitre_id` 117)
- Statut prévu : `a_verifier`

## Titre

Lire et tracer la courbe d’une fonction

## Objectifs

- Connaître le vocabulaire des fonctions : image, antécédent, courbe représentative
- Lire graphiquement des images, des antécédents, des extremums et un tableau de variation
- Résoudre graphiquement des équations et des inéquations
- Tracer une courbe à partir d’un tableau de valeurs, en particulier celles des fonctions carré et inverse

## Introduction

Un relevé de températures, l’évolution d’une population, la trajectoire d’un ballon : beaucoup de phénomènes se lisent sur une **courbe**. Savoir lire une courbe, c’est savoir retrouver des valeurs, repérer quand une grandeur augmente ou diminue, trouver son maximum. Savoir la tracer, c’est savoir passer d’une formule à un dessin précis.

## Corps

## 1. Vocabulaire

- Une **fonction** f associe à chaque nombre x de son **ensemble de définition** un seul nombre noté **f(x)**.
- f(x) est l’**image** de x par f.
- Si f(x) = k, on dit que x est **un antécédent** de k. Un nombre peut avoir zéro, un ou plusieurs antécédents.
- La **courbe représentative** de f est l’ensemble des points M(x ; f(x)) dans un repère. Le point A(x_A ; y_A) est sur la courbe si et seulement si **f(x_A) = y_A**.

Dans toute la leçon, on prend l’exemple de **f(x) = x² − 2x − 3** sur l’intervalle [−2 ; 4].

| x | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|
| f(x) | 5 | 0 | −3 | −4 | −3 | 0 | 5 |

*[Schéma : dans un repère, la courbe de f(x) = x² − 2x − 3 sur [−2 ; 4], en forme de U ; points du tableau de valeurs marqués ; minimum −4 en x = 1 ; pointillés montrant la lecture de l’image de 2 (−3) et des antécédents de 0 (−1 et 3)]*

## 2. Lectures graphiques

- **Image de a :** on part du point d’abscisse a sur l’axe des abscisses, on monte (ou on descend) verticalement jusqu’à la courbe, puis on lit l’ordonnée. *Ici :* f(2) = −3.
- **Antécédents de k :** on trace la droite horizontale d’équation y = k et on lit les abscisses des points d’intersection avec la courbe. *Ici :* les antécédents de 0 sont −1 et 3.
- **Équation f(x) = k :** ses solutions sont les antécédents de k.
- **Inéquation f(x) < k :** ses solutions sont les abscisses des points de la courbe situés **sous** la droite y = k. *Ici :* f(x) < 0 pour x dans ]−1 ; 3[.
- **Équation f(x) = g(x) :** ses solutions sont les abscisses des points d’intersection des deux courbes.

Une lecture graphique donne des valeurs **approchées** ; on la confirme par le calcul quand c’est possible.

## 3. Variations et extremums

- f est **croissante** sur un intervalle si, quand x augmente, f(x) augmente (la courbe « monte »).
- f est **décroissante** si, quand x augmente, f(x) diminue (la courbe « descend »).
- Le **minimum** (ou le **maximum**) de f est la plus petite (ou la plus grande) valeur de f(x).

On résume ces informations dans un **tableau de variation**. *Ici :*

| x | −2 | | 1 | | 4 |
|---|---|---|---|---|---|
| f(x) | 5 | ↘ | −4 | ↗ | 5 |

f est décroissante sur [−2 ; 1] et croissante sur [1 ; 4] ; son minimum est −4, atteint en x = 1 ; son maximum sur [−2 ; 4] est 5, atteint en −2 et en 4.

## 4. Tracer une courbe

1. Choisir des valeurs de x régulièrement espacées dans l’ensemble de définition.
2. Calculer les images et les ranger dans un **tableau de valeurs**.
3. Placer les points dans un repère (choisir des unités adaptées).
4. Relier les points par une **courbe régulière**, sans segments ni angles.

**Deux courbes de référence :**
- la **fonction carré** x ↦ x², définie sur ℝ : sa courbe est une **parabole** de sommet O, symétrique par rapport à l’axe des ordonnées ; décroissante sur ]−∞ ; 0] et croissante sur [0 ; +∞[ ;
- la **fonction inverse** x ↦ 1/x, définie pour **x ≠ 0** : sa courbe est une **hyperbole**, formée de deux branches, symétrique par rapport à l’origine ; décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[.

## À retenir

```json
[
  {"notion": "Image et antécédent", "essentiel": "f(a) est l’image de a ; si f(x) = k, x est un antécédent de k"},
  {"notion": "Point de la courbe", "essentiel": "A(x_A ; y_A) est sur la courbe de f si et seulement si f(x_A) = y_A"},
  {"notion": "Lecture graphique", "essentiel": "Image : lecture verticale puis ordonnée ; antécédents : droite horizontale y = k"},
  {"notion": "Résolution graphique", "essentiel": "f(x) = k : abscisses des points d’intersection avec y = k ; f(x) < k : points sous la droite"},
  {"notion": "Courbes de référence", "essentiel": "Carré : parabole de sommet O ; inverse : hyperbole, définie pour x ≠ 0"}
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
      {"q": "Pour lire l’image de 2 sur la courbe de f, on part :", "choix": ["du point d’abscisse 2 sur l’axe des abscisses", "du point d’ordonnée 2 sur l’axe des ordonnées"]},
      {"q": "Un antécédent de 5 par f est un nombre x tel que :", "choix": ["f(5) = x", "f(x) = 5"]},
      {"q": "Le point A(2 ; −3) est sur la courbe de f si :", "choix": ["f(2) = −3", "f(−3) = 2"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. On part de l’abscisse 2. 2. f(x) = 5. 3. Le point (x_A ; y_A) est sur la courbe si f(x_A) = y_A, ici f(2) = −3.",
    "indice": "L’abscisse est x, l’ordonnée est f(x)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Soit f(x) = x² − 2x − 3. Calcule f(−2), f(0) et f(4).",
    "donnees": null,
    "reponse": {"f_de_moins_2": 5, "f_de_0": -3, "f_de_4": 5},
    "corrige": "f(−2) = 4 + 4 − 3 = 5. f(0) = −3. f(4) = 16 − 8 − 3 = 5.",
    "indice": "Attention : (−2)² = 4 et −2 × (−2) = 4."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "On utilise le tableau de valeurs et le tableau de variation de f(x) = x² − 2x − 3 sur [−2 ; 4]. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Le minimum de f sur [−2 ; 4] est −4, atteint en x = 1.",
      "Le nombre 0 a deux antécédents : −1 et 3.",
      "f est croissante sur [−2 ; 1].",
      "f(x) < 0 pour tout x de l’intervalle ]−1 ; 3[."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai. 2. Vrai : f(−1) = 0 et f(3) = 0. 3. Faux : f est décroissante sur [−2 ; 1]. 4. Vrai : entre −1 et 3, la courbe est sous l’axe des abscisses.",
    "indice": "Relis le tableau de variation de la partie 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Soit g la fonction inverse : g(x) = 1/x. Calcule g(4) et g(−0,5), puis l’antécédent de 5 par g (écris les résultats sous forme décimale).",
    "donnees": null,
    "reponse": {"g_de_4": 0.25, "g_de_moins_0_5": -2, "antecedent_de_5": 0.2},
    "corrige": "g(4) = 1/4 = 0,25. g(−0,5) = 1 ÷ (−0,5) = −2. 1/x = 5 donne x = 1/5 = 0,2.",
    "indice": "Diviser par 0,5, c’est multiplier par 2."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On trace la courbe de f(x) = x² − 2x − 3 et la droite d’équation y = x + 1. Explique comment résoudre graphiquement f(x) = x + 1, puis résous cette équation par le calcul.",
    "donnees": null,
    "reponse": null,
    "corrige": "Graphiquement, les solutions sont les abscisses des points d’intersection de la courbe et de la droite. Par le calcul : x² − 2x − 3 = x + 1 équivaut à x² − 3x − 4 = 0. Δ = 9 + 16 = 25, racines (3 − 5) ÷ 2 = −1 et (3 + 5) ÷ 2 = 4. Les points d’intersection sont (−1 ; 0) et (4 ; 5), ce qui confirme la lecture graphique.",
    "indice": "Ramène l’équation à un trinôme égal à 0."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiches de TD de Seconde L « Lecture graphique » et « Tracer de courbes » ; Sunudaara, cours de Seconde. Les fiches SunuMaths n’ont pas pu être ouvertes (protection du site).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les fonctions de référence (carré, inverse) sont-elles au programme de Seconde L, ou seulement le tracé à partir d’un tableau de valeurs ?",
  "Le dernier exercice utilise le discriminant (chapitre 4) : l’ordre des chapitres le permet-il ?",
  "Un schéma à dessiner : la courbe de f(x) = x² − 2x − 3 avec les lectures d’image et d’antécédents."
]
```
