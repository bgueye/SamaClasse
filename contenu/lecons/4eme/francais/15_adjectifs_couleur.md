# L’accord des adjectifs de couleur (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 15 « L’accord des adjectifs de couleur » (`chapitre_id` 54, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

L’accord des adjectifs de couleur

## Objectifs

- Accorder un adjectif de couleur simple
- Reconnaître un adjectif de couleur tiré d’un nom et le laisser invariable
- Connaître les exceptions qui s’accordent
- Écrire correctement les adjectifs de couleur composés

## Introduction

On écrit « des pagnes **verts** », mais « des pagnes **orange** » et « des pagnes **vert clair** ». Les adjectifs de couleur ne s’accordent pas tous de la même façon. Pour savoir s’il faut accorder, il faut se demander d’où vient le mot de couleur, et s’il est seul.

## Corps

## 1. L’adjectif de couleur simple s’accorde

Un adjectif qui est **seulement un nom de couleur** s’accorde en genre et en nombre avec le nom : blanc, noir, rouge, vert, bleu, jaune, gris, brun, violet, roux, blond…

- *des mangues **vertes** ; une robe **blanche** ; des cheveux **gris** ; des étoffes **violettes***.

## 2. Le nom employé comme adjectif de couleur reste invariable

Quand la couleur est désignée par le **nom d’une chose** (un fruit, une fleur, une pierre, un métal…), le mot reste **invariable**. On sous-entend « de la couleur de ».

- *des boubous **orange*** (de la couleur de l’orange) ;
- *des yeux **marron*** (de la couleur du marron) ;
- *des chemises **crème**, **olive**, **émeraude**, **kaki**, **turquoise**, **cerise**, **or**, **argent***.

**Exceptions** : six noms devenus de vrais adjectifs **s’accordent** : **rose, mauve, pourpre, écarlate, fauve, incarnat**. — *des fleurs **roses** ; des joues **écarlates***.

## 3. L’adjectif de couleur composé reste invariable

Quand la couleur est exprimée par **plusieurs mots**, l’ensemble reste **invariable** :

- deux adjectifs : *des pagnes **bleu-vert*** ;
- un adjectif précisé par un autre mot : *des chemises **vert clair**, **bleu foncé**, **jaune pâle*** ;
- un adjectif précisé par un nom : *des yeux **bleu ciel**, des murs **gris perle**, des tissus **rouge sang***.

> Les adjectifs composés de deux couleurs sont reliés par un **trait d’union** (*bleu-vert*) ; un adjectif suivi d’un mot qui le précise ne prend pas de trait d’union (*vert clair*).

## 4. Plusieurs couleurs pour un même nom

Si chaque objet a **une** couleur, chaque adjectif s’accorde : *des drapeaux **verts** et **rouges*** (certains verts, d’autres rouges). Si chaque objet a **plusieurs** couleurs, les adjectifs restent au singulier : *des drapeaux **vert, jaune et rouge*** (chacun porte les trois couleurs, comme le drapeau du Sénégal).

## À retenir

```json
[
  {"notion": "Adjectif simple", "essentiel": "Il s’accorde : des mangues vertes, des robes blanches"},
  {"notion": "Nom de chose", "essentiel": "Invariable : des boubous orange, des yeux marron, des chemises kaki"},
  {"notion": "Exceptions", "essentiel": "Rose, mauve, pourpre, écarlate, fauve, incarnat s’accordent"},
  {"notion": "Couleur composée", "essentiel": "Invariable : des pagnes bleu-vert, des chemises vert clair, des yeux bleu ciel"},
  {"notion": "Plusieurs couleurs", "essentiel": "Chaque objet de plusieurs couleurs : adjectifs au singulier (des drapeaux vert, jaune et rouge)"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces adjectifs de couleur selon qu’ils s’accordent ou restent invariables : noir, orange, rose, marron, jaune, kaki, mauve, crème, violet.",
    "donnees": {"categories": {"accord": "S’accorde", "invariable": "Reste invariable"}},
    "reponse": {"accord": ["noir", "rose", "jaune", "mauve", "violet"], "invariable": ["orange", "marron", "kaki", "crème"]},
    "corrige": "S’accordent : noir, jaune, violet (adjectifs simples) ; rose et mauve (exceptions). Invariables : orange, marron, kaki, crème (noms de choses).",
    "indice": "Demande-toi si le mot est d’abord le nom d’une chose (un fruit, une matière…)."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte.",
    "donnees": {"questions": [
      {"q": "Elle porte des sandales (orange).", "choix": ["orange", "oranges"]},
      {"q": "Les bougainvilliers ont des fleurs (rose).", "choix": ["rose", "roses"]},
      {"q": "Il a acheté des chemises (bleu clair).", "choix": ["bleu clair", "bleues claires", "bleues clair"]},
      {"q": "Les feuilles du manguier sont (vert).", "choix": ["vert", "vertes"]},
      {"q": "Le marché vend des tissus (rouge sang).", "choix": ["rouges sang", "rouge sang", "rouges sangs"]}
    ]},
    "reponse": [0, 1, 0, 1, 1],
    "corrige": "1. orange : nom de fruit, invariable. 2. roses : exception qui s’accorde. 3. bleu clair : couleur composée, invariable. 4. vertes : adjectif simple. 5. rouge sang : couleur composée, invariable.",
    "indice": "Dès qu’il y a deux mots pour dire la couleur, rien ne s’accorde."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "On écrit « des yeux marrons ».",
      "On écrit « des joues écarlates ».",
      "On écrit « des murs gris perle ».",
      "« Des drapeaux vert, jaune et rouge » désigne des drapeaux qui ont chacun les trois couleurs."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : « marron » est le nom d’un fruit, il reste invariable : « des yeux marron ». 2. Vrai : « écarlate » fait partie des exceptions. 3. Vrai : couleur composée. 4. Vrai.",
    "indice": "Rose, mauve, pourpre, écarlate, fauve, incarnat : les six exceptions."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Accorde, si nécessaire, les adjectifs de couleur, dans l’ordre : des robes (blanc) ; des pagnes (vert pomme) ; des lèvres (pourpre) ; des boubous (indigo) ; des pirogues (bleu et jaune), chacune peinte de ces deux couleurs.",
    "donnees": null,
    "reponse": ["blanches", "vert pomme", "pourpres", "indigo", "bleu et jaune"],
    "corrige": "blanches (adjectif simple) ; vert pomme (composé, invariable) ; pourpres (exception) ; indigo (nom d’une plante et d’une teinture, invariable) ; bleu et jaune (chaque pirogue a les deux couleurs).",
    "indice": "Pour les pirogues, chaque objet porte plusieurs couleurs : regarde la dernière partie de la leçon."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Décris en quatre ou cinq phrases un marché coloré (les tissus, les fruits, les vêtements des vendeuses). Emploie au moins un adjectif de couleur simple, un nom employé comme adjectif de couleur, une exception et une couleur composée, puis justifie leur accord.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Les étals débordent de mangues jaunes et de papayes orange. Les vendeuses portent des foulards roses et des pagnes bleu nuit. Plus loin, des wax vert émeraude pendent au soleil. » Jaunes : adjectif simple, accordé. Orange : nom de fruit, invariable. Roses : exception, accordé. Bleu nuit et vert émeraude : couleurs composées, invariables.",
    "indice": "Avant d’écrire chaque couleur, demande-toi : un mot ou plusieurs ? un adjectif ou un nom de chose ?"
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« L’accord des adjectifs de couleur ») ; exercices de langue du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. Nomad compte « violet » parmi les exceptions : c’est un adjectif simple, qui s’accorde normalement (violette, violets). La liste des exceptions retenue ici est la liste habituelle (rose, mauve, pourpre, écarlate, fauve, incarnat). « Orange » et « marron », absents de Nomad, ont été ajoutés.

## Points à vérifier

```json
[
  "La liste des exceptions est-elle la même dans le cahier (rose, mauve, pourpre, écarlate, fauve, incarnat) ?",
  "Le cas de plusieurs couleurs pour un même nom (des drapeaux vert, jaune et rouge) est-il étudié en 4ème ?"
]
```
