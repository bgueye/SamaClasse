# Solutions aqueuses (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 8 « Solutions aqueuses » (`chapitre_id` 336, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Solutions aqueuses, concentrations et dilution

## Objectifs

- Utiliser le vocabulaire : soluté, solvant, solution, solution saturée
- Calculer une concentration massique et une concentration molaire
- Passer de l’une à l’autre avec la masse molaire
- Préparer une solution par dissolution ou par dilution

## Introduction

Le bissap sucré, l’eau de mer, le sérum des hôpitaux : ce sont des **solutions aqueuses**, c’est-à-dire des mélanges où une substance est dissoute dans l’eau. Pour savoir si un sirop est très sucré, ou pour préparer un médicament, il faut connaître la **quantité** de substance dissoute : c’est la **concentration**.

## Corps

## 1. Vocabulaire

- Le **soluté** est la substance qui se **dissout** (le sucre, le sel).
- Le **solvant** est le liquide qui dissout ; dans une solution **aqueuse**, c’est l’**eau**.
- La **solution** est le mélange homogène obtenu.
- Une solution est **saturée** quand le solvant ne peut plus dissoudre de soluté, à une température donnée : le soluté en trop reste au fond.

## 2. La concentration massique

> **Cm = m / V**
>
> Cm en grammes par litre (**g/L**), m (masse de soluté dissous) en g, V (volume de **solution**) en L.

*Exemple :* on dissout 14,2 g de sulfate de sodium et on complète à 500 mL (0,5 L) : Cm = 14,2 / 0,5 = **28,4 g/L**.

## 3. Quantité de matière et masse molaire

La **quantité de matière** n se mesure en **moles** (mol). La **masse molaire** M est la masse d’une mole (en g/mol). On la calcule en additionnant les masses molaires atomiques.

*Exemple :* M(Na₂SO₄) = 2 × 23 + 32 + 4 × 16 = **142 g/mol**.

> **n = m / M**

*Exemple :* 14,2 g de Na₂SO₄ : n = 14,2 / 142 = **0,1 mol**.

## 4. La concentration molaire

> **C = n / V**
>
> C en moles par litre (**mol/L**), n en mol, V en L.

*Exemple :* 0,1 mol dans 0,5 L : C = 0,1 / 0,5 = **0,2 mol/L**.

**Relation entre les deux concentrations :**

> **Cm = C × M** ou **C = Cm / M**

*Vérification :* C = 28,4 / 142 = 0,2 mol/L.

## 5. Préparer une solution

**Par dissolution d’un solide :**

1. Calculer la masse à peser : m = C × V × M.
2. Peser le soluté et l’introduire dans une **fiole jaugée**.
3. Ajouter de l’eau distillée, agiter pour dissoudre, puis compléter **jusqu’au trait de jauge**.

**Par dilution :** diluer, c’est **ajouter du solvant** à une solution. La quantité de soluté ne change pas, mais le volume augmente : la concentration **diminue**.

> **Relation de dilution : C₁ × V₁ = C₂ × V₂**
>
> (C₁, V₁ : solution de départ, dite **mère** ; C₂, V₂ : solution obtenue, dite **fille**)

*Exemple :* pour préparer 200 mL de solution à 0,1 mol/L à partir d’une solution à 0,5 mol/L, on prélève V₁ = C₂ × V₂ / C₁ = 0,1 × 200 / 0,5 = **40 mL** de solution mère, que l’on complète à 200 mL avec de l’eau.

## À retenir

```json
[
  {"notion": "Vocabulaire", "essentiel": "Soluté dissous dans un solvant (l’eau) ; solution saturée : le solvant ne dissout plus"},
  {"notion": "Concentration massique", "essentiel": "Cm = m / V en g/L"},
  {"notion": "Quantité de matière", "essentiel": "n = m / M en moles ; M = somme des masses molaires atomiques"},
  {"notion": "Concentration molaire", "essentiel": "C = n / V en mol/L ; Cm = C × M"},
  {"notion": "Dilution", "essentiel": "Ajouter du solvant fait baisser la concentration ; C₁ × V₁ = C₂ × V₂"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Dans une solution d’eau sucrée, choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Le soluté est :", "choix": ["le sucre", "l’eau", "la solution"]},
      {"q": "Le solvant est :", "choix": ["le sucre", "l’eau", "le récipient"]},
      {"q": "Quand on ajoute de l’eau, la concentration :", "choix": ["augmente", "diminue", "ne change pas"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Le sucre se dissout : c’est le soluté. 2. L’eau dissout : c’est le solvant. 3. On fait une dilution : la concentration diminue.",
    "indice": "Relis « Vocabulaire » et « Dilution » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On dissout 9 g de sel dans de l’eau et on complète à 250 mL. Calcule la concentration massique de la solution (en g/L).",
    "donnees": null,
    "reponse": {"Cm_g_par_L": 36},
    "corrige": "V = 250 mL = 0,25 L. Cm = 9 / 0,25 = 36 g/L.",
    "indice": "Convertis le volume en litres, puis Cm = m / V."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On dissout 4 g d’hydroxyde de sodium (NaOH) dans 500 mL de solution. Données : M(Na) = 23 g/mol, M(O) = 16 g/mol, M(H) = 1 g/mol. Calcule la masse molaire de NaOH, la quantité de matière, puis la concentration molaire.",
    "donnees": null,
    "reponse": {"M_g_par_mol": 40, "n_mol": 0.1, "C_mol_par_L": 0.2},
    "corrige": "M(NaOH) = 23 + 16 + 1 = 40 g/mol. n = 4 / 40 = 0,1 mol. C = 0,1 / 0,5 = 0,2 mol/L.",
    "indice": "Additionne les masses molaires atomiques, puis n = m / M et C = n / V (V en litres)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On veut préparer 100 mL d’une solution à 0,05 mol/L à partir d’une solution mère à 0,5 mol/L. Quel volume de solution mère faut-il prélever (en mL) ?",
    "donnees": null,
    "reponse": {"V1_mL": 10},
    "corrige": "C₁ × V₁ = C₂ × V₂, donc V₁ = C₂ × V₂ / C₁ = 0,05 × 100 / 0,5 = 10 mL. On prélève 10 mL et on complète à 100 mL avec de l’eau distillée.",
    "indice": "Utilise la relation de dilution C₁ × V₁ = C₂ × V₂ et isole V₁."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Fatou ajoute du sucre dans un verre de bissap et remue. Au bout d’un moment, du sucre reste au fond, même en remuant longtemps. Explique ce qui se passe. Que peut-elle faire pour dissoudre le reste ?",
    "donnees": null,
    "reponse": null,
    "corrige": "La solution est saturée : à cette température, l’eau ne peut plus dissoudre de sucre, le surplus reste au fond. Pour le dissoudre, elle peut ajouter du bissap (plus de solvant) ou chauffer légèrement, car on dissout généralement plus de sucre dans l’eau chaude.",
    "indice": "Relis la définition d’une solution saturée."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (C1 « Solutions aqueuses » : vocabulaire, concentrations massique et molaire, dissolution, dilution) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exemple du sulfate de sodium repris des données d’un exercice du fascicule.

## Points à vérifier

```json
[
  "La relation de dilution C₁V₁ = C₂V₂ est-elle au programme de 3ème ?",
  "Ce chapitre précède-t-il « Acides et bases » (leçon déjà publiée, qui utilise n = C × V) ?"
]
```
