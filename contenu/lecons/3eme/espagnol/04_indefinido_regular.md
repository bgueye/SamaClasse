# Passé simple des verbes réguliers (3ème, espagnol)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, espagnol, n° 4 « Passé simple des verbes réguliers » (`chapitre_id` 431, statut `source`)
- Statut prévu : `a_verifier`

## Titre

El pretérito indefinido de los verbos regulares

## Objectifs

- Conjuguer les verbes réguliers au pretérito indefinido
- Appliquer les changements d’orthographe (-car, -gar, -zar, i → y)
- Employer l’indefinido avec les marqueurs de temps
- Raconter des actions passées

## Introduction

Le **pretérito indefinido** correspond au passé simple français, mais il est bien plus utilisé : c’est le temps du **récit** et des actions **terminées** dans le passé. *Ayer **visité** a mi abuela* : « Hier, j’ai rendu visite à ma grand-mère ».

## Corps

## I. Terminaciones

| Pronombre | -AR (hablar) | -ER (comer) | -IR (vivir) |
|---|---|---|---|
| yo | habl**é** | com**í** | viv**í** |
| tú | habl**aste** | com**iste** | viv**iste** |
| él, ella, usted | habl**ó** | com**ió** | viv**ió** |
| nosotros | habl**amos** | com**imos** | viv**imos** |
| vosotros | habl**asteis** | com**isteis** | viv**isteis** |
| ellos, ustedes | habl**aron** | com**ieron** | viv**ieron** |

> Les verbes en **-er** et **-ir** ont les **mêmes** terminaisons.

> **Attention à l’accent** : *hablo* (je parle, présent) ≠ *habló* (il a parlé). À la 1re personne du pluriel, les verbes en -ar et -ir ont la même forme qu’au présent : *hablamos, vivimos* ; le contexte indique le temps.

## II. Cambios ortográficos

Pour garder le même son, certains verbes changent d’orthographe à la **1re personne du singulier** :

- **-car → -qué** : buscar → *busqué*, tocar → *toqué*, sacar → *saqué*
- **-gar → -gué** : llegar → *llegué*, jugar → *jugué*, pagar → *pagué*
- **-zar → -cé** : empezar → *empecé*, cruzar → *crucé*

Pour les verbes **-eer, -uir**, le **i** devient **y** aux 3es personnes : leer → *leyó, leyeron* ; oír → *oyó, oyeron* ; construir → *construyó, construyeron*.

## III. Uso

L’indefinido exprime une action **ponctuelle et terminée**, dans une **période terminée**. Marqueurs : *ayer, anteayer, anoche, el lunes pasado, la semana pasada, el año pasado, en 1960, hace tres días, un día*.

- *Senegal **ganó** la Copa de África en 2022.*
- *Anoche **cenamos** en casa de mis tíos.*
- *Mi hermano **nació** en 2012.*

## À retenir

```json
[
  {"notion": "Verbes en -ar", "essentiel": "-é, -aste, -ó, -amos, -asteis, -aron : hablé, habló"},
  {"notion": "Verbes en -er et -ir", "essentiel": "-í, -iste, -ió, -imos, -isteis, -ieron : comí, vivió"},
  {"notion": "Orthographe", "essentiel": "Busqué, llegué, empecé ; leyó, oyó, construyó"},
  {"notion": "Accent", "essentiel": "Hablo (présent) ≠ habló (passé)"},
  {"notion": "Emploi", "essentiel": "Action terminée, période terminée : ayer, anoche, el año pasado, hace dos días"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Conjuga en pretérito indefinido.\n\n1. yo (hablar)\n2. él (comer)\n3. nosotros (vivir)\n4. tú (trabajar)\n5. ellos (escribir)\n\nEscribe las cinco formas.",
    "donnees": null,
    "reponse": ["hablé", "comió", "vivimos", "trabajaste", "escribieron"],
    "corrige": "1. hablé. 2. comió. 3. vivimos. 4. trabajaste. 5. escribieron.",
    "indice": "Relis le tableau des terminaisons."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Escribe la forma de « yo » en pretérito indefinido, en este orden: buscar, llegar, empezar, jugar, tocar.",
    "donnees": null,
    "reponse": ["busqué", "llegué", "empecé", "jugué", "toqué"],
    "corrige": "busqué ; llegué ; empecé ; jugué ; toqué.",
    "indice": "-car → -qué ; -gar → -gué ; -zar → -cé."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Elige la forma correcta.",
    "donnees": {"questions": [
      {"q": "Ayer mi madre ___ (preparar) un yassa delicioso.", "choix": ["prepara", "preparó", "preparo"]},
      {"q": "Anoche nosotros ___ (cenar) en casa de mis tíos.", "choix": ["cenamos", "cenimos", "cenábamos"]},
      {"q": "El año pasado Ibrahima ___ (leer) diez libros.", "choix": ["leió", "leyó", "lee"]},
      {"q": "Yo ___ (llegar) tarde a clase el lunes pasado.", "choix": ["llegé", "llegué", "llegó"]}
    ]},
    "reponse": [1, 0, 1, 1],
    "corrige": "1. preparó. 2. cenamos. 3. leyó (i → y). 4. llegué (-gar → -gué).",
    "indice": "Attention aux changements d’orthographe."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "¿Verdadero o falso?",
    "donnees": {"affirmations": [
      "« Hablo » y « habló » significan lo mismo.",
      "Los verbos en -er y en -ir tienen las mismas terminaciones en el indefinido.",
      "La forma de « yo » del verbo « pagar » es « pagué ».",
      "El indefinido se usa con « hoy » y « esta semana »."
    ]},
    "reponse": [false, true, true, false],
    "corrige": "1. Faux : hablo = je parle ; habló = il a parlé. 2. Vrai. 3. Vrai. 4. Faux : avec hoy et esta semana, on emploie le pretérito perfecto.",
    "indice": "Relis l’encadré sur l’accent et la partie III."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Cuenta tu último día de vacaciones en cinco frases, con verbos regulares en pretérito indefinido (por ejemplo: levantarse, desayunar, visitar, comer, bailar, volver).",
    "donnees": null,
    "reponse": null,
    "corrige": "Ejemplo: « El último día de vacaciones me levanté tarde. Desayuné pan con mantequilla. Por la tarde visité a mis primos en Rufisque. Comimos juntos y bailamos en el patio. Volví a casa muy contento. » Vérifie les terminaisons : -é, -ó, -amos.",
    "indice": "Utilise yo (-é, -í) et nosotros (-amos, -imos)."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Passé simple des verbes réguliers »), matière marquée « programme français » ; RAE, Diccionario panhispánico de dudas.
- Rédaction originale, aucun passage recopié. Le fait cité (victoire du Sénégal à la Coupe d’Afrique 2022) est vérifiable.

## Points à vérifier

```json
[
  "Les changements d’orthographe (busqué, leyó) sont-ils vus dans ce chapitre en 3ème ?"
]
```
