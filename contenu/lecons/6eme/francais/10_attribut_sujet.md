# Le groupe verbal : l’attribut du sujet (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 10 « Le groupe verbal : l’attribut du sujet » (`chapitre_id` 889)
- Statut prévu : `a_verifier`

## Titre

Le groupe verbal : l’attribut du sujet

## Objectifs

- Reconnaître les verbes d’état
- Identifier l’attribut du sujet
- Connaître la nature de l’attribut
- Accorder l’adjectif attribut avec le sujet
- Distinguer l’attribut du sujet et le COD

## Introduction

« Le ciel **paraît sombre**. » « Mon ami **est brillant**. » Les mots « sombre » et « brillant » donnent une information sur le **sujet** ; ils lui sont reliés par un verbe particulier. Ce sont des **attributs du sujet**.

## Corps

## 1. Les verbes d’état

L’attribut du sujet est relié au sujet par un **verbe d’état** :

**être, paraître, sembler, devenir, demeurer, rester, avoir l’air, passer pour, se sentir.**

On peut toujours remplacer un verbe d’état par **être** : *Le ciel paraît sombre → Le ciel est sombre.*

## 2. L’attribut du sujet

L’attribut du sujet exprime une **qualité** ou un **état** du sujet. Il fait partie du **groupe verbal** : on ne peut ni le supprimer ni le déplacer.

*Ce soldat est **courageux**.* → courageux : attribut du sujet « ce soldat ».

En général, il se place **après** le verbe. Parfois, l’ordre change : *Quelle est **ta préférence** ? **Nombreux** étaient les invités.*

## 3. La nature de l’attribut

| Nature | Exemple |
| --- | --- |
| adjectif qualificatif | Mon ami est **brillant**. |
| participe passé employé comme adjectif | La porte reste **fermée**. |
| nom ou groupe nominal | Ce cheval est **un mâle**. Mon père est **pêcheur**. |
| pronom | Cette case deviendra **la mienne**. |
| verbe à l’infinitif | Son rêve est **de voyager**. |

## 4. L’accord de l’adjectif attribut

L’adjectif attribut s’accorde en **genre** et en **nombre** avec le **sujet** :

- *Le ciel est **sombre**. Les nuages sont **sombres**.*
- *Mon frère semble **fatigué**. Mes sœurs semblent **fatiguées**.*

## 5. Attribut ou COD ?

| Attribut du sujet | COD |
| --- | --- |
| après un verbe d’état | après un verbe d’action |
| désigne la même personne ou chose que le sujet | désigne une autre personne ou chose |
| *Moussa est **un bon élève**.* (Moussa = un bon élève) | *Moussa aide **un bon élève**.* (Moussa ≠ l’élève) |

## À retenir

```json
[
  {"notion": "Verbes d’état", "essentiel": "Être, paraître, sembler, devenir, rester, demeurer, avoir l’air, passer pour"},
  {"notion": "Attribut du sujet", "essentiel": "Qualité ou état du sujet, relié par un verbe d’état : Le ciel paraît sombre"},
  {"notion": "Nature", "essentiel": "Adjectif, participe passé, nom ou groupe nominal, pronom, infinitif"},
  {"notion": "Accord", "essentiel": "L’adjectif attribut s’accorde avec le sujet : Mes sœurs semblent fatiguées"},
  {"notion": "Attribut ou COD", "essentiel": "Attribut = le sujet, après un verbe d’état ; COD = une autre chose, après un verbe d’action"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces verbes : sembler, manger, devenir, courir, rester, écrire, paraître, porter.",
    "donnees": {"categories": {"etat": "Verbe d’état", "action": "Verbe d’action"}},
    "reponse": {"etat": ["sembler", "devenir", "rester", "paraître"], "action": ["manger", "courir", "écrire", "porter"]},
    "corrige": "Verbes d’état (on peut les remplacer par « être ») : sembler, devenir, rester, paraître. Verbes d’action : manger, courir, écrire, porter.",
    "indice": "Remplace le verbe par « être » : est-ce possible ?"
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Quel est l’attribut du sujet dans chaque phrase ?",
    "donnees": {"questions": [
      {"q": "Le vieux baobab semble très solide.", "choix": ["Le vieux baobab", "semble", "très solide"]},
      {"q": "Ma cousine deviendra infirmière.", "choix": ["infirmière", "Ma cousine", "deviendra"]},
      {"q": "Les élèves restent calmes pendant l’examen.", "choix": ["pendant l’examen", "calmes", "Les élèves"]}
    ]},
    "reponse": [2, 0, 1],
    "corrige": "1. très solide : qualité du sujet, après « semble ». 2. infirmière : nom attribut, après « deviendra ». 3. calmes : adjectif attribut, accordé avec « les élèves » ; « pendant l’examen » est un CC de temps.",
    "indice": "Cherche ce qui vient après le verbe d’état et parle du sujet."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Accorde l’adjectif entre parenthèses, dans l’ordre : Les mangues sont (mûr). — Ma sœur paraît (content). — Ces garçons semblent (heureux). — La route devient (dangereux).",
    "donnees": null,
    "reponse": ["mûres", "contente", "heureux", "dangereuse"],
    "corrige": "mûres (féminin pluriel, comme « les mangues ») ; contente (féminin singulier, comme « ma sœur ») ; heureux (masculin pluriel : il ne change pas, il finit déjà par -x) ; dangereuse (féminin singulier, -eux → -euse).",
    "indice": "Cherche le sujet : est-il masculin ou féminin, singulier ou pluriel ?"
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases selon la fonction du groupe en fin de phrase : Mon oncle est un commerçant. — Mon oncle connaît un commerçant. — Fatou reste une amie fidèle. — Fatou invite une amie.",
    "donnees": {"categories": {"attribut": "Attribut du sujet", "cod": "COD"}},
    "reponse": {"attribut": ["Mon oncle est un commerçant.", "Fatou reste une amie fidèle."], "cod": ["Mon oncle connaît un commerçant.", "Fatou invite une amie."]},
    "corrige": "Attributs (après un verbe d’état, même personne que le sujet) : « Mon oncle est un commerçant », « Fatou reste une amie fidèle ». COD (après un verbe d’action, une autre personne) : « Mon oncle connaît un commerçant », « Fatou invite une amie ».",
    "indice": "Le sujet et le groupe désignent-ils la même personne ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Écris trois phrases sur un membre de ta famille, chacune avec un verbe d’état différent et un attribut de nature différente (un adjectif, un nom, un infinitif). Indique la nature de chaque attribut.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Ma mère semble toujours joyeuse. » (adjectif) — « Mon grand frère est devenu mécanicien. » (nom) — « Son rêve est d’ouvrir un garage. » (infinitif). Vérifie : verbes d’état, accord de l’adjectif avec le sujet.",
    "indice": "Utilise sembler, devenir, être."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le groupe verbal : l’attribut du sujet ».
- Rédaction originale, aucun passage recopié ; la liste des verbes d’état, l’ordre inversé et la nature de l’attribut suivent la source.
- Erreur de la source non reprise : « Le ciel parait sombre » (écrit ici « paraît »).
- Ajouts sans source : l’accord de l’adjectif attribut, le tableau attribut / COD. La construction indirecte (« passer pour un sage ») et l’attribut adverbe ou pronom relatif de la source ne sont pas développés.

## Points à vérifier

```json
[
  "Le cahier présente-t-il « passer pour » parmi les verbes d’état en 6ème ?",
  "La distinction attribut / COD est-elle faite dans ce chapitre ?"
]
```
