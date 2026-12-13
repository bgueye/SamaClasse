# La formation des mots avec des affixes scientifiques (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 19 « La formation des mots avec des affixes scientifiques » (`chapitre_id` 58, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

La formation des mots avec des affixes scientifiques

## Objectifs

- Reconnaître les éléments grecs et latins d’un mot savant
- Connaître le sens des affixes scientifiques les plus courants
- Comprendre un mot inconnu en le décomposant
- Former des mots savants

## Introduction

Que veut dire « hydrographie » ? Si l’on sait que **hydro** signifie « eau » et **graphie** « description », on comprend : la description des eaux (fleuves, lacs) d’une région. Beaucoup de mots des sciences sont formés d’éléments **grecs** ou **latins**. Les connaître permet de deviner le sens de centaines de mots.

## Corps

## 1. Qu’est-ce qu’un affixe scientifique ?

Dans la leçon sur la préfixation et la suffixation, on a vu des préfixes et des suffixes français (*re-, in-, -ment, -eur*). Les mots savants, eux, sont formés d’éléments venus du **grec** ou du **latin**, qui ont un sens précis. Placés au début du mot, ils jouent le rôle de **préfixes** ; placés à la fin, celui de **suffixes**.

*thermo* (chaleur) + *mètre* (mesure) → **thermomètre** : instrument qui mesure la chaleur.

## 2. Éléments placés au début du mot

| Élément | Sens | Exemples |
|---|---|---|
| anthropo- | homme | anthropologie |
| auto- | soi-même | autobiographie, automobile |
| bio- | vie | biologie, biographie |
| chrono- | temps | chronologie, chronomètre |
| géo- | terre | géographie, géologie |
| hydro- | eau | hydraulique, hydrographie |
| micro- | petit | microscope, microbe |
| macro- | grand | macroéconomie |
| mono- | un seul | monologue, monothéisme |
| poly- | plusieurs | polygone, polythéisme |
| télé- | loin | téléphone, télévision |
| thermo- | chaleur | thermomètre |
| photo- | lumière | photographie, photosynthèse |
| hémi- (grec), semi- (latin) | moitié | hémisphère, semi-remorque |

## 3. Éléments placés à la fin du mot

| Élément | Sens | Exemples |
|---|---|---|
| -logie, -logue | science, discours ; spécialiste | biologie, géologue |
| -graphie, -graphe | écriture, description | biographie, géographe |
| -mètre | mesure | baromètre, kilomètre |
| -scope | qui observe | microscope, télescope |
| -phone | voix, son | téléphone, microphone |
| -phile | qui aime | francophile, cinéphile |
| -phobe | qui craint, qui déteste | claustrophobe, xénophobe |
| -cide | qui tue | insecticide, herbicide |
| -vore | qui mange | herbivore, carnivore |
| -cratie | pouvoir | démocratie |
| -drome | course, piste | aérodrome, hippodrome |

## 4. Comprendre un mot en le décomposant

On découpe le mot en éléments, on donne le sens de chacun, puis on reconstitue le sens du mot :

- **chronomètre** = chrono (temps) + mètre (mesure) → instrument qui mesure le temps ;
- **insectivore** = insecti (insecte) + vore (qui mange) → qui se nourrit d’insectes ;
- **démocratie** = démo (peuple) + cratie (pouvoir) → pouvoir du peuple.

## À retenir

```json
[
  {"notion": "Mots savants", "essentiel": "Formés d’éléments grecs ou latins qui ont un sens précis"},
  {"notion": "Éléments du début", "essentiel": "Bio (vie), géo (terre), hydro (eau), micro (petit), télé (loin), thermo (chaleur), chrono (temps)"},
  {"notion": "Éléments de la fin", "essentiel": "-logie (science), -graphie (description), -mètre (mesure), -scope (observer), -cide (tuer), -vore (manger)"},
  {"notion": "Méthode", "essentiel": "Découper le mot, donner le sens de chaque élément, reconstituer le sens du mot"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque élément à son sens.",
    "donnees": {
      "gauche": ["hydro-", "chrono-", "-vore", "-scope", "géo-", "-cide"],
      "droite": ["qui tue", "temps", "terre", "eau", "qui observe", "qui mange"]
    },
    "reponse": {
      "hydro-": "eau",
      "chrono-": "temps",
      "-vore": "qui mange",
      "-scope": "qui observe",
      "géo-": "terre",
      "-cide": "qui tue"
    },
    "corrige": "hydro : eau ; chrono : temps ; -vore : qui mange ; -scope : qui observe ; géo : terre ; -cide : qui tue.",
    "indice": "Pense à un mot connu qui contient chaque élément : hydraulique, chronomètre, carnivore, microscope, géographie, insecticide."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quel est le sens du mot ?",
    "donnees": {"questions": [
      {"q": "Un granivore", "choix": ["qui mange des graines", "qui sème des graines", "qui vend des graines"]},
      {"q": "Un hydromètre", "choix": ["un instrument qui mesure la densité d’un liquide", "un spécialiste de l’eau", "un réservoir d’eau"]},
      {"q": "Une biographie", "choix": ["la science de la vie", "le récit de la vie de quelqu’un", "un appareil médical"]},
      {"q": "Un raticide", "choix": ["un produit qui tue les rats", "un piège à oiseaux", "un spécialiste des rongeurs"]}
    ]},
    "reponse": [0, 0, 1, 0],
    "corrige": "1. Grani (graine) + vore (qui mange). 2. Hydro (eau, liquide) + mètre (mesure). 3. Bio (vie) + graphie (écriture). 4. Rati (rat) + cide (qui tue).",
    "indice": "Découpe chaque mot en deux et donne le sens de chaque partie."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Trouve le mot savant qui correspond à chaque définition, dans l’ordre : science de la Terre ; instrument qui sert à voir de très petits objets ; animal qui mange de la chair ; instrument qui mesure la chaleur.",
    "donnees": null,
    "reponse": ["géologie", "microscope", "carnivore", "thermomètre"],
    "corrige": "géologie (géo + logie) ; microscope (micro + scope) ; carnivore (carni + vore) ; thermomètre (thermo + mètre).",
    "indice": "Assemble un élément du début et un élément de la fin."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un « polyglotte » parle plusieurs langues.",
      "Un « hippodrome » est un lieu où courent des chevaux.",
      "Un « francophile » déteste la France.",
      "Le « télescope » sert à observer ce qui est loin."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : poly (plusieurs) + glotte (langue). 2. Vrai : hippo (cheval) + drome (course). 3. Faux : -phile veut dire « qui aime » ; celui qui déteste est francophobe. 4. Vrai : télé (loin) + scope (observer).",
    "indice": "Ne confonds pas -phile (qui aime) et -phobe (qui craint, qui déteste)."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Décompose les mots suivants et explique leur sens : « photosynthèse », « chronologie », « herbicide », « hémisphère ». Puis invente un mot savant (qui n’existe pas) pour désigner une personne qui aime les mangues, et explique comment tu l’as formé.",
    "donnees": null,
    "reponse": null,
    "corrige": "Photosynthèse : photo (lumière) + synthèse (fabrication) : fabrication de matière par la plante grâce à la lumière. Chronologie : chrono (temps) + logie (étude) : ordre des événements dans le temps. Herbicide : herbi (herbe) + cide (qui tue) : produit qui tue les mauvaises herbes. Hémisphère : hémi (moitié) + sphère : moitié du globe. Mot inventé possible : « mangophile », formé de « mango » (mangue) et de -phile (qui aime).",
    "indice": "Utilise les deux tableaux de la leçon."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« La formation des mots avec des affixes scientifiques ») ; exercices de vocabulaire du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. Le tableau d’affixes de Nomad est une image non lisible ; les tableaux de la leçon ont été composés à partir des étymologies grecques et latines usuelles.

## Points à vérifier

```json
[
  "Le cahier parle-t-il de « préfixes et suffixes savants », d’« éléments grecs et latins » ou d’« affixes scientifiques » ?",
  "La liste des éléments à connaître est-elle fixée par le professeur ? Celle-ci en compte 25 environ."
]
```
