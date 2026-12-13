# Passé simple des verbes réguliers (4ème, espagnol)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, espagnol, n° 4 « Passé simple des verbes réguliers » (`chapitre_id` 110, statut `source`)
- Statut prévu : `a_verifier`

## Titre

El pretérito indefinido de los verbos regulares

## Objectifs

- Conjuguer les verbes réguliers au pretérito indefinido
- Placer les accents écrits de yo et de él
- Connaître les changements d’orthographe (llegué, saqué, empecé, leyó)
- Raconter une action passée et terminée

## Introduction

« Hier, j’ai joué au football », « L’an dernier, nous avons visité Gorée » : pour raconter une action **passée et terminée**, l’espagnol emploie très souvent le **pretérito indefinido**, qu’on appelle aussi passé simple. En français, on le traduit le plus souvent par le **passé composé**.

## Corps

## I. La conjugación

On enlève **-ar**, **-er** ou **-ir** et on ajoute les terminaisons. Les verbes en **-er** et en **-ir** ont les **mêmes** terminaisons.

| Pronombre | Hablar | Comer | Vivir |
|---|---|---|---|
| yo | hablé | comí | viví |
| tú | hablaste | comiste | viviste |
| él, ella, usted | habló | comió | vivió |
| nosotros | hablamos | comimos | vivimos |
| vosotros | hablasteis | comisteis | vivisteis |
| ellos, ellas, ustedes | hablaron | comieron | vivieron |

> **L’accent écrit** se trouve seulement à **yo** et à **él** : *hablé, habló ; comí, comió*. Il change le sens : *hablo* (je parle) n’est pas *habló* (il a parlé).

> À **nosotros**, les verbes en -ar et en -ir ont la même forme au présent et au passé : *hablamos*, *vivimos*. C’est le contexte qui aide : *Ayer **hablamos** con el director.* (Hier, nous avons parlé avec le directeur.)

## II. Cuándo se usa

Le pretérito indefinido raconte une action **terminée**, à un **moment précis** du passé, qui n’a plus de lien avec le présent.

- ***Ayer jugué** al fútbol.* (Hier, j’ai joué au football.)
- ***El año pasado visitamos** la isla de Gorea.* (L’an dernier, nous avons visité l’île de Gorée.)
- *Mi abuelo **nació** en 1950.* (Mon grand-père est né en 1950.)

Mots qui l’annoncent : *ayer* (hier), *anoche* (hier soir), *anteayer* (avant-hier), *el lunes pasado* (lundi dernier), *el año pasado* (l’an dernier), *hace dos días* (il y a deux jours), *en 2020*.

## III. Cambios ortográficos (pour garder le son)

Certains verbes réguliers changent une lettre à **yo**, pour garder la prononciation du radical :

| Verbes en | Changement | Exemple |
|---|---|---|
| -car | c → **qu** | sacar → **saqué**, sacaste, sacó… |
| -gar | g → **gu** | llegar → **llegué**, llegaste, llegó… |
| -zar | z → **c** | empezar → **empecé**, empezaste, empezó… |

Les verbes **leer, creer, oír, caer** prennent un **y** à la 3e personne : *leer* → ***leyó, leyeron*** ; *oír* → ***oyó, oyeron***. Les autres formes portent un accent sur le i : *leí, leíste, leímos, leísteis*.

## À retenir

```json
[
  {"notion": "-ar", "essentiel": "-é, -aste, -ó, -amos, -asteis, -aron : hablé, habló, hablaron"},
  {"notion": "-er et -ir", "essentiel": "-í, -iste, -ió, -imos, -isteis, -ieron : comí, vivió, comieron"},
  {"notion": "Accents", "essentiel": "Seulement à yo et à él : hablé, habló (hablo = je parle)"},
  {"notion": "Usage", "essentiel": "Action passée, terminée et datée : ayer jugué, el año pasado visitamos"},
  {"notion": "Orthographe", "essentiel": "Saqué, llegué, empecé ; leyó, leyeron, oyó"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Conjugue au pretérito indefinido, dans l’ordre : yo (cantar) ; tú (beber) ; ella (escribir) ; nosotros (comer) ; ellos (trabajar).",
    "donnees": null,
    "reponse": ["canté", "bebiste", "escribió", "comimos", "trabajaron"],
    "corrige": "canté ; bebiste ; escribió ; comimos ; trabajaron.",
    "indice": "Les verbes en -er et en -ir ont les mêmes terminaisons."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Elige la forma correcta.",
    "donnees": {"questions": [
      {"q": "Ayer mi hermano ___ (llegar) tarde a casa.", "choix": ["llego", "llegó", "llegué"]},
      {"q": "Anoche yo ___ (llegar) a las diez.", "choix": ["llegé", "llegué", "llegó"]},
      {"q": "El sábado pasado nosotros ___ (bailar) en la boda.", "choix": ["bailamos", "bailemos", "bailaron"]},
      {"q": "Mis padres ___ (leer) el periódico.", "choix": ["leieron", "leyeron", "leeron"]}
    ]},
    "reponse": [1, 1, 0, 1],
    "corrige": "1. llegó : 3e personne, accent sur le o. 2. llegué : g → gu devant é. 3. bailamos : même forme qu’au présent, le contexte (el sábado pasado) indique le passé. 4. leyeron : le i devient y entre deux voyelles.",
    "indice": "« Llego » sans accent veut dire « j’arrive »."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase à sa traduction.",
    "donnees": {
      "gauche": ["Compré pan.", "Compró pan.", "Compro pan.", "Compramos pan ayer."],
      "droite": ["J’achète du pain.", "Nous avons acheté du pain hier.", "Il a acheté du pain.", "J’ai acheté du pain."]
    },
    "reponse": {
      "Compré pan.": "J’ai acheté du pain.",
      "Compró pan.": "Il a acheté du pain.",
      "Compro pan.": "J’achète du pain.",
      "Compramos pan ayer.": "Nous avons acheté du pain hier."
    },
    "corrige": "Compré : yo, passé. Compró : él, passé. Compro : yo, présent (sans accent). Compramos… ayer : nosotros, passé grâce à « ayer ».",
    "indice": "Regarde l’accent et la dernière lettre."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "¿Verdadero o falso?",
    "donnees": {"affirmations": [
      "La forme yo de « sacar » est « saqué ».",
      "« Vivimos » peut être au présent ou au pretérito indefinido.",
      "La forme él de « comer » est « comío ».",
      "« Hace dos días » annonce souvent un pretérito indefinido."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : c → qu devant é. 2. Vrai : même forme, le contexte tranche. 3. Faux : comió. 4. Vrai : il y a deux jours, action datée.",
    "indice": "Pour -er et -ir, la 3e personne se termine par -ió."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Raconte en espagnol, en cinq phrases, ce que tu as fait le week-end dernier. Emploie au moins cinq verbes réguliers différents au pretérito indefinido, dont un verbe en -gar ou en -car à la forme yo.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « El sábado pasado me levanté temprano. Ayudé a mi madre en la cocina. Por la tarde, jugué al fútbol con mis amigos en la playa. Luego, comí un buen thieboudienne. El domingo, escribí una carta a mi prima. » Verbes : levanté, ayudé, jugué (g → gu), comí, escribí.",
    "indice": "Commence par un mot de temps : el sábado pasado, ayer, el domingo…"
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Passé simple des verbes réguliers »), matière marquée « programme français » ; RAE, Diccionario panhispánico de dudas.
- Rédaction originale, aucun passage recopié. Non repris de Nomad : la forme « ríeron », fautive (on écrit « rieron »). Le même chapitre existe en 3ème (leçon 128).

## Points à vérifier

```json
[
  "Les verbes en -ir qui changent de voyelle à la 3e personne (pedir → pidió, dormir → durmió), présentés par Nomad dans ce chapitre, sont-ils au programme de 4ème ? Je les ai laissés de côté, car ce ne sont pas des verbes réguliers.",
  "Le cahier appelle-t-il ce temps « passé simple », « pretérito indefinido » ou « pretérito perfecto simple » ?"
]
```
