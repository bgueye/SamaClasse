# Poids, relation entre poids et masse (4ème, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, sciences physiques, n° 4 « Poids, relation entre poids et masse » (`chapitre_id` 18, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le poids d’un corps et la relation P = m × g

## Objectifs

- Définir le poids d’un corps et donner ses caractéristiques
- Mesurer un poids avec un dynamomètre
- Trouver le centre de gravité d’un objet
- Utiliser la relation P = m × g
- Distinguer le poids et la masse

## Introduction

Une mangue qui se détache de sa branche tombe toujours vers le sol, jamais vers le ciel. Un fil à plomb, utilisé par le maçon, pend toujours de la même façon. C’est la Terre qui attire tous les objets : cette attraction s’appelle le **poids**.

## Corps

## 1. Le poids d’un corps

> **Définition.** Le **poids** d’un corps est la force d’attraction que la Terre exerce sur ce corps.

Le poids est une **force à distance** : la Terre attire l’objet sans le toucher. Ses caractéristiques sont :

- **point d’application** : le **centre de gravité** G du corps ;
- **direction** : la **verticale** du lieu (celle du fil à plomb) ;
- **sens** : **vers le bas** (vers le centre de la Terre) ;
- **intensité** (ou valeur) : P, en **newtons** (N).

On représente le poids par une **flèche** (un vecteur) qui part de G, verticale, dirigée vers le bas, de longueur proportionnelle à P selon une échelle choisie.

*Exemple :* une boule de poids 5 N, avec l’échelle 1 cm pour 2 N, est représentée par une flèche de 5 / 2 = **2,5 cm**.

*[Schéma : boule posée sur le sol, son poids représenté par une flèche verticale vers le bas partant du centre de gravité G]*

## 2. Mesure du poids

Le poids se mesure avec un **dynamomètre** : un ressort qui s’allonge d’autant plus que l’objet accroché est lourd. On lit la valeur en newtons sur la graduation.

> **Attention :** la balance mesure une **masse** (en kg) ; le dynamomètre mesure un **poids** (en N).

## 3. Le centre de gravité

- Pour un objet **homogène et symétrique** (règle, disque, boule), le centre de gravité est au **centre de symétrie** : au milieu de la règle, au centre du disque ou de la boule.
- Pour une plaque de forme quelconque, on utilise la **méthode des suspensions** : on suspend la plaque par un point A et on trace la verticale passant par A (avec un fil à plomb) ; on recommence avec un autre point B. Le centre de gravité G est le point où les deux verticales se coupent.

*[Schéma : recherche du centre de gravité d’une plaque de carton par deux suspensions successives, les deux verticales se coupent en G]*

> **NB :** pour une plaque triangulaire homogène, G est le point de rencontre des trois médianes. Posée sur la pointe d’un crayon placée sous G, la plaque reste en équilibre.

## 4. Relation entre poids et masse

On mesure la masse m (avec une balance) et le poids P (avec un dynamomètre) de plusieurs objets. Le quotient P / m est toujours le même : environ **9,8 N/kg**.

> **Relation.** **P = m × g**
>
> - P : poids en newtons (N) ;
> - m : masse en kilogrammes (kg) ;
> - g : **intensité de la pesanteur**, en newtons par kilogramme (N/kg).

Au Sénégal, g ≈ **9,8 N/kg** ; on prend souvent **g = 10 N/kg** pour simplifier les calculs.

*Exemple :* un sac de mil de 25 kg a un poids P = 25 × 10 = **250 N**.

On en déduit aussi **m = P / g**.

## 5. Poids et masse : deux grandeurs différentes

| | Masse | Poids |
| --- | --- | --- |
| Ce qu’elle représente | la quantité de matière | l’attraction de la Terre (ou d’un astre) |
| Unité | kilogramme (kg) | newton (N) |
| Appareil de mesure | balance | dynamomètre |
| Dépend du lieu ? | non | oui, car g varie |

La valeur de g dépend du lieu : environ 9,78 N/kg à l’équateur, 9,83 N/kg aux pôles, et seulement **1,6 N/kg sur la Lune**. Un astronaute garde la même masse sur la Lune, mais son poids y est environ six fois plus faible.

> **NB :** dans la vie courante, on dit « je pèse 50 kilos » : c’est un abus de langage. On devrait dire « ma masse est de 50 kg ».

## À retenir

```json
[
  {"notion": "Poids", "essentiel": "Force d’attraction exercée par la Terre sur un corps ; force à distance"},
  {"notion": "Caractéristiques", "essentiel": "Appliqué au centre de gravité G, vertical, vers le bas, intensité en newtons"},
  {"notion": "Mesure", "essentiel": "Le poids se mesure avec un dynamomètre ; la masse, avec une balance"},
  {"notion": "Centre de gravité", "essentiel": "Centre de symétrie d’un objet homogène ; sinon, intersection des verticales de deux suspensions"},
  {"notion": "Relation", "essentiel": "P = m × g, avec P en N, m en kg, g en N/kg ; g ≈ 9,8 N/kg (souvent arrondi à 10)"},
  {"notion": "Poids ou masse ?", "essentiel": "La masse ne dépend pas du lieu ; le poids dépend de g (1,6 N/kg sur la Lune)"}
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
      "La direction du poids est oblique.",
      "Le point d’application du poids d’un corps est son centre de gravité.",
      "La valeur du poids d’un objet se mesure avec une balance.",
      "Le poids est dirigé du bas vers le haut.",
      "L’intensité de la pesanteur g est de l’ordre de 10 N/kg sur la Terre."
    ]},
    "reponse": [false, true, false, false, true],
    "corrige": "1. Faux : le poids est vertical. 2. Vrai. 3. Faux : la balance mesure la masse ; le poids se mesure avec un dynamomètre. 4. Faux : le poids est dirigé vers le bas. 5. Vrai : g ≈ 9,8 N/kg.",
    "indice": "Relis « Caractéristiques » et « Mesure » dans À retenir."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque grandeur ou appareil à ce qui lui correspond.",
    "donnees": {
      "gauche": ["Masse", "Poids", "Balance", "Dynamomètre"],
      "droite": ["Mesure un poids", "S’exprime en newtons (N)", "S’exprime en kilogrammes (kg)", "Mesure une masse"]
    },
    "reponse": {
      "Masse": "S’exprime en kilogrammes (kg)",
      "Poids": "S’exprime en newtons (N)",
      "Balance": "Mesure une masse",
      "Dynamomètre": "Mesure un poids"
    },
    "corrige": "La masse s’exprime en kilogrammes et se mesure avec une balance ; le poids s’exprime en newtons et se mesure avec un dynamomètre.",
    "indice": "Relis le tableau « Poids et masse : deux grandeurs différentes »."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élévateur soulève des charges dont le poids ne dépasse pas 5 000 N. Quelle est la masse maximale (en kg) qu’il peut soulever ? On prend g = 10 N/kg.",
    "donnees": null,
    "reponse": {"masse_kg": 500},
    "corrige": "m = P / g = 5 000 / 10 = 500 kg.",
    "indice": "De P = m × g, on tire m = P / g."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une boule posée sur le sol a un poids de 5 N. Avec l’échelle 1 cm pour 2 N, quelle doit être la longueur (en cm) de la flèche qui représente ce poids ?",
    "donnees": null,
    "reponse": {"longueur_cm": 2.5},
    "corrige": "Longueur = 5 ÷ 2 = 2,5 cm. La flèche part du centre de gravité de la boule, verticale, vers le bas.",
    "indice": "Divise l’intensité par la valeur représentée par 1 cm."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Fatou a une masse de 60 kg. Calcule son poids sur la Terre (g = 10 N/kg), sa masse sur la Lune (en kg), puis son poids sur la Lune (g = 1,6 N/kg).",
    "donnees": null,
    "reponse": {"poids_terre_N": 600, "masse_lune_kg": 60, "poids_lune_N": 96},
    "corrige": "Sur la Terre : P = 60 × 10 = 600 N. La masse ne dépend pas du lieu : 60 kg sur la Lune. Sur la Lune : P = 60 × 1,6 = 96 N, environ six fois moins que sur la Terre.",
    "indice": "La masse reste la même partout ; seul g change."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Corrige les erreurs d’unité ou de vocabulaire dans ces étiquettes : sur une boîte de sucre, « Poids net : 1 kg » ; sur une tablette de chocolat, « Masse : 125 grs » ; sur un camion, « Poids à vide : 1 520 kg ».",
    "donnees": null,
    "reponse": null,
    "corrige": "« Poids net : 1 kg » : le kilogramme est une unité de masse ; il faut écrire « Masse nette : 1 kg » (ou « Poids net : 10 N »). « Masse : 125 grs » : le symbole du gramme est g, sans s ; il faut écrire « Masse : 125 g ». « Poids à vide : 1 520 kg » : il faut écrire « Masse à vide : 1 520 kg » (ou « Poids à vide : 15 200 N » avec g = 10 N/kg).",
    "indice": "Une valeur en kilogrammes est une masse ; un poids s’exprime en newtons."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 4ème (P4 « Poids, relation entre poids et masse », p. 19 : caractéristiques du poids, centre de gravité par suspensions, P = m × g, poids sur la Lune) ; Sunudaara, « Poids d’un corps, relation poids-masse, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié. Exercices 1, 3, 4, 5 et 6 repris des données d’exercices du fascicule (g arrondi à 10 N/kg au lieu de 9,8).

## Points à vérifier

```json
[
  "Valeur de g retenue en 4ème : 9,8 N/kg (fascicule) ou 10 N/kg ?",
  "La représentation d’une force par un vecteur à l’échelle est-elle vue dès la 4ème, ou seulement en 3ème (chapitre « Forces ») ?"
]
```
