# Équilibre d’un solide mobile autour d’un axe fixe (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 11 « Équilibre d’un solide mobile autour d’un axe fixe » (`chapitre_id` 497)
- Statut prévu : `a_verifier`

## Titre

Moment d’une force, couple et théorème des moments

## Objectifs

- Reconnaître une force qui a un effet de rotation autour d’un axe
- Calculer le moment d’une force : M = ± F × d
- Calculer le moment d’un couple de forces et d’un couple de torsion
- Appliquer le théorème des moments et les conditions d’équilibre

## Introduction

Pour ouvrir une porte, on pousse près de la poignée, loin des gonds. Pour desserrer un écrou, on prend une longue clé. Pour soulever une lourde pierre, on utilise une barre et un appui. Dans tous ces cas, une même force est plus efficace si elle s’exerce **loin de l’axe** de rotation. Dans cette leçon, tu découvres la grandeur qui mesure cet effet : le **moment** d’une force.

## Corps

## 1. Solide mobile autour d’un axe

Une porte tourne autour de la droite qui passe par ses gonds ; le fléau d’une balance tourne autour de son couteau. Cette droite est l’**axe de rotation** Δ.

On choisit un **sens positif** de rotation, souvent le sens inverse des aiguilles d’une montre (sens trigonométrique).

**Quelles forces font tourner ?** Une force n’a **aucun effet de rotation** si sa droite d’action est **parallèle** à l’axe ou si elle **coupe** l’axe. Les autres forces peuvent faire tourner le solide.

**Bras de levier :** c’est la **distance d** entre l’axe et la droite d’action de la force, mesurée perpendiculairement à cette droite.

## 2. Moment d’une force

Une barre à trous tourne autour d’un axe horizontal. On la maintient horizontale avec un dynamomètre placé à différentes distances de l’axe. On constate que plus le bras de levier est petit, plus la force nécessaire est grande, et que le produit **F × d reste constant**.

| F (N) | 0,25 | 0,40 | 0,50 | 1,00 |
|---|---|---|---|---|
| d (m) | 0,16 | 0,10 | 0,08 | 0,04 |
| F × d (N·m) | 0,040 | 0,040 | 0,040 | 0,040 |

Le **moment** d’une force F⃗ par rapport à l’axe Δ est :

**M_Δ(F⃗) = ± F × d**, en **newton-mètre (N·m)**.

- signe **+** si la force tend à faire tourner le solide dans le sens positif ;
- signe **−** dans le cas contraire.

Si la droite d’action passe par l’axe, d = 0 et le moment est nul.

*Exemple :* on pousse une porte avec une force de 20 N, perpendiculaire à la porte, à 0,8 m des gonds : M = 20 × 0,8 = **16 N·m**. À 0,2 m des gonds, il faudrait 80 N pour le même effet.

## 3. Couple de forces

Un **couple** est formé de deux forces **parallèles**, de **sens contraires** et de **même intensité** F, dont les droites d’action sont distantes de d. Il fait tourner le solide sans le déplacer : c’est l’action des deux mains sur un volant ou sur un robinet.

Son moment par rapport à un axe perpendiculaire à son plan est : **M = ± F × d**, où d est la distance entre les deux droites d’action. Ce moment ne dépend pas de la position de l’axe.

*Exemple :* sur un volant de 40 cm de diamètre, chaque main exerce 15 N : M = 15 × 0,40 = **6 N·m**.

**Couple de torsion :** un fil métallique tordu d’un angle α exerce un couple de rappel dont le moment est proportionnel à l’angle : **M = −C × α**, avec C la **constante de torsion** du fil (N·m/rad) et α en radian.

## 4. Théorème des moments

**Énoncé :** si un solide mobile autour d’un axe fixe Δ est en équilibre, la **somme algébrique des moments** de toutes les forces extérieures par rapport à Δ est **nulle** :

**Σ M_Δ(F⃗_ext) = 0**.

Autrement dit, la somme des moments qui tendent à faire tourner le solide dans un sens est égale à la somme des moments qui tendent à le faire tourner dans l’autre.

**Conditions d’équilibre d’un solide mobile autour d’un axe fixe :**

- **Σ F⃗_ext = 0⃗** : le centre de gravité ne se déplace pas (condition de non-translation) ;
- **Σ M_Δ(F⃗_ext) = 0** : le solide ne tourne pas (condition de non-rotation).

La réaction de l’axe passe par l’axe : son moment est nul. C’est pourquoi on peut l’ignorer dans le théorème des moments.

*Exemple : la bascule (le levier).* Deux enfants sont assis sur une balançoire à bascule. Awa (P₁ = 300 N) est à d₁ = 2 m de l’axe. Pour équilibrer, Moussa (P₂ = 400 N) doit s’asseoir à d₂ tel que 300 × 2 − 400 × d₂ = 0, soit **d₂ = 1,5 m**.

*[Schéma : barre en équilibre autour d’un axe O, avec deux poids accrochés de part et d’autre à des distances d₁ et d₂, et les bras de levier indiqués]*

## À retenir

```json
[
  {"notion": "Effet de rotation", "essentiel": "Une force parallèle à l’axe ou dont la droite d’action coupe l’axe ne fait pas tourner"},
  {"notion": "Moment", "essentiel": "M_Δ(F⃗) = ± F × d en N·m ; d : bras de levier"},
  {"notion": "Couple", "essentiel": "Deux forces parallèles, opposées, de même valeur : M = F × d"},
  {"notion": "Théorème des moments", "essentiel": "À l’équilibre, Σ M_Δ(F⃗_ext) = 0"},
  {"notion": "Conditions d’équilibre", "essentiel": "Σ F⃗_ext = 0⃗ (non-translation) et Σ M_Δ = 0 (non-rotation)"}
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
      {"q": "Une force dont la droite d’action coupe l’axe de rotation :", "choix": ["a un moment nul", "a un moment maximal", "fait toujours tourner le solide"]},
      {"q": "Le moment d’une force s’exprime en :", "choix": ["N", "N·m", "N/m"]},
      {"q": "Pour un même moment, si le bras de levier double, la force nécessaire :", "choix": ["double", "est divisée par deux", "ne change pas"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Son bras de levier est nul : M = 0. 2. Newton-mètre. 3. F × d est constant : si d double, F est divisée par deux.",
    "indice": "M = F × d."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un mécanicien desserre un écrou avec une clé de 25 cm en exerçant une force de 120 N perpendiculaire à la clé, à son extrémité. Calcule le moment M de cette force. Quelle force F₂ faudrait-il avec une clé de 40 cm pour le même moment ?",
    "donnees": null,
    "reponse": {"M_Nm": 30, "F2_N": 75},
    "corrige": "M = F × d = 120 × 0,25 = 30 N·m. Avec 0,40 m : F₂ = 30 ÷ 0,40 = 75 N.",
    "indice": "Convertis les centimètres en mètres."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une barre légère tourne autour d’un axe O. À gauche, on accroche une charge de 6 N à 0,15 m de O. À droite, on accroche une charge de 4 N. À quelle distance d de O faut-il la placer pour l’équilibre ? Avec la même charge de 4 N placée à 0,20 m, quelle force verticale F supplémentaire faut-il ajouter à droite, à 0,10 m de O ?",
    "donnees": null,
    "reponse": {"d_m": 0.225, "F_N": 1},
    "corrige": "Théorème des moments : 6 × 0,15 = 4 × d, donc d = 0,9 ÷ 4 = 0,225 m. Avec la charge à 0,20 m : 4 × 0,20 = 0,8 N·m ; il manque 0,9 − 0,8 = 0,1 N·m, apporté par F × 0,10 : F = 1 N.",
    "indice": "Moments à gauche = moments à droite."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La réaction de l’axe intervient dans le théorème des moments avec un moment non nul.",
      "Un couple de forces fait tourner un solide sans le déplacer.",
      "On pousse une porte plus facilement près des gonds que près de la poignée.",
      "Le moment d’un couple de deux forces de 10 N distantes de 0,3 m vaut 3 N·m."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : la réaction passe par l’axe, son moment est nul. 2. Vrai. 3. Faux : près des gonds, le bras de levier est petit, il faut une force plus grande. 4. Vrai : 10 × 0,3 = 3 N·m.",
    "indice": "Une force dont la droite d’action passe par l’axe a un moment nul."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un ouvrier veut soulever une pierre de poids 900 N avec une barre de fer de 1,8 m posée sur un caillou servant d’appui. La pierre est à 0,3 m de l’appui. Quelle force minimale doit-il exercer, perpendiculairement à la barre, à l’autre extrémité ? Explique pourquoi le levier « multiplie » la force.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le bras de levier de l’ouvrier vaut 1,8 − 0,3 = 1,5 m. Théorème des moments par rapport à l’appui : 900 × 0,3 = F × 1,5, donc F = 270 ÷ 1,5 = 180 N. Le levier « multiplie » la force par 5 parce que le bras de levier de l’ouvrier est 5 fois plus grand que celui de la pierre : un petit effort loin de l’axe équilibre une grande force près de l’axe. En contrepartie, l’ouvrier doit déplacer son extrémité de la barre 5 fois plus que la pierre ne monte.",
    "indice": "L’appui est l’axe de rotation."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Équilibre d’un solide mobile autour d’un axe fixe » (Seconde S).
- Erreurs de la source non reprises : dans son tableau, les bras de levier 0,9 m, 0,8 m et 0,6 m (il faut 0,09, 0,08 et 0,06 m pour que F × d soit constant) ; la première condition d’équilibre appelée « condition de non-rotation » (c’est la non-translation) ; une confusion entre les deux sens de rotation. Le tableau de mesures de la leçon est rédigé pour l’occasion.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le couple de torsion (M = −C × α) est-il exigé en Seconde S ?",
  "Le cahier choisit-il le sens trigonométrique comme sens positif par défaut ?"
]
```
