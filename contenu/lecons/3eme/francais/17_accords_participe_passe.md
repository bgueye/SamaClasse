# Les accords du participe passé (3ème, français)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, français, n° 17 « Les accords du participe passé » (`chapitre_id` 371, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Les trois règles d’accord du participe passé

## Objectifs

- Reconnaître un participe passé et sa terminaison
- Accorder le participe passé employé seul
- Accorder le participe passé employé avec « être »
- Accorder le participe passé employé avec « avoir »

## Introduction

« Les mangues que j’ai **cueillies** », « Elles sont **parties** », « J’ai **mangé** des mangues » : pourquoi le participe passé s’accorde-t-il dans certains cas et pas dans d’autres ? Tout dépend de la façon dont il est employé. Trois règles suffisent pour la plupart des cas.

## Corps

## 1. Trouver la terminaison du participe passé

Le participe passé se termine par **-é** (1er groupe : *chanté*), **-i** (2e groupe : *fini*), ou **-i, -u, -is, -it, -t** (3e groupe : *parti, venu, pris, écrit, peint*).

> **Astuce :** pour entendre la lettre finale muette, mets le participe au **féminin** : *prise* → *pris* ; *écrite* → *écrit* ; *peinte* → *peint*.

> **Participe passé ou infinitif ?** Remplace par un verbe du 3e groupe, comme *vendre* : « Il a mangé » → « Il a vendu » (participe, -é) ; « Il va manger » → « Il va vendre » (infinitif, -er).

## 2. Le participe passé employé seul (sans auxiliaire)

Il s’accorde comme un **adjectif**, en genre et en nombre, avec le nom ou le pronom auquel il se rapporte.

- des tomates **séchées** ; une lettre **écrite** à la main ;
- **Fatiguées**, les marchandes se sont assises.

## 3. Le participe passé employé avec « être »

Il s’accorde en genre et en nombre avec le **sujet** du verbe.

- Ma sœur est **partie** à Kaolack.
- Les élèves sont **arrivés** en retard.
- Les maisons ont été **construites** l’an dernier. (voix passive)

> Cherche le sujet avec « Qui est-ce qui ? » : *Qui est-ce qui est parti ?* → *ma sœur* (féminin singulier) → *partie*.

## 4. Le participe passé employé avec « avoir »

Il ne s’accorde **jamais avec le sujet**.

- Il s’accorde avec le **COD** si celui-ci est placé **avant** le verbe :
  - Les mangues **que** j’ai **cueillies** sont mûres. (*que* = les mangues, COD placé avant)
  - Ces lettres, je **les** ai **écrites** hier.
  - **Quelles** robes as-tu **achetées** ?
- Il **reste invariable** si le COD est placé **après** le verbe, ou s’il n’y a pas de COD :
  - J’ai **cueilli** des mangues. (COD après)
  - Elles ont **dormi**. (pas de COD)

> **Méthode :** 1. Repère l’auxiliaire *avoir*. 2. Pose la question « quoi ? » ou « qui ? » après le participe pour trouver le COD. 3. Le COD est-il avant ? Si oui, accorde avec lui.

## À retenir

```json
[
  {"notion": "Terminaison", "essentiel": "Mettre le participe au féminin pour entendre la lettre muette : prise → pris"},
  {"notion": "Employé seul", "essentiel": "S’accorde comme un adjectif avec le nom : des tomates séchées"},
  {"notion": "Avec être", "essentiel": "S’accorde avec le sujet : elles sont parties"},
  {"notion": "Avec avoir", "essentiel": "S’accorde avec le COD placé avant : les mangues que j’ai cueillies"},
  {"notion": "Invariable", "essentiel": "Avec avoir, si le COD est après ou absent : j’ai cueilli des mangues"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la forme correcte du participe passé.",
    "donnees": {"questions": [
      {"q": "Les filles sont (venu) nous voir.", "choix": ["venu", "venus", "venues"]},
      {"q": "Nous avons (mangé) du thiéboudiène.", "choix": ["mangé", "mangés", "mangées"]},
      {"q": "La porte (fermé), personne ne peut entrer.", "choix": ["fermé", "fermée", "fermer"]},
      {"q": "Les histoires que grand-mère a (raconté) sont belles.", "choix": ["raconté", "racontés", "racontées"]}
    ]},
    "reponse": [2, 0, 1, 2],
    "corrige": "1. « venues » : avec être, accord avec le sujet « les filles ». 2. « mangé » : avec avoir, le COD est après. 3. « fermée » : employé seul, accord avec « la porte ». 4. « racontées » : avec avoir, le COD « que » (= les histoires) est avant.",
    "indice": "Repère d’abord l’auxiliaire, ou son absence."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces phrases selon la règle appliquée : Elles sont sorties. — Une chemise repassée. — Les livres que tu as lus. — Ils sont tombés. — Des fruits pourris. — Je les ai vues.",
    "donnees": {"categories": {"seul": "Employé seul", "etre": "Avec être", "avoir": "Avec avoir"}},
    "reponse": {"seul": ["Une chemise repassée.", "Des fruits pourris."], "etre": ["Elles sont sorties.", "Ils sont tombés."], "avoir": ["Les livres que tu as lus.", "Je les ai vues."]},
    "corrige": "Employé seul : une chemise repassée, des fruits pourris. Avec être : elles sont sorties, ils sont tombés. Avec avoir (COD placé avant) : les livres que tu as lus, je les ai vues.",
    "indice": "Cherche l’auxiliaire devant le participe."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Les phrases suivantes sont-elles correctement écrites ?",
    "donnees": {"affirmations": [
      "Les enfants ont jouées dans la cour.",
      "La leçon que j’ai apprise était difficile.",
      "Mes cousines sont arrivé hier.",
      "Ces photos, je les ai prises à Gorée."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : « ont joué » (avoir, pas de COD ; jamais d’accord avec le sujet). 2. Vrai : COD « que » (= la leçon) avant. 3. Faux : « sont arrivées » (être, accord avec le sujet). 4. Vrai : COD « les » (= ces photos) avant.",
    "indice": "Avec avoir, on n’accorde jamais avec le sujet."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Participe passé en -é ou infinitif en -er ?",
    "donnees": {"questions": [
      {"q": "Il faut (arroser) les plantes.", "choix": ["arrosé", "arroser"]},
      {"q": "Elle a (arroser) les plantes.", "choix": ["arrosé", "arroser"]},
      {"q": "Nous allons (commencer) la leçon.", "choix": ["commencé", "commencer"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "Remplace par « vendre » : il faut vendre (infinitif → arroser) ; elle a vendu (participe → arrosé) ; nous allons vendre (infinitif → commencer).",
    "indice": "Remplace par « vendre » ou « vendu »."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Explique l’accord des participes dans la phrase : « Les chansons que les griots ont chantées pendant la fête, nous les avons tous applaudies, mais certains sont repartis tôt. »",
    "donnees": null,
    "reponse": null,
    "corrige": "« Chantées » : auxiliaire avoir, COD « que » (= les chansons, féminin pluriel) placé avant : accord au féminin pluriel. « Applaudies » : auxiliaire avoir, COD « les » (= les chansons) placé avant : féminin pluriel. « Repartis » : auxiliaire être, accord avec le sujet « certains » (masculin pluriel).",
    "indice": "Pour chaque participe : quel auxiliaire ? Où est le COD ? Quel est le sujet ?"
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Nomad Education, 3e Sénégal (« Les accords du participe passé ») ; exercices d’orthographe du fascicule ADEM-Dakar de français (collège).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le participe passé des verbes pronominaux est traité au chapitre 19 : rien à ajouter ici ?"
]
```
