# Notions d’intensité et de tension (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 5 « Notions d’intensité et de tension » (`chapitre_id` 185)
- Statut prévu : `a_verifier`

## Titre

Intensité, tension et loi d’Ohm

## Objectifs

- Mesurer une intensité avec un ampèremètre et une tension avec un voltmètre
- Appliquer les lois de l’intensité (unicité en série, loi des nœuds)
- Appliquer les lois de la tension (additivité en série, égalité en dérivation)
- Utiliser la loi d’Ohm U = R × I

## Introduction

Sur une pile, on lit « 4,5 V » ; sur un chargeur, « 5 V – 2 A ». Le **volt** et l’**ampère** sont les unités de deux grandeurs essentielles de l’électricité : la **tension** et l’**intensité** du courant. Dans cette leçon, tu apprends à les mesurer et à connaître les lois qu’elles suivent dans un circuit.

## Corps

## 1. L’intensité du courant

L’**intensité** I mesure le **débit** du courant : la quantité d’électricité qui traverse une section du circuit chaque seconde. Elle s’exprime en **ampère (A)** ; on utilise aussi le milliampère (1 mA = 0,001 A).

*Ordres de grandeur :* lampe de poche ≈ 0,3 A ; ampoule de maison ≈ 0,5 A ; démarreur de voiture ≈ 100 A ; foudre : des milliers d’ampères.

**Mesure :** avec un **ampèremètre**, branché **en série** dans le circuit. Le courant entre par la borne **A** (ou mA) et sort par la borne **COM**. On commence par le **plus grand calibre**.

**Lecture d’un appareil à aiguille :** **I = calibre × n ÷ N**, où n est la division indiquée par l’aiguille et N le nombre total de divisions. *Exemple :* calibre 300 mA, échelle de 100 divisions, aiguille sur 80 : I = 300 × 80 ÷ 100 = **240 mA**.

**Lois de l’intensité :**
- dans un circuit **en série**, l’intensité est **la même en tout point** ;
- **loi des nœuds** : la somme des intensités des courants qui **arrivent** à un nœud est égale à la somme des intensités des courants qui en **repartent**. *Exemple :* I = I₁ + I₂.

## 2. La tension électrique

La **tension** U entre deux points A et B d’un circuit, notée **U_AB**, s’exprime en **volt (V)**. Un générateur a une tension entre ses bornes même quand il ne débite pas de courant.

*Ordres de grandeur :* pile plate 4,5 V ; batterie de voiture 12 V ; prise du secteur au Sénégal **220 V** ; ligne à haute tension : plusieurs centaines de milliers de volts.

**Mesure :** avec un **voltmètre**, branché **en dérivation** aux bornes du dipôle : borne **V** du côté de A, borne **COM** du côté de B pour mesurer U_AB.

*[Schéma : circuit avec une pile, un interrupteur et une lampe ; un ampèremètre branché en série dans la boucle, un voltmètre branché en dérivation aux bornes de la lampe ; bornes A, V et COM indiquées]*

**Lois de la tension :**
- **en série** : la tension aux bornes de l’ensemble est la **somme** des tensions aux bornes de chaque dipôle (**additivité**). *Exemple :* U = U₁ + U₂ ;
- **en dérivation** : tous les dipôles branchés entre les deux mêmes nœuds ont la **même tension** à leurs bornes.

**Tension du secteur :** elle est **alternative** : elle change de sens 100 fois par seconde. Sa **fréquence** est de 50 Hz au Sénégal ; 220 V est sa **valeur efficace** (sa valeur maximale vaut environ 220 × √2 ≈ 311 V).

## 3. La loi d’Ohm

Un **résistor** (ou « résistance ») est un dipôle qui limite le courant. Sa **résistance** R s’exprime en **ohm (Ω)**.

On fait varier la tension U aux bornes d’un résistor et on mesure l’intensité I : U est **proportionnelle** à I. C’est la **loi d’Ohm** :

> **U = R × I**   avec U en V, I en A et R en Ω

*Exemple :* un résistor de 30 Ω traversé par un courant de 0,1 A a une tension U = 30 × 0,1 = **3 V** à ses bornes.

## À retenir

```json
[
  {"notion": "Intensité", "essentiel": "En ampère (A) ; ampèremètre branché en série ; I = calibre × n ÷ N"},
  {"notion": "Lois de l’intensité", "essentiel": "Même intensité partout en série ; loi des nœuds : somme des courants qui arrivent = somme des courants qui repartent"},
  {"notion": "Tension", "essentiel": "En volt (V) ; voltmètre branché en dérivation"},
  {"notion": "Lois de la tension", "essentiel": "Série : les tensions s’additionnent ; dérivation : même tension aux bornes des branches"},
  {"notion": "Loi d’Ohm", "essentiel": "U = R × I ; R en ohm (Ω)"}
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
      {"q": "Un voltmètre se branche :", "choix": ["en série", "en dérivation"]},
      {"q": "La résistance d’un résistor s’exprime en :", "choix": ["volt", "ampère", "ohm"]}
    ]},
    "reponse": [0, 1, 2],
    "corrige": "1. L’ampèremètre se place dans la boucle, en série. 2. Le voltmètre se place aux bornes du dipôle, en dérivation. 3. En ohm (Ω).",
    "indice": "Le courant doit traverser l’ampèremètre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un ampèremètre à aiguille a une échelle de 100 divisions. Sur le calibre 3 A, l’aiguille s’arrête sur la division 45. Calcule l’intensité en A.",
    "donnees": null,
    "reponse": {"intensite_A": 1.35},
    "corrige": "I = calibre × n ÷ N = 3 × 45 ÷ 100 = 1,35 A.",
    "indice": "I = calibre × n ÷ N."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Dans un circuit en dérivation, le courant de la branche principale vaut 0,8 A. La branche de la lampe L₁ est traversée par 0,3 A. Calcule l’intensité dans la branche de L₂. Dans un autre circuit, en série, une pile de 9 V alimente deux lampes ; la tension aux bornes de la première vaut 5,5 V. Calcule la tension aux bornes de la seconde.",
    "donnees": null,
    "reponse": {"intensite_L2_A": 0.5, "tension_seconde_lampe_V": 3.5},
    "corrige": "Loi des nœuds : I = I₁ + I₂, donc I₂ = 0,8 − 0,3 = 0,5 A. Additivité des tensions en série : 9 = 5,5 + U₂, donc U₂ = 3,5 V.",
    "indice": "Loi des nœuds pour le premier circuit, additivité des tensions pour le second."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un résistor de résistance R = 220 Ω est branché sous une tension de 4,4 V. Calcule l’intensité du courant qui le traverse, en A puis en mA.",
    "donnees": null,
    "reponse": {"intensite_A": 0.02, "intensite_mA": 20},
    "corrige": "D’après la loi d’Ohm, I = U ÷ R = 4,4 ÷ 220 = 0,02 A, soit 20 mA.",
    "indice": "De U = R × I, on tire I = U ÷ R."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On mesure la tension U aux bornes d’un dipôle pour plusieurs intensités I : (0,05 A ; 1,5 V), (0,10 A ; 3,0 V), (0,20 A ; 6,0 V). Ce dipôle suit-il la loi d’Ohm ? Si oui, calcule sa résistance. Que deviendrait la courbe U en fonction de I ?",
    "donnees": null,
    "reponse": null,
    "corrige": "On calcule U ÷ I : 1,5 ÷ 0,05 = 30 ; 3,0 ÷ 0,10 = 30 ; 6,0 ÷ 0,20 = 30. Le quotient est constant : U est proportionnelle à I, le dipôle suit la loi d’Ohm avec R = 30 Ω. Sa caractéristique U en fonction de I est une droite qui passe par l’origine, de coefficient directeur 30.",
    "indice": "Calcule U ÷ I pour chaque mesure."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Notion d’intensité et de tension » (Seconde L). Erreurs de la source non reprises : lecture du voltmètre écrite avec I, points de mesure absents du tableau dans le calcul de R, « 220 V à 380 V » à la prise. L’oscilloscope et le calcul d’incertitude (classe de l’appareil) de la source ne sont pas repris.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "L’oscilloscope, la classe d’un appareil (incertitude) et la convention récepteur sont-ils au programme de Seconde L ? Je ne les ai pas mis.",
  "La loi d’Ohm est-elle vue dans ce chapitre en Seconde L, comme dans la source ?",
  "Un schéma à dessiner : branchement d’un ampèremètre en série et d’un voltmètre en dérivation."
]
```
