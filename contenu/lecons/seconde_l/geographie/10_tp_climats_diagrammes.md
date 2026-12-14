# TP : carte des climats et construction de diagrammes (Seconde L, géographie)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, géographie, n° 10 « TP : carte des climats et construction de diagrammes » (`chapitre_id` 162)
- Statut prévu : `a_verifier`

## Titre

TP : la carte des climats et le diagramme ombrothermique

## Objectifs

- Localiser les grands types de climat sur une carte du monde
- Construire un diagramme ombrothermique à partir d’un tableau de données
- Repérer les mois secs avec la règle P ≤ 2T
- Identifier un climat à partir de son diagramme

## Introduction

Un **diagramme ombrothermique** (du grec *ombros*, la pluie, et *thermos*, la chaleur) représente sur un même graphique les **températures** et les **précipitations** moyennes de chaque mois en un lieu. D’un coup d’œil, on voit la saison des pluies, la saison sèche, les mois chauds et les mois froids : il permet d’identifier un climat. Ce TP apprend à le construire, puis à placer les grands climats sur une carte du monde.

## Corps

## 1. Les grands types de climat

| Zone | Climat | Températures | Précipitations | Exemple |
|---|---|---|---|---|
| Intertropicale | **équatorial** | chaud toute l’année (25 à 27 °C), amplitude très faible | abondantes toute l’année (plus de 1 500 mm), pas de saison sèche | Libreville, Kinshasa |
| | **tropical humide** | chaud, amplitude faible | saison des pluies longue, saison sèche courte | Ziguinchor, Abidjan (subéquatorial) |
| | **tropical sec** (soudanien, sahélien) | chaud, très chaud avant les pluies | saison des pluies courte (3 à 4 mois), saison sèche longue | Dakar, Kaolack, Matam |
| | **désertique chaud** | très chaud, forte amplitude entre le jour et la nuit | moins de 200 mm, irrégulières | Sahara, Atar |
| Tempérée | **méditerranéen** | étés chauds, hivers doux | pluies en automne et en hiver, été sec | Alger, Marseille |
| | **océanique** | étés frais, hivers doux | pluies toute l’année | Brest, Londres |
| | **continental** | étés chauds, hivers très froids | pluies surtout en été | Moscou |
| Polaire | **polaire** | froid toute l’année | faibles, surtout sous forme de neige | Groenland, Antarctique |

Les **climats de montagne** se rencontrent dans toutes les zones : ils sont plus frais et souvent plus humides que le climat de la plaine voisine.

**Pour la carte des climats** : on colorie chaque climat d’une couleur, du plus chaud (rouge, orange) au plus froid (bleu, violet), en suivant une **logique de couleurs** : le climat désertique en jaune, les climats humides en vert. La légende est organisée par zone (intertropicale, tempérée, polaire).

## 2. Construire un diagramme ombrothermique

On part d’un tableau des moyennes mensuelles. Exemple : **Dakar** (valeurs arrondies, données de la classe à préférer si elles diffèrent).

| Mois | J | F | M | A | M | J | J | A | S | O | N | D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T (°C) | 21 | 21 | 21 | 22 | 23 | 26 | 27 | 28 | 28 | 28 | 26 | 23 |
| P (mm) | 1 | 1 | 0 | 0 | 1 | 12 | 60 | 160 | 130 | 25 | 2 | 2 |

**Étape 1 : les axes.** Sur du papier millimétré, trace un axe horizontal de 12 cm : 1 cm par mois, avec l’initiale de chaque mois au milieu de son intervalle.

**Étape 2 : l’axe des températures**, à **gauche**, en rouge : par exemple 1 cm pour 10 °C.

**Étape 3 : l’axe des précipitations**, à **droite**, en bleu, avec une échelle **double** : 1 cm pour **20 mm**. Ainsi, chaque fois que la graduation de gauche indique T, celle de droite indique 2T, à la même hauteur. Si les pluies sont très fortes, on peut agrandir l’axe des précipitations au-delà de la hauteur des températures.

**Étape 4 : les précipitations.** Pour chaque mois, dessine un **rectangle bleu** (une barre) de la hauteur des précipitations.

**Étape 5 : les températures.** Place pour chaque mois un **point rouge** au milieu de l’intervalle, puis relie les points par une **courbe rouge**.

**Étape 6 : le titre et la source** : « Diagramme ombrothermique de Dakar », avec la source des données.

*[Schéma : diagramme ombrothermique de Dakar construit avec les données du tableau ; barres bleues des précipitations (axe de droite, 0 à 200 mm), courbe rouge des températures (axe de gauche, 0 à 100 °C à la même hauteur, 1 °C pour 2 mm) ; les barres ne dépassent la courbe qu’en juillet, août et septembre]*

## 3. Lire le diagramme : la règle P ≤ 2T

Un mois est considéré comme **sec** quand ses précipitations en mm sont **inférieures ou égales au double** de sa température en °C : **P ≤ 2T**. Sur un diagramme bien construit (1 °C pour 2 mm), les mois secs sont ceux où la **barre reste sous la courbe**.

Pour Dakar : en juillet, 60 > 2 × 27 = 54 (mois humide) ; en octobre, 25 < 2 × 28 = 56 (mois sec). Dakar a donc **3 mois humides** (juillet, août, septembre) et **9 mois secs**.

**Pour commenter un diagramme**, on relève : le total annuel des pluies, le nombre et la place des mois humides, la température moyenne annuelle, le mois le plus chaud, le plus froid et l’amplitude annuelle ; puis on nomme le climat. Dakar : environ 400 mm, 3 mois humides, moyenne d’environ 24,5 °C, amplitude de 7 °C : **climat tropical sec** de type sahélien, adouci par la mer.

## À retenir

```json
[
  {"notion": "Diagramme ombrothermique", "essentiel": "Températures (courbe rouge, à gauche) et précipitations (barres bleues, à droite) de chaque mois"},
  {"notion": "Échelle double", "essentiel": "1 °C pour 2 mm : 10 °C à gauche à la même hauteur que 20 mm à droite"},
  {"notion": "Mois sec", "essentiel": "P ≤ 2T : la barre des pluies reste sous la courbe des températures"},
  {"notion": "Commentaire", "essentiel": "Total des pluies, mois humides, température moyenne, amplitude, puis nom du climat"},
  {"notion": "Climats intertropicaux", "essentiel": "Équatorial, tropical humide, tropical sec, désertique, selon la durée de la saison des pluies"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque climat à sa description.",
    "donnees": {
      "gauche": ["équatorial", "méditerranéen", "désertique chaud", "continental"],
      "droite": ["été sec, pluies en automne et en hiver", "chaud et pluvieux toute l’année", "hivers très froids et étés chauds", "moins de 200 mm de pluie par an"]
    },
    "reponse": {
      "équatorial": "chaud et pluvieux toute l’année",
      "méditerranéen": "été sec, pluies en automne et en hiver",
      "désertique chaud": "moins de 200 mm de pluie par an",
      "continental": "hivers très froids et étés chauds"
    },
    "corrige": "Équatorial : chaud et pluvieux toute l’année. Méditerranéen : été sec. Désertique chaud : moins de 200 mm. Continental : hivers très froids, étés chauds.",
    "indice": "Relis le tableau des grands types de climat."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Avec le tableau des données de Dakar, calcule le total annuel des précipitations (en mm) et l’amplitude thermique annuelle (en °C).",
    "donnees": null,
    "reponse": {"total_mm": 394, "amplitude": 7},
    "corrige": "Total : 1 + 1 + 0 + 0 + 1 + 12 + 60 + 160 + 130 + 25 + 2 + 2 = 394 mm. Amplitude : mois le plus chaud 28 °C, mois le plus froid 21 °C, donc 28 − 21 = 7 °C.",
    "indice": "Additionne les douze valeurs de P ; pour l’amplitude, fais la différence entre la plus haute et la plus basse valeur de T."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Applique la règle P ≤ 2T aux mois de Dakar. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Juin (T = 26 °C, P = 12 mm) est un mois sec.",
      "Juillet (T = 27 °C, P = 60 mm) est un mois sec.",
      "Septembre (T = 28 °C, P = 130 mm) est un mois humide.",
      "Octobre (T = 28 °C, P = 25 mm) est un mois humide."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : 12 ≤ 52. 2. Faux : 60 > 54, juillet est humide. 3. Vrai : 130 > 56. 4. Faux : 25 ≤ 56, octobre est sec.",
    "indice": "Pour chaque mois, compare P au double de T."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Sur un diagramme ombrothermique, si 10 °C sont à 1 cm, 1 cm vaut pour les pluies :", "choix": ["10 mm", "20 mm", "100 mm"]},
      {"q": "Les précipitations sont représentées par :", "choix": ["une courbe rouge", "des barres bleues", "des points noirs"]},
      {"q": "Un lieu avec 12 mois humides et une température proche de 26 °C toute l’année a un climat :", "choix": ["tropical sec", "équatorial", "méditerranéen"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. 20 mm : l’échelle des pluies est le double de celle des températures. 2. Des barres bleues. 3. Équatorial.",
    "indice": "Relis les étapes de construction et le tableau des climats."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Ziguinchor reçoit environ 1 400 mm de pluie par an, répartis sur 5 mois humides (juin à octobre), avec une température moyenne de 27 °C. Compare son climat à celui de Dakar et explique la différence.",
    "donnees": null,
    "reponse": null,
    "corrige": "Les deux villes ont un climat tropical, chaud toute l’année, avec une saison des pluies en été et une saison sèche le reste de l’année. Mais Ziguinchor est beaucoup plus arrosée : environ 1 400 mm contre 400 mm à Dakar, et 5 mois humides contre 3. Ziguinchor a donc un climat tropical humide (de type sud-soudanien ou guinéen), Dakar un climat tropical sec (sahélien) adouci par la mer. La différence vient de la latitude : Ziguinchor, plus au sud, reçoit la mousson plus tôt et plus longtemps, quand le front intertropical remonte vers le nord en été.",
    "indice": "Compare le total des pluies et le nombre de mois humides, puis pense au déplacement de la mousson."
  }
]
```

## Sources et fidélité

- Programme : Office du Bac, programme de géographie de Seconde (intitulé du TP). Aucune fiche de TP de Seconde n’a été trouvée ; la méthode s’appuie en partie sur la fiche de Sunudaara (5e) « Méthodologie de construction d’un diagramme climatique » et sur la règle de Gaussen (P ≤ 2T).
- Rédaction originale, aucun passage recopié. Non repris de Sunudaara : la contradiction entre l’introduction (pluies à gauche, températures à droite) et les étapes (l’inverse) ; la règle P = 2T donnée sans l’échelle qui la rend exacte. Les données de Dakar sont des valeurs arrondies, proches des normales récentes.

## Points à vérifier

```json
[
  "Les données climatiques de Dakar utilisées en classe : les valeurs arrondies du tableau (394 mm) peuvent être remplacées par celles du cahier.",
  "Le cours place-t-il les températures à gauche et les précipitations à droite, comme ici ?",
  "La classification des climats tropicaux du cours (guinéen, soudanien, sahélien, ou tropical humide et tropical sec) est-elle celle retenue ?"
]
```
