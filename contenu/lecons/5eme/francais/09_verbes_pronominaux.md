# Les verbes pronominaux (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 9 « Les verbes pronominaux » (`chapitre_id` 661)
- Statut prévu : `a_verifier`

## Titre

Les verbes pronominaux

## Objectifs

- Reconnaître un verbe pronominal et le conjuguer
- Distinguer les quatre sens du verbe pronominal : réfléchi, réciproque, passif, essentiellement pronominal
- Employer l’auxiliaire être aux temps composés

## Introduction

« Je me lave », « Ils se saluent », « Le riz se vend cher », « L’oiseau s’envole » : tous ces verbes sont précédés d’un pronom qui renvoie au sujet. Ce sont des **verbes pronominaux**. Pourtant, le pronom n’a pas le même sens dans les quatre phrases.

## Corps

## 1. Qu’est-ce qu’un verbe pronominal ?

Un verbe **pronominal** est précédé, à l’infinitif, du pronom **se** : *se laver, se lever, s’envoler.*

Il se conjugue avec **deux pronoms** de la même personne : le pronom sujet et un **pronom réfléchi** (me, te, se, nous, vous, se).

| Présent | Passé composé |
| --- | --- |
| je **me** lave | je **me suis** lavé(e) |
| tu **te** laves | tu **t’es** lavé(e) |
| il / elle **se** lave | il / elle **s’est** lavé(e) |
| nous **nous** lavons | nous **nous sommes** lavé(e)s |
| vous **vous** lavez | vous **vous êtes** lavé(e)s |
| ils / elles **se** lavent | ils / elles **se sont** lavé(e)s |

Aux temps composés, le verbe pronominal se conjugue **toujours avec l’auxiliaire être**.

À l’impératif, le pronom se place après le verbe : *Lave-**toi** ! Levons-**nous** !*

## 2. Les quatre sens du verbe pronominal

**Sens réfléchi** : le sujet fait l’action **sur lui-même** ou pour lui-même. *Lamine se lave.* (il lave lui-même) *Awa s’achète un vélo.* (pour elle-même)

**Sens réciproque** : plusieurs sujets font l’action **les uns sur les autres**. Le sujet est donc toujours au **pluriel**. On peut ajouter *l’un l’autre, mutuellement*. *Les deux amis se serrent la main. Elles se sont écrit des lettres.*

**Sens passif** : le sujet **subit** l’action, faite par quelqu’un qu’on ne nomme pas. On peut le remplacer par une phrase à la voix passive. *Le pétrole se vend cher.* = Le pétrole est vendu cher. *Ce mot s’écrit avec un accent.*

**Verbes essentiellement pronominaux** : ils **n’existent qu’à la forme pronominale**. Le pronom *se* ne peut pas être enlevé : *s’évanouir, s’envoler, s’enfuir, s’évader, se souvenir, s’absenter, se moquer, se méfier.*

**Le test** : enlève *se*. Si le verbe qui reste existe (*laver*), le verbe n’est pas essentiellement pronominal. S’il n’existe pas (« évanouir »), il l’est.

## À retenir

```json
[
  {"notion": "Verbe pronominal", "essentiel": "Précédé de « se » à l’infinitif ; deux pronoms de la même personne : je me lave"},
  {"notion": "Temps composés", "essentiel": "Toujours avec l’auxiliaire être : elle s’est levée"},
  {"notion": "Sens réfléchi", "essentiel": "Le sujet agit sur lui-même : Lamine se lave"},
  {"notion": "Sens réciproque", "essentiel": "Sujets au pluriel qui agissent l’un sur l’autre : ils se saluent"},
  {"notion": "Sens passif", "essentiel": "Le sujet subit l’action : le pétrole se vend cher"},
  {"notion": "Essentiellement pronominal", "essentiel": "N’existe qu’avec « se » : s’évanouir, s’envoler, se souvenir"}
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
      {"q": "Aux temps composés, un verbe pronominal se conjugue avec :", "choix": ["l’auxiliaire avoir", "l’auxiliaire être", "les deux"]},
      {"q": "Le sujet d’un verbe pronominal de sens réciproque est :", "choix": ["toujours au singulier", "toujours au pluriel", "toujours un nom propre"]},
      {"q": "Lequel de ces verbes est essentiellement pronominal ?", "choix": ["se laver", "se lever", "s’enfuir"]}
    ]},
    "reponse": [1, 1, 2],
    "corrige": "1. Être : elle s’est lavée. 2. Au pluriel : il faut au moins deux personnes qui agissent l’une sur l’autre. 3. S’enfuir : « enfuir » n’existe pas seul.",
    "indice": "Pour la dernière question, enlève « se » : le verbe qui reste existe-t-il ?"
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase au sens de son verbe pronominal.",
    "donnees": {"gauche": ["Moussa se coiffe devant le miroir.", "Les deux lutteurs se défient du regard.", "Les arachides se récoltent en octobre.", "Le prisonnier s’est évadé."], "droite": ["sens passif", "essentiellement pronominal", "sens réfléchi", "sens réciproque"]},
    "reponse": {"Moussa se coiffe devant le miroir.": "sens réfléchi", "Les deux lutteurs se défient du regard.": "sens réciproque", "Les arachides se récoltent en octobre.": "sens passif", "Le prisonnier s’est évadé.": "essentiellement pronominal"},
    "corrige": "Moussa coiffe lui-même : réfléchi. Chaque lutteur défie l’autre : réciproque. Les arachides sont récoltées : passif. « Évader » n’existe pas seul : essentiellement pronominal.",
    "indice": "Pour le sens passif, essaie de dire : « … sont récoltées »."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte au passé composé.",
    "donnees": {"questions": [
      {"q": "Ce matin, elles (se réveiller) tôt.", "choix": ["se sont réveillées", "s’ont réveillées", "se sont réveillé"]},
      {"q": "Nous (se souvenir) de cette fête.", "choix": ["nous avons souvenus", "nous sommes souvenus", "nous sommes souvenu"]},
      {"q": "Tu (se tromper) de chemin, Awa.", "choix": ["t’es trompée", "t’as trompée", "t’es trompé"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Elles se sont réveillées : auxiliaire être, accord avec le sujet féminin pluriel. 2. Nous nous sommes souvenus. 3. Tu t’es trompée : Awa est une fille.",
    "indice": "L’auxiliaire est toujours être ; le participe s’accorde ici avec le sujet."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans « Ce plat se mange chaud », le verbe est de sens passif.",
      "Dans « Je me souviens de toi », on peut enlever le pronom « me ».",
      "À l’impératif, on dit « Lève-toi ! ».",
      "Dans « Ils se regardent l’un l’autre », le verbe est de sens réfléchi."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : ce plat est mangé chaud. 2. Faux : « se souvenir » est essentiellement pronominal. 3. Vrai : le pronom se place après le verbe. 4. Faux : « l’un l’autre » marque le sens réciproque.",
    "indice": "« L’un l’autre » et « mutuellement » signalent une action réciproque."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique pourquoi le verbe « se laver » n’a pas le même sens dans « Fatou se lave » et dans « Ce tissu se lave à l’eau froide ».",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans « Fatou se lave », le verbe est de sens réfléchi : Fatou fait l’action et la reçoit elle-même (elle lave son corps). Dans « Ce tissu se lave à l’eau froide », le verbe est de sens passif : le tissu ne fait rien, il subit l’action faite par quelqu’un qu’on ne nomme pas ; on peut dire « Ce tissu est lavé à l’eau froide ». Le même verbe pronominal peut donc avoir des sens différents selon le sujet.",
    "indice": "Demande-toi si le sujet peut faire lui-même l’action."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Les verbes pronominaux ».
- Rédaction originale, aucun passage recopié. L’accord du participe passé des verbes pronominaux n’est vu ici que dans les cas simples où il s’accorde avec le sujet ; les cas particuliers (elles se sont écrit des lettres) relèvent des classes suivantes.

## Points à vérifier

```json
[
  "L’accord du participe passé des verbes pronominaux est-il étudié en 5ème, ou seulement l’emploi de l’auxiliaire être ?",
  "Le cahier dit-il « essentiellement pronominal » ou « toujours pronominal » ?"
]
```
