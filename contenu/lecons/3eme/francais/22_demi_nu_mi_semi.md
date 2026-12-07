# Demi, nu, mi et semi (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 22 « Demi, nu, mi et semi » (`chapitre_id` 376, statut `source`)
- Statut prévu : `a_verifier`

## Titre

L’accord de demi, nu, mi et semi

## Objectifs

- Accorder « demi » selon sa place
- Accorder « nu » selon sa place
- Écrire correctement « mi » et « semi »
- Employer le trait d’union à bon escient

## Introduction

« Une **demi-heure** » mais « une heure et **demie** » ; « **nu-pieds** » mais « pieds **nus** ». L’accord de ces mots dépend de leur **place** par rapport au nom. La règle est simple à retenir.

## Corps

## 1. Demi

- **Placé avant le nom**, « demi » est **invariable** et relié au nom par un **trait d’union** :
  - une *demi*-heure, deux *demi*-journées, un *demi*-litre.
- **Placé après le nom**, précédé de « et », il s’accorde **en genre seulement** (jamais au pluriel) :
  - une heure et *demie*, deux heures et *demie*, trois kilos et *demi*.
- **À demi** (locution adverbiale) est invariable ; devant un adjectif, il n’a pas de trait d’union : une porte *à demi* ouverte.
- **Une demie** (nom) signifie la moitié d’une heure : l’horloge a sonné la *demie*. **Un demi** (nom) : un demi de mêlée, un demi-verre.

## 2. Nu

- **Placé avant le nom**, « nu » est **invariable** et suivi d’un **trait d’union** :
  - *nu*-pieds, *nu*-tête, *nu*-jambes.
- **Placé après le nom**, il **s’accorde** en genre et en nombre :
  - pieds *nus*, tête *nue*, jambes *nues*, les bras *nus*.
- **À nu** est invariable : mettre les fils électriques *à nu*.

## 3. Mi

« Mi » est **toujours invariable** et toujours suivi d’un **trait d’union** :

- à *mi*-chemin, la *mi*-temps, à *mi*-hauteur, des yeux *mi*-clos, la *mi*-janvier.

## 4. Semi

« Semi » est **toujours invariable** et suivi d’un **trait d’union** :

- des *semi*-remorques, une *semi*-voyelle, des produits *semi*-finis, un *semi*-marathon.

## 5. Résumé

| Mot | Avant le nom | Après le nom |
|---|---|---|
| **demi** | invariable + trait d’union : une demi-heure | accord en genre : une heure et demie |
| **nu** | invariable + trait d’union : nu-pieds | accord en genre et en nombre : pieds nus |
| **mi**, **semi** | toujours invariables + trait d’union | — |

## À retenir

```json
[
  {"notion": "Demi avant le nom", "essentiel": "Invariable, avec trait d’union : une demi-heure"},
  {"notion": "Demi après le nom", "essentiel": "Accord en genre seulement : deux heures et demie"},
  {"notion": "Nu avant le nom", "essentiel": "Invariable, avec trait d’union : nu-pieds"},
  {"notion": "Nu après le nom", "essentiel": "Accord en genre et en nombre : pieds nus, tête nue"},
  {"notion": "Mi et semi", "essentiel": "Toujours invariables, avec trait d’union : la mi-temps, des semi-remorques"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis l’orthographe correcte.",
    "donnees": {"questions": [
      {"q": "Le car est parti il y a une …", "choix": ["demi-heure", "demie-heure", "demi heure"]},
      {"q": "La cérémonie a duré deux heures et …", "choix": ["demi", "demie", "demies"]},
      {"q": "Les enfants jouent … dans le sable.", "choix": ["nus-pieds", "nu-pieds", "nu pieds"]},
      {"q": "Ils marchent pieds … sur la plage.", "choix": ["nu", "nus", "nues"]}
    ]},
    "reponse": [0, 1, 1, 1],
    "corrige": "1. « demi-heure » : avant le nom, invariable avec trait d’union. 2. « demie » : après le nom, accord en genre (heure, féminin), jamais au pluriel. 3. « nu-pieds » : avant le nom, invariable. 4. « nus » : après le nom, accord avec « pieds ».",
    "indice": "Regarde si le mot est avant ou après le nom."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Les expressions suivantes sont-elles correctement écrites ?",
    "donnees": {"affirmations": [
      "trois kilos et demi",
      "à mi-chemin",
      "des semis-remorques",
      "les yeux mi-clos"
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : après le nom, accord avec « kilos » au masculin, sans pluriel. 2. Vrai. 3. Faux : « des semi-remorques », semi est invariable. 4. Vrai : mi est invariable.",
    "indice": "Mi et semi ne s’accordent jamais."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces expressions : une demi-baguette, une tête nue, la mi-temps, une heure et demie, des bras nus, des semi-finales.",
    "donnees": {"categories": {"invariable": "Mot invariable", "accorde": "Mot accordé"}},
    "reponse": {"invariable": ["une demi-baguette", "la mi-temps", "des semi-finales"], "accorde": ["une tête nue", "une heure et demie", "des bras nus"]},
    "corrige": "Invariables : demi (avant le nom), mi, semi. Accordés : nue (après « tête »), demie (après « heure », en genre), nus (après « bras »).",
    "indice": "Avant le nom ou dans mi- et semi- : invariable ; après le nom : accord."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Complète correctement.",
    "donnees": {"questions": [
      {"q": "Nous nous retrouverons à la … janvier.", "choix": ["mi", "mi-", "mie"]},
      {"q": "La fenêtre était à … ouverte.", "choix": ["demi", "demie", "demi-"]},
      {"q": "Deux … journées de travail.", "choix": ["demies", "demi-", "demis"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. « mi-janvier » (trait d’union). 2. « à demi ouverte » : locution invariable, sans trait d’union devant un adjectif. 3. « deux demi-journées » : avant le nom, invariable avec trait d’union.",
    "indice": "Relis le tableau résumé."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Corrige les erreurs de ce message et explique chaque correction : « Rendez-vous à midi et demi au terrain. Venez nus-pieds, le match dure une heure et demie, avec une mi temps de dix minutes. »",
    "donnees": null,
    "reponse": null,
    "corrige": "« Midi et demi » est correct : « midi » est masculin, donc « demi » au masculin. « Nus-pieds » devient « nu-pieds » : avant le nom, « nu » est invariable. « Une heure et demie » est correct : après le nom féminin, accord en genre. « Mi temps » devient « mi-temps » : « mi » est toujours suivi d’un trait d’union.",
    "indice": "Midi est masculin ; heure est féminin."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Mi, demi, semi ») ; exercices d’orthographe du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "« Midi et demi » : le professeur accepte-t-il aussi « midi et demie » (usage courant) ?"
]
```
