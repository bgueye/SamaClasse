# TP : planètes du système solaire, représentations de la Terre, coordonnées géographiques (Seconde L, géographie)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, géographie, n° 3 « TP : planètes du système solaire, représentations de la Terre, coordonnées géographiques » (`chapitre_id` 155)
- Statut prévu : `a_verifier`

## Titre

TP : les planètes, les représentations de la Terre et les coordonnées géographiques

## Objectifs

- Classer les planètes du système solaire
- Distinguer les grandes familles de projections et leurs déformations
- Lire une échelle et calculer une distance réelle
- Donner les coordonnées géographiques d’un lieu

## Introduction

Pour étudier la Terre, le géographe doit la situer parmi les autres planètes, la représenter sur une feuille plane et repérer précisément chaque lieu. Ce travail pratique rassemble ces trois savoir-faire : classer les planètes, choisir et lire une carte, donner la latitude et la longitude d’un lieu.

## Corps

## 1. Les planètes du système solaire

Le **système solaire** est formé du **Soleil**, une étoile, et de tous les corps qui tournent autour de lui. Depuis 2006, l’Union astronomique internationale (UAI) appelle **planète** un corps qui tourne autour du Soleil, qui est assez massif pour être presque **sphérique** et qui a **fait le vide** autour de son orbite. Il y en a **huit**.

| Famille | Planètes | Caractères |
|---|---|---|
| **Planètes telluriques** (rocheuses) | Mercure, Vénus, Terre, Mars | petites, denses, surface solide, proches du Soleil |
| **Planètes géantes** (gazeuses ou joviennes) | Jupiter, Saturne, Uranus, Neptune | très grosses, peu denses, surtout hydrogène et hélium, nombreux satellites, anneaux |

Entre Mars et Jupiter se trouve la **ceinture d’astéroïdes**. Les **planètes naines** (Cérès, Pluton, Éris, Makémaké, Hauméa) n’ont pas fait le vide autour de leur orbite : Pluton n’est plus classée parmi les planètes depuis 2006. Il faut aussi distinguer :

- la **comète**, un bloc de glace et de poussières qui développe une chevelure et une queue en s’approchant du Soleil ;
- le **météore** (« étoile filante »), la traînée lumineuse d’un petit corps qui brûle dans l’atmosphère ;
- la **météorite**, le morceau qui atteint le sol.

La Terre est la **seule planète connue** où l’eau existe sous ses trois états et où la vie est présente.

## 2. Représenter la Terre : les projections

On ne peut pas aplatir une sphère sans la déformer. Une **projection cartographique** est une méthode pour représenter la surface courbe de la Terre sur un plan. Toute projection **déforme** soit les surfaces, soit les angles (les formes), soit les distances.

| Projection | Surface de projection | Avantage | Déformation |
|---|---|---|---|
| **Cylindrique** (Mercator, 1569) | un cylindre autour de l’équateur | conserve les angles : utile pour la navigation | les surfaces sont exagérées vers les pôles : le Groenland (2,2 millions de km²) paraît aussi grand que l’Afrique (30 millions de km²) |
| **Conique** (Lambert, 1772) | un cône posé sur le globe | bonne représentation des latitudes moyennes | déforme les régions proches de l’équateur et des pôles |
| **Azimutale** (polaire, plane) | un plan tangent en un point, souvent un pôle | bonne représentation des régions polaires | déforme fortement les régions éloignées du point de contact |

*[Schéma : trois petits dessins côte à côte montrant le globe avec un cylindre autour de l’équateur (projection cylindrique), un cône posé sur l’hémisphère Nord (projection conique) et un plan touchant le pôle Nord (projection azimutale)]*

Il existe aussi des projections qui **respectent les surfaces** (comme celle de Peters), utiles pour comparer la taille des continents : l’Afrique y retrouve sa vraie place.

## 3. Les éléments d’une carte et l’échelle

Une carte doit comporter : un **titre**, une **orientation** (flèche du nord), une **légende** (signification des couleurs et symboles), une **échelle** et une **source** avec une date.

L’**échelle** est le rapport entre une distance sur la carte et la distance réelle :

- l’**échelle numérique** est une fraction : **1/50 000** signifie que 1 cm sur la carte représente 50 000 cm, soit **500 m** sur le terrain ;
- l’**échelle graphique** est un segment gradué : par exemple, un segment de 2 cm marqué « 10 km ».

Une **grande échelle** (1/10 000) montre un petit espace avec beaucoup de détails (plan de quartier). Une **petite échelle** (1/10 000 000) montre un grand espace avec peu de détails (carte de l’Afrique). Plus le dénominateur est grand, plus l’échelle est petite.

**Calculer une distance réelle** : distance réelle = distance sur la carte × dénominateur de l’échelle, puis on convertit (100 000 cm = 1 km).

## 4. Se repérer : les coordonnées géographiques

Le globe est quadrillé de lignes imaginaires :

- les **parallèles** sont des cercles parallèles à l’équateur ; le plus grand est l’**équateur** (0°) ;
- les **méridiens** sont des demi-cercles qui vont d’un pôle à l’autre ; le méridien d’origine est celui de **Greenwich** (0°).

La **latitude** d’un lieu est l’angle qui le sépare de l’équateur : de **0° à 90° Nord ou Sud**. La **longitude** est l’angle qui le sépare du méridien de Greenwich : de **0° à 180° Est ou Ouest**. Un degré se divise en 60 minutes (′).

| Lieu | Latitude | Longitude |
|---|---|---|
| Dakar | 14° 40′ N | 17° 26′ O |
| Saint-Louis | 16° 02′ N | 16° 30′ O |
| Ziguinchor | 12° 35′ N | 16° 16′ O |

On écrit toujours la latitude en premier. Sur un méridien, un degré de latitude mesure environ **111 km**.

## À retenir

```json
[
  {"notion": "Planètes telluriques", "essentiel": "Mercure, Vénus, Terre, Mars : petites, rocheuses, proches du Soleil"},
  {"notion": "Planètes géantes", "essentiel": "Jupiter, Saturne, Uranus, Neptune : grosses, gazeuses, peu denses"},
  {"notion": "Projection", "essentiel": "Représentation de la sphère sur un plan ; toute projection déforme surfaces, angles ou distances"},
  {"notion": "Échelle", "essentiel": "1/50 000 : 1 cm sur la carte = 50 000 cm = 500 m sur le terrain"},
  {"notion": "Latitude", "essentiel": "Angle par rapport à l’équateur, de 0° à 90° Nord ou Sud"},
  {"notion": "Longitude", "essentiel": "Angle par rapport au méridien de Greenwich, de 0° à 180° Est ou Ouest"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces planètes dans la bonne famille : Mars, Saturne, Vénus, Neptune, Mercure, Jupiter.",
    "donnees": {"categories": {"telluriques": "Planètes telluriques", "geantes": "Planètes géantes"}},
    "reponse": {"telluriques": ["Mars", "Vénus", "Mercure"], "geantes": ["Saturne", "Neptune", "Jupiter"]},
    "corrige": "Telluriques : Mars, Vénus, Mercure (rocheuses, proches du Soleil). Géantes : Saturne, Neptune, Jupiter (gazeuses).",
    "indice": "Les quatre planètes les plus proches du Soleil sont rocheuses."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La projection de Mercator :", "choix": ["respecte les surfaces", "respecte les angles et agrandit les régions polaires", "représente bien seulement les pôles"]},
      {"q": "La latitude se mesure par rapport :", "choix": ["au méridien de Greenwich", "à l’équateur", "au tropique du Cancer"]},
      {"q": "Une « étoile filante » est :", "choix": ["une météorite tombée au sol", "un météore", "une comète"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. Elle respecte les angles et agrandit les régions polaires (le Groenland paraît énorme). 2. À l’équateur. 3. Un météore : la traînée lumineuse d’un petit corps qui brûle dans l’atmosphère.",
    "indice": "Relis le tableau des projections et la partie 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Sur une carte au 1/2 000 000, Dakar et Thiès sont séparées de 3,5 cm. Calcule la distance réelle en kilomètres.",
    "donnees": null,
    "reponse": {"distance_km": 70},
    "corrige": "3,5 × 2 000 000 = 7 000 000 cm. 7 000 000 cm = 70 000 m = 70 km : c’est bien l’ordre de grandeur de la distance entre Dakar et Thiès.",
    "indice": "Multiplie par le dénominateur, puis divise par 100 000 pour passer des centimètres aux kilomètres."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Une carte au 1/10 000 est à plus grande échelle qu’une carte au 1/1 000 000.",
      "Dakar a une latitude Nord et une longitude Ouest.",
      "Pluton est la neuvième planète du système solaire.",
      "Toute projection déforme au moins une partie de la réalité."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : plus le dénominateur est petit, plus l’échelle est grande. 2. Vrai : 14° 40′ N et 17° 26′ O. 3. Faux : depuis 2006, Pluton est une planète naine ; il y a huit planètes. 4. Vrai : on ne peut pas aplatir une sphère sans la déformer.",
    "indice": "Compare les dénominateurs, puis relis les parties 1 et 4."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Sur une carte du monde en projection de Mercator, l’Afrique et le Groenland semblent avoir presque la même taille. Explique pourquoi et indique quel type de carte il faudrait utiliser pour comparer la superficie des continents.",
    "donnees": null,
    "reponse": null,
    "corrige": "La projection de Mercator est une projection cylindrique : elle conserve les angles, mais elle agrandit de plus en plus les surfaces quand on s’éloigne de l’équateur. Le Groenland, situé près du pôle Nord, est donc très exagéré, alors que l’Afrique, traversée par l’équateur, l’est peu. En réalité, l’Afrique (environ 30 millions de km²) est près de 14 fois plus grande que le Groenland (environ 2,2 millions de km²). Pour comparer les superficies, il faut une projection qui respecte les surfaces (projection équivalente, comme celle de Peters).",
    "indice": "Pense à ce que la projection de Mercator conserve et à ce qu’elle déforme."
  }
]
```

## Sources et fidélité

- Programme : Office du Bac, programme de géographie de Seconde ; Jangalma, géographie 2nde, « Travaux pratiques : les planètes du système solaire » et « Les formes de représentation de la Terre ».
- Rédaction originale, aucun passage recopié. Non repris de Jangalma : le critère « non lumineux par lui-même » dans la définition d’une planète ; le météore défini comme le fragment qui atteint le sol (c’est la météorite) ; Éris donnée plus grande que Pluton ; « les trois premières planètes naines » ; les nombres de satellites, dépassés. Ajouts : les coordonnées de villes sénégalaises, la projection de Peters.

## Points à vérifier

```json
[
  "Le TP demande-t-il de construire une carte ou un tableau des planètes avec des données chiffrées (distances, durées de révolution) ?",
  "La projection de Peters (ou une projection équivalente) est-elle citée en classe ?"
]
```
