# Les rapports sémantiques et analogiques (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 14 « Les rapports sémantiques et analogiques » (`chapitre_id` 368, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Synonymes, antonymes, homonymes, paronymes et polysémie

## Objectifs

- Reconnaître les synonymes et les antonymes
- Distinguer homonymes et paronymes
- Comprendre la polysémie et le sens propre ou figuré d’un mot
- Utiliser ces rapports pour enrichir son expression

## Introduction

Les mots ne vivent pas isolés : ils entretiennent entre eux des **rapports de sens** (rapports **sémantiques**) ou de **forme** (rapports **analogiques**). Les connaître aide à éviter les répétitions, à comprendre un texte et à ne pas confondre des mots qui se ressemblent.

## Corps

## 1. Les synonymes

Des **synonymes** sont des mots de même nature qui ont un **sens proche** : *peur, crainte, frayeur, terreur* ; *maison, demeure, habitation*.

Ils ne sont presque jamais parfaitement équivalents. Ils diffèrent par :

- l’**intensité** : *peur* < *frayeur* < *terreur* ;
- le **niveau de langue** : *voiture* (courant), *bagnole* (familier), *automobile* (soutenu) ;
- le **contexte** : on dit *un ancien élève*, pas *un vieil élève*.

## 2. Les antonymes

Des **antonymes** sont des mots de **sens contraire** : *chaud / froid*, *monter / descendre*, *l’ordre / le désordre*.

On les forme souvent avec un **préfixe** : *possible / impossible*, *honnête / malhonnête*, *faire / défaire*, *légal / illégal*, *responsable / irresponsable*.

Un mot polysémique peut avoir plusieurs antonymes : *un temps sec / humide*, *un pain sec / frais*, *un ton sec / aimable*.

## 3. Les homonymes

Des **homonymes** se prononcent ou s’écrivent de la même façon, mais ont des **sens différents**.

- **Homophones** (même prononciation) : *ver, vert, verre, vers, vair* ; *mer, mère, maire* ; *sain, saint, sein, seing*.
- **Homographes** (même orthographe) : *le livre* (ouvrage) / *la livre* (monnaie, poids) ; *les fils* (enfants) / *les fils* (de fer).

## 4. Les paronymes

Des **paronymes** sont des mots de forme **proche** mais de **sens différent**, souvent confondus :

- *conjecture* (supposition) / *conjoncture* (situation) ;
- *éminent* (remarquable) / *imminent* (sur le point d’arriver) ;
- *collusion* (entente secrète) / *collision* (choc) ;
- *effraction* (fait de forcer une porte) / *infraction* (faute contre la loi) ;
- *recouvrer* (retrouver) / *recouvrir* (couvrir à nouveau).

## 5. La polysémie : sens propre et sens figuré

Un mot **polysémique** a **plusieurs sens** : *la tête* (partie du corps, chef, début d’une liste…). Le contexte permet de choisir le bon sens.

- **Sens propre** : le sens premier, concret. — *Le feu brûle dans le foyer.*
- **Sens figuré** : un sens imagé, dérivé. — *Le feu de la colère brûle dans ses yeux.*

## 6. Rapports analogiques : générique et spécifique

Un **terme générique** (hyperonyme) désigne une catégorie ; les **termes spécifiques** (hyponymes) en désignent les éléments : *fruit* → *mangue, papaye, orange* ; *instrument de musique* → *kora, tam-tam, xalam*.

## À retenir

```json
[
  {"notion": "Synonymes", "essentiel": "Sens proche ; diffèrent par l’intensité, le niveau de langue ou le contexte"},
  {"notion": "Antonymes", "essentiel": "Sens contraire ; souvent formés avec un préfixe (in-, dé-, mal-, il-, ir-)"},
  {"notion": "Homonymes", "essentiel": "Même prononciation (homophones) ou même orthographe (homographes), sens différents"},
  {"notion": "Paronymes", "essentiel": "Forme proche, sens différent : éminent / imminent, collision / collusion"},
  {"notion": "Polysémie", "essentiel": "Un mot a plusieurs sens : sens propre (concret) et sens figuré (imagé)"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque paire de mots au rapport qui les unit.",
    "donnees": {
      "gauche": ["content / joyeux", "lent / rapide", "chair / chère", "éruption / irruption"],
      "droite": ["Paronymes", "Antonymes", "Synonymes", "Homophones"]
    },
    "reponse": {"content / joyeux": "Synonymes", "lent / rapide": "Antonymes", "chair / chère": "Homophones", "éruption / irruption": "Paronymes"},
    "corrige": "Content / joyeux : synonymes. Lent / rapide : antonymes. Chair / chère : homophones. Éruption (d’un volcan) / irruption (entrée brutale) : paronymes.",
    "indice": "Sens proche, sens contraire, même son ou forme voisine ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le mot qui convient.",
    "donnees": {"questions": [
      {"q": "Le départ du car est … : montez vite !", "choix": ["éminent", "imminent"]},
      {"q": "Les voleurs sont entrés par … dans la boutique.", "choix": ["infraction", "effraction"]},
      {"q": "Après sa maladie, il a … la santé.", "choix": ["recouvré", "recouvert"]},
      {"q": "La … entre les deux voitures a fait trois blessés.", "choix": ["collusion", "collision"]}
    ]},
    "reponse": [1, 1, 0, 1],
    "corrige": "1. Imminent (sur le point d’arriver). 2. Effraction (en forçant une porte). 3. Recouvré (retrouvé). 4. Collision (choc).",
    "indice": "Relis la liste des paronymes."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range ces synonymes de la plus faible à la plus forte intensité : terreur, inquiétude, peur, frayeur.",
    "donnees": null,
    "reponse": ["inquiétude", "peur", "frayeur", "terreur"],
    "corrige": "Inquiétude → peur → frayeur → terreur.",
    "indice": "La terreur est une peur extrême."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Le mot en tête de la phrase est-il employé au sens propre ou au sens figuré ?",
    "donnees": {"questions": [
      {"q": "Racine : les racines du manguier s’enfoncent dans le sol.", "choix": ["sens propre", "sens figuré"]},
      {"q": "Racine : il faut connaître ses racines culturelles.", "choix": ["sens propre", "sens figuré"]},
      {"q": "Glacer : son regard m’a glacé.", "choix": ["sens propre", "sens figuré"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Sens propre : partie de la plante. 2. Sens figuré : origines. 3. Sens figuré : effrayer, intimider.",
    "indice": "Le sens propre est concret ; le sens figuré est une image."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Donne un antonyme de « sec » dans chacune de ces expressions : un climat sec, un pain sec, une réponse sèche. Qu’en conclus-tu sur le mot « sec » ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Un climat humide, un pain frais (ou moelleux), une réponse aimable (ou douce). Le mot « sec » est polysémique : il a plusieurs sens selon le contexte, et chaque sens a son propre antonyme.",
    "indice": "Change de contraire selon ce que « sec » qualifie."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les rapports sémantiques : synonymie et antonymie ») ; exercices de vocabulaire du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Que recouvre exactement « rapports analogiques » dans le cours (paronymes, mots de même famille, hyperonymes) ?",
  "Les termes hyperonyme et hyponyme sont-ils employés en 3ème ?"
]
```
