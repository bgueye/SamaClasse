# Les constituants de la phrase verbale simple (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 2 « Les constituants de la phrase verbale simple » (`chapitre_id` 654)
- Statut prévu : `a_verifier`

## Titre

Les constituants de la phrase verbale simple

## Objectifs

- Reconnaître une phrase verbale simple
- Identifier le groupe sujet et le groupe verbal
- Distinguer les groupes obligatoires des groupes facultatifs
- Réduire une phrase à sa phrase minimale

## Introduction

« Chaque matin, Moussa conduit le troupeau au pâturage. » Peut-on enlever « chaque matin » ? Oui, la phrase garde un sens. Peut-on enlever « le troupeau » ? Non : « Moussa conduit au pâturage » est incomplet. Une phrase n’est pas un simple alignement de mots : elle est faite de **groupes**, dont certains sont indispensables et d’autres non.

## Corps

## 1. La phrase verbale simple

Une **phrase** est une suite de mots qui a un sens complet. À l’écrit, elle commence par une **majuscule** et se termine par un **point** (. ? ! …). À l’oral, elle est marquée par l’intonation.

- Une phrase **verbale** est organisée autour d’un **verbe conjugué** : *Le car part.*
- Une phrase **non verbale** n’a pas de verbe conjugué : *Quelle chaleur !*
- Une phrase **simple** ne contient **qu’un seul verbe conjugué**, donc une seule proposition.

## 2. Les constituants obligatoires

**Le groupe sujet (GS)** indique de qui ou de quoi on parle. On le trouve en posant la question « qui est-ce qui ? » ou « qu’est-ce qui ? » devant le verbe. Ce peut être :

- un nom : *Fatou chante.*
- un groupe nominal : *La petite sœur de Fatou chante.*
- un pronom : *Elle chante.*
- un infinitif : *Lire est un plaisir.*

**Le groupe verbal (GV)** dit ce qu’on affirme du sujet. Il comprend le **verbe** et les compléments qu’on ne peut **ni déplacer ni supprimer** sans changer ou détruire le sens :

- le complément d’objet : *Nous mangerons **un thiéboudienne**.* (COD)
- l’attribut du sujet : *Cette mangue est **mûre**.*
- certains compléments de lieu : *Toute la famille va **à Touba**.*

**Phrases sans sujet** : à l’impératif et dans certaines phrases à l’infinitif, il n’y a pas de groupe sujet exprimé. *Ferme la porte. Que faire ?*

## 3. Les constituants facultatifs

Les **groupes facultatifs** peuvent être **supprimés** et le plus souvent **déplacés**. Ce sont généralement des **compléments circonstanciels** (temps, lieu, manière, cause…).

*Nous irons à la plage **demain**. → **Demain**, nous irons à la plage. → Nous irons à la plage.*

Deux tests permettent de les reconnaître :

1. **Le déplacement** : si le groupe peut changer de place, il est sans doute facultatif.
2. **La suppression** : si la phrase garde un sens complet sans lui, il est facultatif.

## 4. La phrase minimale

Quand on supprime tous les groupes facultatifs, on obtient la **phrase minimale** : groupe sujet + groupe verbal réduit à l’essentiel.

*Hier soir, sous l’arbre à palabres, le vieux conteur racontait une histoire aux enfants.* → Phrase minimale : *Le conteur racontait une histoire.*

Remarque : on supprime aussi les **expansions du nom** (adjectifs, compléments du nom), qui ne sont pas indispensables : « vieux » disparaît.

## À retenir

```json
[
  {"notion": "Phrase verbale simple", "essentiel": "Organisée autour d’un seul verbe conjugué"},
  {"notion": "Groupe sujet", "essentiel": "Répond à « qui est-ce qui ? » ; nom, groupe nominal, pronom ou infinitif"},
  {"notion": "Groupe verbal", "essentiel": "Verbe + compléments non supprimables : COD, COI, attribut, certains compléments de lieu"},
  {"notion": "Groupes facultatifs", "essentiel": "Supprimables et souvent déplaçables : surtout les compléments circonstanciels"},
  {"notion": "Phrase minimale", "essentiel": "Ce qui reste quand on a supprimé tous les éléments facultatifs"}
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
      {"q": "Une phrase simple contient :", "choix": ["un seul verbe conjugué", "deux verbes conjugués", "aucun verbe"]},
      {"q": "Dans « Les pirogues rentrent au port », le groupe sujet est :", "choix": ["rentrent", "Les pirogues", "au port"]},
      {"q": "Un groupe facultatif peut être :", "choix": ["supprimé et souvent déplacé", "jamais déplacé", "seulement un COD"]},
      {"q": "« Range ta chambre ! » n’a pas de groupe sujet car le verbe est :", "choix": ["à l’infinitif", "à l’impératif", "au futur"]}
    ]},
    "reponse": [0, 1, 0, 1],
    "corrige": "1. Un seul verbe conjugué. 2. « Les pirogues » : qui est-ce qui rentre ? 3. On peut le supprimer et souvent le déplacer. 4. L’impératif n’a pas de sujet exprimé.",
    "indice": "Pose la question « qui est-ce qui ? » devant le verbe pour trouver le sujet."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Dans la phrase « Le soir, les paysans reviennent au village avec leurs outils », classe les groupes : « Le soir », « les paysans », « reviennent au village », « avec leurs outils ».",
    "donnees": {"categories": {"obligatoire": "Obligatoire", "facultatif": "Facultatif"}},
    "reponse": {"obligatoire": ["les paysans", "reviennent au village"], "facultatif": ["Le soir", "avec leurs outils"]},
    "corrige": "Obligatoires : « les paysans » (sujet) et « reviennent au village » (groupe verbal). Facultatifs : « Le soir » (temps) et « avec leurs outils » (accompagnement), qu’on peut supprimer.",
    "indice": "Essaie de supprimer chaque groupe : la phrase garde-t-elle un sens complet ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle est la phrase minimale de chaque phrase ?",
    "donnees": {"questions": [
      {"q": "Chaque année, à la Tabaski, ma grand-mère prépare un délicieux repas.", "choix": ["Ma grand-mère prépare un repas.", "Ma grand-mère prépare.", "À la Tabaski, ma grand-mère prépare un repas."]},
      {"q": "Le lion, roi de la forêt, est un animal dangereux.", "choix": ["Le lion est dangereux.", "Le lion est un animal.", "Le lion, roi de la forêt, est un animal."]}
    ]},
    "reponse": [0, 1],
    "corrige": "1. « Ma grand-mère prépare un repas » : on supprime les compléments de temps et l’adjectif « délicieux » ; le COD reste, car « ma grand-mère prépare » serait incomplet ici. 2. « Le lion est un animal » : l’apposition « roi de la forêt » et l’adjectif épithète « dangereux » sont supprimables ; « un animal » est l’attribut du sujet.",
    "indice": "Garde le sujet, le verbe et les compléments sans lesquels le verbe n’a plus de sens."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Lire est un plaisir », le sujet est un infinitif.",
      "Dans « Cette eau est fraîche », « fraîche » peut être supprimé.",
      "Dans « Nous partirons demain », « demain » est un groupe facultatif.",
      "« Quelle belle journée ! » est une phrase verbale."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : « lire » est sujet de « est ». 2. Faux : « fraîche » est attribut du sujet, il appartient au groupe verbal. 3. Vrai : on peut le supprimer ou le déplacer. 4. Faux : il n’y a pas de verbe conjugué, c’est une phrase non verbale.",
    "indice": "Un attribut du sujet fait partie du groupe verbal : sans lui, « Cette eau est » ne veut rien dire."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Réduis la phrase suivante en phrase minimale, puis indique la fonction de chaque groupe supprimé : « Ce jeune homme marchait lentement sur la route, la tête baissée. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Phrase minimale : « Cet homme marchait. » (on peut aussi garder « Ce jeune homme marchait »). Groupes supprimés : « jeune », adjectif épithète de « homme » ; « lentement », complément circonstanciel de manière ; « sur la route », complément circonstanciel de lieu ; « la tête baissée », complément circonstanciel de manière. Le verbe « marcher » n’a pas besoin de complément, il reste seul dans le groupe verbal.",
    "indice": "Supprime un à un les groupes, puis vérifie à chaque fois que la phrase garde un sens complet."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les constituants de la phrase verbale simple » ; fascicule ADEM-Dakar de français (collège), exercices 6 (fonctions), 7, 8 et 15 (expansions, réduction en phrase minimale ; phrase du jeune homme de l’exercice 5 adaptée).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "En classe, le complément de lieu de « aller » (va à Touba) est-il compté dans le groupe verbal, comme chez Nomad, ou comme complément circonstanciel facultatif ?",
  "Les termes « groupe sujet » et « groupe verbal » sont-ils ceux du cahier, ou « GNS » et « GV » ?"
]
```
