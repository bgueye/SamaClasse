# Géométrie dans l’espace (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 13 « Géométrie dans l’espace » (`chapitre_id` 508)
- Statut prévu : `a_verifier`

## Titre

Géométrie dans l’espace : droites et plans, positions relatives, parallélisme et orthogonalité

## Objectifs

- Utiliser les règles d’incidence pour déterminer un plan
- Étudier la position relative de deux droites, d’une droite et d’un plan, de deux plans
- Déterminer l’intersection de deux plans
- Utiliser le parallélisme et l’orthogonalité dans un cube ou un tétraèdre

## Introduction

Une case, une boîte de sucre, une pyramide, un château d’eau : le monde a trois dimensions. Dans l’espace, deux droites peuvent ne pas se couper sans être parallèles, ce qui est impossible dans le plan. Ce chapitre donne les règles pour raisonner sur des solides dessinés en **perspective cavalière** : quels points sont dans un même plan, où deux plans se coupent, quand une droite est perpendiculaire à un plan.

## Corps

## 1. Règles d’incidence

- Par deux points distincts passe **une seule droite**.
- Par trois points **non alignés** passe **un seul plan**. Un plan est aussi déterminé par une droite et un point extérieur, ou par deux droites sécantes, ou par deux droites parallèles distinctes.
- Si deux points distincts d’une droite sont dans un plan, **toute la droite** est dans ce plan.
- Dans chaque plan de l’espace, on applique **tous les théorèmes de géométrie plane** (Thalès, Pythagore…).

**Perspective cavalière.** Les faces de face sont en vraie grandeur ; les fuyantes sont réduites et inclinées ; deux droites parallèles restent parallèles sur le dessin ; les traits cachés sont en pointillés.

## 2. Positions relatives

**Deux droites** sont :
- **coplanaires** (dans un même plan) : sécantes ou parallèles ;
- **non coplanaires** : elles ne se coupent pas et ne sont pas parallèles.

*Exemple dans le cube ABCDEFGH :* (AB) et (EF) sont parallèles ; (AB) et (BF) sont sécantes en B ; (AB) et (CG) sont **non coplanaires**.

*[Schéma : cube ABCDEFGH en perspective cavalière, face ABCD en bas et EFGH en haut, avec les arêtes cachées en pointillés]*

**Une droite et un plan** : la droite est contenue dans le plan, ou elle le coupe en un seul point, ou elle lui est **parallèle** (sans point commun).

**Deux plans** : ils sont **parallèles** (confondus ou sans point commun) ou **sécants** suivant une **droite**.

## 3. Intersection de deux plans

Pour trouver la droite d’intersection de deux plans sécants, on cherche **deux points communs** aux deux plans.

*Exemple :* dans un tétraèdre ABCD, I est un point de [AB] et J un point de [CD]. I appartient au plan (AJB) (car il est sur (AB)) et au plan (CID). J appartient au plan (CID) (car il est sur (CD)) et au plan (AJB). Les deux plans se coupent donc suivant la droite **(IJ)**.

## 4. Parallélisme

- Si une droite (d) est parallèle à une droite (d′) contenue dans un plan P, alors (d) est **parallèle à P**.
- Si un plan contient **deux droites sécantes** parallèles à un autre plan, les deux plans sont **parallèles**.
- **Théorème du toit** : si deux plans sécants contiennent deux droites parallèles, leur droite d’intersection est parallèle à ces deux droites.
- Si deux plans sont parallèles, tout plan qui coupe l’un coupe l’autre, et les deux droites d’intersection sont **parallèles**.

## 5. Orthogonalité

- Deux droites de l’espace sont **orthogonales** si leurs parallèles menées par un même point sont perpendiculaires. Elles peuvent être orthogonales sans se couper : dans le cube, (AB) et (CG) sont orthogonales.
- Une droite est **perpendiculaire à un plan** si elle est orthogonale à **deux droites sécantes** de ce plan. Elle est alors orthogonale à toutes les droites du plan.

*Exemple :* dans le cube, (AE) est orthogonale à (AB) et à (AD), sécantes et contenues dans la face ABCD : (AE) est perpendiculaire au plan (ABC).

## À retenir

```json
[
  {"notion": "Plan", "essentiel": "Déterminé par trois points non alignés, une droite et un point, ou deux droites sécantes ou parallèles"},
  {"notion": "Deux droites", "essentiel": "Coplanaires (sécantes ou parallèles) ou non coplanaires"},
  {"notion": "Deux plans", "essentiel": "Parallèles ou sécants suivant une droite ; on la trouve avec deux points communs"},
  {"notion": "Théorème du toit", "essentiel": "Deux plans sécants contenant deux droites parallèles se coupent suivant une parallèle à ces droites"},
  {"notion": "Droite perpendiculaire à un plan", "essentiel": "Orthogonale à deux droites sécantes du plan"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Dans le cube ABCDEFGH (face ABCD en bas, E au-dessus de A, F au-dessus de B, G au-dessus de C, H au-dessus de D), choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les droites (AB) et (CG) sont :", "choix": ["sécantes", "parallèles", "non coplanaires"]},
      {"q": "Les droites (AB) et (HG) sont :", "choix": ["parallèles", "sécantes", "non coplanaires"]},
      {"q": "Les plans (ABC) et (EFG) sont :", "choix": ["parallèles", "sécants", "confondus"]}
    ]},
    "reponse": [2, 0, 0],
    "corrige": "1. (AB) est dans la face du bas, (CG) est une arête verticale qui ne passe pas par A ni B : elles ne se coupent pas et ne sont pas parallèles, donc non coplanaires. 2. (HG) est parallèle à (DC), elle-même parallèle à (AB) : parallèles. 3. Ce sont les faces du bas et du haut : parallèles.",
    "indice": "Dessine le cube et repère chaque arête."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Deux droites qui ne se coupent pas sont toujours parallèles.",
      "Trois points non alignés déterminent un unique plan.",
      "Dans le cube, (AE) est perpendiculaire au plan (ABC).",
      "Deux plans sécants se coupent suivant une droite."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : dans l’espace, elles peuvent être non coplanaires. 2. Vrai. 3. Vrai : (AE) est orthogonale à (AB) et (AD), sécantes dans ce plan. 4. Vrai.",
    "indice": "Pense au cube pour trouver un contre-exemple."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Dans le cube ABCDEFGH, classe les droites suivantes selon leur position par rapport à la droite (AB) : (EF), (BF), (CG), (DC), (EH), (AD).",
    "donnees": {"categories": ["Parallèle à (AB)", "Sécante à (AB)", "Non coplanaire avec (AB)"]},
    "reponse": {"Parallèle à (AB)": ["(EF)", "(DC)"], "Sécante à (AB)": ["(BF)", "(AD)"], "Non coplanaire avec (AB)": ["(CG)", "(EH)"]},
    "corrige": "(EF) et (DC) sont parallèles à (AB). (BF) coupe (AB) en B, (AD) la coupe en A. (CG) et (EH) ne la coupent pas et ne lui sont pas parallèles : non coplanaires.",
    "indice": "Deux droites parallèles ou sécantes sont dans un même plan."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "ABCD est un tétraèdre, I un point de [AB] et J un point de [CD]. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le point I appartient au plan :", "choix": ["(AJB)", "(BCD)", "(ACD)"]},
      {"q": "L’intersection des plans (AJB) et (CID) est la droite :", "choix": ["(IJ)", "(AB)", "(CD)"]}
    ]},
    "reponse": [0, 0],
    "corrige": "1. I est sur (AB), qui est contenue dans le plan (AJB). 2. I et J sont tous deux dans (AJB) et dans (CID) : les plans se coupent suivant (IJ).",
    "indice": "Cherche deux points communs aux deux plans."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "SABCD est une pyramide à base carrée ABCD. Détermine la droite d’intersection des plans (SAB) et (SCD), en justifiant.",
    "donnees": null,
    "reponse": null,
    "corrige": "S est un point commun aux deux plans. Les droites (AB) et (CD) sont parallèles (côtés opposés du carré) ; (AB) est dans (SAB) et (CD) dans (SCD). D’après le théorème du toit, les deux plans, sécants en une droite passant par S, se coupent suivant la droite passant par S et parallèle à (AB) et à (CD).",
    "indice": "Utilise le théorème du toit."
  }
]
```

## Sources et fidélité

- Programme : SunuMaths, fiche de TD « Géométrie dans l’espace » de 2nde S (tétraèdre, cube ABCDEFGH, pyramide SABCD, intersections de plans) ; l’exercice du tétraèdre et des plans (AJB) et (CID) en est inspiré. Aucun cours rédigé trouvé pour ce chapitre : contenu d’après le programme et les connaissances usuelles.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le théorème du toit et l’orthogonalité droite-plan sont-ils au programme de Seconde S ?",
  "Les sections planes d’un cube ou d’un tétraèdre sont-elles demandées ?",
  "Les calculs de volumes et d’aires (pyramide, cône, sphère) font-ils partie de ce chapitre ?"
]
```
