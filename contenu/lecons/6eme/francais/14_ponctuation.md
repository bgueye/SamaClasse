# La ponctuation : les points et la virgule (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 14 « La ponctuation : les points et la virgule » (`chapitre_id` 893)
- Statut prévu : `a_verifier`

## Titre

La ponctuation : les points et la virgule

## Objectifs

- Connaître le rôle des différents points
- Savoir quels signes sont suivis d’une majuscule ou d’une minuscule
- Employer la virgule dans une énumération et pour isoler un groupe
- Ponctuer correctement un court texte

## Introduction

« Mange, Awa ! » et « Mange Awa ! » : une simple virgule change tout. Dans la première phrase, on parle à Awa ; dans la seconde… on propose de la manger ! La **ponctuation** rend le texte clair et lui donne son sens.

## Corps

## 1. Les points qui terminent une phrase

Ils sont suivis d’une **majuscule**.

| Signe | Rôle | Exemple |
| --- | --- | --- |
| point (.) | termine une phrase déclarative ou impérative | J’apprends ma leçon. Elle est importante. |
| point d’interrogation (?) | termine une question directe | As-tu fait tes exercices ? |
| point d’exclamation (!) | termine une phrase exclamative ou un ordre fort | Qu’il est généreux ! Sors d’ici ! |
| points de suspension (…) | toujours trois ; la phrase est inachevée, ou on laisse deviner | Chers invités, comprenez notre joie de… |

Les points de suspension peuvent aussi être suivis d’une minuscule quand la phrase continue : *Il hésita… puis il partit.*

## 2. Les signes à l’intérieur de la phrase

Ils sont suivis d’une **minuscule**.

| Signe | Rôle | Exemple |
| --- | --- | --- |
| deux-points (:) | annoncent une explication, une énumération ou une citation | Je mange : j’ai faim. — Les points cardinaux sont : le nord, le sud, l’est et l’ouest. — On dit souvent : « Qui vole un œuf vole un bœuf. » |
| point-virgule (;) | sépare deux propositions liées par le sens | Le chaton miaule ; sa mère l’a abandonné. |

Après les deux-points qui ouvrent une citation, on met des guillemets et une majuscule.

## 3. La virgule

Elle marque une **petite pause**. On l’emploie pour :

| Emploi | Exemple |
| --- | --- |
| séparer les éléments d’une énumération (sauf devant le dernier, précédé de « et ») | Elle a acheté du gombo, du manioc, de l’oseille et du piment. |
| isoler un complément circonstanciel placé en début de phrase | Demain, nous irons à Ngor. |
| isoler une subordonnée placée en tête | Quand je travaille, je me concentre. |
| isoler le nom de la personne à qui l’on parle | Awa, viens ici ! |
| isoler une explication (apposition) | Dakar, la capitale, compte beaucoup d’habitants. |

**Attention** : on ne met **jamais** de virgule entre le sujet et le verbe : *Les élèves de la classe de 6ème(,) sont sortis.*

## À retenir

```json
[
  {"notion": "Points de fin de phrase", "essentiel": "Point, point d’interrogation, point d’exclamation, points de suspension : majuscule après"},
  {"notion": "Deux-points", "essentiel": "Explication, énumération ou citation ; minuscule après (sauf citation)"},
  {"notion": "Point-virgule", "essentiel": "Sépare deux propositions liées par le sens ; minuscule après"},
  {"notion": "Virgule", "essentiel": "Énumération, complément ou subordonnée en tête, personne à qui l’on parle"},
  {"notion": "Interdit", "essentiel": "Pas de virgule entre le sujet et le verbe"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis le signe qui termine la phrase.",
    "donnees": {"questions": [
      {"q": "À quelle heure commence le cours", "choix": [".", "?", "!"]},
      {"q": "Quelle belle journée", "choix": ["?", ".", "!"]},
      {"q": "Le soleil se lève à l’est", "choix": [".", "?", "…"]}
    ]},
    "reponse": [1, 2, 0],
    "corrige": "1. ? : c’est une question. 2. ! : on exprime un sentiment. 3. . : c’est une phrase déclarative.",
    "indice": "Question, sentiment ou information ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Les points de suspension sont toujours au nombre de trois.", "Après un point-virgule, on met une majuscule.", "On peut mettre une virgule entre le sujet et le verbe.", "Les deux-points peuvent annoncer une énumération."]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai. 2. Faux : la phrase continue, on met une minuscule. 3. Faux : jamais de virgule entre le sujet et son verbe. 4. Vrai : « Il y a trois couleurs : vert, jaune, rouge. »",
    "indice": "Le point-virgule ne termine pas la phrase."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase à l’emploi de la virgule qu’elle illustre.",
    "donnees": {"gauche": ["J’ai vu des chèvres, des moutons et des ânes.", "Le soir, les pêcheurs rentrent.", "Moussa, ferme la porte !", "Gorée, une île célèbre, attire les touristes."], "droite": ["personne à qui l’on parle", "explication (apposition)", "énumération", "complément en début de phrase"]},
    "reponse": {"J’ai vu des chèvres, des moutons et des ânes.": "énumération", "Le soir, les pêcheurs rentrent.": "complément en début de phrase", "Moussa, ferme la porte !": "personne à qui l’on parle", "Gorée, une île célèbre, attire les touristes.": "explication (apposition)"},
    "corrige": "Énumération : chèvres, moutons, ânes. Complément en tête : « Le soir ». Personne à qui l’on parle : « Moussa ». Apposition : « une île célèbre » explique « Gorée ».",
    "indice": "Que sépare chaque virgule ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Récris ces phrases avec la ponctuation qui convient, dans l’ordre : demain nous irons au champ — maman a acheté du riz du poisson et des légumes — où as-tu mis ton cartable",
    "donnees": null,
    "reponse": ["Demain, nous irons au champ.", "Maman a acheté du riz, du poisson et des légumes.", "Où as-tu mis ton cartable ?"],
    "corrige": "« Demain, nous irons au champ. » (virgule après le complément en tête) ; « Maman a acheté du riz, du poisson et des légumes. » (virgules de l’énumération, pas devant « et ») ; « Où as-tu mis ton cartable ? » (question). N’oublie pas la majuscule au début.",
    "indice": "Majuscule au début, signe à la fin, virgules à l’intérieur."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Ponctue ce petit texte et ajoute les majuscules : « le maître entra dans la classe les élèves se levèrent asseyez-vous dit-il aujourd’hui nous allons étudier la ponctuation la virgule le point et les deux-points »",
    "donnees": null,
    "reponse": null,
    "corrige": "« Le maître entra dans la classe. Les élèves se levèrent. « Asseyez-vous ! » dit-il. « Aujourd’hui, nous allons étudier la ponctuation : la virgule, le point et les deux-points. » » D’autres ponctuations justes sont possibles (par exemple un point-virgule entre les deux premières phrases).",
    "indice": "Repère les phrases, les paroles, le complément en tête et l’énumération."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « La ponctuation : les points et la virgule ».
- Rédaction originale, aucun passage recopié ; le classement des points suivis d’une majuscule ou d’une minuscule et les emplois de la virgule suivent la source.
- Erreurs de la source non reprises : « j’ai fin » (pour « j’ai faim »), un point-virgule mal placé dans la définition du point. La source range les points de suspension parmi les signes suivis d’une majuscule seulement ; la leçon précise qu’ils peuvent être suivis d’une minuscule.
- Ajouts sans source : la virgule devant le nom de la personne à qui l’on parle, l’apposition, l’interdiction de la virgule entre sujet et verbe.

## Points à vérifier

```json
[
  "Le cahier présente-t-il l’apposition dès la 6ème ?",
  "L’exemple « Mange, Awa ! / Mange Awa ! » convient-il à la classe ?"
]
```
