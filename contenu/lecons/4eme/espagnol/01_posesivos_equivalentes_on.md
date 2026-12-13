# Les possessifs et les équivalents de « on » (4ème, espagnol)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, espagnol, n° 1 « Les possessifs et les équivalents de « on » » (`chapitre_id` 107, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Los posesivos y los equivalentes de « on »

## Objectifs

- Employer les possessifs placés avant le nom (mi, tu, su…)
- Employer les possessifs placés après le nom ou après le verbe (mío, tuyo, suyo…)
- Lever l’ambiguïté de « su »
- Traduire « on » de plusieurs façons

## Introduction

« Mon frère », « c’est à moi », « on parle espagnol » : ces expressions de tous les jours ne se traduisent pas mot à mot en espagnol. Les possessifs ont **deux formes** selon leur place, et le pronom « on » **n’existe pas** : l’espagnol le remplace par d’autres tournures.

## Corps

## I. Los posesivos antes del nombre

Ils se placent **devant le nom**, **sans article**, et s’accordent avec la **chose possédée**.

| Possesseur | Un objet | Plusieurs objets | Français |
|---|---|---|---|
| yo | mi | mis | mon, ma / mes |
| tú | tu | tus | ton, ta / tes |
| él, ella, usted | su | sus | son, sa / ses |
| nosotros | nuestro, nuestra | nuestros, nuestras | notre / nos |
| vosotros | vuestro, vuestra | vuestros, vuestras | votre / vos |
| ellos, ellas, ustedes | su | sus | leur / leurs |

- *Mi padre es pescador.* (Mon père est pêcheur.) — *Mis hermanas van al colegio.* (Mes sœurs vont au collège.)
- *Nuestra casa está en Thiès.* (Notre maison est à Thiès.)

> On dit *mi libro* (mon livre), jamais « el mi libro ».

**« Su » a plusieurs sens** : son, sa, leur, et aussi votre quand on vouvoie (usted, ustedes). En cas de doute, on précise avec **de + pronom** : *su coche* → *el coche **de él**, el coche **de ella**, el coche **de usted***.

## II. Los posesivos después del nombre o del verbo

Ils se placent **après le nom**, **après le verbe ser**, ou **après un article** (ils remplacent alors le nom). Ils s’accordent en **genre** et en **nombre**.

| Possesseur | Formes | Français |
|---|---|---|
| yo | mío, mía, míos, mías | à moi, le mien |
| tú | tuyo, tuya, tuyos, tuyas | à toi, le tien |
| él, ella, usted | suyo, suya, suyos, suyas | à lui, à elle, le sien |
| nosotros | nuestro, nuestra, nuestros, nuestras | à nous, le nôtre |
| vosotros | vuestro, vuestra, vuestros, vuestras | à vous, le vôtre |
| ellos, ellas, ustedes | suyo, suya, suyos, suyas | à eux, le leur |

- Après le nom : *un amigo **mío*** (un de mes amis).
- Après *ser* : *Este cuaderno es **mío**.* (Ce cahier est à moi.)
- Avec l’article : *Tu mochila es azul; **la mía** es roja.* (Ton sac est bleu ; le mien est rouge.)

## III. Los equivalentes de « on »

1. **Se + verbe à la 3e personne.** C’est la forme la plus courante. Le verbe s’accorde avec le nom qui suit.
   - *En Senegal **se habla** wolof y francés.* (Au Sénégal, on parle wolof et français.)
   - *Aquí **se venden** mangos.* (Ici, on vend des mangues.) — pluriel, car *mangos* est au pluriel.
2. **La 3e personne du pluriel**, quand on ne sait pas qui fait l’action et que celui qui parle n’est **pas** concerné.
   - ***Llaman** a la puerta.* (On frappe à la porte.) — ***Dicen** que va a llover.* (On dit qu’il va pleuvoir.)
3. **La 1re personne du pluriel**, quand « on » veut dire « nous ».
   - *En clase **hablamos** español.* (En classe, on parle espagnol.)
4. **Uno, una + 3e personne du singulier**, pour une idée générale où celui qui parle se sent concerné, surtout avec un verbe pronominal.
   - *Cuando hace calor, **uno se cansa** pronto.* (Quand il fait chaud, on se fatigue vite.)

## À retenir

```json
[
  {"notion": "Avant le nom", "essentiel": "Mi, tu, su, nuestro, vuestro, su (+ s au pluriel), sans article : mi libro, mis libros"},
  {"notion": "Après le nom ou le verbe", "essentiel": "Mío, tuyo, suyo, nuestro, vuestro, suyo : es mío, un amigo mío, la mía"},
  {"notion": "Accord", "essentiel": "Le possessif s’accorde avec la chose possédée, pas avec le possesseur"},
  {"notion": "Su", "essentiel": "Son, sa, leur ou votre ; on précise avec de él, de ella, de usted"},
  {"notion": "On", "essentiel": "Se habla, se venden ; llaman a la puerta ; hablamos (nous) ; uno se cansa"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Mets le possessif au pluriel, dans l’ordre : mi amigo ; tu cuaderno ; su hermana ; nuestra profesora ; vuestro libro.",
    "donnees": null,
    "reponse": ["mis amigos", "tus cuadernos", "sus hermanas", "nuestras profesoras", "vuestros libros"],
    "corrige": "mis amigos ; tus cuadernos ; sus hermanas ; nuestras profesoras ; vuestros libros.",
    "indice": "Le possessif prend un -s, comme le nom ; nuestro et vuestro gardent leur genre."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Elige el posesivo correcto.",
    "donnees": {"questions": [
      {"q": "Awa y yo vivimos en Dakar: ___ casa es grande.", "choix": ["nuestra", "su", "mi"]},
      {"q": "—¿Es tuyo este bolígrafo? —Sí, es ___.", "choix": ["mi", "mío", "el mi"]},
      {"q": "Moussa tiene dos perros: ___ perros son negros.", "choix": ["su", "sus", "suyos"]},
      {"q": "Mi bicicleta es azul y ___ es verde (la de ti).", "choix": ["tu", "la tuya", "tuya"]}
    ]},
    "reponse": [0, 1, 1, 1],
    "corrige": "1. nuestra : la maison est à nous (Awa et moi). 2. mío : après « es », forme longue. 3. sus : plusieurs chiens. 4. la tuya : le possessif remplace le nom « bicicleta ».",
    "indice": "Après le verbe ser ou avec un article, on emploie la forme longue (mío, tuyo…)."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Relie chaque phrase française à sa traduction.",
    "donnees": {
      "gauche": ["On vend du poisson au marché.", "On frappe à la porte.", "Au collège, on étudie l’espagnol (nous, les élèves).", "On dit que le professeur est malade."],
      "droite": ["Dicen que el profesor está enfermo.", "En el colegio estudiamos español.", "Se vende pescado en el mercado.", "Llaman a la puerta."]
    },
    "reponse": {
      "On vend du poisson au marché.": "Se vende pescado en el mercado.",
      "On frappe à la porte.": "Llaman a la puerta.",
      "Au collège, on étudie l’espagnol (nous, les élèves).": "En el colegio estudiamos español.",
      "On dit que le professeur est malade.": "Dicen que el profesor está enfermo."
    },
    "corrige": "Se vende : forme générale avec se. Llaman, dicen : 3e personne du pluriel, on ne sait pas qui. Estudiamos : « on » veut dire « nous ».",
    "indice": "Quand « on » veut dire « nous », on emploie la 1re personne du pluriel."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "¿Verdadero o falso?",
    "donnees": {"affirmations": [
      "« Se venden frutas » est correct, car le verbe s’accorde avec « frutas ».",
      "On peut dire « el mi libro ».",
      "« Su casa » peut vouloir dire « sa maison » ou « leur maison ».",
      "« Un amigo mío » veut dire « un de mes amis »."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : mi libro, sans article. 3. Vrai : su sert pour un ou plusieurs possesseurs. 4. Vrai.",
    "indice": "Le possessif court ne prend jamais d’article."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Présente ta famille et ton quartier en cinq phrases en espagnol. Emploie au moins trois possessifs différents et une tournure qui traduit « on ».",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Mi familia vive en Rufisque. Mi padre es mecánico y mi madre vende tela en el mercado. Mis dos hermanos van a la escuela. Nuestra casa es pequeña, pero es bonita. En mi barrio se juega al fútbol todas las tardes. » Possessifs : mi, mis, nuestra ; « on » : se juega.",
    "indice": "Mi padre…, mis hermanos…, nuestra casa… ; pour « on », pense à se + verbe."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 4e Sénégal (« Les possessifs et les équivalents de « on » »), matière marquée « programme français » ; RAE, Diccionario panhispánico de dudas.
- Rédaction originale, aucun passage recopié. Corrigé par rapport à Nomad : la liste des formes longues répétait « suyo » deux fois ; l’ambiguïté de « su » n’était pas signalée.

## Points à vérifier

```json
[
  "La tournure « uno, una + verbe » est-elle étudiée en 4ème, ou seulement se, la 3e personne du pluriel et nosotros ?",
  "La précision « de él, de ella, de usted » pour lever l’ambiguïté de « su » est-elle au programme de 4ème ?"
]
```
