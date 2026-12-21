# La subordonnée relative (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 13 « La subordonnée relative » (`chapitre_id` 892)
- Statut prévu : `a_verifier`

## Titre

La subordonnée relative

## Objectifs

- Reconnaître une proposition subordonnée relative et la délimiter
- Savoir que la relative complète un nom, son antécédent
- Remplacer une relative par un adjectif ou un complément du nom
- Ne pas confondre la relative avec une autre subordonnée introduite par « que »

## Introduction

« Un homme sage n’agit pas ainsi. » « Un homme **qui est sage** n’agit pas ainsi. » Les deux phrases ont le même sens. Dans la seconde, l’adjectif « sage » est remplacé par une proposition introduite par le pronom relatif « qui » : c’est une **subordonnée relative**.

## Corps

## 1. Qu’est-ce qu’une subordonnée relative ?

La **subordonnée relative** :
- est introduite par un **pronom relatif** (qui, que, dont, où, lequel…) ;
- complète un **nom** ou un pronom placé avant elle : son **antécédent** ;
- fait partie du **groupe nominal**, comme un adjectif ou un complément du nom.

*L’arbre **sur lequel le berger est monté** est un tamarinier.* → la relative complète « l’arbre ».

## 2. Délimiter la relative

La relative commence au **pronom relatif** et s’arrête avant le **verbe de la principale** (ou à la fin de la phrase).

*[Le jeune homme] [**que j’ai envoyé**] [est un ami de mon fils].*
- principale : *Le jeune homme est un ami de mon fils.*
- relative : *que j’ai envoyé*, qui complète « le jeune homme ».

Si on la supprime, la phrase reste correcte : *Le jeune homme est un ami de mon fils.*

## 3. Remplacer la relative

On peut souvent remplacer la relative par :
- un **adjectif** : *un homme qui est sage* → *un homme **sage*** ;
- un **complément du nom** : *une femme qui a de la vertu* → *une femme **de vertu*** ;
- un **participe** : *un élève qui travaille* → *un élève **travailleur***.

## 4. La fonction de la relative

La relative est en général **complément de l’antécédent**.

**Cas particulier** : dans certains proverbes, la relative n’a pas d’antécédent et elle est **sujet** du verbe :
*Qui vole un œuf vole un bœuf.* → « Qui vole un œuf » est sujet de « vole ».

## 5. Relative ou complétive ?

« Que » n’introduit pas toujours une relative. Il faut chercher un **antécédent** :

| Relative | Complétive |
| --- | --- |
| « que » remplace un nom placé avant lui | « que » ne remplace rien ; il suit un verbe (penser, dire, savoir, croire…) |
| *Le jeune homme **que** j’ai envoyé est là.* (que = le jeune homme) | *Je pense **que** tu as raison.* (pas d’antécédent) |

## À retenir

```json
[
  {"notion": "Subordonnée relative", "essentiel": "Introduite par un pronom relatif ; complète un nom, son antécédent"},
  {"notion": "Délimiter", "essentiel": "Du pronom relatif jusqu’avant le verbe de la principale"},
  {"notion": "Remplacer", "essentiel": "Par un adjectif (un homme sage) ou un complément du nom (une femme de vertu)"},
  {"notion": "Fonction", "essentiel": "Complément de l’antécédent ; parfois sujet (Qui vole un œuf…)"},
  {"notion": "Relative ou complétive", "essentiel": "Relative : que a un antécédent ; complétive : que suit un verbe, sans antécédent"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la subordonnée relative ?",
    "donnees": {"questions": [
      {"q": "Le car qui part à huit heures va à Kaolack.", "choix": ["Le car va à Kaolack", "qui part à huit heures", "à huit heures"]},
      {"q": "Les beignets que vend Ndèye sont délicieux.", "choix": ["que vend Ndèye", "Les beignets", "sont délicieux"]},
      {"q": "J’aime la plage où nous allons le dimanche.", "choix": ["J’aime la plage", "le dimanche", "où nous allons le dimanche"]}
    ]},
    "reponse": [1, 0, 2],
    "corrige": "1. « qui part à huit heures » complète « le car ». 2. « que vend Ndèye » complète « les beignets ». 3. « où nous allons le dimanche » complète « la plage ».",
    "indice": "La relative commence par le pronom relatif."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Remplace chaque relative par un adjectif, dans l’ordre : un enfant qui obéit — une eau qu’on peut boire — un élève qui a du courage — un chemin qui est étroit.",
    "donnees": null,
    "reponse": ["un enfant obéissant", "une eau potable", "un élève courageux", "un chemin étroit"],
    "corrige": "un enfant obéissant ; une eau potable ; un élève courageux ; un chemin étroit. L’adjectif a le même rôle que la relative : il complète le nom.",
    "indice": "Cherche l’adjectif qui dit la même chose."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases selon la subordonnée introduite par « que » : Le pagne que tu portes est beau. — Je crois que l’hivernage sera pluvieux. — La leçon que nous révisons est longue. — Il dit qu’il viendra demain.",
    "donnees": {"categories": {"relative": "Subordonnée relative", "completive": "Subordonnée complétive"}},
    "reponse": {"relative": ["Le pagne que tu portes est beau.", "La leçon que nous révisons est longue."], "completive": ["Je crois que l’hivernage sera pluvieux.", "Il dit qu’il viendra demain."]},
    "corrige": "Relatives : « que » remplace un antécédent (le pagne, la leçon). Complétives : « que » suit les verbes « crois » et « dit », sans antécédent.",
    "indice": "« Que » remplace-t-il un nom placé juste avant ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["La relative fait partie du groupe nominal.", "On ne peut jamais supprimer une relative.", "Dans « Qui dort dîne », la relative est sujet du verbe « dîne ».", "Une relative est toujours introduite par « que »."]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : elle complète un nom. 2. Faux : on peut en général la supprimer. 3. Vrai : « Qui dort » n’a pas d’antécédent et est sujet. 4. Faux : qui, que, dont, où, lequel…",
    "indice": "Pense au test de la suppression."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Écris un petit portrait de ton meilleur ami ou de ta meilleure amie en quatre phrases, avec au moins trois subordonnées relatives introduites par des pronoms différents (qui, que, dont, où).",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Mon meilleur ami est un garçon qui rit tout le temps. Il habite la maison que tu vois au bout de la rue. C’est un ami dont je suis fier. Nous jouons au football sur le terrain où nous nous sommes rencontrés. » Vérifie : chaque relative complète un nom, le bon pronom selon la fonction.",
    "indice": "Qui pour le sujet, que pour le COD, dont avec « de », où pour le lieu."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « La subordonnée relative ».
- Rédaction originale, aucun passage recopié ; la substitution par un adjectif ou un complément du nom, la relative sujet des proverbes et la distinction avec la complétive suivent la source.
- Erreur de la source non reprise : « pronoms relatif ». Le proverbe « Qui vole un bœuf volera un bœuf » cité dans la source est remplacé par « Qui vole un œuf vole un bœuf ». L’interrogative indirecte, présente dans la source, n’est pas reprise ici.

## Points à vérifier

```json
[
  "La distinction relative / complétive est-elle vue en 6ème ?",
  "Le cahier présente-t-il la relative sans antécédent (« Qui dort dîne ») ?"
]
```
