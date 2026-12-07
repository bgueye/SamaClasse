# Le système immunitaire (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 8 « Le système immunitaire » (`chapitre_id` 347, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les organes et les cellules de l'immunité

## Objectifs

- Identifier les organes du système immunitaire
- Citer les différents globules blancs et leur rôle
- Interpréter la variation du nombre de globules blancs lors d'une infection

## Introduction

Lors d'une angine, on sent parfois de petites boules gonflées sous la mâchoire : ce sont des **ganglions**. Ils font partie du **système immunitaire**, l'ensemble des organes et des cellules qui défendent l'organisme.

## Corps

## 1. Les organes du système immunitaire

| Organes | Rôle |
|---|---|
| **Moelle osseuse** (dans les os) | fabrique tous les globules blancs |
| **Thymus** (dans la poitrine) | lieu de maturation des lymphocytes T |
| **Ganglions lymphatiques** (cou, aisselles, aine) | lieux de rencontre entre globules blancs et microbes |
| **Rate** | filtre le sang, contient de nombreux globules blancs |
| **Amygdales**, végétations, appendice | défense à l'entrée des voies respiratoires et digestives |

Ces organes sont reliés par le **sang** et la **lymphe**, qui circule dans les vaisseaux lymphatiques.

*Observations :* un ganglion **gonfle** lors d'une infection voisine (angine, plaie infectée) : les globules blancs s'y multiplient. Chez un animal privé de thymus à la naissance, les défenses sont très affaiblies.

## 2. Les globules blancs (leucocytes)

| Globules blancs | Rôle |
|---|---|
| **Polynucléaires** | phagocytose ; arrivent les premiers dans l'inflammation |
| **Monocytes**, qui deviennent **macrophages** dans les tissus | phagocytose de gros débris et de microbes |
| **Lymphocytes B** | produisent les **anticorps** |
| **Lymphocytes T** | détruisent les cellules infectées et aident les autres globules blancs |

Les polynucléaires et les macrophages assurent une défense **non spécifique** ; les lymphocytes, une défense **spécifique**.

## 3. Le nombre de globules blancs

Un adulte en bonne santé a environ **4 000 à 10 000 globules blancs par mm³** de sang.

Lors d'une **infection**, leur nombre **augmente** : la moelle osseuse en fabrique davantage pour combattre les microbes. Une **numération formule sanguine** (prise de sang) aide le médecin à reconnaître une infection.

À l'inverse, un nombre trop **faible** de globules blancs (par exemple de lymphocytes T dans l'infection par le VIH) **affaiblit** les défenses de l'organisme.

## À retenir

```json
[
  {"notion": "Organes", "essentiel": "Moelle osseuse, thymus, ganglions, rate, amygdales"},
  {"notion": "Moelle osseuse", "essentiel": "Fabrique tous les globules blancs"},
  {"notion": "Phagocytes", "essentiel": "Polynucléaires et macrophages : défense non spécifique"},
  {"notion": "Lymphocytes", "essentiel": "B : anticorps ; T : détruisent les cellules infectées ; défense spécifique"},
  {"notion": "Infection", "essentiel": "Le nombre de globules blancs augmente (normal : 4 000 à 10 000 par mm³)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque organe à son rôle.",
    "donnees": {
      "gauche": ["Moelle osseuse", "Thymus", "Ganglion lymphatique", "Rate"],
      "droite": ["Filtre le sang", "Fabrique les globules blancs", "Lieu de rencontre avec les microbes", "Maturation des lymphocytes T"]
    },
    "reponse": {"Moelle osseuse": "Fabrique les globules blancs", "Thymus": "Maturation des lymphocytes T", "Ganglion lymphatique": "Lieu de rencontre avec les microbes", "Rate": "Filtre le sang"},
    "corrige": "Moelle osseuse : fabrique les globules blancs. Thymus : maturation des lymphocytes T. Ganglion : rencontre avec les microbes. Rate : filtre le sang.",
    "indice": "Relis le tableau des organes."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces globules blancs selon le type de défense : polynucléaire, lymphocyte B, macrophage, lymphocyte T.",
    "donnees": {"categories": {"non_specifique": "Défense non spécifique", "specifique": "Défense spécifique"}},
    "reponse": {"non_specifique": ["polynucléaire", "macrophage"], "specifique": ["lymphocyte B", "lymphocyte T"]},
    "corrige": "Non spécifique (phagocytose) : polynucléaire, macrophage. Spécifique : lymphocytes B et T.",
    "indice": "Les phagocytes agissent contre n’importe quel microbe."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Une prise de sang donne 18 000 globules blancs par mm³. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Ce résultat est :", "choix": ["normal", "plus élevé que la normale", "plus faible que la normale"]},
      {"q": "Il peut indiquer :", "choix": ["une infection", "une bonne santé", "un manque de sommeil"]}
    ]},
    "reponse": [1, 0],
    "corrige": "1. La normale est de 4 000 à 10 000 par mm³ : 18 000 est trop élevé. 2. L’organisme fabrique plus de globules blancs pour lutter contre une infection.",
    "indice": "Compare avec la valeur normale donnée dans la leçon."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élève a 7 000 globules blancs par mm³ ; 30 % sont des lymphocytes. Combien a-t-il de lymphocytes par mm³ ?",
    "donnees": null,
    "reponse": {"lymphocytes_par_mm3": 2100},
    "corrige": "7 000 × 30 / 100 = 2 100 lymphocytes par mm³.",
    "indice": "Calcule 30 % de 7 000."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Khady a une plaie infectée à la main. Le médecin sent un ganglion gonflé sous son aisselle. Explique ce qui se passe dans ce ganglion.",
    "donnees": null,
    "reponse": null,
    "corrige": "Les microbes de la plaie ou leurs débris sont transportés par la lymphe jusqu’au ganglion le plus proche, sous l’aisselle. Là, ils rencontrent les globules blancs, notamment les lymphocytes, qui se multiplient pour les combattre. Cette multiplication fait gonfler le ganglion.",
    "indice": "Le ganglion est un lieu de rencontre entre microbes et globules blancs."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 8, objectifs : organes du système immunitaire par observations cliniques et expériences, nombre de leucocytes, rôle des leucocytes) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Distinction organes centraux et périphériques attendue en 3ème ?",
  "Valeur normale des leucocytes retenue en classe (4 000 à 10 000 par mm³) ?"
]
```
