# La place de l’adjectif, le pluriel des noms et la coordination (6ème, anglais)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, anglais, n° 8 « La place de l’adjectif, le pluriel des noms et la coordination » (`chapitre_id` 966)
- Statut prévu : `a_verifier`

## Titre

Adjectives, plural nouns, and and but

## Objectifs

- Placer l’adjectif devant le nom et le laisser invariable
- Ranger plusieurs adjectifs dans le bon ordre
- Former le pluriel des noms, réguliers et irréguliers
- Relier des mots ou des idées avec and et but

## Introduction

« a **big red** car », « two **beautiful** **children** », « I like mangoes **but** I don’t like bananas. » En anglais, l’adjectif ne se place pas comme en français et il ne s’accorde jamais. Le pluriel des noms, lui, suit quelques règles faciles, avec des exceptions à connaître.

## Corps

## 1. La place de l’adjectif

L’adjectif se place **devant le nom** : *a **blue** car* (et non « a car blue »), *an **old** man*, *a **big** house*.

Il est **invariable** : il ne prend jamais de -s au pluriel. *a big house, two **big** houses.*

Après le verbe be, il se place comme en français : *The house is big.*

## 2. L’ordre de plusieurs adjectifs

Quand il y a plusieurs adjectifs, on les range dans cet ordre :

| Ordre | Catégorie | Exemples |
| --- | --- | --- |
| 1 | opinion | beautiful, nice, boring |
| 2 | taille | big, small, tall |
| 3 | âge | young, old, new |
| 4 | forme | round, square |
| 5 | couleur | red, blue, black |
| 6 | origine | Senegalese, French |
| 7 | matière | wooden, plastic, cotton |

*a **beautiful big** house ; a **small old** bus ; a **new red** bike ; a **brown wooden** table.*

Le jugement (opinion) se place **toujours en premier**, le plus loin du nom : *a **nice** little girl.*

## 3. Le pluriel des noms

| Règle | Exemples |
| --- | --- |
| Cas général : **+ s** | dog → dogs, book → books |
| Nom terminé par -s, -ss, -sh, -ch, -x : **+ es** | bus → buses, glass → glasses, dish → dishes, match → matches, box → boxes |
| Nom terminé par -o : souvent **+ es** | potato → potatoes, tomato → tomatoes ; mais radio → radios, piano → pianos |
| Consonne + **y** : **y** devient **ies** | baby → babies, story → stories |
| Voyelle + **y** : **+ s** | boy → boys, day → days |
| Nom terminé par -f ou -fe : souvent **-ves** | knife → knives, wife → wives, leaf → leaves |

**Pluriels irréguliers**, à apprendre par cœur :

| Singulier | Pluriel |
| --- | --- |
| man / woman | men / women |
| child | children |
| foot | feet |
| tooth | teeth |
| mouse | mice |

**Attention** : *fish* ne change pas en général : *one fish, three fish.* *Sheep* (mouton) non plus : *two sheep.*

## 4. La coordination : and et but

- **and** (et) relie deux mots ou deux idées qui **vont dans le même sens** : *milk and sugar ; I called Jean and we talked for an hour.*
- **but** (mais) relie deux idées **opposées** : *I like milk but I don’t like cheese. He is small but very strong.*

## À retenir

```json
[
  {"notion": "Place de l’adjectif", "essentiel": "Devant le nom et invariable : a blue car, two blue cars"},
  {"notion": "Ordre des adjectifs", "essentiel": "Opinion, taille, âge, forme, couleur, origine, matière : a beautiful big red car"},
  {"notion": "Pluriel régulier", "essentiel": "+ s ; + es après s, sh, ch, x ; consonne + y → ies ; f → ves"},
  {"notion": "Pluriels irréguliers", "essentiel": "men, women, children, feet, teeth, mice ; fish et sheep ne changent pas"},
  {"notion": "And / but", "essentiel": "And : idées dans le même sens ; but : idées opposées"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choose the right translation.",
    "donnees": {"questions": [
      {"q": "une voiture rouge", "choix": ["a car red", "a red car", "a reds car"]},
      {"q": "deux grands arbres", "choix": ["two bigs trees", "two trees big", "two big trees"]},
      {"q": "un vieux bus jaune", "choix": ["an old yellow bus", "a yellow old bus", "a bus old yellow"]}
    ]},
    "reponse": [1, 2, 0],
    "corrige": "1. a red car : l’adjectif devant le nom. 2. two big trees : l’adjectif est invariable. 3. an old yellow bus : l’âge avant la couleur.",
    "indice": "L’adjectif se place devant le nom et ne prend jamais de -s."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Write the plural of these nouns, in this order: book, box, baby, knife, tomato.",
    "donnees": null,
    "reponse": ["books", "boxes", "babies", "knives", "tomatoes"],
    "corrige": "books (cas général) ; boxes (-x : + es) ; babies (consonne + y : ies) ; knives (-fe : ves) ; tomatoes (-o : + es).",
    "indice": "Regarde la fin de chaque nom."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Match each noun with its irregular plural.",
    "donnees": {"gauche": ["child", "man", "foot", "tooth", "mouse"], "droite": ["teeth", "mice", "children", "feet", "men"]},
    "reponse": {"child": "children", "man": "men", "foot": "feet", "tooth": "teeth", "mouse": "mice"},
    "corrige": "child → children, man → men, foot → feet, tooth → teeth, mouse → mice. Ces pluriels ne prennent pas de -s : il faut les apprendre.",
    "indice": "Foot et tooth changent de la même façon : oo devient ee."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choose and or but.",
    "donnees": {"questions": [
      {"q": "I like rice ___ fish.", "choix": ["and", "but"]},
      {"q": "My brother is tall ___ my sister is short.", "choix": ["and", "but"]},
      {"q": "She speaks Wolof ___ French.", "choix": ["and", "but"]},
      {"q": "It is sunny ___ it is not hot.", "choix": ["and", "but"]}
    ]},
    "reponse": [0, 1, 0, 1],
    "corrige": "1. and : deux choses aimées. 2. but : grand s’oppose à petit. 3. and : deux langues parlées. 4. but : on s’attendrait à ce qu’il fasse chaud.",
    "indice": "But annonce une opposition, une surprise."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Describe your house or your street in 5 sentences. Use at least four adjectives, two plural nouns and the words and and but.",
    "donnees": null,
    "reponse": null,
    "corrige": "Example: « I live in a small white house in Guédiawaye. There are three rooms and a little yard. In the yard, there are two big mango trees. My street is narrow but very lively. Children play football there every evening. » Vérifie : adjectifs devant le nom et invariables, pluriels (rooms, trees, children), and et but.",
    "indice": "Adjectif devant le nom, sans -s ; and pour ajouter, but pour opposer."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 6e Sénégal (« La place de l’adjectif, le pluriel des noms et la coordination », contenu signalé comme venant du programme français) ; British Council LearnEnglish (grammaire).
- Rédaction originale, aucun passage recopié ; l’ordre des adjectifs est simplifié (7 catégories au lieu de 10 : quantité, température et but laissés de côté) pour la 6ème.
- Erreur de la source corrigée : elle donne « fish → fishes » comme pluriel régulier ; le pluriel courant est fish (fishes ne désigne que plusieurs espèces).
- Ajouts sans source : l’invariabilité de l’adjectif, sheep, les exemples de -o en -s (radio), and reliant deux mots.

## Points à vérifier

```json
[
  "L’ordre de plusieurs adjectifs est-il demandé en 6ème, ou seulement la place de l’adjectif devant le nom ?",
  "Le cahier emploie-t-il un moyen mnémotechnique pour l’ordre des adjectifs ?"
]
```
