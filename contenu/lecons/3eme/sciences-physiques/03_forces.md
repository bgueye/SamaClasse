# Forces (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 3 « Forces » (`chapitre_id` 331, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les forces et l’équilibre d’un solide

## Objectifs

- Reconnaître les effets d’une force
- Donner les quatre caractéristiques d’une force et la représenter
- Calculer le poids d’un corps
- Énoncer les conditions d’équilibre d’un solide soumis à deux forces

## Introduction

Pousser une charrette, tirer un seau du puits, lancer un ballon : chaque fois, on exerce une **force**. Une force peut mettre un objet en mouvement, le freiner, le dévier ou le déformer. Pour l’étudier, on décrit sa direction, son sens et sa valeur, et on la représente par une flèche.

## Corps

## 1. Effets d’une force

Une force peut :

- **mettre en mouvement** un objet ou **modifier son mouvement** (accélérer, freiner, dévier) ;
- **déformer** un objet (un ressort qui s’allonge, une balle qui s’écrase) ;
- **maintenir un objet en équilibre** (le fil qui retient une lampe).

On distingue les forces **de contact** (la main qui pousse, la corde qui tire, le sol qui soutient) et les forces **à distance** (le poids, la force d’un aimant).

## 2. Caractéristiques et représentation

Une force est caractérisée par :

1. son **point d’application** ;
2. sa **direction** (la droite d’action) ;
3. son **sens** ;
4. son **intensité** (ou valeur), en **newtons** (N), mesurée avec un **dynamomètre**.

On la représente par un **vecteur** (une flèche) : origine au point d’application, même direction et même sens que la force, **longueur proportionnelle à l’intensité** selon une **échelle** choisie.

*Exemple :* avec l’échelle 1 cm pour 0,25 N, une force de 0,5 N est représentée par une flèche de **2 cm**.

## 3. Le poids

Le **poids** est la force d’attraction que la Terre exerce sur un objet. Ses caractéristiques :

- point d’application : le **centre de gravité** G de l’objet ;
- direction : la **verticale** ;
- sens : **vers le bas** ;
- intensité : **P = m × g**, avec m en kilogrammes, g ≈ **10 N/kg** (9,8 N/kg plus précisément) et P en newtons.

*Exemple :* un sac de riz de 50 kg a un poids P = 50 × 10 = **500 N**.

> **NB :** la **masse** (en kg) ne dépend pas du lieu ; le **poids** (en N) dépend de g, qui est plus faible sur la Lune (environ 1,6 N/kg).

## 4. Équilibre d’un solide soumis à deux forces

> **Condition d’équilibre.** Un solide soumis à deux forces F₁ et F₂ est en équilibre si ces deux forces ont :
>
> - la **même droite d’action** ;
> - des **sens contraires** ;
> - la **même intensité**.
>
> Leurs vecteurs sont alors **opposés** : leur somme est nulle.

*Exemple :* une lampe suspendue à un fil est en équilibre sous l’action de son **poids** P (vertical, vers le bas) et de la **tension** T du fil (verticale, vers le haut) : **T = P**.

*Exemple :* un livre posé sur une table est en équilibre sous l’action de son poids et de la **réaction** de la table, verticale, vers le haut, de même intensité.

*[Schéma : lampe suspendue, flèches du poids et de la tension du fil, de même longueur et de sens contraires]*

## À retenir

```json
[
  {"notion": "Effets", "essentiel": "Mettre en mouvement, modifier un mouvement, déformer, maintenir en équilibre"},
  {"notion": "Caractéristiques", "essentiel": "Point d’application, direction, sens, intensité en newtons (dynamomètre)"},
  {"notion": "Représentation", "essentiel": "Une flèche dont la longueur est proportionnelle à l’intensité, selon une échelle"},
  {"notion": "Poids", "essentiel": "P = m × g ; vertical, vers le bas, appliqué au centre de gravité ; g ≈ 10 N/kg"},
  {"notion": "Équilibre (deux forces)", "essentiel": "Même droite d’action, sens contraires, même intensité"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque situation à l’effet de la force.",
    "donnees": {
      "gauche": ["Le gardien arrête le ballon.", "On étire un élastique.", "Un fil retient une lampe au plafond.", "On pousse une charrette à l’arrêt."],
      "droite": ["Déformer", "Mettre en mouvement", "Maintenir en équilibre", "Modifier un mouvement"]
    },
    "reponse": {
      "Le gardien arrête le ballon.": "Modifier un mouvement",
      "On étire un élastique.": "Déformer",
      "Un fil retient une lampe au plafond.": "Maintenir en équilibre",
      "On pousse une charrette à l’arrêt.": "Mettre en mouvement"
    },
    "corrige": "Arrêter le ballon modifie son mouvement ; étirer l’élastique le déforme ; le fil maintient la lampe en équilibre ; pousser la charrette la met en mouvement.",
    "indice": "Relis « Effets » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux cylindres de masse 50 g chacun sont suspendus (g = 10 N/kg). Calcule le poids d’un cylindre (en N), puis la longueur (en cm) de la flèche qui le représente avec l’échelle 1 cm pour 0,25 N.",
    "donnees": null,
    "reponse": {"poids_N": 0.5, "longueur_cm": 2},
    "corrige": "m = 50 g = 0,05 kg ; P = 0,05 × 10 = 0,5 N. Longueur = 0,5 ÷ 0,25 = 2 cm.",
    "indice": "Convertis la masse en kilogrammes avant de calculer P = m × g."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "L’intensité d’une force se mesure en kilogrammes.",
      "Le poids d’un objet est toujours vertical et dirigé vers le bas.",
      "Un solide soumis à deux forces de même intensité et de même sens est en équilibre.",
      "Sur la Lune, la masse d’un objet est plus petite que sur la Terre."
    ]},
    "reponse": [false, true, false, false],
    "corrige": "1. Faux : en newtons. 2. Vrai. 3. Faux : les deux forces doivent être de sens contraires (et de même droite d’action). 4. Faux : la masse ne change pas, c’est le poids qui diminue.",
    "indice": "Relis « Poids » et « Équilibre (deux forces) » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un seau d’eau de masse 12 kg est suspendu à une corde et reste immobile (g = 10 N/kg). Calcule son poids, puis l’intensité de la tension de la corde (en N).",
    "donnees": null,
    "reponse": {"poids_N": 120, "tension_N": 120},
    "corrige": "P = 12 × 10 = 120 N. Le seau est en équilibre sous l’action de deux forces : son poids et la tension de la corde ont la même intensité, T = 120 N.",
    "indice": "À l’équilibre, les deux forces ont la même intensité."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un livre est posé sur une table et ne bouge pas. Awa dit : « Aucune force ne s’exerce sur ce livre, puisqu’il est immobile. » A-t-elle raison ? Nomme et décris les forces qui s’exercent sur le livre.",
    "donnees": null,
    "reponse": null,
    "corrige": "Non. Deux forces s’exercent sur le livre : son poids (vertical, vers le bas, appliqué en son centre de gravité) et la réaction de la table (verticale, vers le haut, appliquée à la surface de contact). Elles ont la même intensité et des sens contraires : elles se compensent, c’est pourquoi le livre reste immobile.",
    "indice": "Immobile ne veut pas dire « sans force », mais « forces qui se compensent »."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P3 « Forces » : représentation à l’échelle, poids, équilibre d’un solide soumis à deux forces) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exercice 2 repris des données d’un exercice du fascicule.

## Points à vérifier

```json
[
  "L’équilibre d’un solide soumis à trois forces est-il au programme de 3ème ?",
  "Valeur de g retenue en classe : 10 N/kg ou 9,8 N/kg ?",
  "Un schéma à dessiner (lampe suspendue, poids et tension)."
]
```
