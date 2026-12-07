# La respiration chez l'espèce humaine (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 3 « La respiration chez l'espèce humaine » (`chapitre_id` 342, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les mouvements respiratoires et les échanges gazeux

## Objectifs

- Décrire l'inspiration et l'expiration
- Montrer que la respiration consomme du dioxygène et rejette du dioxyde de carbone
- Décrire le trajet de l'air dans l'appareil respiratoire
- Expliquer les échanges gazeux au niveau des alvéoles pulmonaires
- Citer des règles d'hygiène respiratoire

## Introduction

Nous respirons environ quinze fois par minute, sans y penser, le jour comme la nuit. Que se passe-t-il dans notre poitrine à chaque respiration ? Et pourquoi l'air que nous rejetons n'est-il pas le même que celui que nous inspirons ?

## Corps

## 1. Les mouvements respiratoires

La respiration comprend deux mouvements :

| | **Inspiration** (l'air entre) | **Expiration** (l'air sort) |
|---|---|---|
| Côtes | se soulèvent | s'abaissent |
| Diaphragme | se contracte et s'abaisse | se relâche et remonte |
| Volume de la cage thoracique | **augmente** | **diminue** |
| Poumons | se gonflent | se dégonflent |

On peut mesurer le **tour de poitrine** : il est plus grand après une inspiration qu'après une expiration.

## 2. Air inspiré et air expiré

| Gaz | Air inspiré | Air expiré |
|---|---|---|
| Dioxygène (O₂) | environ **21 %** | environ **16 %** |
| Dioxyde de carbone (CO₂) | environ **0,03 %** | environ **4 %** |
| Diazote (N₂) | environ 78 % | environ 78 % |
| Vapeur d'eau | variable | plus abondante |

La respiration **consomme du dioxygène** et **rejette du dioxyde de carbone** et de la vapeur d'eau.

*Mise en évidence du CO₂ :* on souffle avec une paille dans de l'**eau de chaux** : elle se **trouble**. L'air expiré contient du dioxyde de carbone.

## 3. Le trajet de l'air

L'air entre par le **nez** (ou la bouche), passe par le **pharynx**, le **larynx**, la **trachée**, puis les **bronches** et les **bronchioles**, jusqu'aux **alvéoles pulmonaires**. L'ensemble forme l'**appareil respiratoire**.

Le nez **réchauffe**, **humidifie** et **filtre** l'air grâce à ses poils et à son mucus.

*[Schéma : appareil respiratoire légendé, des fosses nasales aux alvéoles]*

## 4. Les échanges gazeux dans les alvéoles

Les poumons contiennent des millions d'**alvéoles** : de minuscules sacs à **paroi très fine**, entourés de nombreux **capillaires sanguins**. La surface totale des alvéoles est immense (environ 100 m²), ce qui facilite les échanges.

Au niveau des alvéoles :

- le **dioxygène** passe de l'air alvéolaire **vers le sang** ;
- le **dioxyde de carbone** passe du sang **vers l'air alvéolaire**, puis est rejeté à l'expiration.

Le sang qui sort des poumons est donc **riche en dioxygène** et pauvre en dioxyde de carbone. Il transporte le dioxygène vers tous les organes.

*Le tissu pulmonaire* est rose, spongieux et élastique : un morceau de poumon d'animal **flotte** sur l'eau, car il contient de l'air.

## 5. Hygiène respiratoire

- Ne pas **fumer** : le tabac encrasse les bronches et cause des maladies graves (bronchite, cancer du poumon).
- Respirer par le **nez** et éviter les lieux enfumés ou poussiéreux.
- Pratiquer une **activité physique** régulière.
- Se faire vacciner et se soigner contre les maladies respiratoires (tuberculose, asthme).

## À retenir

```json
[
  {"notion": "Inspiration, expiration", "essentiel": "Inspiration : côtes soulevées, diaphragme abaissé, volume thoracique augmente ; expiration : l’inverse"},
  {"notion": "Air expiré", "essentiel": "Moins de dioxygène (16 % au lieu de 21 %), plus de dioxyde de carbone (4 %)"},
  {"notion": "Test du CO₂", "essentiel": "Il trouble l’eau de chaux"},
  {"notion": "Trajet de l’air", "essentiel": "Nez, pharynx, larynx, trachée, bronches, bronchioles, alvéoles"},
  {"notion": "Échanges alvéolaires", "essentiel": "O₂ de l’alvéole vers le sang ; CO₂ du sang vers l’alvéole"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Range dans l’ordre les organes traversés par l’air, de l’extérieur jusqu’aux alvéoles : bronches, trachée, nez, alvéoles, larynx, bronchioles, pharynx.",
    "donnees": null,
    "reponse": ["nez", "pharynx", "larynx", "trachée", "bronches", "bronchioles", "alvéoles"],
    "corrige": "Nez → pharynx → larynx → trachée → bronches → bronchioles → alvéoles.",
    "indice": "L’air descend du nez vers les poumons ; les conduits deviennent de plus en plus fins."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Pendant l’inspiration, le volume de la cage thoracique augmente.",
      "L’air expiré contient plus de dioxygène que l’air inspiré.",
      "Le dioxyde de carbone trouble l’eau de chaux.",
      "Au niveau des alvéoles, le dioxygène passe du sang vers l’air."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai. 2. Faux : il en contient moins (16 % au lieu de 21 %). 3. Vrai. 4. Faux : le dioxygène passe de l’air alvéolaire vers le sang.",
    "indice": "Relis « Air expiré » et « Échanges alvéolaires » dans À retenir."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un élève inspire 0,5 L d’air à chaque mouvement et respire 15 fois par minute. Quel volume d’air inspire-t-il en une minute (en L) ? En une heure (en L) ?",
    "donnees": null,
    "reponse": {"par_minute_L": 7.5, "par_heure_L": 450},
    "corrige": "Par minute : 0,5 × 15 = 7,5 L. Par heure : 7,5 × 60 = 450 L.",
    "indice": "Multiplie le volume d’un mouvement par le nombre de mouvements, puis par 60 minutes."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Les échanges gazeux se font au niveau :", "choix": ["de la trachée", "des alvéoles", "du larynx"]},
      {"q": "Ce qui facilite ces échanges :", "choix": ["une paroi épaisse", "une paroi fine et une très grande surface", "le diaphragme"]},
      {"q": "Le sang qui sort des poumons est :", "choix": ["riche en dioxygène", "riche en dioxyde de carbone", "sans gaz"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. Les alvéoles. 2. Une paroi très fine entourée de capillaires, et une surface immense. 3. Il s’est chargé de dioxygène dans les alvéoles.",
    "indice": "Relis la partie « Les échanges gazeux dans les alvéoles »."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un fumeur s’essouffle vite quand il monte un escalier. À l’aide de la leçon, propose une explication.",
    "donnees": null,
    "reponse": null,
    "corrige": "La fumée de tabac encrasse les bronches et abîme les alvéoles. Les échanges gazeux se font moins bien : moins de dioxygène passe dans le sang. Quand l’effort augmente les besoins en dioxygène des muscles, il respire plus vite pour compenser, et s’essouffle.",
    "indice": "Que devient le passage du dioxygène vers le sang si les alvéoles sont abîmées ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 3, objectifs : cage thoracique, O₂ consommé et CO₂ rejeté, trajet de l’air, tissu pulmonaire, échanges alvéolaires) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Pourcentages des gaz dans l’air inspiré et expiré : valeurs retenues en classe ?",
  "Un schéma à dessiner (appareil respiratoire)."
]
```
