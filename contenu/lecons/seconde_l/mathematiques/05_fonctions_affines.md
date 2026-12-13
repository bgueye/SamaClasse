# Fonctions affines et droites du plan (Seconde L, mathématiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, mathématiques, n° 5 « Fonctions affines et droites du plan » (`chapitre_id` 116)
- Statut prévu : `a_verifier`

## Titre

Fonctions affines et équations de droites

## Objectifs

- Reconnaître une fonction affine et donner son sens de variation
- Représenter graphiquement une fonction affine
- Calculer le coefficient directeur et l’équation d’une droite passant par deux points
- Étudier la position de deux droites et calculer leur point d’intersection

## Introduction

Un taxi demande une prise en charge de 500 F, puis 300 F par kilomètre. Pour x kilomètres, le prix est **f(x) = 300x + 500**. Cette fonction est une **fonction affine**. Sa représentation graphique est une **droite**. Dans cette leçon, tu apprends à passer de la fonction à la droite, et de la droite à son équation.

## Corps

## 1. Fonction affine

Une fonction **affine** est une fonction de la forme **f(x) = ax + b**, où a et b sont des réels fixés. Elle est définie sur ℝ.

- Si **b = 0**, f(x) = ax : f est **linéaire** (situation de proportionnalité).
- Si **a = 0**, f(x) = b : f est **constante**.

## 2. Sens de variation

Pour deux réels x₁ et x₂ : f(x₂) − f(x₁) = a(x₂ − x₁). Donc :

- si **a > 0**, f est **croissante** sur ℝ ;
- si **a < 0**, f est **décroissante** sur ℝ ;
- si **a = 0**, f est constante.

## 3. Représentation graphique

Dans un repère, la représentation graphique de f(x) = ax + b est une **droite** :

- **b** est l’**ordonnée à l’origine** : la droite passe par le point (0 ; b) ;
- **a** est le **coefficient directeur** (ou pente) : quand x augmente de 1, y augmente de a.

Pour la tracer, il suffit de **deux points**. *Exemple :* f(x) = 2x + 1 passe par (0 ; 1) et (2 ; 5).

**Calcul de a à partir de deux points.** Si la droite passe par A(x_A ; y_A) et B(x_B ; y_B), avec x_A ≠ x_B :

> **a = (y_B − y_A) ÷ (x_B − x_A)**

*Exemple :* A(1 ; 3) et B(4 ; 9) : a = (9 − 3) ÷ (4 − 1) = 2. Puis b : 3 = 2 × 1 + b, donc b = 1. La droite (AB) a pour équation **y = 2x + 1**.

## 4. Équations de droites

- Toute droite **non parallèle à l’axe des ordonnées** a une équation de la forme **y = ax + b**.
- Une droite **parallèle à l’axe des ordonnées** a une équation de la forme **x = c** (elle ne représente pas une fonction).
- Un point M(x ; y) est sur la droite d’équation y = ax + b si et seulement si ses coordonnées vérifient l’égalité.

## 5. Positions de deux droites

Soit (D) : y = ax + b et (D′) : y = a′x + b′.

- (D) et (D′) sont **parallèles** si et seulement si **a = a′** (même coefficient directeur). Si de plus b = b′, elles sont confondues.
- Si a ≠ a′, elles sont **sécantes**. On trouve le point d’intersection en résolvant ax + b = a′x + b′.

*Exemple :* y = 2x + 1 et y = −x + 4. 2x + 1 = −x + 4 donne 3x = 3, x = 1, puis y = 3. Point d’intersection : **I(1 ; 3)**.

*[Schéma : dans un repère orthonormé, les droites d’équations y = 2x + 1 et y = −x + 4, qui se coupent au point I(1 ; 3) ; ordonnées à l’origine 1 et 4 marquées sur l’axe des ordonnées]*

**Remarque.** Dans un repère **orthonormé**, les deux droites sont **perpendiculaires** si et seulement si **a × a′ = −1**.

## 6. Application : comparer deux tarifs

Location d’une voiture. Tarif A : 5 000 F plus 1 000 F par jour, soit f(x) = 1 000x + 5 000. Tarif B : 2 000 F par jour, soit g(x) = 2 000x. Les deux tarifs sont égaux quand 1 000x + 5 000 = 2 000x, c’est-à-dire pour **x = 5 jours**. En dessous de 5 jours, B est moins cher ; au-delà, A est moins cher.

## À retenir

```json
[
  {"notion": "Fonction affine", "essentiel": "f(x) = ax + b ; linéaire si b = 0, constante si a = 0"},
  {"notion": "Sens de variation", "essentiel": "a > 0 : croissante ; a < 0 : décroissante"},
  {"notion": "Représentation", "essentiel": "Une droite d’ordonnée à l’origine b et de coefficient directeur a"},
  {"notion": "Coefficient directeur", "essentiel": "a = (y_B − y_A) ÷ (x_B − x_A) pour deux points A et B de la droite"},
  {"notion": "Deux droites", "essentiel": "Parallèles si même coefficient directeur ; sinon sécantes : on résout ax + b = a′x + b′"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque fonction à son sens de variation.",
    "donnees": {"gauche": ["f(x) = 3x − 2", "g(x) = −2x + 5", "h(x) = 4"], "droite": ["constante", "croissante", "décroissante"]},
    "reponse": {"f(x) = 3x − 2": "croissante", "g(x) = −2x + 5": "décroissante", "h(x) = 4": "constante"},
    "corrige": "f : a = 3 > 0, croissante. g : a = −2 < 0, décroissante. h : a = 0, constante.",
    "indice": "Regarde le signe du coefficient de x."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "f est une fonction affine telle que f(2) = 7 et f(5) = 13. Détermine a et b tels que f(x) = ax + b.",
    "donnees": null,
    "reponse": {"a": 2, "b": 3},
    "corrige": "a = (13 − 7) ÷ (5 − 2) = 6 ÷ 3 = 2. Puis 7 = 2 × 2 + b, donc b = 3. f(x) = 2x + 3. Vérification : f(5) = 10 + 3 = 13.",
    "indice": "a = (f(5) − f(2)) ÷ (5 − 2)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule les coordonnées du point d’intersection des droites d’équations y = 3x − 1 et y = −x + 7.",
    "donnees": null,
    "reponse": {"x": 2, "y": 5},
    "corrige": "3x − 1 = −x + 7 donne 4x = 8, donc x = 2. Puis y = 3 × 2 − 1 = 5. Vérification : −2 + 7 = 5. Point d’intersection : (2 ; 5).",
    "indice": "Égale les deux expressions de y."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les droites d’équations y = 2x + 1 et y = 2x − 3 sont :", "choix": ["sécantes", "parallèles", "confondues"]},
      {"q": "La droite de coefficient directeur 3 qui passe par (0 ; −2) a pour équation :", "choix": ["y = 3x − 2", "y = −2x + 3", "y = 3x + 2"]},
      {"q": "La droite parallèle à l’axe des ordonnées qui passe par (4 ; 1) a pour équation :", "choix": ["y = 4", "x = 4", "y = x + 4"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Même coefficient directeur 2, ordonnées à l’origine différentes : parallèles. 2. a = 3 et b = −2 : y = 3x − 2. 3. Tous ses points ont pour abscisse 4 : x = 4.",
    "indice": "Compare les coefficients directeurs."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pour louer une voiture, le tarif A coûte 5 000 F plus 1 000 F par jour, le tarif B coûte 2 000 F par jour. Écris le prix de chaque tarif en fonction du nombre x de jours, puis dis quel tarif choisir selon la durée de location.",
    "donnees": null,
    "reponse": null,
    "corrige": "Tarif A : f(x) = 1 000x + 5 000 (fonction affine). Tarif B : g(x) = 2 000x (fonction linéaire). Les prix sont égaux quand 1 000x + 5 000 = 2 000x, soit x = 5 (10 000 F). Pour moins de 5 jours, g(x) < f(x) : le tarif B est moins cher. Pour plus de 5 jours, le tarif A est moins cher. Pour 5 jours, les deux coûtent 10 000 F. Graphiquement, c’est le point d’intersection des deux droites.",
    "indice": "Cherche le nombre de jours pour lequel les deux prix sont égaux."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiche de TD de Seconde L « Fonctions affines et droites du plan » ; Sunudaara, cours de Seconde. La fiche SunuMaths n’a pas pu être ouverte (protection du site).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La condition de perpendicularité a × a′ = −1 est-elle au programme de Seconde L ? Je l’ai mise en simple remarque.",
  "Le cours utilise-t-il « coefficient directeur » ou « pente » ?",
  "Un schéma à dessiner : les droites y = 2x + 1 et y = −x + 4 et leur point d’intersection."
]
```
