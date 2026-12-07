# Travail et puissance (3ème, sciences physiques)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, sciences physiques, n° 4 « Travail et puissance » (`chapitre_id` 332, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le travail et la puissance d’une force

## Objectifs

- Calculer le travail d’une force constante colinéaire au déplacement
- Distinguer travail moteur et travail résistant
- Calculer le travail du poids
- Calculer une puissance mécanique

## Introduction

Monter un sac de ciment au premier étage demande un effort, que l’on monte lentement ou vite. En physique, cet effort se mesure par le **travail** de la force. Mais celui qui monte le sac plus vite est plus **puissant** : la **puissance** tient compte du temps mis pour fournir ce travail.

## Corps

## 1. Le travail d’une force

Une force **travaille** quand son point d’application **se déplace**. Une force dont le point d’application ne bouge pas ne travaille pas (porter un sac sans bouger ne produit aucun travail, au sens de la physique).

> **Travail d’une force constante colinéaire au déplacement :**
>
> **W = F × L**
>
> W en **joules** (J), F en **newtons** (N), L (longueur du déplacement) en **mètres** (m).

*Exemple :* on pousse une brouette avec une force de 150 N sur 20 m, dans le sens du déplacement : W = 150 × 20 = **3 000 J**.

## 2. Travail moteur et travail résistant

- Si la force est dans le **même sens** que le déplacement, elle **favorise** le mouvement : son travail est **moteur** (positif).
- Si la force est de **sens contraire** au déplacement, elle **s’oppose** au mouvement : son travail est **résistant** (négatif). *Exemple :* les frottements.

*Exemple :* un wagonnet avance de 50 m ; les frottements de 40 N s’y opposent. Leur travail est W = −40 × 50 = **−2 000 J** (travail résistant).

## 3. Le travail du poids

Quand un objet de masse m **descend** d’une hauteur h, son poids fait un travail **moteur** :

> **W = P × h = m × g × h**

Quand il **monte** de h, le travail du poids est **résistant** : W = −m × g × h.

*Exemple :* une mangue de 0,2 kg tombe d’une branche située à 5 m (g = 10 N/kg) : W = 0,2 × 10 × 5 = **10 J**.

## 4. La puissance

La **puissance** mesure la **rapidité** avec laquelle un travail est fourni.

> **P = W / t**
>
> P en **watts** (W), W en joules (J), t en **secondes** (s).

*Exemple :* un ouvrier monte un sac de 50 kg à 4 m de haut en 20 s. Travail fourni : 50 × 10 × 4 = 2 000 J. Puissance : 2 000 ÷ 20 = **100 W**.

**Autres unités.** 1 kilowatt (kW) = 1 000 W. On rencontre aussi le **cheval-vapeur** (ch) : 1 ch ≈ 736 W.

> **NB :** le **watt** (W, unité de puissance) ne doit pas être confondu avec la lettre W qui désigne le **travail**.

## À retenir

```json
[
  {"notion": "Travail", "essentiel": "W = F × L (force colinéaire au déplacement) ; en joules ; pas de déplacement, pas de travail"},
  {"notion": "Moteur ou résistant", "essentiel": "Même sens que le déplacement : moteur (positif) ; sens contraire : résistant (négatif)"},
  {"notion": "Travail du poids", "essentiel": "W = m × g × h ; moteur à la descente, résistant à la montée"},
  {"notion": "Puissance", "essentiel": "P = W / t ; en watts ; 1 kW = 1 000 W"}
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
      "Une personne qui porte un sac sans bouger fournit un travail.",
      "Le joule est l’unité de travail.",
      "Le travail des frottements est un travail moteur.",
      "Quand un objet monte, le travail de son poids est résistant."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : sans déplacement du point d’application, pas de travail. 2. Vrai. 3. Faux : les frottements s’opposent au mouvement, leur travail est résistant. 4. Vrai.",
    "indice": "Relis « Travail » et « Moteur ou résistant » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une force de 80 N, dans le sens du déplacement, déplace son point d’application de 150 cm. Calcule son travail (en J).",
    "donnees": null,
    "reponse": {"travail_J": 120},
    "corrige": "L = 150 cm = 1,5 m. W = 80 × 1,5 = 120 J (travail moteur).",
    "indice": "Convertis d’abord la longueur en mètres."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un bloc de 3 kg tombe d’une hauteur de 12 m (g = 10 N/kg). Calcule le travail de son poids (en J).",
    "donnees": null,
    "reponse": {"travail_J": 360},
    "corrige": "W = m × g × h = 3 × 10 × 12 = 360 J. Le poids est dans le sens du mouvement : travail moteur.",
    "indice": "Utilise W = m × g × h."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un haltérophile soulève une barre de 150 kg à 2 m de hauteur en 3 s (g = 10 N/kg). Calcule le travail qu’il fournit (en J), puis sa puissance (en W).",
    "donnees": null,
    "reponse": {"travail_J": 3000, "puissance_W": 1000},
    "corrige": "W = 150 × 10 × 2 = 3 000 J. P = 3 000 ÷ 3 = 1 000 W, soit 1 kW.",
    "indice": "Calcule le travail contre le poids (m × g × h), puis divise par la durée."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Moussa et Ibrahima montent chacun un sac de 25 kg au même étage, à 6 m de haut. Moussa met 30 s, Ibrahima 1 minute. Ont-ils fourni le même travail ? La même puissance ? Justifie par le calcul (g = 10 N/kg).",
    "donnees": null,
    "reponse": null,
    "corrige": "Travail : 25 × 10 × 6 = 1 500 J pour chacun : le même travail, car même sac et même hauteur. Puissance : Moussa 1 500 ÷ 30 = 50 W ; Ibrahima 1 500 ÷ 60 = 25 W. Moussa est deux fois plus puissant, car il fournit le même travail en deux fois moins de temps.",
    "indice": "Le travail ne dépend pas de la durée ; la puissance, si."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 3ème (P4 « Travail et puissance » : travail moteur et résistant, travail du poids, puissance) ;
  [Sunudaara, sciences physiques 3e](https://www.sunudaara.com).
- Rédaction originale, aucun passage recopié. Exercices 2 et 4 inspirés d’exercices du fascicule, données modifiées.

## Points à vérifier

```json
[
  "Le cheval-vapeur et le travail d’une force non colinéaire (W = F × L × cos α) sont-ils au programme de 3ème ?"
]
```
