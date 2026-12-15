# Parallélogramme (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 9 « Parallélogramme » (`chapitre_id` 634, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le parallélogramme : propriétés et reconnaissance

## Objectifs

- Connaître la définition et les propriétés du parallélogramme
- Construire un parallélogramme à partir de données
- Démontrer qu’un quadrilatère est un parallélogramme
- Calculer le périmètre et l’aire d’un parallélogramme

## Introduction

Trace un segment [AB], place un point O hors de ce segment, puis construis les symétriques C et D de A et de B par rapport à O. Le quadrilatère ABCD obtenu a ses côtés opposés parallèles : c’est un **parallélogramme**. Ce lien avec la symétrie centrale explique toutes ses propriétés.

## Corps

## 1. Définition

> Un **parallélogramme** est un quadrilatère dont les **côtés opposés sont parallèles** deux à deux.

ABCD est un parallélogramme : (AB) // (DC) et (AD) // (BC). Le point d’intersection O de ses diagonales est son **centre**.

## 2. Propriétés

Si ABCD est un parallélogramme, alors :

- ses **diagonales se coupent en leur milieu** O ; O est le centre de symétrie du parallélogramme ;
- ses **côtés opposés ont la même longueur** : AB = DC et AD = BC ;
- ses **angles opposés ont la même mesure** : Â = Ĉ et B̂ = D̂ ;
- deux **angles consécutifs** sont **supplémentaires** : Â + B̂ = 180°.

*Exemple :* ABCD est un parallélogramme avec AB = 6 cm, BC = 3,5 cm et Â = 70°. Alors CD = 6 cm, AD = 3,5 cm, Ĉ = 70° et B̂ = D̂ = 180° − 70° = 110°.

## 3. Reconnaître un parallélogramme

Un quadrilatère est un parallélogramme si l’une de ces conditions est vraie :

- ses **côtés opposés sont parallèles** deux à deux (définition) ;
- ses **diagonales ont le même milieu** ;
- ses **côtés opposés ont la même longueur** deux à deux (quadrilatère non croisé) ;
- il a **deux côtés opposés parallèles et de même longueur** (quadrilatère non croisé).

*Exemple :* ABC est un triangle, I est le milieu de [BC] et K le symétrique de A par rapport à I. Les diagonales [AK] et [BC] du quadrilatère ABKC ont le même milieu I : **ABKC est un parallélogramme**.

## 4. Construire un parallélogramme

- **Avec deux côtés et un angle** : on trace [AB] et l’angle Â, on place D sur l’autre côté de l’angle, puis on trace la parallèle à (AB) passant par D et la parallèle à (AD) passant par B ; elles se coupent en C.
- **Au compas** : on trace [AB] et [AD], puis on reporte BC = AD à partir de B et DC = AB à partir de D.
- **Avec les diagonales** : on trace deux segments qui ont le même milieu ; leurs extrémités sont les sommets.

## 5. Périmètre et aire

- **Périmètre** : P = 2 × (AB + BC).
- **Aire** : A = **base × hauteur**, la hauteur étant la distance entre la base et le côté opposé.

*Exemple :* base 8 cm, hauteur 5 cm : A = 8 × 5 = 40 cm².

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "Quadrilatère dont les côtés opposés sont parallèles deux à deux"},
  {"notion": "Diagonales", "essentiel": "Elles se coupent en leur milieu, centre de symétrie du parallélogramme"},
  {"notion": "Côtés et angles", "essentiel": "Côtés opposés de même longueur ; angles opposés égaux ; angles consécutifs supplémentaires"},
  {"notion": "Reconnaître", "essentiel": "Diagonales de même milieu, ou côtés opposés parallèles, ou deux côtés opposés parallèles et de même longueur"},
  {"notion": "Aire", "essentiel": "Aire = base × hauteur"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "ABCD est un parallélogramme. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Ses diagonales se coupent en leur milieu.",
      "Ses diagonales ont toujours la même longueur.",
      "Ses angles opposés ont la même mesure.",
      "Deux angles consécutifs sont complémentaires."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai. 2. Faux : c’est vrai seulement pour un rectangle. 3. Vrai. 4. Faux : deux angles consécutifs sont supplémentaires (somme 180°).",
    "indice": "Relis les quatre propriétés du parallélogramme."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "ABCD est un parallélogramme avec AB = 6 cm, BC = 3,5 cm et Â = 70°. Donne CD et AD (en cm), puis Ĉ et B̂ (en degrés).",
    "donnees": null,
    "reponse": {"CD": 6, "AD": 3.5, "Ĉ": 70, "B̂": 110},
    "corrige": "Côtés opposés de même longueur : CD = AB = 6 cm et AD = BC = 3,5 cm. Angles opposés égaux : Ĉ = Â = 70°. Angles consécutifs supplémentaires : B̂ = 180 − 70 = 110°.",
    "indice": "Dans un parallélogramme, deux angles consécutifs font 180° à eux deux."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "EFG est un triangle tel que EF = 5 cm, l’angle GEF mesure 70° et l’angle EFG mesure 50°. 1. Calcule l’angle EGF. 2. H est le point tel que EHGF est un parallélogramme. Calcule l’angle GEH.",
    "donnees": null,
    "reponse": {"EGF": 60, "GEH": 60},
    "corrige": "1. Somme des angles d’un triangle : EGF = 180 − 70 − 50 = 60°. 2. Dans le parallélogramme EHGF, (EH) // (FG). Les angles GEH et EGF sont alternes-internes par rapport aux parallèles (EH) et (FG) coupées par la sécante (EG) : GEH = EGF = 60°.",
    "indice": "Repère les côtés parallèles du parallélogramme EHGF et la sécante (EG)."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Pour prouver qu’un quadrilatère est un parallélogramme, il suffit de montrer que :", "choix": ["ses diagonales ont le même milieu", "ses diagonales sont perpendiculaires", "deux côtés consécutifs sont égaux"]},
      {"q": "I est le milieu de [BC] et K le symétrique de A par rapport à I. ABKC est :", "choix": ["un parallélogramme", "un trapèze qui n’est pas un parallélogramme", "un triangle"]},
      {"q": "L’aire d’un parallélogramme de base 8 cm et de hauteur 5 cm est :", "choix": ["40 cm²", "26 cm²", "20 cm²"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Diagonales de même milieu : c’est une propriété caractéristique. 2. Les diagonales [AK] et [BC] ont le même milieu I. 3. 8 × 5 = 40 cm².",
    "indice": "Pense à la propriété des diagonales."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "ABCD et BEFC sont deux parallélogrammes (les points sont placés de façon que AEFD ne soit pas croisé). Démontre que AEFD est un parallélogramme.",
    "donnees": null,
    "reponse": null,
    "corrige": "ABCD est un parallélogramme : (AD) // (BC) et AD = BC. BEFC est un parallélogramme : (EF) // (BC) et EF = BC. Donc (AD) // (EF), car deux droites parallèles à une même troisième sont parallèles, et AD = EF. Le quadrilatère AEFD a deux côtés opposés [AD] et [EF] parallèles et de même longueur : c’est un parallélogramme.",
    "indice": "Compare chacun des segments [AD] et [EF] au segment [BC]."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 46 à 50) ; Sunudaara, « Le quadrilatère, 5e ».
- Rédaction originale, aucun passage recopié. Le triangle EFG (70° et 50°), le parallélogramme ABKC et la figure ABCD, BEFC viennent des exercices 8, 11 et 14 du fascicule.
- Remarque : Sunudaara définit le parallélogramme par des côtés « parallèles et de même longueur » ; je garde la définition par le parallélisme seul, la longueur étant une propriété.

## Points à vérifier

```json
[
  "L’aire du parallélogramme (base × hauteur) est-elle au programme de ce chapitre en 5ème ?",
  "Les propriétés réciproques (côtés opposés de même longueur, deux côtés parallèles et égaux) sont-elles toutes vues, ou seulement les diagonales de même milieu ?"
]
```
