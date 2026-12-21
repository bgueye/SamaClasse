# Droites perpendiculaires et droites parallèles (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 13 « Droites perpendiculaires et droites parallèles » (`chapitre_id` 861, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Droites perpendiculaires, droites parallèles et médiatrice

## Objectifs

- Reconnaître et construire des droites perpendiculaires
- Reconnaître et construire des droites parallèles
- Utiliser les propriétés qui relient perpendiculaires et parallèles
- Construire la médiatrice d’un segment et connaître sa propriété

## Introduction

Regarde les lignes d’un cahier : elles ne se croisent jamais, ce sont des **parallèles**. La marge, elle, coupe chaque ligne en faisant un angle droit : elle leur est **perpendiculaire**. Ces deux idées sont partout en géométrie et en construction.

## Corps

## 1. Droites perpendiculaires

> Deux droites sont **perpendiculaires** si elles se coupent en formant un **angle droit**. On écrit **(D) ⊥ (D′)**.

- On vérifie ou on construit un angle droit avec l’**équerre**.
- **Construction à l’équerre** : on pose un côté de l’angle droit de l’équerre le long de (D), on fait glisser l’équerre jusqu’au point A, puis on trace.
- **Construction au compas** (perpendiculaire à (D) passant par A) : on trace un arc de centre A qui coupe (D) en deux points E et F ; de E et de F, avec une même ouverture, on trace deux arcs qui se coupent en un point G ; la droite (AG) est la perpendiculaire.
- Par un point donné, il passe **une seule** perpendiculaire à une droite.

## 2. Droites parallèles

> Deux droites sont **parallèles** si elles n’ont **aucun point commun** (ou si elles sont confondues). On écrit **(D) // (D′)**.

- **Construction à la règle et à l’équerre** : on trace d’abord une perpendiculaire à (D), puis une perpendiculaire à cette perpendiculaire passant par le point voulu.
- Par un point donné, il passe **une seule** parallèle à une droite.

## 3. Propriétés à connaître

| Si… | alors… |
|---|---|
| deux droites sont **perpendiculaires à une même droite** | elles sont **parallèles** entre elles |
| deux droites sont **parallèles** et une troisième est **perpendiculaire à l’une** | elle est **perpendiculaire à l’autre** |
| deux droites sont **parallèles à une même droite** | elles sont **parallèles** entre elles |

> (D1) ⊥ (D2) et (D2) ⊥ (D3) : (D1) et (D3) sont perpendiculaires à la même droite (D2), donc **(D1) // (D3)**.

## 4. La médiatrice d’un segment

> La **médiatrice** d’un segment est la droite qui passe par son **milieu** et qui lui est **perpendiculaire**.

- **Construction au compas** : de A et de B, avec une même ouverture (plus grande que la moitié de AB), on trace deux arcs de chaque côté du segment ; la droite qui joint les deux points d’intersection est la médiatrice.
- **Propriété** : tout point de la médiatrice de [AB] est **à égale distance** de A et de B. Et inversement, tout point à égale distance de A et de B est sur la médiatrice.
- Application : pour placer un terrain de sport à égale distance de deux quartiers A et B, on le place sur la médiatrice de [AB].

## 5. Hauteur d’un triangle

Dans un triangle, la **hauteur** issue d’un sommet est la droite qui passe par ce sommet et qui est perpendiculaire au côté opposé.

## À retenir

```json
[
  {"notion": "Perpendiculaires", "essentiel": "Elles se coupent en formant un angle droit : (D) ⊥ (D′)"},
  {"notion": "Parallèles", "essentiel": "Elles n’ont aucun point commun : (D) // (D′)"},
  {"notion": "Propriété 1", "essentiel": "Deux droites perpendiculaires à une même droite sont parallèles"},
  {"notion": "Propriété 2", "essentiel": "Si deux droites sont parallèles, toute perpendiculaire à l’une est perpendiculaire à l’autre"},
  {"notion": "Médiatrice", "essentiel": "Droite perpendiculaire au segment en son milieu ; ses points sont à égale distance des extrémités"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Complète avec le bon mot.",
    "donnees": {"questions": [
      {"q": "La médiatrice d’un segment passe par le … de ce segment.", "choix": ["milieu", "extrémité", "centre"]},
      {"q": "Deux droites perpendiculaires à une même droite sont …", "choix": ["perpendiculaires", "parallèles", "sécantes"]},
      {"q": "Un point situé à égale distance des extrémités d’un segment appartient à sa …", "choix": ["hauteur", "médiatrice", "parallèle"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Milieu. 2. Parallèles. 3. Médiatrice.",
    "indice": "Relis les parties 3 et 4."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "On sait que (D1) ⊥ (D2), (D2) ⊥ (D3) et (L) ⊥ (D2). Vrai ou faux ?",
    "donnees": {"affirmations": [
      "(D1) // (D3)",
      "(L) // (D1)",
      "(L) ⊥ (D3)",
      "(D2) ⊥ (L)"
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : toutes deux perpendiculaires à (D2). 2. Vrai : même raison. 3. Faux : (L) et (D3) sont toutes deux perpendiculaires à (D2), donc parallèles. 4. Vrai : c’est une donnée.",
    "indice": "Fais une figure à main levée."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Range dans l’ordre les étapes de la construction de la médiatrice de [AB] au compas : tracer la droite qui joint les deux points d’intersection ; tracer le segment [AB] ; de B, tracer deux arcs avec la même ouverture ; de A, tracer deux arcs avec une ouverture plus grande que la moitié de AB.",
    "donnees": null,
    "reponse": ["tracer le segment [AB]", "de A, tracer deux arcs avec une ouverture plus grande que la moitié de AB", "de B, tracer deux arcs avec la même ouverture", "tracer la droite qui joint les deux points d’intersection"],
    "corrige": "Tracer [AB] → arcs de centre A → arcs de centre B avec la même ouverture → droite joignant les deux points d’intersection.",
    "indice": "Relis la partie 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux quartiers A et B sont à 900 m l’un de l’autre. Le marché C est au milieu. On veut placer un terrain T à égale distance de A et de B, et à 500 m du marché. Sur un plan à l’échelle 1/10 000, quelles longueurs (en cm) faut-il tracer pour AB et pour CT ?",
    "donnees": null,
    "reponse": {"AB sur le plan en cm": 9, "CT sur le plan en cm": 5},
    "corrige": "À l’échelle 1/10 000, 1 cm représente 10 000 cm = 100 m. AB : 900 ÷ 100 = 9 cm. CT : 500 ÷ 100 = 5 cm. T est sur la médiatrice de [AB] (qui passe par C), à 5 cm de C.",
    "indice": "Combien de mètres représente 1 cm sur le plan ?"
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans le problème précédent, explique pourquoi le terrain T doit être sur la médiatrice de [AB], et pourquoi il y a deux endroits possibles.",
    "donnees": null,
    "reponse": null,
    "corrige": "T doit être à égale distance de A et de B. Or les points à égale distance de A et de B sont exactement les points de la médiatrice de [AB]. Cette médiatrice passe par le milieu C de [AB] (le marché) et lui est perpendiculaire. Il y a deux points de la médiatrice à 500 m de C : un de chaque côté du segment [AB]. Le maire peut choisir l’un ou l’autre.",
    "indice": "Utilise la propriété de la médiatrice."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 50 à 54) ; Sunudaara, « Droites perpendiculaires et droites parallèles 6e ».
- Rédaction originale, aucun passage recopié. Les phrases à compléter, les droites (D1), (D2), (D3) et le terrain multifonctionnel viennent des exercices 1, 13 et 15 du fascicule.
- Sunudaara décrit la construction des parallèles au compas de façon incomplète (centre des arcs non précisé) : seule la construction à l’équerre est détaillée ici.
- Pas de repère de schéma : les constructions sont faites par l’élève sur son cahier.

## Points à vérifier

```json
[
  "Le cahier présente-t-il la construction de la perpendiculaire au compas, ou seulement à l’équerre ?",
  "La hauteur d’un triangle est-elle vue ici ou au chapitre « Polygones » ?"
]
```
