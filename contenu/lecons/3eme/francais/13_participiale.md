# La subordonnée participiale (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 13 « La subordonnée participiale » (`chapitre_id` 367, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La proposition subordonnée participiale

## Objectifs

- Reconnaître une proposition participiale
- La distinguer d’un participe apposé et d’un gérondif
- Identifier la circonstance qu’elle exprime
- Transformer une subordonnée conjonctive en participiale

## Introduction

« **Le travail terminé**, les ouvriers rentrent chez eux. » Ce groupe n’a ni conjonction ni verbe conjugué, et pourtant il fonctionne comme une proposition : il a son propre sujet (*le travail*) et un verbe au participe (*terminé*). C’est une **proposition subordonnée participiale**.

## Corps

## 1. Définition

La **proposition participiale** :

- a pour noyau un **verbe au participe** (présent ou passé) ;
- a son **propre sujet**, **différent** de celui de la principale ;
- n’est introduite par **aucun mot subordonnant** ;
- est le plus souvent séparée de la principale par une **virgule**.

*Exemples :*

- *La nuit tombant*, les enfants rentrèrent. (sujet : la nuit ; participe présent)
- *Les bagages chargés*, le car démarra. (sujet : les bagages ; participe passé)
- *Le maître étant absent*, les élèves sont restés dans la cour.

## 2. Participiale, participe apposé ou gérondif ?

| Construction | Sujet du participe | Exemple |
|---|---|---|
| **Participiale** | **différent** du sujet de la principale | *Le repas fini*, nous sommes sortis. |
| **Participe apposé** | **le même** que le sujet de la principale | *Fatigués*, nous sommes rentrés. |
| **Gérondif** (en + participe présent) | le même que le sujet de la principale | *En rentrant*, nous avons vu Modou. |

> **Méthode :** cherche le sujet du participe. S’il est exprimé juste avant et qu’il n’est pas le sujet du verbe principal, c’est une participiale.

> **Erreur à éviter :** « Étant malade, le médecin m’a examiné » veut dire que c’est le médecin qui est malade ! On écrit : « Comme j’étais malade, le médecin m’a examiné » ou « Moi étant malade, … ».

## 3. Les circonstances exprimées

La participiale est un **complément circonstanciel**. Elle peut exprimer :

- le **temps** : *Le soleil levé*, les paysans partent aux champs. (= quand le soleil est levé)
- la **cause** : *La route étant coupée*, le car a fait demi-tour. (= parce que la route était coupée)
- la **condition** : *Dieu aidant*, nous réussirons. (= si Dieu nous aide)
- la **concession** (plus rare) : *Toutes les portes fermées*, le voleur réussit à entrer.

## 4. Transformer une subordonnée en participiale

- *Quand la cloche eut sonné*, les élèves sortirent. → *La cloche ayant sonné*, les élèves sortirent.
- *Comme le vent soufflait fort*, les pêcheurs ne sont pas sortis. → *Le vent soufflant fort*, les pêcheurs ne sont pas sortis.

La participiale rend le style plus **concis** et plus **soutenu**.

## À retenir

```json
[
  {"notion": "Participiale", "essentiel": "Verbe au participe avec son propre sujet, sans mot subordonnant : le travail terminé, …"},
  {"notion": "Sujet", "essentiel": "Le sujet du participe est différent de celui de la principale"},
  {"notion": "Différence", "essentiel": "Participe apposé et gérondif ont le même sujet que la principale"},
  {"notion": "Circonstances", "essentiel": "Temps, cause, condition, parfois concession"},
  {"notion": "Ponctuation", "essentiel": "Le plus souvent séparée de la principale par une virgule"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Le groupe placé en tête de phrase est-il une proposition participiale ?",
    "donnees": {"questions": [
      {"q": "Les invités partis, maman a rangé le salon.", "choix": ["oui", "non"]},
      {"q": "Épuisé par la course, Abdou s’est assis.", "choix": ["oui", "non"]},
      {"q": "En arrivant au marché, j’ai acheté du poisson.", "choix": ["oui", "non"]},
      {"q": "Le soleil se couchant, les oiseaux regagnent leurs nids.", "choix": ["oui", "non"]}
    ]},
    "reponse": [0, 1, 1, 0],
    "corrige": "1. Oui : sujet « les invités », différent de « maman ». 2. Non : participe apposé, c’est Abdou qui est épuisé. 3. Non : gérondif, c’est « je » qui arrive. 4. Oui : sujet « le soleil », différent de « les oiseaux ».",
    "indice": "Cherche si le participe a un sujet différent de celui du verbe principal."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque participiale à la circonstance qu’elle exprime.",
    "donnees": {
      "gauche": ["Le repas servi, chacun s’installa.", "La pluie ayant détruit le pont, le village est isolé.", "Les conditions le permettant, la course aura lieu dimanche."],
      "droite": ["Condition", "Temps", "Cause"]
    },
    "reponse": {"Le repas servi, chacun s’installa.": "Temps", "La pluie ayant détruit le pont, le village est isolé.": "Cause", "Les conditions le permettant, la course aura lieu dimanche.": "Condition"},
    "corrige": "Le repas servi : temps (quand le repas fut servi). La pluie ayant détruit le pont : cause (parce que la pluie a détruit le pont). Les conditions le permettant : condition (si les conditions le permettent).",
    "indice": "Remplace la participiale par « quand », « parce que » ou « si »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une participiale est introduite par une conjonction de subordination.",
      "Dans une participiale, le verbe est au participe présent ou passé.",
      "« Étant en retard, le professeur m’a grondé » signifie que l’élève était en retard.",
      "La participiale est un complément circonstanciel."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : elle n’a pas de mot subordonnant. 2. Vrai. 3. Faux : grammaticalement, c’est le professeur qui était en retard ; la phrase est mal construite. 4. Vrai.",
    "indice": "Relis l’erreur à éviter de la partie 2."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces groupes : Le match terminé, — Content de sa note, — En courant, — Le marché fermé, — Partis à l’aube, — La saison des pluies venue,",
    "donnees": {"categories": {"participiale": "Proposition participiale", "autre": "Participe apposé ou gérondif"}},
    "reponse": {"participiale": ["Le match terminé,", "Le marché fermé,", "La saison des pluies venue,"], "autre": ["Content de sa note,", "En courant,", "Partis à l’aube,"]},
    "corrige": "Participiales (avec leur propre sujet) : le match terminé, le marché fermé, la saison des pluies venue. Les autres n’ont pas de sujet exprimé : « content de sa note » (adjectif apposé), « partis à l’aube » (participe apposé), « en courant » (gérondif).",
    "indice": "Une participiale contient un nom sujet avant le participe."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Transforme les subordonnées en participiales : « Quand la récolte fut terminée, les paysans organisèrent une fête. » — « Comme la mer était agitée, les pirogues sont restées sur la plage. » Quel est l’effet de cette transformation ?",
    "donnees": null,
    "reponse": null,
    "corrige": "« La récolte terminée, les paysans organisèrent une fête. » « La mer étant agitée, les pirogues sont restées sur la plage. » La participiale supprime la conjonction et le verbe conjugué : la phrase devient plus courte, plus rapide et d’un style plus soutenu. Le lien logique (temps, cause) reste compris grâce au sens.",
    "indice": "Garde le sujet de la subordonnée et mets le verbe au participe."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« La subordonnée participiale » ; l’adresse de la page Nomad parle de condition, à vérifier) ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La page Nomad correspondant à ce chapitre traite-t-elle bien de la participiale ?",
  "La participiale de concession est-elle au programme de 3ème ?"
]
```
