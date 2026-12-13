# La concordance des temps (4ème, français)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, français, n° 22 « La concordance des temps » (`chapitre_id` 61, statut `a_valider`)
- Statut prévu : `a_verifier`

## Titre

La concordance des temps

## Objectifs

- Comprendre ce qu’est la concordance des temps
- Choisir le temps de la subordonnée à l’indicatif selon le temps de la principale
- Choisir le temps de la subordonnée au subjonctif
- Appliquer la concordance après « si »

## Introduction

« Je sais qu’il **viendra**. » « Je savais qu’il **viendrait**. » Le verbe de la subordonnée change quand celui de la principale passe au passé. C’est la **concordance des temps** : le temps de la subordonnée dépend du temps de la principale et du moment de l’action (avant, pendant ou après).

## Corps

## 1. Le principe

Pour choisir le temps du verbe subordonné, on se pose deux questions :

1. À quel temps est le verbe de la **principale** : présent (ou futur), ou passé ?
2. L’action de la subordonnée se passe-t-elle **avant**, **en même temps** ou **après** celle de la principale ?

## 2. La subordonnée à l’indicatif

**La principale est au présent ou au futur.**

| Action de la subordonnée | Temps | Exemple |
|---|---|---|
| avant (antériorité) | passé composé ou imparfait | *Je sais qu’il **est parti**.* |
| en même temps (simultanéité) | présent | *Je sais qu’il **part**.* |
| après (postériorité) | futur | *Je sais qu’il **partira**.* |

**La principale est à un temps du passé.**

| Action de la subordonnée | Temps | Exemple |
|---|---|---|
| avant (antériorité) | plus-que-parfait | *Je savais qu’il **était parti**.* |
| en même temps (simultanéité) | imparfait | *Je savais qu’il **partait**.* |
| après (postériorité) | conditionnel présent (futur dans le passé) | *Je savais qu’il **partirait**.* |

> Une vérité générale reste au présent : *Le maître nous a rappelé que la Terre **tourne** autour du Soleil.*

## 3. La subordonnée au subjonctif

Dans la langue courante, on n’emploie que **deux temps** du subjonctif, quel que soit le temps de la principale :

- le **subjonctif présent** pour une action en même temps ou après : *Je veux / je voulais qu’il **vienne**.*
- le **subjonctif passé** pour une action antérieure : *Je suis content / j’étais content qu’il **soit venu**.*

Dans la langue littéraire, après une principale au passé, on rencontre l’**imparfait** et le **plus-que-parfait du subjonctif** : *Je voulais qu’il **vînt**. Nous avions craint qu’elle **fût partie**.* Il faut savoir les reconnaître en lecture.

## 4. La concordance après « si »

| Subordonnée | Principale | Exemple |
|---|---|---|
| si + présent | futur | *Si tu viens, je serai content.* |
| si + imparfait | conditionnel présent | *Si tu venais, je serais content.* |
| si + plus-que-parfait | conditionnel passé | *Si tu étais venu, j’aurais été content.* |

## 5. Pourquoi c’est important

Dans un récit au passé (le plus souvent au passé simple et à l’imparfait), toutes les subordonnées doivent être au passé. Une faute de concordance brouille l’ordre des événements : au lieu de « Il a dit qu’il viendra », on écrit *« Il a dit qu’il **viendrait** »*.

## À retenir

```json
[
  {"notion": "Principe", "essentiel": "Le temps de la subordonnée dépend du temps de la principale et du moment de l’action"},
  {"notion": "Principale au présent", "essentiel": "Avant : passé composé ; en même temps : présent ; après : futur"},
  {"notion": "Principale au passé", "essentiel": "Avant : plus-que-parfait ; en même temps : imparfait ; après : conditionnel présent"},
  {"notion": "Subjonctif", "essentiel": "Langue courante : subjonctif présent (même moment ou après), subjonctif passé (avant)"},
  {"notion": "Vérité générale", "essentiel": "Elle reste au présent, même après une principale au passé"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "La principale est au passé. Choisis le temps correct de la subordonnée.",
    "donnees": {"questions": [
      {"q": "Je croyais qu’il (dormir) déjà. (en même temps)", "choix": ["dort", "dormait", "dormira"]},
      {"q": "Elle a annoncé qu’elle (venir) le lendemain. (après)", "choix": ["viendra", "viendrait", "vient"]},
      {"q": "Nous savions qu’il (partir) la veille. (avant)", "choix": ["est parti", "était parti", "partira"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. dormait : simultanéité, imparfait. 2. viendrait : postériorité, conditionnel présent. 3. était parti : antériorité, plus-que-parfait.",
    "indice": "Avec une principale au passé : plus-que-parfait (avant), imparfait (pendant), conditionnel (après)."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Mets la phrase « Je pense qu’il a raison » au passé. Relie chaque phrase au présent à sa transposition au passé.",
    "donnees": {
      "gauche": ["Je pense qu’il a raison.", "Je pense qu’il a eu raison.", "Je pense qu’il aura raison."],
      "droite": ["Je pensais qu’il aurait raison.", "Je pensais qu’il avait raison.", "Je pensais qu’il avait eu raison."]
    },
    "reponse": {
      "Je pense qu’il a raison.": "Je pensais qu’il avait raison.",
      "Je pense qu’il a eu raison.": "Je pensais qu’il avait eu raison.",
      "Je pense qu’il aura raison.": "Je pensais qu’il aurait raison."
    },
    "corrige": "Présent → imparfait ; passé composé → plus-que-parfait ; futur → conditionnel présent.",
    "indice": "Chaque temps de la subordonnée « recule » d’un cran vers le passé."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "« Nous savions qu’il est parti » respecte la concordance des temps.",
      "« Le professeur a expliqué que l’eau bout à 100 °C » est correct.",
      "« Je voulais qu’il vînt » est au plus-que-parfait du subjonctif.",
      "Dans la langue courante, on dit « Je voulais qu’il vienne »."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : après une principale au passé, l’antériorité demande le plus-que-parfait : « qu’il était parti ». 2. Vrai : c’est une vérité générale, elle reste au présent. 3. Faux : « vînt » est à l’imparfait du subjonctif. 4. Vrai.",
    "indice": "Une vérité générale échappe à la concordance."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la forme correcte du verbe.",
    "donnees": {"questions": [
      {"q": "J’étais heureux qu’il (réussir) son examen la semaine précédente.", "choix": ["réussisse", "ait réussi", "réussirait"]},
      {"q": "Ma mère exige que je (rentrer) avant la nuit.", "choix": ["rentre", "sois rentré", "rentrerai"]},
      {"q": "Si tu avais écouté, tu (comprendre).", "choix": ["comprendrais", "aurais compris", "comprendras"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. ait réussi : subjonctif passé, action antérieure. 2. rentre : subjonctif présent, action postérieure. 3. aurais compris : si + plus-que-parfait, conditionnel passé.",
    "indice": "Au subjonctif, l’action antérieure se met au subjonctif passé."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Réécris ce passage au passé, en commençant par « Hier, ma grand-mère m’a raconté que… » : « Ma grand-mère me raconte que son village est au bord du fleuve, qu’elle y a grandi et qu’elle y retournera un jour. Elle dit aussi que le fleuve se jette dans l’océan Atlantique. »",
    "donnees": null,
    "reponse": null,
    "corrige": "« Hier, ma grand-mère m’a raconté que son village était au bord du fleuve, qu’elle y avait grandi et qu’elle y retournerait un jour. Elle a dit aussi que le fleuve se jette dans l’océan Atlantique. » Simultanéité : imparfait (était). Antériorité : plus-que-parfait (avait grandi). Postériorité : conditionnel présent (retournerait). Vérité générale : présent conservé (se jette).",
    "indice": "Pour chaque subordonnée, demande-toi si l’action est avant, pendant ou après le moment où elle raconte."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« La concordance des temps ») ; exercices de conjugaison du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié. Nomad donne « Nous savions qu’il est parti » comme exemple d’antériorité ; c’est une faute de concordance, reprise ici comme phrase à corriger (exercice 3).

## Points à vérifier

```json
[
  "L’imparfait et le plus-que-parfait du subjonctif sont-ils à conjuguer en 4ème, ou seulement à reconnaître ?",
  "La concordance après « si » est-elle revue dans cette leçon ou seulement dans celle sur la subordonnée de condition ?"
]
```
