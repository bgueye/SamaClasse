# Propriétés chimiques des métaux usuels (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 10 « Propriétés chimiques des métaux usuels » (`chapitre_id` 338, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les métaux usuels face à l’air, aux acides et aux bases

## Objectifs

- Décrire l’action du dioxygène sur les métaux à chaud et à froid
- Décrire l’action des acides dilués sur les métaux et identifier le gaz dégagé
- Écrire et équilibrer les équations-bilans correspondantes
- Expliquer le choix d’un métal selon son usage (toits, protection contre la rouille)

## Introduction

Les tôles des toits sont en zinc ou en acier galvanisé, les marmites en aluminium, les fils électriques en cuivre. Pourquoi ces choix ? Parce que les métaux ne réagissent pas tous de la même façon avec l’air, l’eau ou les acides. Le fer rouille vite à l’air humide, alors que l’aluminium et le zinc se protègent eux-mêmes.

## Corps

Métaux usuels étudiés : fer (Fe), zinc (Zn), aluminium (Al), cuivre (Cu), plomb (Pb).

## 1. Action du dioxygène à chaud

Chauffés dans l’air ou dans le dioxygène, les métaux usuels **brûlent** ou **s’oxydent** en donnant des **oxydes** :

| Métal | Équation-bilan | Produit |
|---|---|---|
| Fer | 3 Fe + 2 O₂ → Fe₃O₄ | oxyde magnétique de fer (noir) |
| Aluminium | 4 Al + 3 O₂ → 2 Al₂O₃ | alumine (blanche) |
| Zinc | 2 Zn + O₂ → 2 ZnO | oxyde de zinc (blanc) |
| Cuivre | 2 Cu + O₂ → 2 CuO | oxyde de cuivre II (noir) |

## 2. Action de l’air à froid

- Le **fer** se recouvre de **rouille** dans l’air **humide**. La rouille est **poreuse** : elle laisse passer l’air et l’eau, et le fer continue de se corroder en profondeur.
- L’**aluminium** et le **zinc** se couvrent d’une fine couche d’oxyde **imperméable** qui **protège** le métal en dessous.
- Le **cuivre** se couvre lentement d’une couche verte (vert-de-gris) protectrice.

**Protéger le fer :** peinture, graissage, ou recouvrement par du zinc (**galvanisation**). C’est pourquoi on utilise des tôles en zinc ou en acier galvanisé pour les toits, et non du fer nu.

## 3. Action des acides dilués

*Expérience :* on verse de l’acide chlorhydrique dilué sur de la grenaille de zinc. Une **effervescence** se produit : un gaz se dégage.

**Identification du gaz :** on approche une flamme de l’ouverture du tube : une petite **détonation** se produit. C’est le **dihydrogène** (H₂).

| Métal | Réaction avec l’acide chlorhydrique dilué | Équation ionique |
|---|---|---|
| Zinc | oui, dégagement de H₂ | Zn + 2 H⁺ → Zn²⁺ + H₂ |
| Fer | oui, dégagement de H₂ | Fe + 2 H⁺ → Fe²⁺ + H₂ |
| Aluminium | oui, dégagement de H₂ | 2 Al + 6 H⁺ → 2 Al³⁺ + 3 H₂ |
| Cuivre | **non** | — |
| Plomb | presque pas (très lente) | — |

> **Équilibrer une équation ionique :** il faut conserver les **atomes** et les **charges**. Dans 2 Al + 6 H⁺ → 2 Al³⁺ + 3 H₂ : 6 charges + de chaque côté (6 × 1 = 2 × 3).

## 4. Action des bases

La **soude** (hydroxyde de sodium) concentrée attaque l’**aluminium** et le **zinc**, avec dégagement de dihydrogène. Elle n’attaque ni le fer ni le cuivre. Il ne faut donc pas nettoyer une marmite en aluminium avec un produit très basique.

## À retenir

```json
[
  {"notion": "Oxydation à chaud", "essentiel": "Métal + dioxygène → oxyde : 3 Fe + 2 O₂ → Fe₃O₄ ; 4 Al + 3 O₂ → 2 Al₂O₃"},
  {"notion": "Air humide", "essentiel": "La rouille du fer est poreuse ; l’oxyde d’aluminium ou de zinc protège le métal"},
  {"notion": "Acides dilués", "essentiel": "Zinc, fer, aluminium réagissent et libèrent du dihydrogène ; le cuivre ne réagit pas"},
  {"notion": "Test du dihydrogène", "essentiel": "Petite détonation à l’approche d’une flamme"},
  {"notion": "Équation équilibrée", "essentiel": "Conserver les atomes et les charges : Zn + 2 H⁺ → Zn²⁺ + H₂"}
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
      "Le cuivre est attaqué par l’acide chlorhydrique dilué.",
      "Le gaz dégagé par l’action d’un acide sur le zinc est le dihydrogène.",
      "La rouille protège le fer contre la corrosion.",
      "La couche d’oxyde qui recouvre l’aluminium le protège."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : le cuivre ne réagit pas avec l’acide chlorhydrique dilué. 2. Vrai. 3. Faux : la rouille est poreuse, le fer continue de rouiller. 4. Vrai : elle est imperméable.",
    "indice": "Relis « Air humide » et « Acides dilués » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Équilibre l’équation : … Al + … H⁺ → … Al³⁺ + … H₂, avec les plus petits nombres entiers. Donne les quatre coefficients dans l’ordre.",
    "donnees": null,
    "reponse": {"Al": 2, "H_plus": 6, "Al3_plus": 2, "H2": 3},
    "corrige": "2 Al + 6 H⁺ → 2 Al³⁺ + 3 H₂. Atomes : 2 Al et 6 H de chaque côté. Charges : 6 + à gauche, 2 × 3 = 6 + à droite.",
    "indice": "Commence par équilibrer les charges : chaque Al³⁺ porte 3 charges, chaque H⁺ une seule."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "On verse de l’acide chlorhydrique dilué dans quatre tubes. Y a-t-il une réaction ?",
    "donnees": {"questions": [
      {"q": "Limaille de fer", "choix": ["Oui", "Non"]},
      {"q": "Poudre d’aluminium", "choix": ["Oui", "Non"]},
      {"q": "Tournure de cuivre", "choix": ["Oui", "Non"]},
      {"q": "Grenaille de zinc", "choix": ["Oui", "Non"]}
    ]},
    "reponse": [0, 0, 1, 0],
    "corrige": "Le fer, l’aluminium et le zinc sont attaqués, avec dégagement de dihydrogène ; le cuivre ne réagit pas.",
    "indice": "Un seul des quatre métaux résiste à l’acide chlorhydrique dilué."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Équilibre l’équation de la combustion du fer : … Fe + … O₂ → Fe₃O₄. Donne les deux coefficients manquants.",
    "donnees": null,
    "reponse": {"Fe": 3, "O2": 2},
    "corrige": "3 Fe + 2 O₂ → Fe₃O₄ : 3 atomes de fer et 4 atomes d’oxygène de chaque côté.",
    "indice": "Fe₃O₄ contient 3 atomes de fer et 4 atomes d’oxygène ; une molécule O₂ en apporte 2."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique pourquoi on utilise des tôles de zinc (ou d’acier galvanisé) et non des tôles de fer nu pour couvrir les toits des maisons.",
    "donnees": null,
    "reponse": null,
    "corrige": "À l’air humide et sous la pluie, le fer nu rouille ; la rouille est poreuse, la corrosion continue en profondeur et la tôle se troue. Le zinc se couvre d’une couche d’oxyde imperméable qui le protège. Sur l’acier galvanisé, la couche de zinc protège le fer en dessous. Les tôles durent donc beaucoup plus longtemps.",
    "indice": "Compare la couche qui se forme sur le fer (la rouille) et celle qui se forme sur le zinc."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (C3 « Propriétés chimiques des métaux usuels » : oxydation à chaud, attaque par l’acide chlorhydrique, équations ioniques, zinc des toits) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exercices 2, 3 et 5 repris de situations d’exercices du fascicule.

## Points à vérifier

```json
[
  "L’action des bases (soude) sur l’aluminium et le zinc est-elle au programme de 3ème ?",
  "Les équations ioniques sont-elles exigées, ou seulement les équations globales ?"
]
```
