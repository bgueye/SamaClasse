# Étude de situation et caractéristiques de la Terre (3ème, géographie)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, géographie, n° 1 « Étude de situation et caractéristiques de la Terre » (`chapitre_id` 398, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La Terre dans le système solaire : situation, forme et mouvements

## Objectifs

- Situer la Terre dans le système solaire
- Décrire la forme et les dimensions de la Terre
- Expliquer les conséquences de la rotation et de la révolution
- Calculer un décalage horaire

## Introduction

La Terre est la seule planète connue où la vie existe. Elle tourne sur elle-même et autour du Soleil : ces mouvements expliquent l’alternance du jour et de la nuit, les saisons et les différences d’heure entre les pays. Quand il est midi à Dakar, il est déjà 13 h à Paris en hiver et 17 h à Pékin.

## Corps

## 1. La Terre dans le système solaire

Le **système solaire** est formé d’une étoile, le **Soleil**, et de **huit planètes** qui tournent autour : Mercure, Vénus, **la Terre**, Mars (planètes telluriques, rocheuses), Jupiter, Saturne, Uranus, Neptune (planètes gazeuses). Il appartient à une galaxie, la **Voie lactée**.

La Terre est la **troisième planète** à partir du Soleil, à environ **150 millions de km**. Elle a un satellite naturel, la **Lune**.

## 2. Forme et dimensions

- La Terre est une **sphère** légèrement aplatie aux pôles.
- Rayon moyen : environ **6 370 km** ; circonférence à l’équateur : environ **40 000 km**.
- Sa surface est couverte à environ **71 % d’eau** (océans, mers) : on l’appelle la « planète bleue ».

Pour se repérer, on utilise les **coordonnées géographiques** : la **latitude** (de 0° à l’équateur à 90° aux pôles, nord ou sud) et la **longitude** (de 0° au méridien de Greenwich à 180°, est ou ouest). Dakar est située vers 14° 40′ N et 17° 26′ O.

## 3. La rotation et ses conséquences

La Terre tourne sur elle-même, d’ouest en est, autour d’un axe passant par les pôles, en **24 heures** : c’est la **rotation**.

Conséquences :

- l’**alternance du jour et de la nuit** ;
- le **décalage horaire** : la Terre fait 360° en 24 h, soit **15° par heure**. Le monde est divisé en **24 fuseaux horaires**. Quand on va vers l’**est**, on **ajoute** une heure par fuseau ; vers l’**ouest**, on en **retire** une.

Le Sénégal est à l’heure du méridien de Greenwich (**heure GMT**, ou UTC + 0).

## 4. La révolution et ses conséquences

La Terre tourne autour du Soleil en **365 jours 6 heures** environ : c’est la **révolution**. Tous les quatre ans, on ajoute un jour (le 29 février) : c’est l’année **bissextile**.

L’axe de la Terre est **incliné** d’environ **23° 26′**. Avec la révolution, cette inclinaison explique :

- les **saisons** (les rayons du Soleil n’arrivent pas avec la même inclinaison selon les moments de l’année) ;
- l’**inégale durée du jour et de la nuit** selon la latitude et la saison ;
- les **lignes remarquables** : tropique du Cancer et tropique du Capricorne (23° 26′), cercles polaires (66° 34′).

## À retenir

```json
[
  {"notion": "Situation", "essentiel": "Troisième planète du système solaire, à environ 150 millions de km du Soleil"},
  {"notion": "Forme", "essentiel": "Sphère aplatie aux pôles ; 40 000 km de circonférence ; 71 % d’eau"},
  {"notion": "Rotation", "essentiel": "24 h sur elle-même : jour et nuit, décalage horaire (15° par heure)"},
  {"notion": "Révolution", "essentiel": "365 jours 6 heures autour du Soleil ; avec l’inclinaison de l’axe : les saisons"},
  {"notion": "Décalage horaire", "essentiel": "Vers l’est on ajoute, vers l’ouest on retire une heure par fuseau ; Sénégal à GMT"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mouvement ou élément à sa conséquence.",
    "donnees": {
      "gauche": ["La rotation", "La révolution et l’inclinaison de l’axe", "La forme sphérique", "Les 24 fuseaux horaires"],
      "droite": ["Les saisons", "Le jour et la nuit", "L’inégale répartition de la chaleur selon la latitude", "Le décalage horaire entre les pays"]
    },
    "reponse": {"La rotation": "Le jour et la nuit", "La révolution et l’inclinaison de l’axe": "Les saisons", "La forme sphérique": "L’inégale répartition de la chaleur selon la latitude", "Les 24 fuseaux horaires": "Le décalage horaire entre les pays"},
    "corrige": "Rotation : jour et nuit. Révolution et inclinaison : saisons. Forme sphérique : les rayons du Soleil arrivent plus obliquement vers les pôles, d’où l’inégale répartition de la chaleur. Fuseaux : décalage horaire.",
    "indice": "Relis les parties 3 et 4."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La Terre est la planète numéro … à partir du Soleil :", "choix": ["deux", "trois", "quatre"]},
      {"q": "La rotation de la Terre dure environ :", "choix": ["24 heures", "365 jours", "29 jours"]},
      {"q": "La Terre tourne sur elle-même :", "choix": ["d’est en ouest", "d’ouest en est", "du nord au sud"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Troisième (après Mercure et Vénus). 2. 24 heures. 3. D’ouest en est : c’est pourquoi le Soleil semble se lever à l’est.",
    "indice": "Relis les parties 1 et 3."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Il est 10 h à Dakar (GMT). Quelle heure est-il à Moscou, située 3 fuseaux à l’est ? Et à New York, située 5 fuseaux à l’ouest ?",
    "donnees": null,
    "reponse": {"moscou_h": 13, "new_york_h": 5},
    "corrige": "Moscou : 10 + 3 = 13 h. New York : 10 − 5 = 5 h du matin.",
    "indice": "Vers l’est on ajoute, vers l’ouest on retire une heure par fuseau."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux villes sont séparées de 60° de longitude. Combien d’heures de décalage y a-t-il entre elles ?",
    "donnees": null,
    "reponse": {"decalage_h": 4},
    "corrige": "La Terre tourne de 15° par heure : 60 ÷ 15 = 4 heures.",
    "indice": "360° en 24 h, soit 15° par heure."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pourquoi un match de football joué à 20 h à Paris est-il retransmis en direct à 19 h à Dakar en hiver ? Explique à l’aide de la leçon.",
    "donnees": null,
    "reponse": null,
    "corrige": "La Terre tourne d’ouest en est : les pays situés plus à l’est voient le Soleil plus tôt et ont une heure plus avancée. Paris est à l’est de Dakar ; en hiver, la France est à l’heure GMT + 1 alors que le Sénégal est à GMT. Il y a donc une heure de décalage : 20 h à Paris correspond à 19 h à Dakar.",
    "indice": "Pense à la rotation et aux fuseaux horaires."
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Sunudaara, histoire-géographie 3e (« Étude de situation et caractéristiques de la Terre »).
- Rédaction originale, aucun passage recopié. Chiffres usuels arrondis (distance au Soleil, rayon, circonférence).

## Points à vérifier

```json
[
  "Les coordonnées géographiques et les fuseaux horaires sont-ils traités dans ce chapitre en 3ème ?",
  "Exercice 5 : la France passe à GMT + 2 en été ; garder l’exemple en hiver ?"
]
```
