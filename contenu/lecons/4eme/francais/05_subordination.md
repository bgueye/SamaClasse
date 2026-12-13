# La subordination (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 5 « La subordination » (`chapitre_id` 44, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

La subordination

## Objectifs

- Reconnaître une proposition principale et une proposition subordonnée
- Identifier le mot qui introduit la subordonnée
- Distinguer les grandes sortes de subordonnées
- Reconnaître la subordonnée participiale et la subordonnée infinitive

## Introduction

Dans « Je sais **que tu travailles bien** », la partie en gras ne peut pas former une phrase à elle seule : elle **dépend** de « Je sais ». C’est une proposition **subordonnée**. La subordination est la troisième manière de relier des propositions, après la juxtaposition et la coordination.

## Corps

## 1. Principale et subordonnée

- La **proposition subordonnée** dépend d’une autre proposition ; seule, elle n’a pas de sens complet.
- La **proposition principale** est celle dont dépend la subordonnée.
- La subordonnée joue souvent le rôle d’un **complément** : elle peut être remplacée par un groupe nominal.

*Je pars **quand le soleil se lève**.* → *Je pars **au lever du soleil**.*

## 2. Les subordonnées introduites par un mot subordonnant

| Sorte | Mot qui l’introduit | Rôle | Exemple |
|---|---|---|---|
| Relative | pronom relatif : qui, que, quoi, dont, où, lequel… | complète un nom (l’antécédent) | *Le pagne **que tu portes** est beau.* |
| Complétive | conjonction « que » | COD ou sujet d’un verbe | *Je crois **qu’il viendra**.* |
| Interrogative indirecte | si, qui, quand, où, comment, pourquoi… | COD d’un verbe comme « demander », « savoir » | *Je me demande **s’il viendra**.* |
| Circonstancielle | conjonction de subordination : quand, parce que, pour que, bien que, si… | complément circonstanciel | *Il reste **parce qu’il pleut**.* |

Les conjonctions qui introduisent les circonstancielles expriment des rapports variés : le **temps** (quand, lorsque, dès que), la **cause** (parce que, puisque, comme), la **conséquence** (si bien que, de sorte que), le **but** (pour que, afin que), l’**opposition** (bien que, alors que), la **condition** (si, à condition que), la **comparaison** (comme, ainsi que). Chacune fait l’objet d’une leçon.

## 3. Les subordonnées sans mot subordonnant

**La subordonnée participiale** a pour verbe un **participe** (présent ou passé) et **son propre sujet**, différent de celui de la principale. Elle exprime une circonstance (temps, cause).

- ***La pluie ayant cessé**, les enfants sortirent jouer.* (sujet : la pluie)
- ***Le travail terminé**, les ouvriers rentrèrent.*

> Ne pas confondre : dans « *Fatigués par la marche, les élèves s’assirent* », le participe se rapporte au sujet de la principale ; ce n’est pas une participiale, mais un participe apposé.

**La subordonnée infinitive** a pour verbe un **infinitif** et **son propre sujet**. Elle suit un verbe de perception (voir, entendre, regarder, sentir) ou « laisser », « faire ».

- *J’entends **les oiseaux chanter**.* (ce sont les oiseaux qui chantent)
- *Nous regardons **les pirogues rentrer au port**.*

## 4. Repérer une subordonnée : la méthode

1. Compter les **verbes conjugués** : chacun est le noyau d’une proposition.
2. Chercher le **mot subordonnant** au début de chaque proposition.
3. Se demander de quelle proposition dépend la subordonnée, et quel est son rôle.

## À retenir

```json
[
  {"notion": "Subordonnée", "essentiel": "Proposition qui dépend d’une principale ; seule, elle n’a pas de sens complet"},
  {"notion": "Relative", "essentiel": "Introduite par un pronom relatif (qui, que, dont, où…), elle complète un nom"},
  {"notion": "Complétive", "essentiel": "Introduite par la conjonction « que », elle est souvent COD du verbe"},
  {"notion": "Circonstancielle", "essentiel": "Introduite par une conjonction (quand, parce que, pour que, bien que, si…), elle exprime une circonstance"},
  {"notion": "Participiale et infinitive", "essentiel": "Sans mot subordonnant ; verbe au participe ou à l’infinitif, avec leur propre sujet"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Quelle est la nature de la subordonnée entre guillemets ?",
    "donnees": {"questions": [
      {"q": "Le livre « dont je t’ai parlé » est épuisé.", "choix": ["relative", "complétive", "circonstancielle"]},
      {"q": "Mon père pense « que la récolte sera bonne ».", "choix": ["relative", "complétive", "circonstancielle"]},
      {"q": "Nous partirons « dès que le car arrivera ».", "choix": ["relative", "complétive", "circonstancielle"]},
      {"q": "Je ne sais pas « où il habite ».", "choix": ["relative", "interrogative indirecte", "circonstancielle"]}
    ]},
    "reponse": [0, 1, 2, 1],
    "corrige": "1. Relative (dont, antécédent « livre »). 2. Complétive (que, COD de « pense »). 3. Circonstancielle de temps (dès que). 4. Interrogative indirecte (où, COD de « sais », pas d’antécédent).",
    "indice": "Regarde le mot qui introduit la subordonnée, puis le mot qu’elle complète : un nom, un verbe ou toute la phrase."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « J’entends le coq chanter », « le coq chanter » est une subordonnée infinitive.",
      "Dans « Le soleil s’étant levé, nous partîmes », la subordonnée est participiale.",
      "Dans « Épuisé, le coureur s’arrêta », « Épuisé » forme une subordonnée participiale.",
      "Une subordonnée peut souvent être remplacée par un groupe nominal."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : le coq est le sujet de « chanter ». 2. Vrai : « le soleil » est le sujet du participe, différent de « nous ». 3. Faux : « Épuisé » n’a pas de sujet propre, il se rapporte au coureur. 4. Vrai : « quand le soleil se lève » = « au lever du soleil ».",
    "indice": "Une participiale et une infinitive ont leur propre sujet, différent de celui de la principale."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces mots selon qu’ils introduisent une relative ou une circonstancielle : qui, parce que, dont, lorsque, lequel, bien que, où (« la ville où je vis »), afin que.",
    "donnees": {"categories": {"relative": "Introduit une relative", "circonstancielle": "Introduit une circonstancielle"}},
    "reponse": {"relative": ["qui", "dont", "lequel", "où (« la ville où je vis »)"], "circonstancielle": ["parce que", "lorsque", "bien que", "afin que"]},
    "corrige": "Pronoms relatifs : qui, dont, lequel, où (avec l’antécédent « ville »). Conjonctions de subordination : parce que (cause), lorsque (temps), bien que (opposition), afin que (but).",
    "indice": "Un pronom relatif reprend un nom placé juste avant ; une conjonction exprime une circonstance."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Combien de propositions la phrase contient-elle ?",
    "donnees": {"questions": [
      {"q": "Quand la cloche sonne, les élèves rentrent en classe.", "choix": ["une", "deux", "trois"]},
      {"q": "Le maître dit que l’élève qui a gagné recevra un prix.", "choix": ["une", "deux", "trois"]},
      {"q": "Après le repas, toute la famille se repose à l’ombre.", "choix": ["une", "deux", "trois"]}
    ]},
    "reponse": [1, 2, 0],
    "corrige": "1. Deux (sonne, rentrent). 2. Trois (dit, a gagné, recevra). 3. Une seule (se repose) : « après le repas » est un groupe nominal.",
    "indice": "Compte les verbes conjugués : un verbe conjugué, une proposition."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans la phrase « Quand nous sommes arrivés au village, nous avons vu que les femmes qui pilaient le mil chantaient », relève chaque proposition, donne sa nature et, pour les subordonnées, le mot qui l’introduit.",
    "donnees": null,
    "reponse": null,
    "corrige": "Principale : « nous avons vu ». Subordonnée circonstancielle de temps : « Quand nous sommes arrivés au village », introduite par « quand ». Subordonnée complétive : « que les femmes … chantaient », introduite par « que », COD de « avons vu ». Subordonnée relative : « qui pilaient le mil », introduite par « qui », antécédent « femmes ». Il y a quatre verbes conjugués, donc quatre propositions.",
    "indice": "Commence par souligner les quatre verbes conjugués, puis cherche le mot placé au début de chaque proposition."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« La subordination ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. L’exemple de participiale de Nomad (« Épuisés… ») a le même sujet que la principale : c’est un participe apposé. La leçon fait la distinction.

## Points à vérifier

```json
[
  "L’interrogative indirecte est-elle présentée en 4ème comme une sorte de subordonnée à part ?",
  "La distinction entre subordonnée participiale et participe apposé est-elle attendue à ce niveau ?"
]
```
