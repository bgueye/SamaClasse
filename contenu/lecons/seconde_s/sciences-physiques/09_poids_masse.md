# Poids et masse (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 9 « Poids et masse » (`chapitre_id` 499)
- Statut prévu : `a_verifier`

## Titre

Masse, poids et relation P = m × g

## Objectifs

- Définir la masse et la mesurer (simple pesée, double pesée)
- Utiliser la masse volumique et la densité
- Donner les caractéristiques du poids d’un corps
- Appliquer la relation P = m × g et savoir que g dépend du lieu
- Trouver le centre de gravité d’un corps

## Introduction

Au marché de Sandaga, on achète le riz « au kilo » : on parle de **masse**. Mais quand on soulève le sac, on sent qu’il est lourd : c’est son **poids**. Dans la vie courante, on confond les deux mots ; en physique, ce sont deux grandeurs différentes, avec des unités différentes. Un astronaute sur la Lune garde sa masse, mais son poids est six fois plus faible.

## Corps

## 1. La masse

La **masse** d’un corps mesure la quantité de matière qu’il contient. C’est une grandeur **positive**, **additive** (la masse de deux corps réunis est la somme de leurs masses) et **invariable** : elle ne dépend pas du lieu.

Elle s’exprime en **kilogramme (kg)** dans le Système international, avec ses multiples et sous-multiples : 1 t = 1 000 kg ; 1 g = 10⁻³ kg ; 1 mg = 10⁻⁶ kg.

**Mesure :** on mesure une masse avec une **balance**.

- **Simple pesée :** l’objet sur un plateau, des masses marquées sur l’autre jusqu’à l’équilibre (balance de Roberval).
- **Double pesée (méthode de Borda) :** elle donne une mesure juste même si les bras de la balance sont inégaux. On équilibre une **tare** avec l’objet et des masses marquées m₁ ; puis on enlève l’objet et on rétablit l’équilibre avec des masses marquées m₂. L’objet remplace m₂ − m₁ : **m = m₂ − m₁**.

## 2. Masse volumique et densité

La **masse volumique** d’une substance est la masse d’une unité de volume :

**ρ = m ÷ V**, en kg/m³ (ou en g/cm³, ou en kg/L).

*Exemples :* eau ρ = 1 000 kg/m³ = 1 g/cm³ = 1 kg/L ; fer ≈ 7 800 kg/m³ ; huile ≈ 920 kg/m³.

**Conversions :** 1 g/cm³ = 1 kg/L = 1 000 kg/m³. Attention : 1 kg/L vaut 1 000 g/L, et non 1 g/L.

La **densité** d’un solide ou d’un liquide par rapport à l’eau est **d = ρ ÷ ρ_eau** : c’est un nombre **sans unité**. Un corps de densité inférieure à 1 flotte sur l’eau (huile, bois sec) ; un corps de densité supérieure à 1 coule (fer, pierre).

## 3. Le poids

Le **poids** P⃗ d’un corps est la force d’attraction que la Terre exerce sur lui. Ses caractéristiques :

- **point d’application :** le **centre de gravité** G du corps ;
- **direction :** la **verticale du lieu** (indiquée par un fil à plomb) ;
- **sens :** vers le **bas** (vers le centre de la Terre) ;
- **intensité :** P, en newton, mesurée avec un dynamomètre.

## 4. Relation entre poids et masse

L’expérience montre que le poids est proportionnel à la masse :

**P = m × g**, avec P en N, m en kg et **g**, l’**intensité de la pesanteur**, en N/kg.

On écrit aussi **P⃗ = m × g⃗**, où g⃗ est le vecteur champ de pesanteur, vertical et dirigé vers le bas.

**g dépend du lieu :**

- il diminue quand l’**altitude** augmente ;
- il augmente de l’équateur vers les pôles (≈ 9,78 N/kg à l’équateur, ≈ 9,83 N/kg aux pôles) ;
- à Dakar, g ≈ 9,8 N/kg ; dans les exercices, on prend souvent **g = 10 N/kg** ;
- sur la Lune, g ≈ 1,6 N/kg.

*Exemple :* un sac de riz de 50 kg pèse P = 50 × 9,8 = **490 N** à Dakar. Sur la Lune, sa masse reste 50 kg, mais il ne pèserait que 50 × 1,6 = 80 N.

| | Masse | Poids |
|---|---|---|
| Nature | quantité de matière | force (vecteur) |
| Unité | kilogramme (kg) | newton (N) |
| Appareil | balance | dynamomètre |
| Dépend du lieu ? | non | oui |

## 5. Le centre de gravité

Le **centre de gravité** G est le point d’application du poids.

- Pour un corps **homogène** ayant un centre de symétrie (disque, sphère, rectangle), G est ce **centre de symétrie**.
- Pour une plaque quelconque, on la suspend successivement par deux points différents : à chaque fois, la verticale du point de suspension (tracée au fil à plomb) passe par G. G est à l’**intersection** des deux verticales.

*[Schéma : détermination du centre de gravité d’une plaque suspendue par deux points différents ; les deux verticales tracées au fil à plomb se coupent en G]*

## À retenir

```json
[
  {"notion": "Masse", "essentiel": "Quantité de matière, en kg, mesurée à la balance ; ne dépend pas du lieu"},
  {"notion": "Masse volumique et densité", "essentiel": "ρ = m ÷ V ; densité d = ρ ÷ ρ_eau, sans unité"},
  {"notion": "Poids", "essentiel": "Force d’attraction de la Terre : appliqué en G, vertical, vers le bas, en newton"},
  {"notion": "Relation", "essentiel": "P = m × g ; g ≈ 9,8 N/kg au Sénégal, il dépend du lieu"},
  {"notion": "Centre de gravité", "essentiel": "Centre de symétrie d’un corps homogène, ou intersection de verticales de suspension"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces propriétés selon qu’elles concernent la masse ou le poids : se mesure en newton, se mesure avec une balance, ne dépend pas du lieu, est une force, se mesure avec un dynamomètre, s’exprime en kilogramme.",
    "donnees": {"categories": ["Masse", "Poids"]},
    "reponse": {"Masse": ["se mesure avec une balance", "ne dépend pas du lieu", "s’exprime en kilogramme"], "Poids": ["se mesure en newton", "est une force", "se mesure avec un dynamomètre"]},
    "corrige": "La masse : balance, kilogramme, invariable. Le poids : force, newton, dynamomètre, il dépend du lieu.",
    "indice": "Le poids est une force."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élève a une masse de 55 kg. Calcule son poids à Dakar (g = 9,8 N/kg) puis sur la Lune (g = 1,6 N/kg). Quelle est sa masse sur la Lune, en kg ?",
    "donnees": null,
    "reponse": {"P_Dakar_N": 539, "P_Lune_N": 88, "m_Lune_kg": 55},
    "corrige": "À Dakar : P = 55 × 9,8 = 539 N. Sur la Lune : P = 55 × 1,6 = 88 N. La masse ne dépend pas du lieu : 55 kg.",
    "indice": "P = m × g ; la masse ne change pas."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un bloc de métal de volume 20 cm³ a une masse de 158 g. Calcule sa masse volumique en g/cm³, puis en kg/m³, et sa densité par rapport à l’eau. Flotte-t-il ? (Réponds dans le corrigé.)",
    "donnees": null,
    "reponse": {"rho_gcm3": 7.9, "rho_kgm3": 7900, "densite": 7.9},
    "corrige": "ρ = m ÷ V = 158 ÷ 20 = 7,9 g/cm³ = 7 900 kg/m³. d = 7,9 ÷ 1 = 7,9. Sa densité est supérieure à 1 : il coule. (C’est l’ordre de grandeur du fer.)",
    "indice": "1 g/cm³ = 1 000 kg/m³."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Double pesée : la tare est équilibrée par l’objet accompagné de masses marquées m₁ = 35 g. Quand on retire l’objet, il faut m₂ = 210 g pour rétablir l’équilibre. Calcule la masse m de l’objet en g, puis son poids en N avec g = 10 N/kg.",
    "donnees": null,
    "reponse": {"m_g": 175, "P_N": 1.75},
    "corrige": "m = m₂ − m₁ = 210 − 35 = 175 g = 0,175 kg. P = 0,175 × 10 = 1,75 N.",
    "indice": "L’objet remplace m₂ − m₁."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On pèse un même sac de sucre avec un dynamomètre au bord de la mer à Dakar, puis au sommet d’une haute montagne. Les deux mesures diffèrent légèrement. On le pèse ensuite avec une balance de Roberval aux deux endroits : les mesures sont identiques. Explique.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le dynamomètre mesure le poids P = m × g. En altitude, g est un peu plus faible : le poids diminue légèrement. La balance compare la masse du sac à des masses marquées : les deux plateaux subissent la même valeur de g, qui n’intervient donc pas. Elle mesure la masse, qui ne dépend pas du lieu : le résultat est le même.",
    "indice": "La balance compare deux corps soumis au même g."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Poids et masse » (Seconde S).
- Erreurs de la source non reprises : « 1 kg/L = 1 g/L » (c’est 1 000 g/L), la définition ancienne du kilogramme par un étalon de platine iridié (le kilogramme est défini depuis 2019 par la constante de Planck ; je ne détaille pas la définition), et l’expression « dizaine du kilogramme ».
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le cahier prend-il g = 9,8 N/kg ou g = 10 N/kg dans les exercices ?",
  "La loi de gravitation (g = G × M ÷ (R + h)²) est-elle vue en Seconde S, ou seulement l’idée que g diminue avec l’altitude ?",
  "La double pesée est-elle exigée ou seulement présentée ?"
]
```
