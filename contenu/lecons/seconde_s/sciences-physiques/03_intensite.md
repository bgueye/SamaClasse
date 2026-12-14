# Intensité du courant électrique (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 3 « Intensité du courant électrique » (`chapitre_id` 505)
- Statut prévu : `a_verifier`

## Titre

Intensité du courant : définition, mesure et lois

## Objectifs

- Définir l’intensité comme un débit de charges : I = Q ÷ t
- Mesurer une intensité avec un ampèremètre et calculer l’incertitude
- Appliquer la loi d’unicité en série et la loi des nœuds
- Utiliser l’intensité algébrique

## Introduction

Le démarreur d’une voiture demande environ 100 A, un téléphone en charge quelques centaines de milliampères, une montre à quartz quelques microampères. Ces nombres mesurent l’**intensité** du courant. Dans cette leçon, tu apprends ce qu’elle représente, comment la mesurer et quelles lois elle suit dans un circuit.

## Corps

## 1. Définition de l’intensité

Quand un courant circule, des charges traversent chaque section du circuit. Si une quantité d’électricité Q (en valeur absolue) traverse une section pendant la durée t, l’**intensité** du courant continu est :

**I = Q ÷ t**, avec I en **ampère (A)**, Q en coulomb (C), t en seconde (s).

Si N électrons traversent la section, Q = N × e, donc **I = N × e ÷ t**.

*Exemple :* un courant de 0,32 A circule pendant 10 s. Q = I × t = 3,2 C, ce qui représente N = 3,2 ÷ 1,6 × 10⁻¹⁹ = 2 × 10¹⁹ électrons.

**Ordres de grandeur :** foudre, jusqu’à 200 000 A ; démarreur de voiture, ≈ 100 A ; plaque de cuisson, quelques ampères ; lampe, quelques dixièmes d’ampère ; montre à quartz, quelques microampères.

Sous-multiples : 1 mA = 10⁻³ A ; 1 µA = 10⁻⁶ A.

## 2. Mesure avec un ampèremètre

L’**ampèremètre** se branche **en série** : on ouvre le circuit à l’endroit voulu et on y intercale l’appareil. Le courant doit **entrer par la borne A (ou mA)** et sortir par la borne **COM** (borne −).

**Précaution :** on commence par le **plus grand calibre**, puis on descend jusqu’au calibre le plus petit qui reste supérieur à l’intensité mesurée. On ne branche jamais un ampèremètre directement aux bornes d’un générateur.

**Lecture d’un appareil à aiguille :** si l’échelle a N divisions et que l’aiguille s’arrête sur la division n :

**I = calibre × n ÷ N**.

*Exemple :* calibre 300 mA, échelle de 100 divisions, aiguille sur 80 : I = 300 × 80 ÷ 100 = **240 mA**.

**Incertitude :** la **classe** de l’appareil, indiquée par le constructeur, donne l’incertitude absolue :

**ΔI = classe × calibre ÷ 100**.

On écrit le résultat **I = I₀ ± ΔI**. *Exemple :* classe 2, calibre 300 mA : ΔI = 2 × 300 ÷ 100 = 6 mA, donc I = (240 ± 6) mA : l’intensité est comprise entre 234 mA et 246 mA.

Plus la déviation est grande, plus l’incertitude **relative** ΔI ÷ I est petite : c’est pourquoi on choisit le plus petit calibre possible.

## 3. Lois de l’intensité

**Unicité en série :** dans un circuit série, l’intensité est **la même en tout point** : I₁ = I₂ = I₃. Ajouter un récepteur en série fait diminuer cette intensité.

**Loi des nœuds :** en un nœud, la somme des intensités des courants qui **arrivent** est égale à la somme des intensités des courants qui **partent**. Pour un circuit en dérivation : **I = I₁ + I₂**, où I est l’intensité dans la branche principale.

*Exemple :* au nœud A arrivent I₁ = 0,5 A et I₂ = 0,2 A ; il en part I₃ = 0,4 A et I₄. Alors I₄ = 0,5 + 0,2 − 0,4 = **0,3 A**.

## 4. Intensité algébrique

On choisit arbitrairement un **sens positif** sur une branche, indiqué par une flèche. Si le courant circule dans ce sens, son intensité est **positive** ; s’il circule en sens inverse, elle est **négative**. Cela permet d’écrire la loi des nœuds sans connaître à l’avance tous les sens des courants : la somme algébrique des intensités qui arrivent à un nœud est nulle.

## À retenir

```json
[
  {"notion": "Définition", "essentiel": "I = Q ÷ t = N × e ÷ t ; I en ampère, Q en coulomb, t en seconde"},
  {"notion": "Ampèremètre", "essentiel": "En série ; commencer par le plus grand calibre ; I = calibre × n ÷ N"},
  {"notion": "Incertitude", "essentiel": "ΔI = classe × calibre ÷ 100 ; résultat I = I₀ ± ΔI"},
  {"notion": "Unicité", "essentiel": "En série, l’intensité est la même en tout point"},
  {"notion": "Loi des nœuds", "essentiel": "Somme des intensités qui arrivent = somme des intensités qui partent"}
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
      {"q": "Un ampèremètre se branche :", "choix": ["en série", "en dérivation"]},
      {"q": "Pour une première mesure, on choisit :", "choix": ["le plus petit calibre", "le plus grand calibre"]},
      {"q": "Dans un circuit série, l’intensité :", "choix": ["diminue après chaque lampe", "est la même partout", "est plus grande près du générateur"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. En série, le courant doit le traverser. 2. Le plus grand calibre protège l’appareil. 3. C’est la loi d’unicité de l’intensité.",
    "indice": "Le courant ne s’use pas dans une lampe."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un courant de 0,48 A traverse une lampe pendant 5 minutes. Calcule la quantité d’électricité Q (en C) qui l’a traversée, puis le nombre N d’électrons. On donne e = 1,6 × 10⁻¹⁹ C.",
    "donnees": null,
    "reponse": {"Q_C": 144, "N_electrons": 9e20},
    "corrige": "t = 5 × 60 = 300 s. Q = I × t = 0,48 × 300 = 144 C. N = Q ÷ e = 144 ÷ 1,6 × 10⁻¹⁹ = 9 × 10²⁰ électrons.",
    "indice": "Convertis d’abord la durée en secondes."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un ampèremètre de classe 1,5 a une échelle de 150 divisions. Sur le calibre 1 A, l’aiguille s’arrête sur la division 120. Calcule l’intensité I en A et l’incertitude ΔI en A.",
    "donnees": null,
    "reponse": {"I_A": 0.8, "delta_I_A": 0.015},
    "corrige": "I = calibre × n ÷ N = 1 × 120 ÷ 150 = 0,8 A. ΔI = classe × calibre ÷ 100 = 1,5 × 1 ÷ 100 = 0,015 A. On écrit I = (0,800 ± 0,015) A.",
    "indice": "I = calibre × n ÷ N et ΔI = classe × calibre ÷ 100."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Au nœud A d’un circuit arrivent deux courants d’intensités 0,6 A et 0,25 A. Il en part un courant de 0,35 A et un courant d’intensité I₄. Calcule I₄ en A.",
    "donnees": null,
    "reponse": {"I4_A": 0.5},
    "corrige": "Loi des nœuds : 0,6 + 0,25 = 0,35 + I₄, donc I₄ = 0,85 − 0,35 = 0,5 A.",
    "indice": "Ce qui arrive au nœud est égal à ce qui en part."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un élève mesure une intensité d’environ 40 mA avec un ampèremètre de classe 2. Il peut utiliser le calibre 1 A ou le calibre 50 mA. Calcule l’incertitude ΔI dans chaque cas et explique quel calibre il doit choisir.",
    "donnees": null,
    "reponse": null,
    "corrige": "Calibre 1 A = 1 000 mA : ΔI = 2 × 1 000 ÷ 100 = 20 mA, soit la moitié de la valeur mesurée : la mesure est très imprécise. Calibre 50 mA : ΔI = 2 × 50 ÷ 100 = 1 mA. Comme 40 mA < 50 mA, ce calibre convient et donne une mesure bien plus précise. Il faut choisir le plus petit calibre supérieur à l’intensité mesurée, ici 50 mA.",
    "indice": "Compare ΔI à la valeur mesurée."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Intensité du courant électrique » (Seconde S).
- Erreur de la source non reprise : elle écrit D = Q ÷ t pour le débit, au lieu de I = Q ÷ t (un lecteur l’a relevé en commentaire).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Le galvanomètre et le multimètre numérique (bornes A, mA, COM) sont-ils présentés ainsi dans le cours ?",
  "L’intensité algébrique est-elle déjà utilisée en Seconde S, ou seulement en Première ?"
]
```
