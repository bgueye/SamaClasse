# Mouvement : vitesse (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 3 « Mouvement : vitesse » (`chapitre_id` 183)
- Statut prévu : `a_verifier`

## Titre

Décrire un mouvement et calculer une vitesse

## Objectifs

- Comprendre que le mouvement dépend du référentiel choisi
- Reconnaître une trajectoire rectiligne, circulaire ou curviligne
- Calculer une vitesse moyenne et convertir des m/s en km/h
- Reconnaître un mouvement uniforme, accéléré ou ralenti

## Introduction

Assis dans le TER entre Dakar et Diamniadio, tu es **immobile** par rapport à ton siège, mais **en mouvement** par rapport à la gare. Qui a raison ? Les deux ! Pour décrire un mouvement, il faut toujours dire **par rapport à quoi** on l’observe. Ensuite, on peut décrire le chemin suivi et la rapidité du déplacement : la **vitesse**.

## Corps

## 1. Le mouvement est relatif

Un objet est **en mouvement** par rapport à un autre si sa position change par rapport à lui au cours du temps. Sinon, il est **immobile** par rapport à cet objet.

L’objet de référence s’appelle le **référentiel**. Les plus utilisés :

- le **référentiel terrestre** : le sol, un bâtiment, un arbre (mouvements de la vie courante) ;
- le **référentiel géocentrique** : le centre de la Terre (mouvement de la Lune, des satellites) ;
- le **référentiel héliocentrique** : le centre du Soleil (mouvement des planètes).

## 2. La trajectoire

La **trajectoire** est l’ensemble des positions successives occupées par un point de l’objet.

- **Rectiligne** : une droite (une bille qui roule sur une table).
- **Circulaire** : un cercle (la valve d’une roue de vélo vue depuis le cadre du vélo).
- **Curviligne** : une courbe quelconque (un ballon tiré en cloche).

La trajectoire dépend elle aussi du référentiel.

## 3. La vitesse moyenne

La **vitesse moyenne** est la distance parcourue divisée par la durée du parcours :

> **v = d ÷ t**   avec d en mètres (m), t en secondes (s), v en **m/s**

On utilise aussi le **km/h**. Pour convertir : **1 m/s = 3,6 km/h**.

- de m/s en km/h : on **multiplie** par 3,6 ;
- de km/h en m/s : on **divise** par 3,6.

*Exemple :* un car parcourt les 70 km entre Dakar et Thiès en 1 h 24 min, soit 1,4 h. Sa vitesse moyenne est v = 70 ÷ 1,4 = **50 km/h**, soit environ 13,9 m/s.

La **vitesse instantanée** est la vitesse à un instant donné : c’est celle qu’indique le compteur d’une voiture.

## 4. Mouvements uniforme, accéléré, ralenti

On peut étudier un mouvement par une **chronophotographie** : on photographie l’objet à intervalles de temps égaux.

- Les distances entre deux positions successives sont **égales** : la vitesse est constante, le mouvement est **uniforme**.
- Elles **augmentent** : le mouvement est **accéléré**.
- Elles **diminuent** : le mouvement est **ralenti** (ou décéléré).

*[Schéma : trois chronophotographies d’un mobile sur une droite, positions marquées à intervalles de temps égaux ; écarts égaux (uniforme), écarts croissants (accéléré), écarts décroissants (ralenti)]*

**Mouvement rectiligne uniforme :** trajectoire droite et vitesse constante. La position x du mobile vérifie **x = v × t + x₀**, où x₀ est la position à t = 0.

**Mouvement circulaire uniforme :** trajectoire circulaire et vitesse constante. La **période T** est la durée d’un tour ; la **fréquence N = 1 ÷ T** est le nombre de tours par seconde, en hertz (Hz). La vitesse vaut **v = 2πR ÷ T**, où R est le rayon du cercle.

## À retenir

```json
[
  {"notion": "Référentiel", "essentiel": "Objet par rapport auquel on décrit le mouvement ; un mouvement est toujours relatif"},
  {"notion": "Trajectoire", "essentiel": "Ensemble des positions successives : rectiligne, circulaire ou curviligne"},
  {"notion": "Vitesse moyenne", "essentiel": "v = d ÷ t ; en m/s ou en km/h"},
  {"notion": "Conversion", "essentiel": "1 m/s = 3,6 km/h : × 3,6 pour passer en km/h, ÷ 3,6 pour passer en m/s"},
  {"notion": "Nature du mouvement", "essentiel": "Écarts égaux à intervalles de temps égaux : uniforme ; croissants : accéléré ; décroissants : ralenti"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Moussa est assis dans un car rapide qui roule sur la corniche. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Moussa est immobile par rapport à son siège.",
      "Moussa est immobile par rapport à la route.",
      "Le chauffeur est en mouvement par rapport à Moussa.",
      "Un arbre du bord de la route est en mouvement par rapport au car."
    ]},
    "reponse": [true, false, false, true],
    "corrige": "1. Vrai : sa position ne change pas par rapport au siège. 2. Faux : il avance avec le car. 3. Faux : le chauffeur et Moussa restent à la même distance l’un de l’autre. 4. Vrai : dans le référentiel du car, l’arbre défile.",
    "indice": "Demande-toi chaque fois : la position change-t-elle par rapport à l’objet de référence ?"
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Convertis 72 km/h en m/s, puis 15 m/s en km/h.",
    "donnees": null,
    "reponse": {"vitesse_m_s": 20, "vitesse_km_h": 54},
    "corrige": "72 ÷ 3,6 = 20 m/s. 15 × 3,6 = 54 km/h.",
    "indice": "De km/h en m/s : on divise par 3,6."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un athlète court le 100 m en 12,5 s. Calcule sa vitesse moyenne en m/s, puis en km/h.",
    "donnees": null,
    "reponse": {"vitesse_m_s": 8, "vitesse_km_h": 28.8},
    "corrige": "v = d ÷ t = 100 ÷ 12,5 = 8 m/s. En km/h : 8 × 3,6 = 28,8 km/h.",
    "indice": "v = d ÷ t, avec d en m et t en s."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Sur une chronophotographie prise toutes les 0,04 s, les positions successives d’une bille sont espacées de 2 cm, toujours la même distance. Quelle est la nature du mouvement ? Calcule la vitesse de la bille en m/s.",
    "donnees": null,
    "reponse": {"vitesse_m_s": 0.5},
    "corrige": "Les écarts sont égaux à intervalles de temps égaux : le mouvement est uniforme. v = 0,02 m ÷ 0,04 s = 0,5 m/s.",
    "indice": "Convertis 2 cm en mètres."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Awa met 30 minutes pour aller au lycée à vélo, à la vitesse moyenne de 12 km/h. Sa sœur fait le même trajet en bus à la vitesse moyenne de 36 km/h. Quelle distance sépare la maison du lycée ? Combien de temps met le bus ? La vitesse du vélo a-t-elle été constante pendant tout le trajet ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Distance : d = v × t = 12 km/h × 0,5 h = 6 km. Durée en bus : t = d ÷ v = 6 ÷ 36 ≈ 0,167 h, soit 10 minutes. Une vitesse moyenne ne dit pas que la vitesse a été constante : Awa a pu accélérer, ralentir ou s’arrêter aux carrefours. Seule la vitesse instantanée renseigne sur chaque instant.",
    "indice": "30 minutes = 0,5 h ; d = v × t."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Mouvement, vitesse » (Seconde L). La vitesse instantanée par la méthode des positions encadrantes et la rotation (vitesse angulaire) de la source ne sont pas reprises : voir les points à vérifier.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La vitesse instantanée calculée sur un enregistrement (positions encadrantes) et la vitesse angulaire sont-elles au programme de Seconde L ?",
  "La loi horaire x = v × t + x₀ est-elle attendue ?",
  "Un schéma à dessiner : trois chronophotographies (uniforme, accéléré, ralenti)."
]
```
