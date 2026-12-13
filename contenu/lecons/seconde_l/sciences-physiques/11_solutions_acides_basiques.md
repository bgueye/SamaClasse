# Solutions acides, basiques ou neutres (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 11 « Solutions acides, basiques ou neutres » (`chapitre_id` 191)
- Statut prévu : `a_verifier`

## Titre

Le pH : solutions acides, basiques ou neutres

## Objectifs

- Reconnaître une solution acide, basique ou neutre avec un indicateur coloré ou le pH
- Connaître l’échelle de pH et l’effet de la dilution
- Relier l’acidité aux ions H₃O⁺ et la basicité aux ions OH⁻
- Connaître l’action des acides sur les métaux et des bases sur les ions métalliques, et les règles de sécurité

## Introduction

Le jus de citron et le vinaigre ont un goût piquant ; le savon est glissant entre les doigts ; l’eau de Javel attaque la peau. Ces liquides ont une propriété commune qu’on peut mesurer : leur **pH**. Il dit si une solution est **acide**, **basique** ou **neutre**, et à quel point.

## Corps

## 1. Les solutions aqueuses

Une **solution aqueuse** est obtenue en dissolvant une substance, le **soluté**, dans l’eau, le **solvant**. *Exemples :* eau salée, eau sucrée, vinaigre (acide acétique dans l’eau).

## 2. Les indicateurs colorés

Un **indicateur coloré** change de couleur selon le caractère de la solution. Le plus utilisé au laboratoire est le **bleu de bromothymol (BBT)** :

| Solution | Couleur du BBT |
|---|---|
| acide | **jaune** |
| neutre | **vert** |
| basique | **bleu** |

Certains extraits de plantes sont aussi des indicateurs : le jus de chou rouge ou l’infusion de fleurs de bissap changent de couleur selon le milieu.

## 3. Le pH

Le **pH** est un nombre, en général compris entre **0 et 14**, qui mesure l’acidité d’une solution. On le mesure avec du **papier pH** (on compare la couleur à une échelle) ou, plus précisément, avec un **pH-mètre**.

À 25 °C :

- **pH < 7** : solution **acide** (plus le pH est petit, plus elle est acide) ;
- **pH = 7** : solution **neutre** (eau pure) ;
- **pH > 7** : solution **basique** (plus le pH est grand, plus elle est basique).

*Valeurs approchées :* jus de citron ≈ 2,5 ; vinaigre ≈ 3 ; boisson gazeuse ≈ 3 ; lait ≈ 6,5 ; eau pure = 7 ; eau de mer ≈ 8 ; eau savonneuse ≈ 10 ; eau de Javel ≈ 11,5 ; soude (déboucheur) ≈ 13.

*[Schéma : échelle de pH de 0 à 14 graduée, zone acide de 0 à 7, neutre à 7, basique de 7 à 14 ; quelques produits placés sur l’échelle : jus de citron, vinaigre, lait, eau pure, eau de mer, eau savonneuse, eau de Javel]*

**Effet de la dilution :** quand on ajoute de l’eau à une solution acide, son pH **augmente** et se rapproche de 7 ; quand on dilue une solution basique, son pH **diminue** et se rapproche de 7. Une solution diluée reste acide ou basique, mais moins.

## 4. Les ions responsables

- Une solution **acide** contient plus d’ions **hydronium H₃O⁺** que d’ions hydroxyde.
- Une solution **basique** contient plus d’ions **hydroxyde OH⁻** que d’ions H₃O⁺.
- Une solution **neutre** en contient autant.

## 5. Quelques propriétés chimiques

**Les acides attaquent certains métaux** (fer, zinc, aluminium) en dégageant du **dihydrogène** H₂, un gaz qui détone à l’approche d’une flamme.

> Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O

C’est pourquoi on ne conserve pas le jus de citron ou le vinaigre dans un récipient en fer ou en aluminium. Le cuivre, lui, n’est pas attaqué par l’acide chlorhydrique.

**Les bases précipitent les ions métalliques** : les ions hydroxyde forment avec eux des solides colorés qu’on appelle des **précipités**. Ils servent à reconnaître les ions.

| Ion métallique | Réaction avec OH⁻ | Précipité |
|---|---|---|
| Cu²⁺ | Cu²⁺ + 2 OH⁻ → Cu(OH)₂ | **bleu** |
| Fe²⁺ | Fe²⁺ + 2 OH⁻ → Fe(OH)₂ | **vert** |
| Fe³⁺ | Fe³⁺ + 3 OH⁻ → Fe(OH)₃ | **rouille** |

## 6. Sécurité

Les acides et les bases concentrés sont **corrosifs** : ils brûlent la peau et les yeux. On porte des **lunettes** et des **gants** ; pour diluer un acide, on verse toujours **l’acide dans l’eau**, jamais l’eau dans l’acide (risque de projections). Les produits ménagers (eau de Javel, déboucheur) se rangent hors de portée des enfants et ne se mélangent jamais entre eux.

## À retenir

```json
[
  {"notion": "BBT", "essentiel": "Jaune en milieu acide, vert en milieu neutre, bleu en milieu basique"},
  {"notion": "pH", "essentiel": "pH < 7 : acide ; pH = 7 : neutre ; pH > 7 : basique (à 25 °C)"},
  {"notion": "Dilution", "essentiel": "Diluer rapproche le pH de 7"},
  {"notion": "Ions", "essentiel": "Acide : surtout des ions H₃O⁺ ; basique : surtout des ions OH⁻"},
  {"notion": "Propriétés", "essentiel": "Les acides attaquent le fer, le zinc et l’aluminium (dihydrogène) ; les bases précipitent les ions métalliques"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces solutions d’après leur pH : jus de citron (pH 2,5), eau pure (pH 7), eau de Javel (pH 11,5), vinaigre (pH 3), eau savonneuse (pH 10), eau sucrée (pH 7).",
    "donnees": {"categories": {"acide": "Acide", "neutre": "Neutre", "basique": "Basique"}},
    "reponse": {"acide": ["jus de citron", "vinaigre"], "neutre": ["eau pure", "eau sucrée"], "basique": ["eau de Javel", "eau savonneuse"]},
    "corrige": "Acides (pH < 7) : jus de citron, vinaigre. Neutres (pH = 7) : eau pure, eau sucrée. Basiques (pH > 7) : eau de Javel, eau savonneuse.",
    "indice": "Compare chaque pH à 7."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Quelques gouttes de BBT dans du vinaigre donnent la couleur :", "choix": ["bleue", "verte", "jaune"]},
      {"q": "Une solution de pH 12 est :", "choix": ["acide", "neutre", "basique"]},
      {"q": "Une solution basique contient surtout des ions :", "choix": ["H₃O⁺", "OH⁻", "Cl⁻"]}
    ]},
    "reponse": [2, 2, 1],
    "corrige": "1. Le vinaigre est acide : le BBT devient jaune. 2. pH 12 > 7 : basique. 3. Une solution basique contient surtout des ions hydroxyde OH⁻.",
    "indice": "BBT : jaune, vert, bleu de l’acide au basique."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si on dilue du jus de citron avec de l’eau, son pH augmente.",
      "En diluant beaucoup une solution acide, on obtient une solution basique.",
      "Le vinaigre attaque un récipient en aluminium en dégageant du dihydrogène.",
      "Pour diluer un acide concentré, on verse l’eau dans l’acide."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : il se rapproche de 7. 2. Faux : le pH se rapproche de 7 sans le dépasser. 3. Vrai : les acides attaquent l’aluminium. 4. Faux : on verse l’acide dans l’eau, pour éviter les projections.",
    "indice": "La dilution rapproche le pH de 7."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "On ajoute de la soude (ions OH⁻) à trois solutions. Relie chaque ion métallique à la couleur du précipité obtenu.",
    "donnees": {"gauche": ["Cu²⁺", "Fe²⁺", "Fe³⁺"], "droite": ["bleu", "rouille", "vert"]},
    "reponse": {"Cu²⁺": "bleu", "Fe²⁺": "vert", "Fe³⁺": "rouille"},
    "corrige": "Cu²⁺ donne Cu(OH)₂ bleu ; Fe²⁺ donne Fe(OH)₂ vert ; Fe³⁺ donne Fe(OH)₃ couleur rouille.",
    "indice": "Le précipité de l’ion cuivre a la couleur du sulfate de cuivre."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pour nettoyer des toilettes, quelqu’un veut mélanger de l’eau de Javel et un détartrant acide, et conserve le reste du détartrant dans une ancienne bouteille d’eau en plastique posée par terre. Relève les erreurs et donne les bonnes pratiques.",
    "donnees": null,
    "reponse": null,
    "corrige": "On ne mélange jamais deux produits ménagers : l’eau de Javel mélangée à un acide dégage un gaz toxique, le dichlore. Les produits acides ou basiques concentrés sont corrosifs : il faut porter des gants, éviter les projections dans les yeux et aérer. On les garde dans leur emballage d’origine, bien étiqueté, et hors de portée des enfants : dans une bouteille d’eau, un enfant pourrait le boire.",
    "indice": "Pense au mélange, à l’étiquetage et aux enfants."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Solutions acides, basiques ou neutres » (Seconde L). La page source ne contient presque que des titres pour l’indicateur et le pH, et des équations fausses (attaque des métaux sans le métal parmi les réactifs, « 20H⁻ » pour 2 OH⁻) : la partie sur le pH est rédigée d’après les connaissances usuelles, et les équations sont réécrites et équilibrées.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les équations avec H₃O⁺ et les précipités d’hydroxydes sont-ils au programme de Seconde L, ou seulement le pH et les indicateurs ?",
  "Le dégagement de dichlore (eau de Javel et acide) est cité dans le dernier exercice : faut-il l’expliquer dans le cours ?",
  "Les valeurs de pH des produits courants sont approchées : à vérifier avec le cahier.",
  "Un schéma à dessiner : l’échelle de pH avec quelques produits courants."
]
```
