# Translations et vecteurs (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 11 « Translations et vecteurs » (`chapitre_id` 11, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La translation et le vecteur

## Objectifs

- Construire l’image d’un point ou d’une figure par une translation
- Définir un vecteur par sa direction, son sens et sa longueur
- Reconnaître des vecteurs égaux et les relier au parallélogramme
- Additionner des vecteurs avec la relation de Chasles

## Introduction

Quand un ascenseur monte ou qu’un tapis roulant avance, chaque objet transporté se déplace **dans la même direction**, **dans le même sens** et **de la même distance**. En géométrie, ce glissement s’appelle une **translation**. Pour le décrire, on utilise une flèche : un **vecteur**.

## Corps

## 1. La translation

> La **translation qui transforme A en B** associe à tout point M le point M′ tel que **ABM′M soit un parallélogramme** (éventuellement aplati).

Autrement dit, on fait **glisser** M comme on fait glisser A vers B : même direction que (AB), même sens (de A vers B), même longueur AB.

*[Schéma : points A, B, M et son image M′ ; parallélogramme ABM′M]*

## 2. Le vecteur

La translation qui transforme A en B est représentée par le **vecteur AB** (on écrit AB avec une flèche au-dessus). Un vecteur est défini par :

- sa **direction** : celle de la droite (AB) ;
- son **sens** : de A vers B ;
- sa **longueur** (ou norme) : la distance AB.

Le vecteur BA a la même direction et la même longueur que le vecteur AB, mais le **sens contraire** : c’est le vecteur **opposé**.

## 3. Vecteurs égaux

> Deux vecteurs sont **égaux** s’ils ont **même direction, même sens et même longueur**.
>
> **Propriété.** Les vecteurs AB et DC sont égaux si et seulement si **ABCD est un parallélogramme** (éventuellement aplati).

Attention à l’ordre des lettres : vecteur AB = vecteur DC (et non vecteur CD).

**Milieu :** I est le milieu de [AB] si et seulement si vecteur AI = vecteur IB.

## 4. Propriétés de la translation

Une translation **conserve** :

- les **longueurs** (l’image d’un segment est un segment de même longueur) ;
- l’**alignement** ;
- les **angles** ;
- le **parallélisme**.

L’image d’une droite est une droite **parallèle** ; l’image d’un cercle est un cercle **de même rayon**. Une figure et son image sont **superposables**.

## 5. Somme de vecteurs : la relation de Chasles

> **Relation de Chasles.** Pour tous points A, B et C : **vecteur AB + vecteur BC = vecteur AC**.

*Exemple :* vecteur MN + vecteur NP = vecteur MP.

Enchaîner deux translations revient à faire **une seule translation**, dont le vecteur est la somme des deux vecteurs.

**Règle du parallélogramme :** si ABCD est un parallélogramme, alors vecteur AB + vecteur AD = vecteur AC.

## À retenir

```json
[
  {"notion": "Translation de A vers B", "essentiel": "M′ image de M si ABM′M est un parallélogramme"},
  {"notion": "Vecteur", "essentiel": "Direction, sens, longueur"},
  {"notion": "Vecteurs égaux", "essentiel": "Vecteur AB = vecteur DC si et seulement si ABCD est un parallélogramme"},
  {"notion": "Propriétés", "essentiel": "La translation conserve longueurs, alignement, angles et parallélisme"},
  {"notion": "Chasles", "essentiel": "Vecteur AB + vecteur BC = vecteur AC"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Un vecteur est défini par :", "choix": ["sa direction, son sens et sa longueur", "sa longueur seulement", "son origine seulement"]},
      {"q": "Si vecteur AB = vecteur DC, alors :", "choix": ["ABCD est un parallélogramme", "ABDC est un parallélogramme", "AB = 2 DC"]},
      {"q": "Vecteur EF + vecteur FG est égal à :", "choix": ["vecteur EG", "vecteur GE", "vecteur FE"]}
    ]},
    "reponse": [0, 0, 0],
    "corrige": "1. Direction, sens, longueur. 2. ABCD est un parallélogramme (attention à l’ordre des lettres). 3. Relation de Chasles : vecteur EG.",
    "indice": "Relis les parties 2, 3 et 5."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une translation conserve les longueurs.",
      "Les vecteurs AB et BA sont égaux.",
      "L’image d’une droite par une translation est une droite parallèle.",
      "I est le milieu de [AB] si et seulement si vecteur AI = vecteur IB."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : ils ont des sens contraires, ils sont opposés. 3. Vrai. 4. Vrai.",
    "indice": "Pense au sens des vecteurs."
  },
  {
    "type": "relier",
    "niveau": "j_applique",
    "enonce": "Complète avec la relation de Chasles : relie chaque somme à son résultat.",
    "donnees": {
      "gauche": ["vecteur AB + vecteur BD", "vecteur CA + vecteur AB", "vecteur DC + vecteur CA", "vecteur BC + vecteur CD"],
      "droite": ["vecteur BD", "vecteur DA", "vecteur CB", "vecteur AD"]
    },
    "reponse": {"vecteur AB + vecteur BD": "vecteur AD", "vecteur CA + vecteur AB": "vecteur CB", "vecteur DC + vecteur CA": "vecteur DA", "vecteur BC + vecteur CD": "vecteur BD"},
    "corrige": "AB + BD = AD ; CA + AB = CB ; DC + CA = DA ; BC + CD = BD (la fin du premier vecteur est le début du second).",
    "indice": "Vecteur XY + vecteur YZ = vecteur XZ."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "ABCD est un parallélogramme de centre O. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Vecteur AB est égal à :", "choix": ["vecteur DC", "vecteur CD", "vecteur BC"]},
      {"q": "Vecteur AB + vecteur AD est égal à :", "choix": ["vecteur BD", "vecteur AC", "vecteur CA"]},
      {"q": "Vecteur AO est égal à :", "choix": ["vecteur OC", "vecteur OA", "vecteur OB"]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. ABCD parallélogramme : vecteur AB = vecteur DC. 2. Règle du parallélogramme : vecteur AC. 3. O est le milieu de [AC] : vecteur AO = vecteur OC.",
    "indice": "Les diagonales d’un parallélogramme se coupent en leur milieu."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "A, B et M sont trois points non alignés. Explique comment construire, à la règle et au compas, l’image M′ de M par la translation qui transforme A en B. Que peut-on dire des segments [AM] et [BM′] ?",
    "donnees": null,
    "reponse": null,
    "corrige": "M′ est le point tel que ABM′M soit un parallélogramme. On trace l’arc de centre M et de rayon AB, puis l’arc de centre B et de rayon AM ; leur intersection (du bon côté) est M′. Dans le parallélogramme ABM′M, les côtés opposés [AM] et [BM′] sont parallèles et de même longueur : [BM′] est l’image de [AM] par la translation.",
    "indice": "Un parallélogramme a ses côtés opposés de même longueur."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 49) ; Sunudaara, « Translation et vecteur, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale. Les vecteurs sont écrits « vecteur AB » faute de flèche dans l’affichage des exercices.

## Points à vérifier

```json
[
  "L’écriture « vecteur AB » dans les exercices convient-elle, faute de flèche au-dessus des lettres ?",
  "Un schéma à dessiner (translation et parallélogramme ABM′M)."
]
```
