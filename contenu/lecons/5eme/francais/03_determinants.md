# Les déterminants (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 3 « Les déterminants » (`chapitre_id` 655)
- Statut prévu : `a_verifier`

## Titre

Les déterminants

## Objectifs

- Savoir ce qu’est un déterminant et à quoi il sert
- Reconnaître les différentes sortes d’articles
- Reconnaître les adjectifs possessifs, démonstratifs, interrogatifs, exclamatifs, numéraux et indéfinis
- Ne pas confondre l’article et le pronom personnel

## Introduction

« Le bus », « un bus », « ce bus », « mon bus », « quel bus ? », « deux bus », « chaque bus » : le nom est le même, mais le petit mot placé devant change ce que l’on comprend. Ce petit mot est le **déterminant**. Sans lui, le nom ne peut presque jamais entrer dans une phrase : on ne dit pas « Bus arrive ».

## Corps

## 1. Le rôle du déterminant

Le **déterminant** se place **devant le nom** et forme avec lui le **groupe nominal minimal**. Il :

- **introduit** le nom dans la phrase ;
- indique souvent son **genre** et son **nombre** : *le* tamarinier, *les* tamariniers ;
- précise de quelle manière on présente la chose ou l’être.

Un adjectif qualificatif peut se glisser entre le déterminant et le nom : *un **grand** baobab*.

## 2. Les articles

| Sorte | Formes | Exemple |
| --- | --- | --- |
| Défini | le, la, l’, les | *La pirogue rentre.* (une pirogue connue) |
| Défini contracté | au (à + le), aux (à + les), du (de + le), des (de + les) | *Le maire **du** village arrive.* |
| Indéfini | un, une, des | *Un manguier pousse.* (un manguier quelconque) |
| Partitif | du, de la, de l’ | *Il boit **du** lait.* (une partie, une quantité) |

**Attention** : *le, la, l’, les* placés **devant un verbe** ne sont pas des articles, ce sont des **pronoms personnels** qui remplacent un nom. *Papa a acheté des sandales ; je **les** porterai à la fête.*

## 3. Les adjectifs déterminants

- **Possessifs** : ils indiquent à qui appartient la chose ou le lien entre des personnes. *mon, ton, son, ma, ta, sa, mes, tes, ses, notre, votre, leur, nos, vos, leurs.* *Mes cousins aiment **leurs** chèvres.*
- **Démonstratifs** : ils montrent l’être ou la chose. *ce, cet (devant voyelle ou h muet), cette, ces.* On peut les renforcer avec **-ci** (proche) ou **-là** (éloigné) : *cette table-ci, ce banc-là.*
- **Interrogatifs** : *quel, quelle, quels, quelles* dans une question. *Quel âge as-tu ?*
- **Exclamatifs** : les mêmes formes dans une exclamation. *Quelle chaleur !*
- **Numéraux cardinaux** : ils indiquent le **nombre**. *deux élèves, cent francs.*
- **Indéfinis** : ils indiquent une quantité ou une identité imprécise. *chaque, plusieurs, quelques, aucun, tout, certains, divers, tel, même, autre…* *Chaque membre paie sa cotisation.*

Les **numéraux ordinaux** (*premier, deuxième*) indiquent le **rang** ; ils se placent après un déterminant : *le **deuxième** élève*.

## 4. Les accords

- *Chaque* et *plusieurs* ne changent jamais de forme : *chaque jour, plusieurs jours.*
- *Tout* s’accorde avec le nom : *tout enseignant, toute la classe, tous les élèves, toutes les filles.*
- *Leur* (possessif) prend un **s** quand il y a plusieurs choses possédées : *leur maison, leurs maisons.*

## À retenir

```json
[
  {"notion": "Déterminant", "essentiel": "Mot placé devant le nom, qui l’introduit et indique souvent son genre et son nombre"},
  {"notion": "Articles", "essentiel": "Définis (le, la, les), contractés (au, aux, du, des), indéfinis (un, une, des), partitifs (du, de la, de l’)"},
  {"notion": "Article ou pronom", "essentiel": "Le, la, les devant un nom : article ; devant un verbe : pronom personnel"},
  {"notion": "Adjectifs déterminants", "essentiel": "Possessifs (mon, leur), démonstratifs (ce, cette), interrogatifs et exclamatifs (quel), numéraux (deux), indéfinis (chaque, plusieurs)"},
  {"notion": "Accords", "essentiel": "Chaque et plusieurs invariables ; tout et leur s’accordent"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque déterminant en gras à sa nature : « **Cette** case », « **Quelle** surprise ! », « **Plusieurs** élèves », « **Nos** amis », « **Du** riz ».",
    "donnees": {"gauche": ["Cette", "Quelle", "Plusieurs", "Nos", "Du"], "droite": ["adjectif indéfini", "article partitif", "adjectif démonstratif", "adjectif possessif", "adjectif exclamatif"]},
    "reponse": {"Cette": "adjectif démonstratif", "Quelle": "adjectif exclamatif", "Plusieurs": "adjectif indéfini", "Nos": "adjectif possessif", "Du": "article partitif"},
    "corrige": "Cette : démonstratif ; Quelle : exclamatif (phrase exclamative) ; Plusieurs : indéfini ; Nos : possessif ; Du : partitif (une quantité de riz).",
    "indice": "« Quel » est exclamatif dans une exclamation et interrogatif dans une question."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle est la nature du mot entre guillemets ?",
    "donnees": {"questions": [
      {"q": "Je vois les cars. Je « les » compte.", "choix": ["article défini", "pronom personnel"]},
      {"q": "Le maire « du » village est venu.", "choix": ["article partitif", "article défini contracté"]},
      {"q": "Il mange « du » pain.", "choix": ["article partitif", "article défini contracté"]},
      {"q": "« Les » enfants jouent.", "choix": ["article défini", "pronom personnel"]}
    ]},
    "reponse": [1, 1, 0, 0],
    "corrige": "1. Pronom : « les » est devant le verbe et remplace « les cars ». 2. Contracté : du = de + le (le village). 3. Partitif : une quantité de pain. 4. Article défini devant le nom « enfants ».",
    "indice": "Regarde le mot qui suit : un nom ou un verbe ? Pour « du », essaie de le remplacer par « de le »."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le déterminant correct.",
    "donnees": {"questions": [
      {"q": "(Tout) les élèves doivent être à l’heure.", "choix": ["Tout", "Tous", "Toutes"]},
      {"q": "Les paysans ont vendu (leur) récoltes.", "choix": ["leur", "leurs"]},
      {"q": "(Ce) arbre est un fromager.", "choix": ["Ce", "Cet", "Cette"]},
      {"q": "(Chaque) élève apporte un cahier.", "choix": ["Chaque", "Chaques"]}
    ]},
    "reponse": [1, 1, 1, 0],
    "corrige": "1. Tous (masculin pluriel). 2. Leurs : plusieurs récoltes. 3. Cet, devant un nom masculin qui commence par une voyelle. 4. Chaque est invariable et suivi d’un nom au singulier.",
    "indice": "Relis la partie « Les accords » de la leçon."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe les déterminants de cette phrase selon qu’ils sont des articles ou des adjectifs déterminants : « Ce matin, une vendeuse a apporté des oranges et plusieurs mangues à notre maison. » Déterminants : « Ce », « une », « des », « plusieurs », « notre ».",
    "donnees": {"categories": {"article": "Article", "adjectif": "Adjectif déterminant"}},
    "reponse": {"article": ["une", "des"], "adjectif": ["Ce", "plusieurs", "notre"]},
    "corrige": "Articles : une, des (indéfinis). Adjectifs déterminants : Ce (démonstratif), plusieurs (indéfini), notre (possessif).",
    "indice": "Les articles sont le, la, les, un, une, des et leurs formes contractées ou partitives."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique la différence de sens entre « Donne-moi le livre » et « Donne-moi un livre ». Que nous apprend le choix du déterminant ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Avec l’article défini « le », on parle d’un livre précis, que les deux personnes connaissent déjà (celui dont on a parlé ou qui est sur la table). Avec l’article indéfini « un », on parle d’un livre quelconque, n’importe lequel. Le déterminant ne change pas le nom, mais il indique si la chose est connue ou non de celui qui écoute.",
    "indice": "Demande-toi dans quel cas celui qui écoute sait déjà de quel livre on parle."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les déterminants ».
- Rédaction originale, aucun passage recopié. Nomad classe les ordinaux parmi les déterminants ; ici, ils sont présentés comme placés après un déterminant, ce qui est l’usage courant.

## Points à vérifier

```json
[
  "Le cahier emploie-t-il « adjectif possessif, démonstratif… » (comme Nomad) ou « déterminant possessif, démonstratif… » ?",
  "Les numéraux ordinaux sont-ils rangés parmi les déterminants en classe, comme chez Nomad ?"
]
```
