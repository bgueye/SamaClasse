# Jours, mois, années et heures (5ème, espagnol)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, espagnol, n° 4 « Jours, mois, années et heures » (`chapitre_id` 730)
- Statut prévu : `a_verifier`

## Titre

Los días, los meses, los años y la hora

## Objectifs

- Dire les jours de la semaine et les mois de l’année
- Dire la date et lire une année
- Demander et dire l’heure
- Situer un moment de la journée

## Introduction

« ¿Qué día es hoy? — Hoy es **lunes, 4 de abril**. » « ¿Qué hora es? — **Son las ocho y media**. » Pour organiser sa journée, fixer un rendez-vous ou raconter un souvenir, il faut savoir dire les jours, les mois, les dates et l’heure.

## Corps

## I. Los días de la semana

| Español | Français |
|---|---|
| lunes | lundi |
| martes | mardi |
| miércoles | mercredi |
| jueves | jeudi |
| viernes | vendredi |
| sábado | samedi |
| domingo | dimanche |

- Les jours sont **masculins** et s’écrivent **sans majuscule**.
- *Hoy es lunes.* (Aujourd’hui, c’est lundi.)
- **el** + jour = ce jour-là : *El sábado voy al mercado.* (Samedi, je vais au marché.)
- **los** + jour = chaque semaine : *Los viernes tengo clase de español.* (Le vendredi, j’ai cours d’espagnol.)

## II. Los meses del año

enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre, diciembre.

- Les mois s’écrivent **sans majuscule**.
- **en** + mois : *Mi cumpleaños es en mayo.* (Mon anniversaire est en mai.) *En agosto llueve mucho en Senegal.* (En août, il pleut beaucoup au Sénégal.)

## III. La fecha y el año

- **el** + jour + **de** + mois + **de** + année : *el 4 de abril de 2026* (le 4 avril 2026).
- Le 1er du mois : *el uno* ou *el primero de enero*.
- Demander la date : *¿Qué día es hoy?* ou *¿Cuál es la fecha de hoy?* — *Hoy es el 20 de diciembre.*
- **Lire une année** : comme un nombre ordinaire.
  - 1960 : *mil novecientos sesenta*
  - 2000 : *dos mil*
  - 2026 : *dos mil veintiséis*
- *Senegal es independiente desde el 4 de abril de 1960.* (Le Sénégal est indépendant depuis le 4 avril 1960.)

## IV. La hora

**Demander l’heure** : *¿Qué hora es?* (Quelle heure est-il ?)

- 1 h : *Es **la** una.* — à partir de 2 h : *Son **las** dos, son las cinco.*
- Minutes après l’heure : **y** — *Son las tres y diez.* (3 h 10)
- Le quart : **y cuarto** — *Son las cuatro y cuarto.* (4 h 15)
- La demie : **y media** — *Son las cinco y media.* (5 h 30)
- Minutes avant l’heure suivante : **menos** — *Son las seis menos cuarto.* (5 h 45) *Son las nueve menos diez.* (8 h 50)
- Midi : *Son las doce* ou *Es mediodía* ; minuit : *Es medianoche*.

**Dire à quelle heure** a lieu une action : **a la / a las** — *¿A qué hora empieza la clase? — A las ocho.* (À quelle heure commence le cours ? — À huit heures.)

**Les moments de la journée** :

- *de la mañana* (du matin) : *Son las siete de la mañana.*
- *de la tarde* (de l’après-midi) : *Son las cuatro de la tarde.*
- *de la noche* (du soir) : *Son las diez de la noche.*

> **Attention** : *la mañana* = le matin ; *mañana* (sans article) = demain. *Mañana por la mañana* = demain matin.

## V. Palabras útiles

*hoy* (aujourd’hui), *ayer* (hier), *mañana* (demain), *la semana* (la semaine), *el fin de semana* (le week-end), *el mes* (le mois), *el año* (l’année).

## À retenir

```json
[
  {"notion": "Jours", "essentiel": "lunes, martes, miércoles, jueves, viernes, sábado, domingo ; sans majuscule"},
  {"notion": "El ou los", "essentiel": "El sábado (ce samedi) ; los sábados (chaque samedi)"},
  {"notion": "Date", "essentiel": "el 4 de abril de 2026 ; en mayo (en mai)"},
  {"notion": "Heure", "essentiel": "Es la una ; son las dos ; y cuarto, y media, menos cuarto"},
  {"notion": "À quelle heure ?", "essentiel": "¿A qué hora…? — A las ocho"},
  {"notion": "Mañana", "essentiel": "la mañana = le matin ; mañana = demain"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mot espagnol à sa traduction.",
    "donnees": {"gauche": ["miércoles", "sábado", "febrero", "julio", "ayer"], "droite": ["hier", "juillet", "février", "samedi", "mercredi"]},
    "reponse": {"miércoles": "mercredi", "sábado": "samedi", "febrero": "février", "julio": "juillet", "ayer": "hier"},
    "corrige": "miércoles : mercredi ; sábado : samedi ; febrero : février ; julio : juillet ; ayer : hier.",
    "indice": "Relis les listes des jours et des mois."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quelle heure est-il ? Choisis la bonne phrase.",
    "donnees": {"questions": [
      {"q": "1 h 00", "choix": ["Son las una.", "Es la una.", "Es las una."]},
      {"q": "3 h 15", "choix": ["Son las tres y cuarto.", "Son las tres y media.", "Son las tres menos cuarto."]},
      {"q": "6 h 30", "choix": ["Son las seis y cuarto.", "Son las seis y media.", "Son las siete menos media."]},
      {"q": "8 h 45", "choix": ["Son las ocho y cuarto.", "Son las nueve menos cuarto.", "Son las ocho menos cuarto."]}
    ]},
    "reponse": [1, 0, 1, 1],
    "corrige": "1. Es la una : singulier pour une heure. 2. y cuarto : et quart. 3. y media : et demie. 4. Son las nueve menos cuarto : on part de l’heure suivante (8 h 45 = 9 h moins le quart).",
    "indice": "Pour 45 minutes, on dit « l’heure suivante menos cuarto »."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Écris dans l’ordre ces dates en espagnol, en toutes lettres pour le mois : le 4 avril ; le 25 décembre ; le 6 juin ; le 14 février.",
    "donnees": null,
    "reponse": ["el 4 de abril", "el 25 de diciembre", "el 6 de junio", "el 14 de febrero"],
    "corrige": "el 4 de abril ; el 25 de diciembre ; el 6 de junio ; el 14 de febrero.",
    "indice": "Modèle : el + chiffre + de + mois (sans majuscule)."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "En espagnol, les jours et les mois prennent une majuscule.",
      "« Los lunes juego al fútbol » veut dire « Le lundi (chaque lundi), je joue au football ».",
      "« Mañana por la mañana » veut dire « demain matin ».",
      "2026 se lit « dos mil veintiséis »."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : ils s’écrivent sans majuscule. 2. Vrai : los + jour exprime une habitude. 3. Vrai : mañana (demain) + por la mañana (le matin). 4. Vrai.",
    "indice": "Relis la remarque sur « mañana »."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Écris en espagnol ton emploi du temps d’une journée d’école, en 5 phrases : le jour et la date, puis quatre actions avec leur heure (« A las … »). Utilise au moins une fois « y media » ou « menos cuarto » et un moment de la journée (de la mañana, de la tarde, de la noche).",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Hoy es martes, 20 de diciembre. Me levanto a las seis y media de la mañana. Las clases empiezan a las ocho. Vuelvo a casa a la una y cuarto. Por la noche, ceno a las ocho menos cuarto. » Vérifie : a la una / a las + heure, y / menos pour les minutes, jours et mois sans majuscule.",
    "indice": "Pense à : levantarse, ir al colegio, comer, hacer los deberes, cenar."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 5e Sénégal (« Jours, mois, années et heures », rubrique « Ma boîte à outils »), matière marquée « programme français » ; RAE, Diccionario panhispánico de dudas.
- Rédaction originale, aucun passage recopié. Ajouts sans source : la lecture des années (le titre l’annonce, la source ne l’explique pas), el uno / el primero, midi et minuit, « a las » pour l’heure d’une action, la remarque sur mañana / la mañana, la différence el sábado / los sábados.
- Non repris : « Ayer fue lunes » et « Mañana será miércoles », qui emploient le passé simple et le futur de ser sans les expliquer.

## Points à vérifier

```json
[
  "Le cahier écrit-il les dates avec le chiffre (el 4 de abril) ou en toutes lettres (el cuatro de abril) ?",
  "L’exemple « En agosto llueve mucho en Senegal » remplace celui de la source (« En diciembre hace frío », pensé pour l’Europe) : convient-il ?"
]
```
