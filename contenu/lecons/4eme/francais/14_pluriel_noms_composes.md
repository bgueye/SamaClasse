# Le pluriel des noms composés (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 14 « Le pluriel des noms composés » (`chapitre_id` 53, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

Le pluriel des noms composés

## Objectifs

- Reconnaître les éléments d’un nom composé
- Savoir quels éléments peuvent prendre la marque du pluriel
- Appliquer les règles aux noms composés courants
- Utiliser le sens pour décider de l’accord

## Introduction

Un chef-lieu, des chefs-lieux ; un porte-monnaie, des porte-monnaie ; une pomme de terre, des pommes de terre. Pour mettre un nom composé au pluriel, il ne suffit pas d’ajouter un -s à la fin : il faut regarder **la nature de chaque élément**. Seuls les noms et les adjectifs peuvent varier.

## Corps

## 1. La règle de base

Dans un nom composé, **seuls le nom et l’adjectif** peuvent prendre la marque du pluriel. Le **verbe**, l’**adverbe** et la **préposition** restent **invariables**.

## 2. Les cas courants

| Composition | Ce qui varie | Exemples |
|---|---|---|
| nom + nom (les deux au même niveau) | les deux | *un chef-lieu → des chefs-lieux ; un sapeur-pompier → des sapeurs-pompiers ; un chou-fleur → des choux-fleurs* |
| nom + adjectif, adjectif + nom | les deux | *un coffre-fort → des coffres-forts ; un grand-père → des grands-pères* |
| nom + préposition + nom | le premier nom seulement | *une pomme de terre → des pommes de terre ; un arc-en-ciel → des arcs-en-ciel* |
| nom + nom complément (sans préposition) | le premier nom seulement | *un timbre-poste → des timbres-poste* (un timbre pour la poste) |
| verbe + nom | le nom seulement, **si le sens le permet** | *un tire-bouchon → des tire-bouchons ; un porte-monnaie → des porte-monnaie* (de la monnaie) |
| adverbe ou préposition + nom | le nom seulement | *une avant-garde → des avant-gardes ; un haut-parleur → des haut-parleurs* |
| verbe + verbe, phrase | rien | *un savoir-faire → des savoir-faire ; un va-et-vient → des va-et-vient* |

> **Haut** dans « haut-parleur » est employé comme adverbe (il parle haut) : il reste invariable.

## 3. Quelques cas particuliers

- **Demi** placé devant le nom reste invariable : *des demi-heures*. (Après le nom, il s’accorde en genre : *deux heures et demie*.)
- **Garde** varie s’il désigne une **personne** (un gardien) et reste invariable s’il est **verbe** : *des gardes-malades* (des personnes), mais *des garde-boue* (qui gardent de la boue).
- **Grand** devant un nom féminin : *une grand-mère → des grands-mères* (accord le plus courant aujourd’hui).
- Les noms composés **écrits en un seul mot** suivent la règle générale : *un portefeuille → des portefeuilles ; un passeport → des passeports*. Exception : *madame → mesdames, monsieur → messieurs, bonhomme → bonshommes*.

## 4. Le sens avant tout

Pour un verbe + nom, on se demande ce que désigne le nom : *un porte-avion(s)* porte **des avions** ; *un compte-gouttes* compte **des gouttes** : le nom est déjà au pluriel au singulier. Les rectifications de l’orthographe de 1990 proposent de mettre le nom au pluriel seulement au pluriel (*un compte-goutte, des compte-gouttes*) ; les deux usages sont acceptés.

## À retenir

```json
[
  {"notion": "Règle de base", "essentiel": "Seuls le nom et l’adjectif varient ; verbe, adverbe et préposition restent invariables"},
  {"notion": "Nom + nom ou adjectif", "essentiel": "Les deux varient : des choux-fleurs, des coffres-forts"},
  {"notion": "Nom + préposition + nom", "essentiel": "Seul le premier nom varie : des pommes de terre"},
  {"notion": "Verbe + nom", "essentiel": "Le nom varie si le sens le permet : des tire-bouchons, mais des porte-monnaie"},
  {"notion": "Mots soudés", "essentiel": "Règle générale : des portefeuilles (sauf messieurs, mesdames, bonshommes)"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis le pluriel correct.",
    "donnees": {"questions": [
      {"q": "un chou-fleur", "choix": ["des chou-fleurs", "des choux-fleurs", "des choux-fleur"]},
      {"q": "une pomme de terre", "choix": ["des pommes de terres", "des pomme de terre", "des pommes de terre"]},
      {"q": "un tire-bouchon", "choix": ["des tires-bouchons", "des tire-bouchons", "des tire-bouchon"]},
      {"q": "un savoir-faire", "choix": ["des savoir-faire", "des savoirs-faire", "des savoirs-faires"]}
    ]},
    "reponse": [1, 2, 1, 0],
    "corrige": "1. des choux-fleurs : nom + nom. 2. des pommes de terre : seul le premier nom varie. 3. des tire-bouchons : verbe invariable + nom. 4. des savoir-faire : verbe + verbe, invariable.",
    "indice": "Commence par donner la nature de chaque élément du nom composé."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Écris au pluriel, dans l’ordre : un grand-père, un coffre-fort, un arc-en-ciel, un haut-parleur, une demi-heure.",
    "donnees": null,
    "reponse": ["des grands-pères", "des coffres-forts", "des arcs-en-ciel", "des haut-parleurs", "des demi-heures"],
    "corrige": "des grands-pères (adjectif + nom) ; des coffres-forts (nom + adjectif) ; des arcs-en-ciel (nom + préposition + nom) ; des haut-parleurs (adverbe + nom) ; des demi-heures (demi invariable devant le nom).",
    "indice": "Haut est un adverbe dans « haut-parleur » ; demi ne varie pas devant le nom."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans un nom composé, le verbe peut prendre un -s au pluriel.",
      "On écrit « des porte-monnaie » car il s’agit de monnaie.",
      "On écrit « des gardes-malades » car « garde » désigne ici des personnes.",
      "Le pluriel de « bonhomme » est « des bonhommes »."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : le verbe reste invariable. 2. Vrai. 3. Vrai. 4. Faux : « des bonshommes ».",
    "indice": "Pense au sens : que désigne le nom dans le mot composé ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces noms selon ce qui varie au pluriel : sapeur-pompier, timbre-poste, chef-lieu, pomme de terre, coffre-fort, chef-d’œuvre.",
    "donnees": {"categories": {"deux": "Les deux éléments varient", "premier": "Seul le premier élément varie"}},
    "reponse": {"deux": ["sapeur-pompier", "chef-lieu", "coffre-fort"], "premier": ["timbre-poste", "pomme de terre", "chef-d’œuvre"]},
    "corrige": "Les deux varient : des sapeurs-pompiers, des chefs-lieux, des coffres-forts. Le premier seulement : des timbres-poste (pour la poste), des pommes de terre, des chefs-d’œuvre.",
    "indice": "Quand le second nom est un complément du premier (avec ou sans préposition), il ne varie pas."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique pourquoi on écrit « des chefs-lieux » mais « des chefs-d’œuvre », et « des tire-bouchons » mais « des porte-monnaie ».",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans « chef-lieu », les deux noms sont au même niveau (le lieu qui est le chef) : les deux varient. Dans « chef-d’œuvre », « œuvre » est complément de « chef » (introduit par la préposition « de ») : seul le premier nom varie. Dans « tire-bouchon » et « porte-monnaie », le verbe reste invariable ; on met « bouchons » au pluriel car on tire plusieurs bouchons, mais « monnaie » reste au singulier car il désigne de la monnaie en général.",
    "indice": "Analyse la nature des éléments, puis demande-toi ce que désigne le nom."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Le pluriel des noms composés ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. L’exemple d’introduction de Nomad contient une coquille (« des pomme de terre ») ; la forme correcte est employée ici.

## Points à vérifier

```json
[
  "Les rectifications de l’orthographe de 1990 (des compte-gouttes, un compte-goutte) sont-elles mentionnées au Sénégal, ou faut-il s’en tenir à l’orthographe traditionnelle ?",
  "L’accord de « grand » dans « des grands-mères » (ou « des grand-mères ») : quelle forme le cahier retient-il ?"
]
```
