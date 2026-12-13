# Transformation de la matière (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 10 « Transformation de la matière » (`chapitre_id` 190)
- Statut prévu : `a_verifier`

## Titre

Transformations physiques et réactions chimiques

## Objectifs

- Distinguer une transformation physique d’une transformation chimique
- Écrire et équilibrer une équation-bilan
- Faire un bilan en quantités de matière et en masses
- Connaître les combustions usuelles et leurs dangers

## Introduction

Le beurre de karité qui fond au soleil, l’eau qui bout dans la marmite, le charbon qui brûle dans le fourneau, le fer qui rouille sous la pluie : la matière se transforme sans cesse. Mais dans certains cas, elle reste la même substance ; dans d’autres, de **nouvelles substances** apparaissent. Comment faire la différence, et comment décrire ce qui se passe ?

## Corps

## 1. Les transformations physiques

Au cours d’une **transformation physique**, les substances **ne changent pas de nature** : les molécules restent les mêmes.

- **Changements d’état** : fusion, solidification, vaporisation, liquéfaction, sublimation. Pour un corps pur, la température reste constante pendant le changement d’état (l’eau pure bout à 100 °C sous la pression normale).
- **Dilatation** : les solides, les liquides et surtout les gaz augmentent de volume quand ils sont chauffés (on laisse des joints entre les rails).
- **Dissolution** : le sucre se dissout dans l’eau, il reste du sucre.

## 2. Les transformations chimiques

Au cours d’une **transformation chimique** (ou **réaction chimique**), des substances **disparaissent**, les **réactifs**, et de **nouvelles substances** **apparaissent**, les **produits**.

*Exemple :* le carbone brûle dans le dioxygène. Réactifs : carbone et dioxygène. Produit : dioxyde de carbone, qui trouble l’eau de chaux.

Au cours d’une réaction chimique :

- les **éléments chimiques se conservent** : les atomes se réarrangent, aucun n’apparaît ni ne disparaît ;
- la **masse totale se conserve** : la masse des réactifs consommés est égale à la masse des produits formés (loi de Lavoisier : « Rien ne se perd, rien ne se crée, tout se transforme »).

## 3. L’équation-bilan

Une réaction se représente par une **équation-bilan** : formules des réactifs à gauche, flèche, formules des produits à droite.

Pour respecter la conservation des éléments, on **équilibre** l’équation en plaçant des **coefficients** devant les formules (jamais en changeant les indices).

*Exemples :*
- combustion du carbone : **C + O₂ → CO₂** ;
- synthèse de l’eau : **2 H₂ + O₂ → 2 H₂O** ;
- combustion du méthane : **CH₄ + 2 O₂ → CO₂ + 2 H₂O** ;
- combustion du butane : **2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O** ;
- combustion du fer : **3 Fe + 2 O₂ → Fe₃O₄** ;
- réaction du fer et du soufre : **Fe + S → FeS**.

*Vérification pour le méthane :* à gauche, 1 C, 4 H, 4 O ; à droite, 1 C, 4 H, 2 + 2 = 4 O.

## 4. Le bilan molaire

Les coefficients donnent les **proportions en moles**. Dans **CH₄ + 2 O₂ → CO₂ + 2 H₂O** : 1 mol de méthane réagit avec 2 mol de dioxygène et donne 1 mol de dioxyde de carbone et 2 mol d’eau.

*Bilan en masses (C = 12 ; H = 1 ; O = 16 g/mol) :* 16 g de méthane + 64 g de dioxygène → 44 g de dioxyde de carbone + 36 g d’eau. On vérifie la conservation de la masse : 16 + 64 = 80 g et 44 + 36 = 80 g.

## 5. Les combustions et leurs dangers

Les combustions du bois, du charbon, du butane et de l’essence produisent du **dioxyde de carbone** et de l’**eau**. Quand le dioxygène manque (fourneau dans une pièce fermée), la combustion est **incomplète** : elle produit du **monoxyde de carbone** CO, un gaz **invisible, sans odeur et mortel**. Il ne faut jamais laisser brûler un fourneau dans une chambre fermée.

Le dioxyde de carbone rejeté par les combustions s’ajoute à celui de l’atmosphère et renforce l’**effet de serre** ; les plantes, elles, en absorbent par la photosynthèse : c’est le **cycle du carbone**.

## À retenir

```json
[
  {"notion": "Transformation physique", "essentiel": "Les substances ne changent pas de nature : changement d’état, dilatation, dissolution"},
  {"notion": "Transformation chimique", "essentiel": "Des réactifs disparaissent, des produits apparaissent"},
  {"notion": "Conservation", "essentiel": "Les éléments et la masse totale se conservent (Lavoisier)"},
  {"notion": "Équation-bilan", "essentiel": "On l’équilibre avec des coefficients, jamais en changeant les indices"},
  {"notion": "Bilan molaire", "essentiel": "Les coefficients donnent les proportions en moles des réactifs et des produits"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces transformations : la glace fond ; le charbon brûle ; le sucre se dissout dans le thé ; le fer rouille ; l’eau bout ; le lait caille.",
    "donnees": {"categories": {"physique": "Transformation physique", "chimique": "Transformation chimique"}},
    "reponse": {"physique": ["la glace fond", "le sucre se dissout dans le thé", "l’eau bout"], "chimique": ["le charbon brûle", "le fer rouille", "le lait caille"]},
    "corrige": "Physiques (même substance) : la fusion de la glace, la dissolution du sucre, l’ébullition de l’eau. Chimiques (nouvelles substances) : la combustion du charbon, la rouille, le lait caillé.",
    "indice": "Une nouvelle substance apparaît-elle ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’équation correctement équilibrée.",
    "donnees": {"questions": [
      {"q": "Synthèse de l’eau :", "choix": ["H₂ + O₂ → H₂O", "2 H₂ + O₂ → 2 H₂O", "H₂ + O₂ → H₂O₂"]},
      {"q": "Combustion du fer :", "choix": ["3 Fe + 2 O₂ → Fe₃O₄", "Fe + O₂ → Fe₃O₄", "3 Fe + O₂ → Fe₃O₄"]},
      {"q": "Combustion du méthane :", "choix": ["CH₄ + O₂ → CO₂ + H₂O", "CH₄ + 2 O₂ → CO₂ + 2 H₂O", "CH₄ + 2 O₂ → CO₂ + H₂O"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. 4 H et 2 O de chaque côté. 2. 3 Fe et 4 O de chaque côté. 3. 1 C, 4 H et 4 O de chaque côté. Changer H₂O en H₂O₂ serait faux : on ne modifie jamais les indices.",
    "indice": "Compte les atomes de chaque élément des deux côtés de la flèche."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On fait réagir 5,6 g de fer avec du soufre selon Fe + S → FeS (Fe = 56 ; S = 32 g/mol). Calcule la quantité de fer en mol, la masse de soufre nécessaire, puis la masse de sulfure de fer formée.",
    "donnees": null,
    "reponse": {"quantite_fer_mol": 0.1, "masse_soufre_g": 3.2, "masse_FeS_g": 8.8},
    "corrige": "n(Fe) = 5,6 ÷ 56 = 0,1 mol. D’après l’équation, il faut autant de moles de soufre : m(S) = 0,1 × 32 = 3,2 g. Il se forme 0,1 mol de FeS (M = 88 g/mol) : m = 0,1 × 88 = 8,8 g. On vérifie : 5,6 + 3,2 = 8,8 g.",
    "indice": "1 mol de fer réagit avec 1 mol de soufre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On brûle complètement 0,5 mol de méthane : CH₄ + 2 O₂ → CO₂ + 2 H₂O. Calcule la quantité de dioxygène consommée, puis les masses de dioxyde de carbone et d’eau formées (C = 12 ; H = 1 ; O = 16 g/mol).",
    "donnees": null,
    "reponse": {"dioxygene_mol": 1, "masse_CO2_g": 22, "masse_eau_g": 18},
    "corrige": "n(O₂) = 2 × 0,5 = 1 mol. n(CO₂) = 0,5 mol, m = 0,5 × 44 = 22 g. n(H₂O) = 2 × 0,5 = 1 mol, m = 1 × 18 = 18 g.",
    "indice": "Les coefficients 1, 2, 1, 2 donnent les proportions en moles."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pendant la fraîcheur de décembre, une famille veut chauffer la chambre en y laissant toute la nuit un fourneau à charbon allumé, porte et fenêtres fermées. Explique le danger à l’aide des combustions.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le charbon brûle en consommant le dioxygène de l’air. Dans une pièce fermée, le dioxygène s’épuise et la combustion devient incomplète : au lieu de dioxyde de carbone, elle produit du monoxyde de carbone CO. Ce gaz est invisible et sans odeur ; il empêche le sang de transporter le dioxygène et peut tuer pendant le sommeil. Il ne faut jamais laisser un fourneau allumé dans une pièce fermée, et toujours aérer.",
    "indice": "Que se passe-t-il quand une combustion manque de dioxygène ?"
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Transformation de la matière » (Seconde L). Erreurs de la source non reprises : « 2 H₂ + 2 O₂ → 2 H₂O » non équilibrée, équations d’attaque des métaux par les acides où le métal n’apparaît pas, « 20H⁻ » pour 2 OH⁻. Le rendement d’une réaction, présent dans la source, n’est pas repris.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le rendement d’une réaction et le réactif limitant sont-ils au programme de Seconde L ? Je ne les ai pas mis.",
  "Le cycle biogéochimique du carbone est-il traité en détail dans ce chapitre, ou seulement mentionné ?"
]
```
