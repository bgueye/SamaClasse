# TP : carte des formes de relief, initiation à la coupe topographique (Seconde L, géographie)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, géographie, n° 16 « TP : carte des formes de relief, initiation à la coupe topographique » (`chapitre_id` 168)
- Statut prévu : `a_verifier`

## Titre

TP : la carte du relief et la coupe topographique

## Objectifs

- Réaliser une carte des grands ensembles de relief avec une légende adaptée
- Lire les courbes de niveau d’une carte topographique
- Construire une coupe topographique
- Calculer une exagération des hauteurs

## Introduction

Une carte ordinaire est plate : comment y montrer les hauteurs et les creux ? Les cartographes utilisent des **couleurs d’altitude** sur les cartes à petite échelle, et des **courbes de niveau** sur les cartes topographiques à grande échelle. À partir de ces courbes, on peut dessiner une **coupe topographique**, c’est-à-dire le profil du terrain le long d’une ligne, comme si on le coupait au couteau.

## Corps

## 1. La carte des formes de relief

Sur un fond de carte (du monde ou de l’Afrique), on représente les grands ensembles de relief par des **teintes d’altitude** qui suivent une logique : du **vert** pour les plaines basses, au **jaune**, puis à l’**orange** et au **marron** de plus en plus foncé pour les hautes terres. Les mers sont en **bleu**, plus foncé pour les grandes profondeurs.

On ajoute :

- les **noms** des grandes chaînes de montagnes, en majuscules, le long de leur axe (ANDES, HIMALAYA, ATLAS) ;
- les **sommets** importants par un petit triangle et leur altitude (Kilimandjaro, environ 5 895 m) ;
- les **grands fleuves** en bleu ;
- une **légende** organisée (altitudes en mètres, du plus bas au plus haut), un titre, une orientation et une échelle.

## 2. Lire les courbes de niveau

Une **courbe de niveau** est une ligne qui relie tous les points de **même altitude**. L’écart d’altitude entre deux courbes voisines est l’**équidistance** (par exemple 10 m ou 20 m) ; certaines courbes, plus épaisses, portent leur altitude (courbes maîtresses).

Pour les lire :

- des courbes **serrées** indiquent une **pente forte** ; des courbes **écartées**, une **pente douce** ;
- des courbes fermées en cercles emboîtés, de plus en plus hautes vers le centre, indiquent un **sommet** (colline, butte) ; de plus en plus basses vers le centre, une **cuvette** ;
- une **vallée** se reconnaît aux courbes en forme de **V** dont la pointe est tournée **vers l’amont** (vers les hauteurs) ; une **croupe** (avancée de relief), aux courbes en V tournées vers l’aval.

## 3. Construire une coupe topographique

**Matériel** : la carte topographique, une bande de papier, du papier millimétré, une règle, un crayon.

**Étape 1 : le trait de coupe.** Trace sur la carte un segment entre deux points, **A** et **B**.

**Étape 2 : le relevé.** Pose le bord d’une bande de papier le long du segment AB. Marque A et B, puis chaque point où le segment coupe une courbe de niveau, en notant son **altitude**. Note aussi les éléments utiles : cours d’eau, route, village.

**Étape 3 : le repère.** Sur le papier millimétré, trace une **ligne de base** de même longueur que AB (échelle horizontale = échelle de la carte). Trace à gauche un **axe vertical** gradué en altitudes : c’est l’**échelle des hauteurs**, choisie pour que le relief soit lisible (par exemple 1 cm pour 20 m).

**Étape 4 : le report.** Pose la bande de papier sur la ligne de base et, à la verticale de chaque marque, place un point à la bonne altitude.

**Étape 5 : le profil.** Relie les points par une **ligne courbe** régulière (pas de traits droits, pas d’angles), en arrondissant les sommets et les fonds de vallée. Colorie légèrement le dessous du profil.

**Étape 6 : l’habillage.** Ajoute un titre, l’orientation de la coupe (par exemple « coupe NO-SE »), les deux échelles, et les noms des éléments (vallée, colline, rivière).

*[Schéma : en haut, une petite carte avec des courbes de niveau de 20 m en 20 m formant une colline (sommet à 120 m) et une vallée, et un trait de coupe A-B ; en bas, la coupe topographique correspondante, avec la ligne de base, l’axe des altitudes de 0 à 140 m et le profil qui monte vers la colline puis descend vers la vallée]*

## 4. L’exagération des hauteurs

Sur une coupe, on choisit souvent une échelle verticale plus grande que l’échelle horizontale ; sinon, le relief paraîtrait presque plat. L’**exagération des hauteurs** indique combien de fois les hauteurs sont agrandies par rapport aux longueurs :

**exagération = dénominateur de l’échelle horizontale ÷ dénominateur de l’échelle verticale**

Exemple : carte au 1/50 000 ; échelle verticale de 1 cm pour 100 m, c’est-à-dire 1/10 000. Exagération = 50 000 ÷ 10 000 = **5** : les hauteurs sont agrandies 5 fois. Il faut l’indiquer sur la coupe, car elle rend les pentes plus raides qu’en réalité.

## À retenir

```json
[
  {"notion": "Teintes d’altitude", "essentiel": "Du vert (plaines basses) au marron foncé (hautes montagnes), avec une légende ordonnée"},
  {"notion": "Courbe de niveau", "essentiel": "Ligne qui relie les points de même altitude ; l’équidistance est l’écart entre deux courbes"},
  {"notion": "Lecture des pentes", "essentiel": "Courbes serrées : pente forte ; courbes écartées : pente douce"},
  {"notion": "Coupe topographique", "essentiel": "Trait de coupe, relevé sur une bande de papier, report sur un repère, profil en courbe régulière"},
  {"notion": "Exagération des hauteurs", "essentiel": "Dénominateur de l’échelle horizontale ÷ dénominateur de l’échelle verticale"}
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
      {"q": "Une courbe de niveau relie des points :", "choix": ["de même altitude", "de même distance à la mer", "de même température"]},
      {"q": "Des courbes de niveau très serrées indiquent :", "choix": ["une pente douce", "une pente forte", "une plaine"]},
      {"q": "Sur une carte du relief, les plaines basses sont en général coloriées en :", "choix": ["marron foncé", "vert", "blanc"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. De même altitude. 2. Une pente forte. 3. En vert ; les teintes deviennent jaunes, orange puis marron avec l’altitude.",
    "indice": "Relis les parties 1 et 2."
  },
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "L’équidistance est l’écart d’altitude entre deux courbes de niveau voisines.",
      "Sur une coupe, on relie les points par des traits droits.",
      "Une vallée se reconnaît à des courbes en V dont la pointe est tournée vers l’amont.",
      "L’exagération des hauteurs rend les pentes plus raides qu’en réalité."
    ]},
    "reponse": [true, false, true, true],
    "corrige": "1. Vrai. 2. Faux : on trace une ligne courbe régulière. 3. Vrai. 4. Vrai : il faut donc l’indiquer sur la coupe.",
    "indice": "Relis les parties 2, 3 et 4."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une carte topographique est au 1/25 000. Sur la coupe, l’échelle verticale est de 1 cm pour 50 m. Calcule l’exagération des hauteurs.",
    "donnees": null,
    "reponse": {"exageration": 5},
    "corrige": "1 cm pour 50 m = 1 cm pour 5 000 cm : l’échelle verticale est 1/5 000. Exagération = 25 000 ÷ 5 000 = 5.",
    "indice": "Convertis d’abord l’échelle verticale en échelle numérique (50 m = 5 000 cm)."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Sur une carte où l’équidistance est de 20 m, un trait de coupe part de la courbe 40 m et traverse 4 courbes successives en montant jusqu’au sommet. Quelle est l’altitude de la dernière courbe traversée ? Quelle dénivellation a-t-on gravie depuis la courbe de départ ?",
    "donnees": null,
    "reponse": {"altitude_derniere_courbe": 120, "denivellation": 80},
    "corrige": "Les 4 courbes traversées valent 60, 80, 100 et 120 m : la dernière est à 120 m. Dénivellation : 120 − 40 = 80 m (4 × 20 m).",
    "indice": "Ajoute 20 m pour chaque courbe traversée en montant."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pourquoi est-il nécessaire d’exagérer les hauteurs pour faire la coupe topographique d’une région de plaine comme le bassin arachidier, et pourquoi faut-il toujours l’indiquer ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Dans une plaine comme le bassin arachidier, les différences d’altitude sont très faibles (quelques dizaines de mètres) par rapport aux distances (plusieurs kilomètres). Avec la même échelle pour les longueurs et les hauteurs, le profil serait presque une ligne droite : on ne verrait ni les petites vallées ni les légères ondulations. On agrandit donc les hauteurs pour rendre le relief visible. Mais cette exagération rend les pentes beaucoup plus raides qu’en réalité ; si on ne l’indiquait pas, le lecteur croirait voir de vraies collines. C’est pourquoi on note toujours les deux échelles et la valeur de l’exagération.",
    "indice": "Compare les dénivellations et les distances dans une plaine."
  }
]
```

## Sources et fidélité

- Programme : Office du Bac, programme de géographie de Seconde (intitulé du TP). Aucune fiche de TP n’a été trouvée en ligne ; la méthode suit les règles habituelles de la cartographie scolaire.
- Rédaction originale.

## Points à vérifier

```json
[
  "Le professeur fournit-il un extrait de carte topographique sénégalaise pour la coupe ? On pourrait photographier l’exemple du cahier.",
  "La carte des formes de relief porte-t-elle sur le monde ou sur l’Afrique ?",
  "L’exagération des hauteurs est-elle au programme de Seconde L ?"
]
```
