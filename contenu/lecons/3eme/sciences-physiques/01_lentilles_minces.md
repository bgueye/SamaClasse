# Lentilles minces (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 1 « Lentilles minces » (`chapitre_id` 329, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les lentilles convergentes et divergentes

## Objectifs

- Distinguer une lentille convergente d’une lentille divergente
- Connaître le centre optique, l’axe principal, les foyers et la distance focale
- Calculer la vergence d’une lentille
- Construire l’image d’un objet donnée par une lentille convergente
- Citer des usages des lentilles (loupe, lunettes, appareil photo)

## Introduction

Une loupe grossit les lettres, des lunettes corrigent la vue, l’appareil photo d’un téléphone forme une image nette : tous utilisent des **lentilles**. Une lentille est un morceau de verre ou de plastique transparent qui **dévie** la lumière. Selon sa forme, elle rassemble les rayons ou les écarte.

## Corps

## 1. Deux sortes de lentilles

| | Lentille **convergente** | Lentille **divergente** |
|---|---|---|
| Forme | **bords minces**, centre épais | **bords épais**, centre mince |
| Effet sur un faisceau parallèle | elle le **rabat** vers l’axe : les rayons se croisent en un point | elle l’**ouvre** : les rayons s’écartent |
| Texte vu à travers, de près | **agrandi** | **réduit** |
| Symbole | trait avec deux flèches tournées vers l’extérieur | trait avec deux flèches tournées vers l’intérieur |

Exemples : biconvexe, plan-convexe (convergentes) ; biconcave, plan-concave (divergentes).

*[Schéma : symboles et effets des deux lentilles sur un faisceau parallèle]*

## 2. Éléments d’une lentille convergente

- Le **centre optique** O est le centre de la lentille : un rayon qui passe par O **n’est pas dévié**.
- L’**axe optique principal** est la droite perpendiculaire à la lentille passant par O.
- Le **foyer image** F’ : un faisceau parallèle à l’axe converge en F’ après la lentille. Les rayons du soleil se concentrent en F’ (on peut enflammer un papier : attention aux yeux).
- Le **foyer objet** F est le symétrique de F’ par rapport à O.
- La **distance focale** f = OF’ (en mètres).

## 3. La vergence

> **C = 1 / f**, avec f en **mètres** et C en **dioptries** (δ).

Une lentille convergente a une vergence **positive**, une lentille divergente une vergence **négative**.

*Exemple :* une lentille de distance focale 20 cm = 0,20 m a pour vergence C = 1/0,20 = **5 δ**. Plus la vergence est grande, plus la lentille fait converger la lumière.

## 4. Construire l’image d’un objet (lentille convergente)

On représente l’objet par une flèche AB, A sur l’axe. Pour trouver l’image B’ du point B, on trace **deux** des trois rayons particuliers :

1. le rayon qui passe par **O** n’est pas dévié ;
2. le rayon **parallèle** à l’axe ressort en passant par **F’** ;
3. le rayon qui passe par **F** ressort **parallèle** à l’axe.

B’ est à l’intersection des rayons ; A’ est sur l’axe, à la verticale de B’.

| Position de l’objet | Image |
|---|---|
| Plus loin que F | **réelle** (recueillie sur un écran), **renversée** |
| Entre F et O | **virtuelle** (vue à travers la lentille), **droite**, **agrandie** : c’est la **loupe** |

*[Schéma : construction de l’image A’B’ d’un objet AB placé avant F, avec deux rayons particuliers]*

## 5. Des lentilles dans la vie courante

- **L’œil** : le cristallin est une lentille convergente qui forme l’image sur la rétine.
- **Les lunettes** : verres **divergents** pour les myopes, **convergents** pour les hypermétropes et les presbytes.
- **La loupe**, le **projecteur**, l’**appareil photo**, le **microscope** utilisent des lentilles convergentes.

## À retenir

```json
[
  {"notion": "Convergente, divergente", "essentiel": "Convergente : bords minces, rassemble la lumière ; divergente : bords épais, l’écarte"},
  {"notion": "Éléments", "essentiel": "Centre optique O (rayon non dévié), axe principal, foyers F et F’, distance focale f = OF’"},
  {"notion": "Vergence", "essentiel": "C = 1/f, f en mètres, C en dioptries ; positive si convergente, négative si divergente"},
  {"notion": "Rayons particuliers", "essentiel": "Par O : non dévié ; parallèle à l’axe : ressort par F’ ; par F : ressort parallèle"},
  {"notion": "Images", "essentiel": "Objet au-delà de F : image réelle renversée ; objet entre F et O : image virtuelle droite agrandie (loupe)"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces lentilles d’après leur forme : lentille à bords minces, lentille biconcave, lentille biconvexe, lentille à bords épais, lentille plan-convexe, lentille plan-concave.",
    "donnees": {"categories": {"convergente": "Convergente", "divergente": "Divergente"}},
    "reponse": {"convergente": ["lentille à bords minces", "lentille biconvexe", "lentille plan-convexe"], "divergente": ["lentille biconcave", "lentille à bords épais", "lentille plan-concave"]},
    "corrige": "Bords minces (biconvexe, plan-convexe) : convergentes. Bords épais (biconcave, plan-concave) : divergentes.",
    "indice": "Regarde l’épaisseur des bords : minces pour une convergente, épais pour une divergente."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "L’axe principal d’une lentille convergente est dirigé vers le soleil. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les rayons du soleil convergent vers :", "choix": ["le foyer image F’", "le foyer objet F", "le centre optique O"]},
      {"q": "La distance focale est la distance entre :", "choix": ["F et F’", "O et F’", "la lentille et l’écran"]},
      {"q": "Un rayon qui passe par le centre optique :", "choix": ["n’est pas dévié", "ressort par F’", "ressort parallèle à l’axe"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Un faisceau parallèle à l’axe converge au foyer image F’. 2. f = OF’. 3. Un rayon passant par O n’est pas dévié.",
    "indice": "Relis « Éléments » et « Rayons particuliers » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule la vergence (en dioptries) d’une lentille convergente de distance focale 25 cm, puis la distance focale (en cm) d’une lentille de vergence 8 δ.",
    "donnees": null,
    "reponse": {"vergence_dioptries": 4, "distance_focale_cm": 12.5},
    "corrige": "25 cm = 0,25 m, donc C = 1/0,25 = 4 δ. f = 1/C = 1/8 = 0,125 m = 12,5 cm.",
    "indice": "Convertis d’abord la distance focale en mètres ; f = 1/C et C = 1/f."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une loupe est une lentille divergente.",
      "Un objet placé entre le foyer F et le centre optique donne une image droite et agrandie.",
      "On corrige la myopie avec des verres divergents.",
      "Une image virtuelle peut être recueillie sur un écran."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : c’est une lentille convergente. 2. Vrai : c’est le principe de la loupe. 3. Vrai. 4. Faux : une image virtuelle se voit seulement à travers la lentille.",
    "indice": "Relis « Images » dans À retenir et la partie 5."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Fatou trouve dans un tiroir une lentille sans étiquette. Sans instrument de mesure, propose deux façons de savoir si elle est convergente ou divergente.",
    "donnees": null,
    "reponse": null,
    "corrige": "1. Toucher ses bords : bords minces et centre épais, elle est convergente ; bords épais, divergente. 2. Regarder un texte de près à travers elle : s’il est agrandi, elle est convergente ; s’il est réduit, divergente. (On peut aussi l’exposer au soleil : une convergente concentre la lumière en un point lumineux sur une feuille.)",
    "indice": "Pense à la forme de la lentille et à l’aspect d’un texte vu à travers elle."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P1 « Lentilles minces » : types, axe, foyers, distance focale, vergence, verres correcteurs) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La construction de l’image par les rayons particuliers est-elle au programme de 3ème, ou seulement en Seconde ?",
  "Notation du foyer image : F’ (prime) dans l’application, acceptable ?",
  "Deux schémas à dessiner (symboles et effets des lentilles, construction d’une image)."
]
```
