# L’accord du participe passé avec avoir suivi d’un infinitif (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 16 « Accord du participe passé avec avoir suivi d’un infinitif » (`chapitre_id` 55, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

L’accord du participe passé employé avec avoir suivi d’un infinitif

## Objectifs

- Rappeler la règle d’accord du participe passé avec avoir
- Savoir quand un participe suivi d’un infinitif s’accorde
- Appliquer le test « qui fait l’action de l’infinitif ? »
- Connaître les cas où le participe reste toujours invariable

## Introduction

« Les lutteurs que j’ai **vus** combattre » ; « Les chansons que j’ai **entendu** chanter ». Dans ces deux phrases, le participe passé est employé avec avoir et suivi d’un infinitif, et pourtant l’un s’accorde et l’autre non. Tout dépend de **qui fait l’action** exprimée par l’infinitif.

## Corps

## 1. Rappel : le participe passé avec avoir

Employé avec l’auxiliaire **avoir**, le participe passé :

- ne s’accorde **jamais avec le sujet** ;
- s’accorde avec le **COD** si celui-ci est **placé avant** le verbe ;
- reste invariable si le COD est placé après, ou s’il n’y a pas de COD.

*J’ai cueilli **des mangues**. → Les mangues que j’ai **cueillies**. → Je **les** ai **cueillies**.*

## 2. Le participe passé suivi d’un infinitif

Quand un infinitif suit le participe, il faut chercher si le COD placé avant **fait l’action de l’infinitif**.

- **Oui** : le participe **s’accorde** avec ce COD.
  *Les lutteurs que j’ai **vus** combattre.* → Ce sont les lutteurs **qui combattent**. → accord.
- **Non** (le COD **subit** l’action) : le participe reste **invariable**, car le COD est celui de l’infinitif.
  *Les chansons que j’ai **entendu** chanter.* → Les chansons ne chantent pas, **on les chante**. → pas d’accord.

> **Le test** : remplace le pronom relatif par son antécédent et mets l’infinitif au participe présent. *J’ai vu les lutteurs **combattant*** : la phrase a un sens, donc on accorde. *J’ai entendu les chansons « chantant »* : la phrase n’a pas de sens, donc on n’accorde pas.

Les verbes concernés sont surtout les verbes de **perception** (voir, regarder, entendre, écouter, sentir) et **laisser**, **envoyer**, **mener**.

## 3. Les cas où le participe reste toujours invariable

- **Fait** suivi d’un infinitif est **toujours invariable** : *Les robes qu’elle a **fait** coudre. La lettre que je t’ai **fait** porter.*
- **Laissé** suivi d’un infinitif : depuis les rectifications de l’orthographe de 1990, il peut rester **invariable** dans tous les cas, comme « fait » (*Les enfants qu’on a **laissé** partir*). L’accord selon la règle générale (*laissés partir*) reste admis.
- Les participes **dû, pu, voulu, cru, su, permis…** restent invariables quand un infinitif est **sous-entendu** après eux : *Il a fait tous les efforts qu’il a **pu*** (faire). *Elle a lu tous les livres qu’elle a **voulu*** (lire).

## 4. La méthode en quatre questions

1. Le verbe est-il conjugué avec **avoir** ?
2. Le participe est-il suivi d’un **infinitif** ?
3. Y a-t-il un **COD placé avant** (que, le, la, les, l’) ?
4. Ce COD **fait-il l’action** de l’infinitif ? Oui → accord. Non → invariable. Participe « fait » → toujours invariable.

## À retenir

```json
[
  {"notion": "Règle avec avoir", "essentiel": "Accord avec le COD seulement s’il est placé avant le verbe"},
  {"notion": "Suivi d’un infinitif", "essentiel": "Accord si le COD placé avant fait l’action de l’infinitif ; sinon invariable"},
  {"notion": "Exemples types", "essentiel": "Les lutteurs que j’ai vus combattre (ils combattent) ; les chansons que j’ai entendu chanter (on les chante)"},
  {"notion": "Fait + infinitif", "essentiel": "Toujours invariable : les robes qu’elle a fait coudre"},
  {"notion": "Infinitif sous-entendu", "essentiel": "Dû, pu, voulu restent invariables : tous les efforts qu’il a pu"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la forme correcte du participe passé.",
    "donnees": {"questions": [
      {"q": "Les pirogues que j’ai (vu) partir étaient chargées.", "choix": ["vu", "vues"]},
      {"q": "Les contes que j’ai (entendu) raconter sont anciens.", "choix": ["entendu", "entendus"]},
      {"q": "La maison qu’ils ont (fait) construire est grande.", "choix": ["fait", "faite"]},
      {"q": "Les danseuses que nous avons (regardé) danser étaient habiles.", "choix": ["regardé", "regardées"]}
    ]},
    "reponse": [1, 0, 0, 1],
    "corrige": "1. vues : les pirogues partent. 2. entendu : les contes ne racontent pas, on les raconte. 3. fait : toujours invariable devant un infinitif. 4. regardées : les danseuses dansent.",
    "indice": "Demande-toi si le COD placé avant fait lui-même l’action de l’infinitif."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Ces airs, je les ai souvent entendus chanter », l’accord est correct.",
      "Dans « Il a fait toutes les démarches qu’il a pu », « pu » reste invariable.",
      "« Les élèves que le maître a fait sortir » : « fait » est correctement écrit.",
      "Avec avoir, le participe passé s’accorde avec le sujet."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : les airs ne chantent pas, on les chante ; on écrit « entendu ». 2. Vrai : l’infinitif « faire » est sous-entendu. 3. Vrai : « fait » suivi d’un infinitif est invariable. 4. Faux : jamais avec le sujet.",
    "indice": "Applique le test du participe présent : « J’ai entendu les airs chantant » a-t-il un sens ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases selon que le participe doit s’accorder ou rester invariable : « Les oiseaux que j’ai (vu) s’envoler » ; « La leçon que j’ai (entendu) expliquer » ; « Les enfants qu’elle a (écouté) chanter » ; « Les arbres que j’ai (vu) abattre » ; « Les livres qu’il a (fait) relier ».",
    "donnees": {"categories": {"accord": "Accord", "invariable": "Invariable"}},
    "reponse": {"accord": ["Les oiseaux que j’ai (vu) s’envoler", "Les enfants qu’elle a (écouté) chanter"], "invariable": ["La leçon que j’ai (entendu) expliquer", "Les arbres que j’ai (vu) abattre", "Les livres qu’il a (fait) relier"]},
    "corrige": "Accord : les oiseaux que j’ai vus s’envoler (ils s’envolent) ; les enfants qu’elle a écoutés chanter (ils chantent). Invariable : la leçon que j’ai entendu expliquer (on l’explique) ; les arbres que j’ai vu abattre (on les abat) ; les livres qu’il a fait relier (fait toujours invariable).",
    "indice": "Les arbres abattent-ils, ou sont-ils abattus ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Ma tante ? Je l’ai (entendu) chanter au baptême.", "choix": ["entendu", "entendue"]},
      {"q": "Ces chèvres, le berger les a (laissé) s’échapper.", "choix": ["laissé", "laissées", "les deux sont admis"]},
      {"q": "Il a résolu tous les exercices qu’il a (dû).", "choix": ["dû", "dus"]}
    ]},
    "reponse": [1, 2, 0],
    "corrige": "1. entendue : c’est ma tante qui chante (COD « l’ » placé avant, féminin). 2. Les deux sont admis : « laissé » peut rester invariable depuis 1990, l’accord traditionnel reste accepté. 3. dû : infinitif « résoudre » sous-entendu.",
    "indice": "Pour la première phrase, qui chante ? Pour la dernière, quel infinitif est sous-entendu ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique, en appliquant la méthode de la leçon, pourquoi on écrit « Les musiciens que j’ai entendus jouer » mais « Les morceaux que j’ai entendu jouer ».",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans les deux phrases, le participe « entendu » est employé avec avoir, suivi de l’infinitif « jouer », et le COD « que » est placé avant. Dans la première, « que » reprend « musiciens » : ce sont les musiciens qui jouent ; le COD fait l’action de l’infinitif, donc on accorde (entendus, masculin pluriel). Dans la seconde, « que » reprend « morceaux » : les morceaux ne jouent pas, on les joue ; le COD est celui de l’infinitif, donc le participe reste invariable.",
    "indice": "Utilise le test : « J’ai entendu les musiciens jouant » / « J’ai entendu les morceaux jouant »."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Accord des participes passés conjugués avec avoir suivis de l’infinitif ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. L’exemple « Ces airs, je les ai souvent entendus chanter » de Nomad contredit sa propre règle ; il est repris ici comme erreur à corriger (exercice 2).

## Points à vérifier

```json
[
  "Le cahier applique-t-il la rectification de 1990 pour « laissé » + infinitif (invariable) ou seulement la règle traditionnelle ?",
  "Le cas des participes dû, pu, voulu avec un infinitif sous-entendu est-il au programme de 4ème ?"
]
```
