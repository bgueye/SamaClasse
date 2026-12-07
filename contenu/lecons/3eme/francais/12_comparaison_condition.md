# Les moyens d’exprimer la comparaison et la condition (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 12 « Les moyens d’exprimer la comparaison et la condition » (`chapitre_id` 366, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Exprimer la comparaison et la condition

## Objectifs

- Connaître les moyens d’exprimer la comparaison
- Reconnaître la comparaison et la métaphore
- Connaître les moyens d’exprimer la condition et l’hypothèse
- Respecter la concordance des temps après « si »

## Introduction

« Il court **comme une gazelle** » : on **compare**. « **Si tu travailles**, tu réussiras » : on pose une **condition**. La comparaison rapproche deux réalités ; la condition indique ce dont dépend la réalisation d’un fait.

## Corps

## 1. La comparaison

- **Adjectifs et adverbes au comparatif** : plus… que, moins… que, aussi… que, autant que. — *Le fleuve Sénégal est plus long que la Gambie.*
- **Conjonctions** : comme, ainsi que, de même que, comme si (+ imparfait ou plus-que-parfait). — *Il parle comme s’il savait tout.*
- **Verbes et prépositions** : ressembler à, sembler, paraître, tel, pareil à, semblable à. — *Ses yeux brillent tels des diamants.*
- **Subordonnée comparative** : plus… que, autant que, d’autant plus que. — *Il est plus fort que je ne le pensais.*

En poésie, la **comparaison** rapproche deux éléments à l’aide d’un **outil de comparaison** (comme, tel, pareil à) : *La lune est ronde comme une calebasse.* La **métaphore** fait le même rapprochement **sans outil** : *La lune, calebasse d’argent, éclaire la nuit.*

## 2. La condition et l’hypothèse

- **Préposition + nom ou infinitif** : en cas de, avec, sans, à condition de, à moins de. — *En cas de pluie, la fête aura lieu à l’intérieur.*
- **Gérondif** : *En travaillant davantage, tu réussirais.*
- **Subordonnée au subjonctif** : à condition que, pourvu que, à moins que, pour peu que. — *Je viendrai à condition que tu m’attendes.*
- **Subordonnée au conditionnel** : au cas où, dans le cas où. — *Au cas où il pleuvrait, prends ton parapluie.*
- **Subordonnée introduite par si** (voir ci-dessous).

## 3. La concordance après « si »

| Valeur | Subordonnée (si…) | Principale | Exemple |
|---|---|---|---|
| **Possible** (réalisable) | présent | présent, futur, impératif | *Si tu travailles, tu réussiras.* |
| **Potentiel ou irréel du présent** | imparfait | conditionnel présent | *Si j’étais riche, j’aiderais les pauvres.* |
| **Irréel du passé** | plus-que-parfait | conditionnel passé | *Si tu étais venu, tu l’aurais vu.* |

> **Règle d’or :** **jamais de conditionnel après « si »** quand il exprime une condition. On ne dit pas « si j’aurais », mais **« si j’avais »**.

## À retenir

```json
[
  {"notion": "Comparaison", "essentiel": "Plus… que, aussi… que, comme, ainsi que, tel, ressembler à"},
  {"notion": "Comparaison et métaphore", "essentiel": "La comparaison a un outil (comme, tel) ; la métaphore n’en a pas"},
  {"notion": "Condition", "essentiel": "Si, en cas de, à condition que, pourvu que, à moins que (+ subjonctif), au cas où (+ conditionnel)"},
  {"notion": "Concordance après si", "essentiel": "Si + présent → futur ; si + imparfait → conditionnel présent ; si + plus-que-parfait → conditionnel passé"},
  {"notion": "Règle d’or", "essentiel": "Jamais de conditionnel après « si » : si j’avais, et non si j’aurais"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces mots : comme, à condition que, ainsi que, au cas où, pareil à, à moins que.",
    "donnees": {"categories": {"comparaison": "Comparaison", "condition": "Condition"}},
    "reponse": {"comparaison": ["comme", "ainsi que", "pareil à"], "condition": ["à condition que", "au cas où", "à moins que"]},
    "corrige": "Comparaison : comme, ainsi que, pareil à. Condition : à condition que, au cas où, à moins que.",
    "indice": "La condition indique ce dont dépend un fait."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Si j’ … des ailes, je volerais jusqu’à Saint-Louis.", "choix": ["aurais", "avais", "ai"]},
      {"q": "Si tu avais écouté, tu … la réponse.", "choix": ["saurais eu", "aurais su", "avais su"]},
      {"q": "S’il fait beau demain, nous … à la plage.", "choix": ["irons", "irions", "serions allés"]},
      {"q": "Je te prête mon vélo, à condition que tu me le … ce soir.", "choix": ["rends", "rendes", "rendras"]}
    ]},
    "reponse": [1, 1, 0, 1],
    "corrige": "1. « avais » : si + imparfait (jamais de conditionnel après si). 2. « aurais su » : si + plus-que-parfait → conditionnel passé. 3. « irons » : si + présent → futur. 4. « rendes » : à condition que + subjonctif.",
    "indice": "Relis le tableau de concordance."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Comparaison ou métaphore ?",
    "donnees": {"questions": [
      {"q": "Le baobab, tel un géant, veille sur le village.", "choix": ["comparaison", "métaphore"]},
      {"q": "Le soleil est une boule de feu.", "choix": ["comparaison", "métaphore"]},
      {"q": "Sa voix est douce comme le miel.", "choix": ["comparaison", "métaphore"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Comparaison (outil « tel »). 2. Métaphore (pas d’outil). 3. Comparaison (outil « comme »).",
    "indice": "Cherche un outil de comparaison : comme, tel, pareil à."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "« Si j’aurais su, je serais venu » est correct.",
      "« Au cas où » est suivi du conditionnel.",
      "« Si j’étais ministre, je construirais des écoles » exprime un irréel ou un potentiel du présent.",
      "« Pourvu que » est suivi de l’indicatif."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : « Si j’avais su, je serais venu ». 2. Vrai : au cas où il pleuvrait. 3. Vrai. 4. Faux : pourvu que + subjonctif.",
    "indice": "Rappelle-toi la règle d’or."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Complète de trois façons la phrase « Si j’étais le maire de ma ville, … » puis écris la même idée à l’irréel du passé. Explique le changement de temps.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemples : « Si j’étais le maire de ma ville, je ferais planter des arbres, je construirais une bibliothèque et je ferais ramasser les ordures chaque jour. » Irréel du passé : « Si j’avais été le maire de ma ville, j’aurais fait planter des arbres. » On passe de l’imparfait + conditionnel présent (hypothèse sur le présent) au plus-que-parfait + conditionnel passé (hypothèse sur le passé, qui ne s’est pas réalisée).",
    "indice": "Si + imparfait → conditionnel présent ; si + plus-que-parfait → conditionnel passé."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les moyens d’exprimer la comparaison » et « la condition ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La métaphore est-elle vue dans ce chapitre ou en étude de texte ?",
  "Les termes « potentiel » et « irréel » sont-ils employés en 3ème ?"
]
```
