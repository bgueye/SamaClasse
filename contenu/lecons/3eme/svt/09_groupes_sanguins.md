# Les groupes sanguins (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 9 « Un autre exemple de spécificité immunologique : les groupes sanguins » (`chapitre_id` 348, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les groupes sanguins et la transfusion

## Objectifs

- Raconter la découverte des groupes sanguins
- Expliquer la compatibilité et l'incompatibilité sanguines
- Déterminer un groupe sanguin à partir d'un test d'agglutination
- Représenter les transfusions possibles

## Introduction

Autrefois, les transfusions de sang sauvaient parfois des blessés, mais en tuaient d'autres. Pourquoi ? En 1900, le médecin autrichien **Karl Landsteiner** découvre que tous les sangs ne sont pas identiques : il existe des **groupes sanguins**.

## Corps

## 1. La découverte

Landsteiner mélange les globules rouges (hématies) d'une personne avec le sérum d'une autre. Parfois, rien ne se passe ; parfois, les hématies s'**agglutinent** (elles se collent en amas). Dans le corps, ces amas bouchent les vaisseaux : c'est ce qui rendait certaines transfusions mortelles.

Il en déduit l'existence de quatre groupes : **A**, **B**, **AB** et **O** (système **ABO**).

## 2. Antigènes et anticorps du système ABO

- À la surface des hématies se trouvent ou non des **antigènes** (agglutinogènes) **A** et **B**.
- Dans le plasma se trouvent ou non des **anticorps** (agglutinines) **anti-A** et **anti-B**.

| Groupe | Antigènes sur les hématies | Anticorps dans le plasma |
|---|---|---|
| **A** | A | anti-B |
| **B** | B | anti-A |
| **AB** | A et B | aucun |
| **O** | aucun | anti-A et anti-B |

Une personne n'a **jamais** l'anticorps qui correspond à son propre antigène. L'**agglutination** se produit quand un antigène rencontre l'anticorps correspondant (A avec anti-A, B avec anti-B) : c'est encore une réaction **spécifique**.

## 3. Déterminer son groupe

On dépose une goutte de sang dans un sérum **anti-A** et une autre dans un sérum **anti-B** :

| Anti-A | Anti-B | Groupe |
|---|---|---|
| agglutination | rien | **A** |
| rien | agglutination | **B** |
| agglutination | agglutination | **AB** |
| rien | rien | **O** |

## 4. La transfusion sanguine

**Règle :** les hématies du **donneur** ne doivent pas porter d'antigène reconnu par les anticorps du plasma du **receveur**.

- Le groupe **O** (hématies sans antigène) peut donner à tous : c'est le **donneur universel**.
- Le groupe **AB** (plasma sans anticorps) peut recevoir de tous : c'est le **receveur universel**.
- Chacun peut donner à son propre groupe.

> O → A, B, AB, O ; A → A, AB ; B → B, AB ; AB → AB

*[Schéma fonctionnel : flèches des transfusions possibles entre les quatre groupes]*

En pratique, on transfuse de préférence du sang **du même groupe**, et on tient compte aussi du facteur **Rhésus** (Rh+ ou Rh−).

**Donner son sang** sauve des vies : au Sénégal, le Centre national de transfusion sanguine organise des collectes.

## À retenir

```json
[
  {"notion": "Découverte", "essentiel": "Karl Landsteiner, 1900 : quatre groupes A, B, AB, O"},
  {"notion": "Groupe A", "essentiel": "Antigène A, anticorps anti-B ; groupe B : antigène B, anti-A"},
  {"notion": "Groupes AB et O", "essentiel": "AB : antigènes A et B, aucun anticorps ; O : aucun antigène, anti-A et anti-B"},
  {"notion": "Agglutination", "essentiel": "Un antigène rencontre l’anticorps correspondant : les hématies s’agglutinent"},
  {"notion": "Transfusion", "essentiel": "O donneur universel ; AB receveur universel"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Une personne du groupe A a dans son plasma :", "choix": ["des anticorps anti-A", "des anticorps anti-B", "aucun anticorps"]},
      {"q": "Le donneur universel est du groupe :", "choix": ["AB", "O", "A"]},
      {"q": "Le receveur universel est du groupe :", "choix": ["AB", "O", "B"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. Anti-B (jamais l’anticorps de son propre antigène). 2. O : ses hématies n’ont pas d’antigène. 3. AB : son plasma n’a pas d’anticorps.",
    "indice": "Relis le tableau des antigènes et des anticorps."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque résultat de test à son groupe sanguin.",
    "donnees": {
      "gauche": ["Agglutination avec anti-A seulement", "Agglutination avec anti-B seulement", "Agglutination avec les deux", "Aucune agglutination"],
      "droite": ["Groupe O", "Groupe AB", "Groupe A", "Groupe B"]
    },
    "reponse": {"Agglutination avec anti-A seulement": "Groupe A", "Agglutination avec anti-B seulement": "Groupe B", "Agglutination avec les deux": "Groupe AB", "Aucune agglutination": "Groupe O"},
    "corrige": "Anti-A seul : A. Anti-B seul : B. Les deux : AB. Aucun : O.",
    "indice": "Le sérum anti-A agglutine les hématies qui portent l’antigène A."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une personne du groupe A peut recevoir du sang du groupe O.",
      "Une personne du groupe B peut donner son sang à une personne du groupe A.",
      "Une personne du groupe AB peut recevoir du sang du groupe B.",
      "Une personne du groupe O peut recevoir du sang du groupe A."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : les hématies O n’ont pas d’antigène. 2. Faux : le plasma A contient des anti-B qui agglutineraient les hématies B. 3. Vrai : le plasma AB n’a pas d’anticorps. 4. Faux : le plasma O contient des anti-A.",
    "indice": "Regarde si les anticorps du receveur reconnaissent les antigènes des hématies du donneur."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Moussa est du groupe B. Classe les groupes selon qu’il peut ou non en recevoir du sang : A, B, AB, O.",
    "donnees": {"categories": {"oui": "Il peut recevoir", "non": "Il ne peut pas recevoir"}},
    "reponse": {"oui": ["B", "O"], "non": ["A", "AB"]},
    "corrige": "Son plasma contient des anti-A. Il peut recevoir des hématies sans antigène A : groupes B et O. Il ne peut pas recevoir les groupes A et AB.",
    "indice": "Quels anticorps a une personne du groupe B ? Quels groupes ont l’antigène correspondant ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Après un accident, un blessé dont on ne connaît pas le groupe a besoin d’urgence d’une transfusion. Quel sang l’équipe peut-elle lui donner en attendant ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "On peut lui donner des hématies du groupe O (de préférence Rhésus négatif) : elles ne portent ni antigène A ni antigène B, donc les anticorps du blessé, quel que soit son groupe, ne les agglutineront pas. Dès que possible, on détermine son groupe pour lui transfuser du sang de son propre groupe.",
    "indice": "Quel groupe est le donneur universel, et pourquoi ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 9, objectifs : découverte des groupes sanguins, compatibilité, tests d’agglutination, schéma fonctionnel des transfusions) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le facteur Rhésus est-il au programme de 3ème, ou seulement mentionné ?",
  "Nom exact du Centre national de transfusion sanguine à citer ?"
]
```
