# L’accord du participe passé des verbes pronominaux (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 19 « L’accord du participe passé des verbes pronominaux » (`chapitre_id` 373, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le participe passé des verbes pronominaux

## Objectifs

- Reconnaître un verbe pronominal
- Distinguer les verbes essentiellement pronominaux des autres
- Trouver la fonction du pronom réfléchi
- Accorder correctement le participe passé

## Introduction

« Elles se sont **lavées** » mais « Elles se sont **lavé** les mains » ; « Ils se sont **parlé** » mais « Ils se sont **regardés** ». Avec les verbes pronominaux, l’auxiliaire est toujours *être*, et pourtant l’accord ne se fait pas toujours avec le sujet. Il faut savoir analyser le pronom.

## Corps

## 1. Qu’est-ce qu’un verbe pronominal ?

Un verbe **pronominal** est accompagné d’un **pronom réfléchi** de la même personne que le sujet : *je me, tu te, il se, nous nous, vous vous, ils se*. Aux temps composés, il se conjugue avec **être**.

- *Je me lave* → *je me suis lavé(e)*.

## 2. Les verbes essentiellement pronominaux : accord avec le sujet

Certains verbes **n’existent qu’à la forme pronominale** : *s’enfuir, s’évanouir, se souvenir, s’absenter, se moquer, s’emparer, s’envoler, se méfier, se repentir*… On ne peut pas dire « enfuir quelqu’un ».

Leur participe s’accorde **avec le sujet**.

- Les oiseaux se sont **envolés**.
- Elle s’est **souvenue** de son enfance.
- Les voleurs se sont **enfuis**.

Exception : *s’arroger* (s’attribuer) suit la règle du COD : *Les droits qu’ils se sont arrogés.*

## 3. Les verbes pronominaux de sens passif : accord avec le sujet

- Ces mangues se sont **vendues** rapidement. (= ont été vendues)

## 4. Les verbes réfléchis et réciproques : on analyse le pronom

Le sujet fait l’action **sur lui-même** (réfléchi : *se laver*) ou les sujets agissent **l’un sur l’autre** (réciproque : *se battre, se parler*). On remplace alors *être* par *avoir* pour analyser :

- **Le pronom « se » est COD** → accord avec lui (donc avec le sujet) :
  - Elles se sont **lavées**. (elles ont lavé qui ? se = elles → COD avant)
  - Ils se sont **regardés**. (ils ont regardé qui ? se → COD)
- **Le pronom « se » est COI** (le verbe se construit avec « à ») → **pas d’accord** :
  - Ils se sont **parlé**. (on parle à quelqu’un → se = COI)
  - Elles se sont **téléphoné**, **souri**, **écrit**, **succédé**, **plu**, **nui**, **ri**.
- **Le COD est placé après le verbe** → **pas d’accord** :
  - Elles se sont **lavé** les mains. (lavé quoi ? les mains, COD après)
  - Ils se sont **offert** des cadeaux.
- **Le COD est placé avant** → accord avec ce COD :
  - Les mains qu’elle s’est **lavées**. Les cadeaux qu’ils se sont **offerts**.

> **Méthode :** 1. Le verbe existe-t-il sans « se » ? Sinon, accord avec le sujet. 2. Sinon, remplace « être » par « avoir » et cherche le COD : accord avec le COD s’il est placé avant.

## À retenir

```json
[
  {"notion": "Essentiellement pronominaux", "essentiel": "S’enfuir, se souvenir, s’envoler… : accord avec le sujet"},
  {"notion": "Sens passif", "essentiel": "Accord avec le sujet : ces mangues se sont vendues vite"},
  {"notion": "Se COD", "essentiel": "Accord : elles se sont lavées, ils se sont regardés"},
  {"notion": "Se COI", "essentiel": "Pas d’accord : ils se sont parlé, téléphoné, souri, succédé"},
  {"notion": "COD après", "essentiel": "Pas d’accord : elles se sont lavé les mains ; accord si le COD est avant"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Les moineaux se sont (envolé) à notre approche.", "choix": ["envolé", "envolés"]},
      {"q": "Mes sœurs se sont (téléphoné) hier soir.", "choix": ["téléphoné", "téléphonées"]},
      {"q": "Awa s’est (coupé) le doigt.", "choix": ["coupé", "coupée"]},
      {"q": "Les deux lutteurs se sont (salué) avant le combat.", "choix": ["salué", "salués"]}
    ]},
    "reponse": [1, 0, 0, 1],
    "corrige": "1. « envolés » : essentiellement pronominal, accord avec le sujet. 2. « téléphoné » : on téléphone à quelqu’un, se = COI. 3. « coupé » : le COD « le doigt » est après. 4. « salués » : on salue quelqu’un, se = COD placé avant.",
    "indice": "Remplace « être » par « avoir » et cherche le COD."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces formes : elles se sont souvenues, ils se sont nui, elles se sont battues, ils se sont succédé, elle s’est évanouie, elles se sont écrit.",
    "donnees": {"categories": {"accord": "Participe accordé", "invariable": "Participe invariable"}},
    "reponse": {"accord": ["elles se sont souvenues", "elles se sont battues", "elle s’est évanouie"], "invariable": ["ils se sont nui", "ils se sont succédé", "elles se sont écrit"]},
    "corrige": "Accordés : souvenues et évanouie (essentiellement pronominaux), battues (se = COD). Invariables : nui, succédé, écrit (se = COI : nuire à, succéder à, écrire à).",
    "indice": "Nuire à, succéder à, écrire à : le pronom est COI."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Les phrases suivantes sont-elles correctement écrites ?",
    "donnees": {"affirmations": [
      "Elles se sont lavées les mains avant le repas.",
      "Les promesses qu’ils se sont faites ont été tenues.",
      "Les deux amies se sont souries.",
      "Les enfants se sont moqués de lui."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : « se sont lavé les mains » (COD après). 2. Vrai : COD « qu’ » (= les promesses) avant. 3. Faux : « se sont souri » (sourire à quelqu’un, se = COI). 4. Vrai : se moquer est essentiellement pronominal.",
    "indice": "Pour chaque phrase, cherche où est le COD."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase à la règle qui explique l’accord.",
    "donnees": {
      "gauche": ["Elle s’est évanouie.", "Ils se sont parlé.", "Elles se sont maquillé les yeux.", "Ces tissus se sont bien vendus."],
      "droite": ["COD placé après : invariable", "Sens passif : accord avec le sujet", "Essentiellement pronominal : accord avec le sujet", "Pronom COI : invariable"]
    },
    "reponse": {"Elle s’est évanouie.": "Essentiellement pronominal : accord avec le sujet", "Ils se sont parlé.": "Pronom COI : invariable", "Elles se sont maquillé les yeux.": "COD placé après : invariable", "Ces tissus se sont bien vendus.": "Sens passif : accord avec le sujet"},
    "corrige": "S’évanouir : essentiellement pronominal. Se parler : se = COI. Maquillé les yeux : COD après. Se vendre : sens passif.",
    "indice": "Relis la méthode."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique l’accord dans : « Fatou et Coumba se sont rencontrées au marché, se sont raconté leurs vacances et se sont promis de se revoir. »",
    "donnees": null,
    "reponse": null,
    "corrige": "« Rencontrées » : elles ont rencontré qui ? « se » (l’une l’autre), COD placé avant : accord au féminin pluriel. « Raconté » : elles ont raconté quoi ? « leurs vacances », COD placé après ; « se » est COI (raconter à) : invariable. « Promis » : elles ont promis quoi ? « de se revoir », COD placé après ; « se » est COI (promettre à) : invariable.",
    "indice": "Remplace « être » par « avoir » et cherche le COD de chaque participe."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« L’accord des participes passés des verbes pronominaux ») ; exercices d’orthographe du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "L’exception « s’arroger » et le sens passif sont-ils enseignés en 3ème ?"
]
```
