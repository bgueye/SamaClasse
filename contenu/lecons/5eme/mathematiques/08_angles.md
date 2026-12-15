# Angles (5ème, mathématiques)

Brouillon rédigé le 15/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, mathématiques, n° 8 « Angles » (`chapitre_id` 633, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Angles particuliers et droites parallèles

## Objectifs

- Reconnaître des angles adjacents, complémentaires, supplémentaires et opposés par le sommet
- Calculer la mesure d’un angle complémentaire ou supplémentaire
- Reconnaître des angles alternes-internes, alternes-externes et correspondants
- Utiliser ces angles pour calculer des mesures ou démontrer un parallélisme

## Introduction

Regarde une route droite qui traverse deux voies ferrées parallèles : elle forme avec chaque voie des angles qui se ressemblent. Ce chapitre explique pourquoi certains de ces angles sont égaux, et comment s’en servir pour savoir si deux droites sont parallèles.

## Corps

## 1. Rappels

- Un angle est **aigu** s’il mesure moins de 90°, **droit** s’il mesure 90°, **obtus** s’il mesure entre 90° et 180°, **plat** s’il mesure 180°.
- Deux angles sont **adjacents** s’ils ont le même sommet, un côté commun, et s’ils sont situés de part et d’autre de ce côté.

## 2. Angles complémentaires et supplémentaires

- Deux angles sont **complémentaires** si la somme de leurs mesures est **90°**. 30° et 60° sont complémentaires.
- Deux angles sont **supplémentaires** si la somme de leurs mesures est **180°**. 80° et 100° sont supplémentaires.

*Exemple :* le complémentaire d’un angle de 57° mesure 90° − 57° = 33° ; son supplémentaire mesure 180° − 57° = 123°.

## 3. Angles opposés par le sommet

Deux droites sécantes en O forment quatre angles. Deux angles sont **opposés par le sommet** si les côtés de l’un prolongent les côtés de l’autre.

> Deux angles opposés par le sommet ont **la même mesure**.

## 4. Deux droites coupées par une sécante

Deux droites (D) et (D′) sont coupées par une sécante (Δ) en A et en B. En chaque point, on numérote les angles de 1 à 4 dans le sens des aiguilles d’une montre, en commençant en haut à droite.

*[Schéma : deux droites parallèles (D) et (D′) coupées par une sécante (Δ) en A et B ; en A et en B, les angles numérotés 1 (en haut à droite), 2 (en bas à droite), 3 (en bas à gauche) et 4 (en haut à gauche)]*

- **Alternes-internes** : entre les deux droites, de part et d’autre de la sécante, sans sommet commun. Exemple : Â₃ et B̂₁ ; Â₂ et B̂₄.
- **Alternes-externes** : à l’extérieur des deux droites, de part et d’autre de la sécante. Exemple : Â₁ et B̂₃ ; Â₄ et B̂₂.
- **Correspondants** : du même côté de la sécante, l’un entre les droites et l’autre à l’extérieur, à la même place. Exemple : Â₁ et B̂₁ ; Â₂ et B̂₂.

## 5. Le cas des droites parallèles

> Si deux droites **parallèles** sont coupées par une sécante, alors les angles **alternes-internes**, **alternes-externes** et **correspondants** ont **la même mesure**.

*Exemple :* (D) // (D′) et Â₁ = 65°. Alors B̂₁ = 65° (correspondants), Â₃ = 65° (opposé par le sommet) et Â₂ = 180° − 65° = 115° (supplémentaire de Â₁).

## 6. Démontrer que deux droites sont parallèles

> Si deux droites coupées par une sécante forment deux angles **alternes-internes** (ou **correspondants**) de **même mesure**, alors ces droites sont **parallèles**.

À l’inverse, si deux angles alternes-internes n’ont **pas** la même mesure, les droites **ne sont pas** parallèles.

## À retenir

```json
[
  {"notion": "Complémentaires", "essentiel": "Deux angles dont la somme fait 90°"},
  {"notion": "Supplémentaires", "essentiel": "Deux angles dont la somme fait 180°"},
  {"notion": "Opposés par le sommet", "essentiel": "Ils ont la même mesure"},
  {"notion": "Sécante", "essentiel": "Alternes-internes : entre les droites, de part et d’autre ; correspondants : à la même place"},
  {"notion": "Droites parallèles", "essentiel": "Les angles alternes-internes, alternes-externes et correspondants sont égaux"},
  {"notion": "Démontrer un parallélisme", "essentiel": "Deux angles alternes-internes (ou correspondants) égaux : les droites sont parallèles"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque mesure d’angle à sa nature.",
    "donnees": {
      "gauche": ["35°", "90°", "134°", "180°"],
      "droite": ["Angle plat", "Angle aigu", "Angle obtus", "Angle droit"]
    },
    "reponse": {"35°": "Angle aigu", "90°": "Angle droit", "134°": "Angle obtus", "180°": "Angle plat"},
    "corrige": "35° est inférieur à 90° : aigu. 90° : droit. 134° est entre 90° et 180° : obtus. 180° : plat.",
    "indice": "Compare chaque mesure à 90° et à 180°."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces paires d’angles : 35° et 55° ; 115° et 65° ; 47° et 134° ; 22° et 67° ; 30° et 150°.",
    "donnees": {"categories": {"complementaires": "Complémentaires", "supplementaires": "Supplémentaires", "aucun": "Ni l’un ni l’autre"}},
    "reponse": {"complementaires": ["35° et 55°"], "supplementaires": ["115° et 65°", "30° et 150°"], "aucun": ["47° et 134°", "22° et 67°"]},
    "corrige": "35 + 55 = 90 : complémentaires. 115 + 65 = 180 et 30 + 150 = 180 : supplémentaires. 47 + 134 = 181 et 22 + 67 = 89 : ni l’un ni l’autre.",
    "indice": "Additionne les deux mesures et compare à 90° et à 180°."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "1. a et b sont complémentaires et a = 57° : calcule b. 2. c et d sont supplémentaires et c = 127° : calcule d. 3. e et f sont complémentaires et e = 2 × f : calcule f.",
    "donnees": null,
    "reponse": {"b": 33, "d": 53, "f": 30},
    "corrige": "1. b = 90 − 57 = 33°. 2. d = 180 − 127 = 53°. 3. e + f = 90 et e = 2f, donc 3f = 90 et f = 30° (e = 60°).",
    "indice": "Pour la question 3, remplace e par 2 × f dans e + f = 90."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux droites parallèles (D) et (D′) sont coupées par une sécante en A et B. Les angles sont numérotés comme dans la leçon (1 en haut à droite, puis dans le sens des aiguilles d’une montre). On sait que Â₁ = 65°. Donne B̂₁, B̂₃, Â₂ et B̂₄ (en degrés).",
    "donnees": null,
    "reponse": {"B̂₁": 65, "B̂₃": 65, "Â₂": 115, "B̂₄": 115},
    "corrige": "B̂₁ et Â₁ sont correspondants : 65°. B̂₃ et Â₁ sont alternes-externes : 65°. Â₂ est supplémentaire de Â₁ : 180 − 65 = 115°. B̂₄ et Â₂ sont alternes-internes : 115°.",
    "indice": "Commence par Â₂, supplémentaire de Â₁, puis utilise les droites parallèles."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Deux droites (d) et (d′) sont coupées par une sécante en A et en B. Deux angles alternes-internes mesurent 103° et 102°. Les droites (d) et (d′) sont-elles parallèles ? Justifie.",
    "donnees": null,
    "reponse": null,
    "corrige": "Non. Si (d) et (d′) étaient parallèles, deux angles alternes-internes auraient la même mesure. Or 103° n’est pas égal à 102°. Donc (d) et (d′) ne sont pas parallèles : elles sont sécantes, même si elles semblent presque parallèles sur la figure.",
    "indice": "Que devrait-on avoir si les droites étaient parallèles ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 5ème (p. 40 à 45) ; Sunudaara, « Les angles, 5e ».
- Rédaction originale, aucun passage recopié. Le tableau des paires d’angles et les angles de 103° et 102° viennent des exercices 5, 6 et 17 du fascicule.
- La numérotation des angles (1 à 4 en commençant en haut à droite) est un choix de la leçon ; le schéma devra la suivre.

## Points à vérifier

```json
[
  "Les angles alternes-externes sont-ils au programme de 5ème ? Le fascicule les utilise (exercice 11).",
  "La réciproque (angles égaux, donc droites parallèles) est-elle vue en 5ème ? Le fascicule la demande (exercices 16 et 17).",
  "Un schéma à dessiner : deux parallèles, une sécante et les huit angles numérotés comme dans le texte."
]
```
