# Rectangle (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 12 « Rectangle » (`chapitre_id` 637, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le rectangle, un parallélogramme particulier

## Objectifs

- Connaître la définition et les propriétés du rectangle
- Démontrer qu’un quadrilatère est un rectangle
- Construire un rectangle à partir de données
- Calculer le périmètre et l’aire d’un rectangle

## Introduction

La porte de ta classe, ton cahier, un terrain de football : tous ont la forme d’un **rectangle**. Le rectangle est un parallélogramme particulier ; il a donc toutes ses propriétés, et une de plus, sur ses diagonales.

## Corps

## 1. Définition

> Un **rectangle** est un quadrilatère qui a **quatre angles droits**.

Un rectangle est un **parallélogramme** : ses côtés opposés sont parallèles, car deux droites perpendiculaires à une même droite sont parallèles.

## 2. Propriétés

Si ABCD est un rectangle, alors :

- ses **côtés opposés** sont parallèles et de **même longueur** ;
- ses **diagonales** se coupent en leur **milieu** et ont la **même longueur** : AC = BD ;
- il a un **centre de symétrie** (le point d’intersection O des diagonales) et **deux axes de symétrie** (les médiatrices de ses côtés) ;
- ses quatre sommets sont sur un même **cercle** de centre O, dont le diamètre est une diagonale.

*Exemple :* ABCD est un rectangle de centre L avec LC = 4 cm. Alors AC = 2 × 4 = 8 cm et BD = AC = 8 cm.

## 3. Reconnaître un rectangle

Un quadrilatère est un rectangle si :

- il a **trois angles droits** (le quatrième l’est alors forcément) ;
- c’est un **parallélogramme** qui a **un angle droit** ;
- c’est un **parallélogramme** dont les **diagonales ont la même longueur** ;
- ses **diagonales ont le même milieu et la même longueur**.

**Attention :** un quadrilatère dont les diagonales ont seulement la même longueur n’est pas forcément un rectangle.

## 4. Construire un rectangle

- **Avec ses côtés** : on trace [AB], puis les perpendiculaires à (AB) en A et en B ; on reporte la largeur.
- **Avec ses diagonales** : on trace deux segments de même longueur qui ont le même milieu ; leurs extrémités sont les sommets du rectangle.

## 5. Périmètre et aire

- **Périmètre** : P = 2 × (L + ℓ).
- **Aire** : A = L × ℓ.

*Exemple :* un rectangle a un périmètre de 20 cm et une longueur de 6,5 cm. Sa largeur est 20 ÷ 2 − 6,5 = 3,5 cm et son aire 6,5 × 3,5 = 22,75 cm².

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Quadrilatère qui a quatre angles droits ; c’est un parallélogramme particulier"},
  {"notion": "Diagonales", "essentiel": "Elles ont le même milieu et la même longueur"},
  {"notion": "Symétries", "essentiel": "Un centre de symétrie et deux axes de symétrie"},
  {"notion": "Reconnaître", "essentiel": "Trois angles droits, ou parallélogramme avec un angle droit, ou parallélogramme aux diagonales de même longueur"},
  {"notion": "Mesures", "essentiel": "Périmètre = 2 × (L + ℓ) ; aire = L × ℓ"}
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
      "Un quadrilatère qui a trois angles droits est un rectangle.",
      "Un parallélogramme qui a un angle droit est un rectangle.",
      "Un quadrilatère dont les diagonales ont la même longueur est toujours un rectangle.",
      "Un rectangle a quatre axes de symétrie."
    ]},
    "reponse": [true, true, false, false],
    "corrige": "1. Vrai : le quatrième angle mesure 360 − 270 = 90°. 2. Vrai. 3. Faux : il faut aussi que les diagonales aient le même milieu. 4. Faux : un rectangle (qui n’est pas un carré) a deux axes de symétrie.",
    "indice": "Pour la troisième affirmation, pense à un trapèze isocèle."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. ABCD est un rectangle tel que AB = 3,5 cm et AC = 5 cm. Donne CD et BD (en cm). 2. EFGH est un rectangle de centre L avec LG = 4 cm. Donne EG (en cm).",
    "donnees": null,
    "reponse": {"CD": 3.5, "BD": 5, "EG": 8},
    "corrige": "1. Côtés opposés de même longueur : CD = AB = 3,5 cm. Diagonales de même longueur : BD = AC = 5 cm. 2. L est le milieu de [EG] : EG = 2 × LG = 8 cm.",
    "indice": "Les diagonales d’un rectangle ont la même longueur et le même milieu."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Le rectangle FORT a un périmètre de 20 cm et un côté qui mesure 3,5 cm. Calcule l’autre côté (en cm), puis l’aire de FORT (en cm²).",
    "donnees": null,
    "reponse": {"autre côté": 6.5, "aire": 22.75},
    "corrige": "Demi-périmètre : 20 ÷ 2 = 10 cm. Autre côté : 10 − 3,5 = 6,5 cm. Aire : 6,5 × 3,5 = 22,75 cm².",
    "indice": "La longueur et la largeur font ensemble la moitié du périmètre."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les diagonales d’un rectangle :", "choix": ["ont le même milieu et la même longueur", "sont toujours perpendiculaires", "n’ont pas le même milieu"]},
      {"q": "Un parallélogramme dont les diagonales ont la même longueur est :", "choix": ["un rectangle", "un trapèze qui n’est pas un parallélogramme", "un triangle"]},
      {"q": "Un terrain rectangulaire mesure 100 m sur 60 m. Son aire est :", "choix": ["6 000 m²", "320 m²", "160 m²"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Propriété des diagonales du rectangle. 2. C’est une propriété caractéristique du rectangle. 3. 100 × 60 = 6 000 m² (le périmètre serait 320 m).",
    "indice": "Ne confonds pas périmètre et aire."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "MNP est un triangle rectangle en N. I est le milieu de [MP] et Q est le symétrique de N par rapport à I. Démontre que MNPQ est un rectangle, puis que MP = NQ.",
    "donnees": null,
    "reponse": null,
    "corrige": "I est le milieu de [MP] (par hypothèse) et le milieu de [NQ] (car Q est le symétrique de N par rapport à I). Les diagonales [MP] et [NQ] du quadrilatère MNPQ ont le même milieu : MNPQ est un parallélogramme. De plus, l’angle MNP est droit. Un parallélogramme qui a un angle droit est un rectangle : MNPQ est un rectangle. Les diagonales d’un rectangle ont la même longueur : MP = NQ.",
    "indice": "Commence par montrer que MNPQ est un parallélogramme grâce à ses diagonales."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 59 à 61) ; Sunudaara, « Le quadrilatère, 5e ».
- Rédaction originale, aucun passage recopié. Le rectangle ABCD (3,5 cm et 5 cm), le rectangle de centre L, le rectangle FORT et le triangle MNP viennent des exercices 3, 5, 7 et 9 du fascicule.

## Points à vérifier

```json
[
  "Le cercle circonscrit au rectangle (sommets sur un cercle de centre O) est-il mentionné en 5ème ?",
  "Le cahier présente-t-il le rectangle comme un parallélogramme particulier, avec les mêmes propriétés caractéristiques ?"
]
```
