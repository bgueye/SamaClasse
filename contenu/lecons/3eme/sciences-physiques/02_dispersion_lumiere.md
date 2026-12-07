# Dispersion de la lumière (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 2 « Dispersion de la lumière » (`chapitre_id` 330, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La décomposition de la lumière blanche et la couleur des objets

## Objectifs

- Décrire la dispersion de la lumière blanche par un prisme
- Distinguer lumière monochromatique et lumière polychromatique
- Expliquer la formation de l’arc-en-ciel
- Expliquer la couleur d’un objet éclairé

## Introduction

Après une averse, quand le soleil revient, un **arc-en-ciel** apparaît parfois dans le ciel. D’où viennent ces couleurs, alors que la lumière du soleil paraît blanche ? En 1666, Isaac Newton a montré qu’un prisme de verre décompose la lumière blanche en plusieurs couleurs : la lumière blanche est un **mélange**.

## Corps

## 1. La dispersion par un prisme

*Expérience :* on envoie un étroit faisceau de lumière blanche sur un **prisme** de verre. Sur un écran, on observe une bande colorée : c’est le **spectre** de la lumière blanche.

Les sept couleurs principales, de la **moins déviée** à la **plus déviée** :

**rouge, orangé, jaune, vert, bleu, indigo, violet**

Le prisme dévie différemment chaque couleur : il les **sépare**. Ce phénomène est la **dispersion** de la lumière.

*[Schéma : faisceau de lumière blanche traversant un prisme et spectre sur un écran, rouge le moins dévié, violet le plus dévié]*

## 2. Lumières monochromatiques et polychromatiques

- Une lumière **monochromatique** est formée d’**une seule** radiation (une seule couleur) : elle n’est **pas décomposée** par un prisme. *Exemple :* la lumière d’un laser.
- Une lumière **polychromatique** est formée de **plusieurs** radiations. *Exemple :* la lumière blanche du soleil ou d’une lampe.

**Recomposition.** Si l’on superpose toutes les couleurs du spectre (avec une lentille convergente, ou un disque de Newton qui tourne vite), on retrouve de la **lumière blanche**.

## 3. L’arc-en-ciel

L’arc-en-ciel se forme quand le soleil éclaire des **gouttelettes d’eau** en suspension dans l’air, l’observateur ayant le **soleil dans le dos**. Chaque gouttelette agit comme un petit prisme : elle **disperse** la lumière blanche du soleil. On voit les couleurs dans l’ordre du spectre, le rouge à l’extérieur de l’arc et le violet à l’intérieur.

## 4. La couleur des objets

Un objet éclairé **absorbe** certaines couleurs de la lumière qu’il reçoit et **renvoie** (diffuse) les autres. La couleur qu’on voit est celle de la lumière **renvoyée**.

| Objet éclairé en lumière blanche | Ce qu’il fait | On le voit |
|---|---|---|
| Feuille d’arbre | absorbe toutes les couleurs **sauf le vert** | **vert** |
| Feuille de papier blanc | renvoie **toutes** les couleurs | **blanc** |
| Tissu noir | **absorbe toutes** les couleurs | **noir** |

> **NB :** la couleur dépend aussi de la lumière qui éclaire. Une tomate rouge éclairée en lumière **verte** paraît **noire** : elle absorbe le vert et il n’y a pas de rouge à renvoyer.

**Filtres.** Un filtre coloré laisse **passer** sa propre couleur et absorbe les autres : un filtre rouge placé devant une lampe blanche donne une lumière rouge.

## À retenir

```json
[
  {"notion": "Dispersion", "essentiel": "Un prisme décompose la lumière blanche en un spectre : rouge (le moins dévié) … violet (le plus dévié)"},
  {"notion": "Spectre", "essentiel": "Rouge, orangé, jaune, vert, bleu, indigo, violet"},
  {"notion": "Mono- et polychromatique", "essentiel": "Une seule radiation (laser) / plusieurs radiations (lumière blanche)"},
  {"notion": "Arc-en-ciel", "essentiel": "Dispersion de la lumière du soleil par les gouttelettes d’eau, soleil dans le dos"},
  {"notion": "Couleur d’un objet", "essentiel": "C’est la couleur de la lumière qu’il renvoie ; un objet noir absorbe tout, un objet blanc renvoie tout"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range les couleurs du spectre de la lumière blanche, de la moins déviée à la plus déviée par un prisme : bleu, rouge, vert, violet, jaune, indigo, orangé.",
    "donnees": null,
    "reponse": ["rouge", "orangé", "jaune", "vert", "bleu", "indigo", "violet"],
    "corrige": "Rouge, orangé, jaune, vert, bleu, indigo, violet : le rouge est le moins dévié, le violet le plus dévié.",
    "indice": "Le rouge est le moins dévié et le violet le plus dévié ; le vert est au milieu."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La lumière blanche est une lumière monochromatique.",
      "Un prisme ne décompose pas la lumière d’un laser.",
      "Un objet noir renvoie toutes les couleurs.",
      "Pour voir un arc-en-ciel, il faut avoir le soleil dans le dos."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : elle est polychromatique. 2. Vrai : la lumière d’un laser est monochromatique. 3. Faux : il les absorbe toutes. 4. Vrai.",
    "indice": "Relis « Mono- et polychromatique » et « Couleur d’un objet » dans À retenir."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle couleur voit-on ?",
    "donnees": {"questions": [
      {"q": "Un tissu blanc éclairé en lumière rouge paraît :", "choix": ["blanc", "rouge", "noir"]},
      {"q": "Une feuille verte éclairée en lumière rouge paraît :", "choix": ["verte", "rouge", "noire"]},
      {"q": "Une banane jaune éclairée en lumière blanche paraît :", "choix": ["jaune", "blanche", "noire"]}
    ]},
    "reponse": [1, 2, 0],
    "corrige": "1. Le blanc renvoie toutes les couleurs reçues : ici seulement le rouge. 2. La feuille absorbe le rouge et ne reçoit pas de vert : elle paraît noire. 3. Elle renvoie le jaune de la lumière blanche.",
    "indice": "Un objet ne peut renvoyer qu’une couleur qu’il reçoit."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Au marché, sous un éclairage coloré, Ibrahima achète un pagne qu’il croit bleu. Dehors, au soleil, il le trouve noir. Explique ce qui s’est passé.",
    "donnees": null,
    "reponse": null,
    "corrige": "La couleur vue dépend de la lumière qui éclaire. Sous l’éclairage du marché, le pagne renvoyait sans doute un peu de lumière bleue. Au soleil, il absorbe presque toutes les couleurs de la lumière blanche : il paraît noir. Pour bien voir la couleur d’un tissu, il faut le regarder en lumière blanche.",
    "indice": "Un objet renvoie seulement certaines des couleurs qu’il reçoit : la lumière du marché et celle du soleil ne contiennent pas les mêmes couleurs."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P2 « Dispersion de la lumière » : prisme, spectre, mono- et polychromatique, arc-en-ciel, couleur des objets) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les filtres et la couleur sous une lumière colorée sont-ils au programme de 3ème ?",
  "Un schéma à dessiner (dispersion par un prisme)."
]
```
