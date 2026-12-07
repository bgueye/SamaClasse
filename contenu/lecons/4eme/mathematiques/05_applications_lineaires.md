# Applications linéaires (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 5 « Applications linéaires » (`chapitre_id` 5, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Applications linéaires et proportionnalité

## Objectifs

- Reconnaître une application linéaire x ↦ ax et son coefficient
- Calculer une image et un antécédent
- Représenter graphiquement une application linéaire
- Utiliser les applications linéaires pour la proportionnalité et les pourcentages

## Introduction

Au marché, 1 kg de riz coûte 450 F. Pour 2 kg on paie 900 F, pour 3 kg 1 350 F : le prix est **proportionnel** à la masse. On passe de la masse x au prix en multipliant toujours par le même nombre, 450. Cette règle, x ↦ 450x, est une **application linéaire**.

## Corps

## 1. Définition

> Une **application linéaire** est une application qui, à tout nombre x, associe le nombre **a × x**, où a est un nombre fixé. On la note **f : x ↦ ax**, ou f(x) = ax.
>
> Le nombre a est le **coefficient** de l’application linéaire.

*Exemples :* f(x) = 3x (coefficient 3) ; g(x) = −2x (coefficient −2) ; h(x) = x/4 (coefficient 1/4).

*Contre-exemples :* x ↦ 2x + 1 et x ↦ x² ne sont **pas** linéaires.

## 2. Image et antécédent

- f(x) est l’**image** de x. Pour f(x) = 3x, l’image de 5 est f(5) = 15.
- x est un **antécédent** de f(x). Pour trouver l’antécédent de 21 par f, on résout 3x = 21, soit x = 7.

## 3. Trouver le coefficient

Si l’on connaît un nombre x₀ non nul et son image f(x₀), le coefficient est :

> **a = f(x₀) / x₀**

*Exemple :* f est linéaire et f(4) = 10 ; a = 10/4 = 2,5 ; donc f(x) = 2,5x.

## 4. Propriétés

Pour une application linéaire f :

- **f(x + y) = f(x) + f(y)** ;
- **f(k × x) = k × f(x)**.

*Exemple :* si f(2) = 6, alors f(10) = f(5 × 2) = 5 × 6 = 30.

## 5. Représentation graphique

> Dans un repère, la représentation graphique d’une application linéaire x ↦ ax est une **droite qui passe par l’origine** O du repère.

Pour la tracer, il suffit d’un point en plus de O. *Exemple :* pour f(x) = 2x, f(3) = 6 : on trace la droite passant par O(0 ; 0) et A(3 ; 6).

- Si a > 0, la droite « monte » ; si a < 0, elle « descend ».
- Le coefficient a est aussi appelé **coefficient directeur** de la droite.

*[Schéma : droites représentant x ↦ 2x et x ↦ −x dans un repère]*

## 6. Proportionnalité et pourcentages

- Un **tableau de proportionnalité** traduit une application linéaire : on passe de la première ligne à la seconde en multipliant par a.
- **Appliquer un pourcentage**, c’est utiliser une application linéaire. Prendre 20 % d’un prix : x ↦ 0,20x.
- **Augmenter** de 10 % : x ↦ 1,10x. **Diminuer** de 15 % : x ↦ 0,85x.

*Exemple :* un article à 8 000 F est soldé à −25 %. Nouveau prix : 0,75 × 8 000 = 6 000 F.

## À retenir

```json
[
  {"notion": "Application linéaire", "essentiel": "f : x ↦ ax ; a est le coefficient"},
  {"notion": "Image, antécédent", "essentiel": "Image de x : f(x) = ax ; antécédent de y : résoudre ax = y"},
  {"notion": "Coefficient", "essentiel": "a = f(x₀) / x₀ pour x₀ non nul"},
  {"notion": "Graphique", "essentiel": "Droite passant par l’origine du repère"},
  {"notion": "Pourcentages", "essentiel": "Augmenter de t % : multiplier par (1 + t/100) ; diminuer de t % : multiplier par (1 − t/100)"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces applications : x ↦ 5x, x ↦ x + 5, x ↦ −3x, x ↦ x², x ↦ 0,4x, x ↦ 2x − 1.",
    "donnees": {"categories": {"lineaire": "Linéaire", "non_lineaire": "Non linéaire"}},
    "reponse": {"lineaire": ["x ↦ 5x", "x ↦ −3x", "x ↦ 0,4x"], "non_lineaire": ["x ↦ x + 5", "x ↦ x²", "x ↦ 2x − 1"]},
    "corrige": "Linéaires (de la forme ax) : 5x, −3x, 0,4x. Non linéaires : x + 5, x², 2x − 1.",
    "indice": "Une application linéaire s’écrit seulement « un nombre fois x »."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "f est l’application linéaire de coefficient −4. Calcule l’image de 3, puis l’antécédent de 28.",
    "donnees": null,
    "reponse": {"image_de_3": -12, "antecedent_de_28": -7},
    "corrige": "f(3) = −4 × 3 = −12. Antécédent de 28 : −4x = 28, donc x = −7.",
    "indice": "f(x) = −4x ; pour l’antécédent, résous une équation."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "g est une application linéaire telle que g(5) = 35. Trouve son coefficient, puis calcule g(12).",
    "donnees": null,
    "reponse": {"coefficient": 7, "image_de_12": 84},
    "corrige": "a = g(5) / 5 = 35 / 5 = 7. Donc g(x) = 7x et g(12) = 84.",
    "indice": "a = g(x₀) / x₀."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La représentation graphique de x ↦ 3x passe par :", "choix": ["le point (0 ; 3)", "l’origine du repère", "le point (3 ; 0)"]},
      {"q": "Augmenter un prix de 20 %, c’est le multiplier par :", "choix": ["0,20", "1,20", "0,80"]},
      {"q": "Un pagne à 12 000 F est soldé à −30 %. Son nouveau prix est :", "choix": ["8 400 F", "3 600 F", "11 700 F"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. Une application linéaire est représentée par une droite passant par l’origine. 2. 1 + 20/100 = 1,20. 3. 0,70 × 12 000 = 8 400 F.",
    "indice": "Diminuer de 30 %, c’est garder 70 %."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un taxi-moto demande 150 F par kilomètre. Exprime le prix p(x) en fonction du nombre x de kilomètres. Est-ce une application linéaire ? Combien coûtent 8 km ? Avec 2 100 F, combien de kilomètres peut-on parcourir ?",
    "donnees": null,
    "reponse": null,
    "corrige": "p(x) = 150x : c’est une application linéaire de coefficient 150 (le prix est proportionnel à la distance). Pour 8 km : p(8) = 150 × 8 = 1 200 F. Avec 2 100 F : 150x = 2 100, donc x = 14 km.",
    "indice": "Image pour la première question, antécédent pour la seconde."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 24) ; Sunudaara, « Application linéaire, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les pourcentages (augmentation, diminution) sont-ils traités dans ce chapitre en 4ème ?",
  "Un schéma à dessiner (deux droites passant par l’origine)."
]
```
