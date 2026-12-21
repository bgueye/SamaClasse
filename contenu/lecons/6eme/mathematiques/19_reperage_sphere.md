# Repérage sur la sphère (6ème, mathématiques)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, mathématiques, n° 19 « Repérage sur la sphère » (`chapitre_id` 867, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Se repérer sur la Terre : latitude et longitude

## Objectifs

- Connaître le vocabulaire du globe terrestre : pôles, équateur, hémisphères, méridiens, parallèles
- Comprendre la latitude et la longitude d’un lieu
- Lire et écrire les coordonnées géographiques d’un lieu
- Dire dans quel hémisphère se trouve un lieu

## Introduction

Sur une feuille, on repère un point avec deux coordonnées. Sur la Terre, qui a presque la forme d’une **boule**, on fait de même : chaque ville a une **latitude** et une **longitude**. Dakar, par exemple, est à environ 15° Nord et 17° Ouest.

## Corps

## 1. Le globe terrestre

*[Schéma : globe terrestre avec l’axe des pôles vertical (pôle Nord en haut, pôle Sud en bas), l’équateur en trait épais, deux parallèles au nord et au sud, le méridien de Greenwich en couleur et deux autres méridiens, l’hémisphère Nord légèrement teinté]*

- La Terre tourne autour d’un axe qui passe par le **pôle Nord** et le **pôle Sud** : l’**axe des pôles**.
- L’**équateur** est le grand cercle situé à égale distance des deux pôles. Il partage la Terre en deux **hémisphères** : l’hémisphère **Nord** et l’hémisphère **Sud**.
- Un **méridien** est un demi-cercle qui va d’un pôle à l’autre. Le **méridien d’origine** (0°) passe par **Greenwich**, près de Londres.
- Un **parallèle** est un cercle parallèle à l’équateur. L’équateur est le seul parallèle qui soit un grand cercle.

## 2. Latitude et longitude

- La **latitude** d’un lieu indique de combien de degrés il est **au nord ou au sud de l’équateur**. Elle va de **0°** (équateur) à **90° N** ou **90° S** (pôles). Tous les lieux d’un même **parallèle** ont la **même latitude**.
- La **longitude** d’un lieu indique de combien de degrés il est **à l’est ou à l’ouest du méridien de Greenwich**. Elle va de **0°** à **180° E** ou **180° O** (on écrit aussi W, pour *West*). Tous les lieux d’un même **méridien** ont la **même longitude**.

## 3. Les coordonnées géographiques

On donne d’abord la latitude, puis la longitude :

| Lieu | Coordonnées (environ) |
|---|---|
| Dakar | 15° N ; 17° O |
| Bamako | 13° N ; 8° O |
| Paris | 49° N ; 2° E |
| Point de l’équateur sur le méridien de Greenwich | 0° ; 0° |

- Un lieu de latitude **N** est dans l’hémisphère Nord ; de latitude **S**, dans l’hémisphère Sud.
- Un lieu de longitude **E** est à l’est de Greenwich ; de longitude **O** (W), à l’ouest.
- Le point T(60° N ; 20° O) est dans l’hémisphère Nord, à l’ouest de Greenwich.

## À retenir

```json
[
  {"notion": "Équateur", "essentiel": "Grand cercle à égale distance des pôles ; il sépare les hémisphères Nord et Sud"},
  {"notion": "Méridien", "essentiel": "Demi-cercle d’un pôle à l’autre ; le méridien d’origine passe par Greenwich"},
  {"notion": "Parallèle", "essentiel": "Cercle parallèle à l’équateur"},
  {"notion": "Latitude", "essentiel": "De 0° à 90° Nord ou Sud de l’équateur ; même parallèle, même latitude"},
  {"notion": "Longitude", "essentiel": "De 0° à 180° Est ou Ouest de Greenwich ; même méridien, même longitude"}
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
      {"q": "Un demi-cercle qui va d’un pôle à l’autre est :", "choix": ["un parallèle", "un méridien", "l’équateur"]},
      {"q": "Le cercle qui sépare la Terre en deux hémisphères est :", "choix": ["l’équateur", "le méridien de Greenwich", "l’axe des pôles"]},
      {"q": "Le point de l’équateur situé sur le méridien de Greenwich a pour coordonnées :", "choix": ["0° ; 0°", "90° N ; 0°", "0° ; 180°"]}
    ]},
    "reponse": [1, 0, 0],
    "corrige": "1. Un méridien. 2. L’équateur. 3. 0° ; 0° : latitude 0 (équateur) et longitude 0 (Greenwich).",
    "indice": "Relis la partie 1."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Tout méridien coupe l’équateur en un seul point.",
      "Les lieux situés sur le même méridien ont la même latitude.",
      "Les lieux situés sur le même méridien ont la même longitude.",
      "Les lieux situés sur le même parallèle ont la même latitude."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : un méridien va du nord au sud, ses points ont des latitudes différentes. 3. Vrai. 4. Vrai.",
    "indice": "La latitude se lit sur les parallèles, la longitude sur les méridiens."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces lieux selon leur hémisphère : T (60° N ; 20° O), B (70° N ; 20° E), H (14° S ; 10° O), K (10° S ; 14° E).",
    "donnees": {"categories": {"nord": "Hémisphère Nord", "sud": "Hémisphère Sud"}},
    "reponse": {"nord": ["T", "B"], "sud": ["H", "K"]},
    "corrige": "Nord : T et B (latitudes N). Sud : H et K (latitudes S).",
    "indice": "Regarde la lettre N ou S de la latitude (le premier nombre)."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Dakar (15° N ; 17° O) est :", "choix": ["au nord de l’équateur et à l’ouest de Greenwich", "au sud de l’équateur et à l’est de Greenwich", "sur l’équateur"]},
      {"q": "La latitude d’un lieu est au plus de :", "choix": ["90°", "180°", "360°"]},
      {"q": "Le méridien d’origine passe par :", "choix": ["Dakar", "Greenwich", "le pôle Nord seulement"]}
    ]},
    "reponse": [0, 0, 1],
    "corrige": "1. Au nord de l’équateur (N) et à l’ouest de Greenwich (O). 2. 90° (aux pôles). 3. Greenwich (il passe aussi par les deux pôles, comme tous les méridiens).",
    "indice": "N ou S pour la latitude, E ou O pour la longitude."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Bamako (13° N ; 8° O) et Dakar (15° N ; 17° O) sont-elles sur le même parallèle ? sur le même méridien ? Laquelle est la plus à l’ouest ? Laquelle est la plus au nord ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "Elles n’ont ni la même latitude (13° et 15°), ni la même longitude (8° et 17°) : elles ne sont ni sur le même parallèle ni sur le même méridien. Dakar est la plus à l’ouest, car sa longitude Ouest est plus grande (17° O contre 8° O). Dakar est aussi un peu plus au nord, car sa latitude Nord est plus grande (15° N contre 13° N).",
    "indice": "Compare les latitudes entre elles, puis les longitudes entre elles."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 6ème (p. 74 et 75 : exercices seulement) ; Nomad Education, 6e Sénégal, « Géométrie dans l’espace » (partie « Repérage sur la sphère »). Aucune source ne donne de cours complet pour ce chapitre.
- Rédaction originale, aucun passage recopié. Les phrases à compléter, les affirmations sur les méridiens et parallèles et les lieux T, B, H, K viennent des exercices 3, 5, 6 et 9 du fascicule ; Dakar, Bamako et Paris sont cités dans les exercices 7 et 8.
- Coordonnées arrondies au degré (Dakar : 14° 41′ N, 17° 27′ O ; Bamako : 12° 39′ N, 8° 0′ O ; Paris : 48° 51′ N, 2° 21′ E), à vérifier sur le globe ou l’atlas de la classe.
- Repère de schéma : globe terrestre avec pôles, équateur, parallèles et méridiens.

## Points à vérifier

```json
[
  "Le cahier écrit-il les longitudes Ouest avec « O » ou avec « W » ?",
  "Les coordonnées arrondies de Dakar (15° N ; 17° O) et de Bamako (13° N ; 8° O) conviennent-elles, ou faut-il les degrés et minutes ?"
]
```
