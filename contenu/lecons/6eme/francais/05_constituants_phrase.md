# Les constituants de la phrase verbale (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 5 « Les constituants de la phrase verbale » (`chapitre_id` 884)
- Statut prévu : `a_verifier`

## Titre

Les constituants de la phrase verbale

## Objectifs

- Reconnaître une phrase verbale
- Identifier le groupe sujet et le groupe verbal
- Distinguer les groupes obligatoires et les groupes facultatifs
- Utiliser la suppression et le déplacement pour analyser une phrase

## Introduction

« Chaque matin, Fatou balaie la cour. » Si l’on enlève « chaque matin », la phrase reste correcte. Si l’on enlève « Fatou » ou « balaie la cour », elle ne veut plus rien dire. Une phrase est construite avec des **groupes de mots**, certains **obligatoires**, d’autres **facultatifs**.

## Corps

## 1. La phrase verbale

La **phrase verbale** est construite autour d’un **verbe**, le plus souvent conjugué : *Nous remercions le bon Dieu.* Parfois, le verbe est à l’infinitif : *Apprendre est un devoir.*

Une phrase sans verbe est une **phrase nominale** : *Défense de fumer. Quelle chaleur !*

## 2. Le groupe sujet

Le **sujet** indique qui fait l’action ou de qui l’on parle. On le trouve en posant la question **« Qui est-ce qui ? »** ou **« Qu’est-ce qui ? »** devant le verbe.

Il peut être :
- un **nom** : *Amadou réussit toujours ses devoirs.*
- un **groupe nominal** : *L’élève studieux réussit toujours ses devoirs.*
- un **pronom** : *Il réussit toujours ses devoirs.*

Le sujet commande l’**accord du verbe**. Les phrases à l’impératif n’ont pas de sujet exprimé : *Sache raison garder.*

## 3. Le groupe verbal

Le **groupe verbal** contient le **verbe** et les **compléments** qu’on ne peut ni supprimer ni déplacer sans changer le sens ou rendre la phrase incorrecte :

- le **complément d’objet** : *Nous mangerons **un plat traditionnel**.*
- l’**attribut du sujet** : *Cette relation est **sérieuse**.*
- certains **compléments circonstanciels** obligatoires : *Il va **à la fête du quartier**.*

## 4. Les groupes facultatifs

Ce sont le plus souvent des **compléments circonstanciels** (de lieu, de temps, de manière…). On peut les **supprimer** et les **déplacer** :

- *Il se faufila **à la vue des agents de sécurité**.*
- ***À la vue des agents de sécurité**, il se faufila.*
- *Il se faufila.* (la phrase reste correcte)

## 5. Deux tests utiles

| Test | Ce qu’il montre |
| --- | --- |
| **Suppression** : j’enlève le groupe | Si la phrase reste correcte, le groupe est facultatif. |
| **Déplacement** : je change le groupe de place | Si c’est possible, le groupe est souvent un complément circonstanciel. |

*Chaque matin, Fatou balaie la cour.* → « chaque matin » est facultatif ; « Fatou » (sujet) et « balaie la cour » (groupe verbal) sont obligatoires.

## À retenir

```json
[
  {"notion": "Phrase verbale", "essentiel": "Construite autour d’un verbe ; sans verbe, c’est une phrase nominale"},
  {"notion": "Groupe sujet", "essentiel": "Qui est-ce qui ? Nom, groupe nominal ou pronom ; il commande l’accord du verbe"},
  {"notion": "Groupe verbal", "essentiel": "Le verbe et ses compléments obligatoires : COD, attribut du sujet…"},
  {"notion": "Groupes facultatifs", "essentiel": "Souvent des compléments circonstanciels : on peut les supprimer et les déplacer"},
  {"notion": "Tests", "essentiel": "Suppression et déplacement pour reconnaître les groupes"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quel est le sujet du verbe souligné (en majuscules) ?",
    "donnees": {"questions": [
      {"q": "Les pêcheurs de Kayar RENTRENT au port.", "choix": ["Les pêcheurs de Kayar", "Kayar", "au port"]},
      {"q": "Dans la cour, JOUENT les petits enfants.", "choix": ["Dans la cour", "les petits enfants", "la cour"]},
      {"q": "Elle PRÉPARE le thiéboudienne.", "choix": ["le thiéboudienne", "Elle", "prépare"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Les pêcheurs de Kayar : qui est-ce qui rentre ? 2. les petits enfants : le sujet est placé après le verbe (qui est-ce qui joue ?). 3. Elle : pronom sujet.",
    "indice": "Pose la question « Qui est-ce qui ? » devant le verbe."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Une phrase verbale est construite autour d’un verbe.", "Le sujet peut être un pronom.", "Un complément circonstanciel ne peut jamais être déplacé.", "« Défense de fumer. » est une phrase nominale.", "Le COD fait partie du groupe verbal."]},
    "reponse": [true, true, false, true, true],
    "corrige": "1. Vrai. 2. Vrai : il, elle, nous… 3. Faux : on peut le plus souvent le déplacer. 4. Vrai : il n’y a pas de verbe conjugué. 5. Vrai.",
    "indice": "Rappelle-toi le test du déplacement."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Dans la phrase « Hier soir, mon oncle a réparé la pirogue sur la plage. », classe les groupes : Hier soir, mon oncle, a réparé la pirogue, sur la plage.",
    "donnees": {"categories": {"obligatoire": "Groupe obligatoire", "facultatif": "Groupe facultatif"}},
    "reponse": {"obligatoire": ["mon oncle", "a réparé la pirogue"], "facultatif": ["Hier soir", "sur la plage"]},
    "corrige": "Obligatoires : « mon oncle » (sujet) et « a réparé la pirogue » (groupe verbal avec le COD). Facultatifs : « Hier soir » (temps) et « sur la plage » (lieu) : on peut les supprimer ou les déplacer.",
    "indice": "Supprime chaque groupe : la phrase reste-t-elle correcte ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Récris la phrase « Mariama lit un conte. » en ajoutant d’abord un complément de temps au début, puis un complément de lieu à la fin. Écris les deux étapes, dans l’ordre.",
    "donnees": null,
    "reponse": ["Le soir, Mariama lit un conte.", "Le soir, Mariama lit un conte dans sa chambre."],
    "corrige": "Exemple : « Le soir, Mariama lit un conte. » puis « Le soir, Mariama lit un conte dans sa chambre. » Toute réponse avec un complément de temps et un complément de lieu est juste ; le complément placé en tête est suivi d’une virgule.",
    "indice": "Quand ? puis Où ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Chaque samedi, les élèves nettoient leur école avec courage. », réduis la phrase au minimum en supprimant tous les groupes facultatifs. Explique ta démarche et nomme les groupes que tu as gardés.",
    "donnees": null,
    "reponse": null,
    "corrige": "Phrase minimale : « Les élèves nettoient leur école. » On a supprimé « Chaque samedi » (complément circonstanciel de temps) et « avec courage » (complément circonstanciel de manière), car la phrase reste correcte sans eux. On garde le groupe sujet « les élèves » et le groupe verbal « nettoient leur école » (verbe + COD), qui sont obligatoires.",
    "indice": "Enlève les réponses aux questions quand ? et comment ?"
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Les constituants de la phrase verbale ».
- Rédaction originale, aucun passage recopié ; la distinction groupe sujet, groupe verbal, groupes facultatifs suit la source.
- Ajouts sans source : la phrase nominale, la question « Qui est-ce qui ? », le tableau des tests de suppression et de déplacement. L’exemple de la source sur la « fête patronale de notre église » est remplacé par « la fête du quartier ».

## Points à vérifier

```json
[
  "Le cahier emploie-t-il les termes « groupes obligatoires » et « groupes facultatifs », ou « constituants essentiels » et « constituants accessoires » ?",
  "La phrase nominale est-elle présentée dans ce chapitre ?"
]
```
