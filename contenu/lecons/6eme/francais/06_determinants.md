# Le groupe nominal : les déterminants (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 6 « Le groupe nominal : les déterminants » (`chapitre_id` 885)
- Statut prévu : `a_verifier`

## Titre

Le groupe nominal : les déterminants

## Objectifs

- Reconnaître le déterminant dans un groupe nominal
- Distinguer les différentes sortes d’articles
- Reconnaître les adjectifs possessifs, démonstratifs, interrogatifs, exclamatifs, numéraux et indéfinis
- Distinguer « du » article contracté et « du » article partitif

## Introduction

« Une maison », « ma maison », « cette maison », « quelle maison ? », « deux maisons » : le nom « maison » est toujours précédé d’un petit mot qui change le sens. Ce petit mot est le **déterminant**. Il introduit le nom et indique son genre et son nombre.

## Corps

## 1. Le rôle du déterminant

Le **déterminant** se place **devant le nom**. Il forme avec lui un **groupe nominal** et prend le même **genre** (masculin, féminin) et le même **nombre** (singulier, pluriel) que lui : *le livre, la table, les cahiers.*

## 2. Les articles

| Sorte | Formes | Exemples |
| --- | --- | --- |
| article défini | le, la, l’, les | la famille, les professeurs |
| article défini contracté | au (à + le), aux (à + les), du (de + le), des (de + les) | Les légumes se vendent au marché. |
| article indéfini | un, une, des | une maison en brousse |
| article partitif (une quantité qu’on ne compte pas) | du, de la, de l’ | Nous mangeons du pain et de la viande. |

**« Du » : contracté ou partitif ?** Si l’on peut le remplacer par **de + le**, c’est un article défini contracté : *la place **du** village* (= de le village). Sinon, c’est un partitif : *Je bois **du** lait* (une certaine quantité de lait).

## 3. Les autres déterminants

| Sorte | Formes | Exemples |
| --- | --- | --- |
| possessif (indique à qui appartient) | mon, ton, son, ma, ta, sa, mes, tes, ses, notre, votre, leur, nos, vos, leurs | Mon élève fait toujours ses exercices. |
| démonstratif (montre) | ce, cet, cette, ces | ce quartier, cet arbre, cette école |
| interrogatif ou exclamatif | quel, quelle, quels, quelles | Quel rang occupes-tu ? Quelle vigilance ! |
| numéral cardinal (le nombre) | un, deux, vingt, cent… | cent vingt pages |
| indéfini | chaque, plusieurs, quelques, aucun, tout, certains… | Chaque professeur planifiera son évaluation. |

- **Cet** s’emploie devant un nom masculin qui commence par une voyelle ou un h muet : *cet arbre, cet homme.*
- On peut ajouter **-ci** (proche) ou **-là** (éloigné) au nom : *ce quartier-ci, ces années-là.*
- Les **ordinaux** (premier, deuxième…) indiquent le rang ; ils se placent après un déterminant : *la soixante-treizième page.*

## 4. Attention : déterminant ou pronom ?

Certains mots sont **déterminants** quand ils accompagnent un nom, et **pronoms** quand ils le remplacent :
- *Aucun élève n’est absent.* (déterminant) / *Aucun n’est absent.* (pronom)
- *Leur maison est grande.* (déterminant) / *Je leur parle.* (pronom)

## À retenir

```json
[
  {"notion": "Déterminant", "essentiel": "Placé devant le nom, il en prend le genre et le nombre"},
  {"notion": "Articles", "essentiel": "Défini (le, la, les), contracté (au, aux, du, des), indéfini (un, une, des), partitif (du, de la)"},
  {"notion": "Du", "essentiel": "Contracté si on peut dire de + le ; sinon partitif (du pain)"},
  {"notion": "Autres déterminants", "essentiel": "Possessifs (mon), démonstratifs (ce, cet), interrogatifs et exclamatifs (quel), numéraux (deux), indéfinis (chaque)"},
  {"notion": "Déterminant ou pronom", "essentiel": "Déterminant devant un nom ; pronom à la place du nom"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque déterminant souligné (en majuscules) à sa sorte.",
    "donnees": {"gauche": ["CETTE pirogue", "NOS cahiers", "QUELLE chaleur !", "TROIS mangues", "CHAQUE élève"], "droite": ["numéral cardinal", "indéfini", "démonstratif", "possessif", "exclamatif"]},
    "reponse": {"CETTE pirogue": "démonstratif", "NOS cahiers": "possessif", "QUELLE chaleur !": "exclamatif", "TROIS mangues": "numéral cardinal", "CHAQUE élève": "indéfini"},
    "corrige": "cette : démonstratif ; nos : possessif ; quelle (avec un point d’exclamation) : exclamatif ; trois : numéral cardinal ; chaque : indéfini.",
    "indice": "Quel peut être interrogatif ou exclamatif : regarde la ponctuation."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis le déterminant qui convient.",
    "donnees": {"questions": [
      {"q": "... arbre donne beaucoup d’ombre.", "choix": ["Ce", "Cet", "Cette"]},
      {"q": "Les élèves rangent ... livres.", "choix": ["leur", "leurs", "ses"]},
      {"q": "Nous allons ... marché de Tilène.", "choix": ["du", "au", "le"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. Cet : nom masculin commençant par une voyelle. 2. leurs : plusieurs possesseurs et plusieurs livres. 3. au : à + le = au.",
    "indice": "Devant une voyelle, ce devient cet."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe les « du » de ces groupes : la porte du garage, boire du lait, le cri du coq, manger du riz.",
    "donnees": {"categories": {"contracte": "Article défini contracté (de + le)", "partitif": "Article partitif"}},
    "reponse": {"contracte": ["la porte du garage", "le cri du coq"], "partitif": ["boire du lait", "manger du riz"]},
    "corrige": "Contractés : « la porte de le garage », « le cri de le coq » ont un sens. Partitifs : « du lait », « du riz » désignent une quantité qu’on ne compte pas.",
    "indice": "Essaie de remplacer du par de + le."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": ["Dans « Je leur donne du pain », « leur » est un déterminant.", "« Des » peut être un article indéfini ou un article contracté.", "Le déterminant prend le genre et le nombre du nom.", "Dans « Quel âge as-tu ? », « quel » est un déterminant interrogatif.", "« Plusieurs » est un déterminant possessif."]},
    "reponse": [false, true, true, true, false],
    "corrige": "1. Faux : « leur » est ici un pronom (je donne à eux). 2. Vrai : « des livres » (indéfini), « le bruit des voitures » (de + les). 3. Vrai. 4. Vrai. 5. Faux : c’est un déterminant indéfini.",
    "indice": "Un déterminant est toujours suivi d’un nom."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Relève tous les déterminants de cette phrase et donne leur sorte : « Ce matin, ma grand-mère a acheté du poisson et deux kilos de riz au marché. »",
    "donnees": null,
    "reponse": null,
    "corrige": "Ce (démonstratif, devant matin) ; ma (possessif, devant grand-mère) ; du (article partitif, devant poisson : une certaine quantité) ; deux (numéral cardinal, devant kilos) ; au (article défini contracté, à + le, devant marché). « de » dans « kilos de riz » est une préposition.",
    "indice": "Cherche chaque nom, puis le petit mot placé devant."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le groupe nominal : les déterminants ».
- Rédaction originale, aucun passage recopié ; le classement des déterminants suit la source.
- Erreurs ou imprécisions de la source non reprises : phrase inachevée (« Sa nature est : »), « quelque chose de plus éloignée », « Aucune excuse nous a été présentée » (il manque « ne » : « Aucune excuse ne nous a été présentée »). Les ordinaux sont présentés comme placés après un déterminant, comme dans la leçon de 5ème.
- La source emploie « adjectifs possessifs, démonstratifs… » ; la leçon garde ces noms dans le tableau sous le mot « déterminant », plus courant aujourd’hui.

## Points à vérifier

```json
[
  "Le cahier dit-il « adjectif possessif » ou « déterminant possessif » ?",
  "La liste des déterminants indéfinis du cahier est-elle plus longue (nul, maint, tel) ?"
]
```
