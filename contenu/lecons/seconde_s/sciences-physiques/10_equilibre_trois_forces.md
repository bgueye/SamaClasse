# Équilibre d’un solide soumis à des forces non parallèles (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 10 « Équilibre d’un solide soumis à des forces non parallèles » (`chapitre_id` 498)
- Statut prévu : `a_verifier`

## Titre

Équilibre d’un solide soumis à deux puis à trois forces

## Objectifs

- Énoncer les conditions d’équilibre d’un solide soumis à deux forces
- Énoncer les conditions d’équilibre d’un solide soumis à trois forces non parallèles
- Résoudre un problème d’équilibre par la méthode graphique (triangle des forces)
- Résoudre un problème d’équilibre par projection sur deux axes

## Introduction

Une lampe accrochée au plafond, une pirogue tirée sur la plage et retenue par une corde, un panneau publicitaire tenu par deux câbles : tous ces objets restent immobiles alors que plusieurs forces agissent sur eux. Dans cette leçon, tu apprends à quelles conditions ces forces se compensent, et comment calculer la valeur d’une force inconnue.

## Corps

## 1. Méthode générale

Pour étudier l’équilibre d’un solide, on suit toujours les mêmes étapes :

1. préciser le **système** étudié ;
2. choisir le **référentiel** (ici, le référentiel terrestre) ;
3. faire le **bilan des forces extérieures** qui s’exercent sur le système ;
4. écrire la **condition d’équilibre** ;
5. la **résoudre** graphiquement ou par projection.

## 2. Solide soumis à deux forces

Un solide léger (son poids est négligeable) est tiré par deux fils reliés à deux dynamomètres. À l’équilibre, on constate que les fils sont **dans le prolongement l’un de l’autre** et que les dynamomètres indiquent la **même valeur**.

**Condition d’équilibre :** si un solide soumis à deux forces F⃗₁ et F⃗₂ est en équilibre, ces deux forces ont :

- la **même droite d’action** ;
- des **sens contraires** ;
- la **même intensité**.

Autrement dit : **F⃗₁ + F⃗₂ = 0⃗**, avec la même droite d’action. La somme nulle ne suffit pas : deux forces opposées qui n’ont pas la même droite d’action font **tourner** le solide.

*Exemples :* une lampe suspendue à un fil : T = P. Un livre posé sur une table horizontale : R = P.

## 3. Solide soumis à trois forces non parallèles

Une plaque légère est tirée par trois fils. À l’équilibre, on constate que :

- les trois forces sont dans un **même plan** : elles sont **coplanaires** ;
- leurs droites d’action passent par un **même point** : elles sont **concourantes** ;
- placées bout à bout, les trois flèches forment un **triangle fermé**.

**Conditions d’équilibre :** si un solide soumis à trois forces non parallèles F⃗₁, F⃗₂ et F⃗₃ est en équilibre :

- les trois forces sont **coplanaires** et **concourantes** ;
- leur somme vectorielle est nulle : **F⃗₁ + F⃗₂ + F⃗₃ = 0⃗**.

## 4. Méthode graphique : le triangle des forces

On choisit une échelle. On trace la force connue, puis, à son extrémité, une droite parallèle à la deuxième force, et à son origine une droite parallèle à la troisième. Ces droites se coupent et ferment le **triangle des forces** ; on mesure les côtés et on les convertit avec l’échelle.

## 5. Méthode analytique : projection sur deux axes

On choisit deux axes perpendiculaires Ox et Oy, puis on projette la relation F⃗₁ + F⃗₂ + F⃗₃ = 0⃗ sur chaque axe. On obtient deux équations. Une force F qui fait un angle α avec un axe a pour projection **F × cos α** sur cet axe et **F × sin α** sur l’axe perpendiculaire (avec le signe qui convient).

**Exemple : solide sur un plan incliné sans frottement.** Une caisse de masse m = 2 kg est retenue sur un plan incliné d’un angle α = 30° par un fil parallèle à la pente. On prend g = 10 N/kg.

- Forces : le poids P⃗ (P = m × g = 20 N), la réaction R⃗ du plan (perpendiculaire au plan, car il n’y a pas de frottement) et la tension T⃗ du fil (parallèle à la pente, vers le haut).
- On choisit l’axe Ox le long de la pente, vers le haut, et Oy perpendiculaire au plan.
- Projection sur Ox : T − P × sin α = 0, donc **T = P × sin α = 20 × 0,5 = 10 N**.
- Projection sur Oy : R − P × cos α = 0, donc **R = P × cos α = 20 × 0,866 ≈ 17,3 N**.

*[Schéma : caisse en équilibre sur un plan incliné de 30°, avec le poids vertical, la réaction perpendiculaire au plan et la tension du fil parallèle à la pente ; axes Ox le long de la pente et Oy perpendiculaire]*

## À retenir

```json
[
  {"notion": "Méthode", "essentiel": "Système, référentiel, bilan des forces extérieures, condition d’équilibre, résolution"},
  {"notion": "Deux forces", "essentiel": "Même droite d’action, sens contraires, même intensité : F⃗₁ + F⃗₂ = 0⃗"},
  {"notion": "Trois forces", "essentiel": "Coplanaires, concourantes, et F⃗₁ + F⃗₂ + F⃗₃ = 0⃗"},
  {"notion": "Méthode graphique", "essentiel": "Les trois forces bout à bout forment un triangle fermé"},
  {"notion": "Projection", "essentiel": "On projette la somme nulle sur deux axes perpendiculaires : deux équations"}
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
      {"q": "Un solide soumis à deux forces opposées mais sans la même droite d’action :", "choix": ["est en équilibre", "tourne", "monte"]},
      {"q": "À l’équilibre, trois forces non parallèles sont :", "choix": ["parallèles", "concourantes", "de même intensité"]},
      {"q": "Sans frottement, la réaction d’un plan incliné est :", "choix": ["verticale", "parallèle à la pente", "perpendiculaire au plan"]}
    ]},
    "reponse": [1, 1, 2],
    "corrige": "1. Il manque la même droite d’action : le solide tourne. 2. Leurs droites d’action passent par un même point. 3. Sans frottement, la réaction est normale au plan.",
    "indice": "La somme nulle ne suffit pas pour deux forces."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ? (solide soumis à trois forces non parallèles, en équilibre)",
    "donnees": {"affirmations": [
      "Les trois forces ont toujours la même intensité.",
      "Les trois forces sont dans un même plan.",
      "Placées bout à bout, elles forment un triangle fermé.",
      "Leur somme vectorielle est nulle."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : en général, leurs intensités sont différentes. 2. Vrai : elles sont coplanaires. 3. Vrai : c’est le triangle des forces. 4. Vrai.",
    "indice": "Pense au triangle des forces."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une bille de masse m = 0,4 kg est suspendue à un fil. Un aimant exerce sur elle une force horizontale F⃗ ; à l’équilibre, le fil fait un angle α = 30° avec la verticale. On prend g = 10 N/kg, cos 30° ≈ 0,866 et tan 30° ≈ 0,577. Calcule le poids P, la tension T du fil et la force F (en N, à 0,01 près).",
    "donnees": null,
    "reponse": {"P_N": 4, "T_N": 4.62, "F_N": 2.31},
    "corrige": "P = m × g = 0,4 × 10 = 4 N. Projection sur la verticale : T × cos α − P = 0, donc T = P ÷ cos α = 4 ÷ 0,866 ≈ 4,62 N. Projection sur l’horizontale : F − T × sin α = 0, donc F = T × sin α = P × tan α = 4 × 0,577 ≈ 2,31 N.",
    "indice": "Projette sur la verticale pour T, puis sur l’horizontale pour F."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une pirogue de masse 300 kg est retenue sur une rampe sans frottement inclinée de 20° par une corde parallèle à la rampe. On prend g = 10 N/kg, sin 20° ≈ 0,342 et cos 20° ≈ 0,940. Calcule la tension T de la corde et la réaction R de la rampe, en N.",
    "donnees": null,
    "reponse": {"T_N": 1026, "R_N": 2820},
    "corrige": "P = 300 × 10 = 3 000 N. Projection le long de la rampe : T = P × sin 20° = 3 000 × 0,342 = 1 026 N. Projection perpendiculaire : R = P × cos 20° = 3 000 × 0,940 = 2 820 N.",
    "indice": "C’est le même raisonnement que la caisse sur le plan incliné."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Une lanterne de poids P = 30 N est suspendue au milieu d’un câble accroché à deux poteaux ; les deux moitiés du câble font chacune un angle de 60° avec la verticale. Montre que la tension de chaque moitié vaut 30 N. Que deviendrait cette tension si le câble était presque horizontal ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Sur le point d’attache s’exercent P⃗ et les deux tensions T⃗₁ et T⃗₂, de même valeur T par symétrie. Projection sur la verticale : 2 × T × cos 60° − P = 0, donc T = P ÷ (2 × 0,5) = 30 N. Si le câble devient presque horizontal, l’angle avec la verticale s’approche de 90° et cos α s’approche de 0 : T = P ÷ (2 cos α) devient très grande. C’est pourquoi un câble trop tendu peut casser.",
    "indice": "Par symétrie, les deux tensions ont la même valeur."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Équilibre d’un solide soumis à des forces non parallèles » (Seconde S).
- Rédaction originale, aucun passage recopié. Les exemples (caisse, bille et aimant, pirogue, lanterne) sont rédigés pour la leçon ; la source utilise un ressort et un aimant.

## Points à vérifier

```json
[
  "Les élèves de Seconde S utilisent-ils déjà sinus, cosinus et tangente dans les projections, ou seulement la méthode graphique ?",
  "Les frottements (réaction inclinée, angle de frottement) sont-ils vus dans ce chapitre ?"
]
```
