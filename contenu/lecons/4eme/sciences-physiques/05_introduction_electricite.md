# Introduction à l’électricité (4ème, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, sciences physiques, n° 5 « Introduction à l’électricité » (`chapitre_id` 19, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Le circuit électrique, l’intensité et la tension

## Objectifs

- Réaliser et schématiser un circuit électrique avec les symboles normalisés
- Distinguer conducteurs et isolants
- Indiquer le sens conventionnel du courant et citer ses effets
- Distinguer un circuit en série et un circuit en dérivation
- Mesurer une intensité avec un ampèremètre et une tension avec un voltmètre
- Utiliser les lois de l’intensité et de la tension

## Introduction

La lampe torche, le ventilateur, le téléphone qu’on recharge : tous fonctionnent grâce au **courant électrique**. Pour qu’un appareil fonctionne, il doit faire partie d’un **circuit électrique fermé**. Dans ce chapitre, on apprend à construire un circuit, à le schématiser et à mesurer deux grandeurs électriques : l’**intensité** et la **tension**.

## Corps

## 1. Le circuit électrique

Un circuit électrique simple comprend :

- un **générateur** (pile, batterie, prise du secteur), qui fournit le courant ; il a une borne positive (+) et une borne négative (−) ;
- un ou plusieurs **récepteurs** (lampe, moteur, sonnerie, résistance), qui l’utilisent ;
- des **fils de connexion** ;
- souvent un **interrupteur**, pour ouvrir ou fermer le circuit.

Le courant ne circule que si le circuit est **fermé** (une boucle sans interruption). Un interrupteur ouvert coupe le courant dans toute la boucle.

Pour schématiser un circuit, on utilise des **symboles normalisés**, les mêmes dans le monde entier, et on dessine les fils en traits droits.

*[Schéma : symboles normalisés de la pile, de la lampe, de l’interrupteur ouvert et fermé, du moteur, de l’ampèremètre et du voltmètre]*

## 2. Conducteurs et isolants

On intercale différents objets dans un circuit avec une lampe :

- si la lampe brille, l’objet est un **conducteur** : les métaux (fer, cuivre, aluminium), le graphite (mine de crayon), l’eau salée ;
- si elle reste éteinte, c’est un **isolant** : le verre, les matières plastiques, le bois sec, le caoutchouc, l’air.

Les fils électriques sont en cuivre (conducteur) entourés de plastique (isolant), pour la sécurité.

## 3. Sens du courant et effets

> **Sens conventionnel.** À l’extérieur du générateur, le courant circule de la borne **positive (+)** vers la borne **négative (−)**. On l’indique par une flèche sur les fils.

Le courant électrique produit plusieurs **effets** :

- **effet thermique** : il chauffe les conducteurs (fer à repasser, plaque chauffante) ;
- **effet lumineux** : il fait briller une lampe ou une diode ;
- **effet magnétique** : il dévie l’aiguille d’une boussole placée près d’un fil ;
- **effet chimique** : il provoque des réactions chimiques (électrolyse).

Les effets **magnétique** et **chimique** changent quand on inverse le sens du courant ; l’effet **thermique** n’en dépend pas. Une **diode** ne laisse passer le courant que dans un seul sens.

## 4. Circuit en série et circuit en dérivation

- Dans un **circuit en série**, les dipôles sont branchés **les uns à la suite des autres** : il n’y a qu’une seule boucle. Si une lampe grille, les autres s’éteignent.
- Dans un **circuit en dérivation**, il y a **plusieurs boucles** : la **branche principale** contient le générateur, les **branches dérivées** partent d’un **nœud** (point où se rejoignent au moins trois fils). Si une lampe grille, celles des autres branches continuent de briller.

*[Schéma : à gauche, circuit en série (générateur, interrupteur, deux lampes, ampèremètre) ; à droite, circuit en dérivation (générateur, deux lampes sur deux branches) ; le sens du courant est indiqué]*

Les appareils d’une maison sont branchés **en dérivation** : chacun fonctionne même si les autres sont éteints.

## 5. L’intensité du courant

L’**intensité** I du courant se mesure en **ampères** (A) avec un **ampèremètre**, branché **en série** dans le circuit (le courant doit le traverser), la borne A (ou +) du côté de la borne + du générateur. On utilise aussi le milliampère : **1 A = 1 000 mA**.

*Lecture d’un ampèremètre à aiguille :* I = calibre × (division lue) / (nombre total de divisions).
*Exemple :* calibre 1 A, cadran de 100 divisions, aiguille sur 50 : I = 1 × 50 / 100 = **0,5 A**. On choisit le **plus petit calibre supérieur** à la valeur à mesurer.

> **Lois de l’intensité.**
>
> - **En série**, l’intensité est **la même en tout point** du circuit (loi d’unicité).
> - **En dérivation**, l’intensité dans la branche principale est égale à la **somme** des intensités dans les branches dérivées : **I = I₁ + I₂** (loi des nœuds).

## 6. La tension électrique

La **tension** U entre deux points d’un circuit se mesure en **volts** (V) avec un **voltmètre**, branché **en dérivation** (aux bornes du dipôle), la borne V du côté de la borne + du générateur et la borne COM du côté de la borne −. On utilise aussi : 1 V = 1 000 mV ; 1 kV = 1 000 V.

Ordres de grandeur : pile ronde 1,5 V ; pile plate 4,5 V ; batterie de voiture 12 V ; prise du secteur au Sénégal 220 V.

> **Lois de la tension.**
>
> - **En série**, la tension aux bornes du générateur est égale à la **somme** des tensions aux bornes des récepteurs : **U = U₁ + U₂** (loi d’additivité).
> - **En dérivation**, les dipôles ont **la même tension** à leurs bornes.

*Exemple :* deux lampes en série ont à leurs bornes 2,5 V et 2 V : le générateur fournit U = 2,5 + 2 = **4,5 V**.

> **Sécurité :** la tension du secteur (220 V) est **dangereuse** : ne jamais toucher un fil dénudé ni introduire un objet dans une prise. Trop d’appareils sur une même multiprise font chauffer les fils et peuvent provoquer un incendie.

## À retenir

```json
[
  {"notion": "Circuit électrique", "essentiel": "Générateur, récepteurs, fils et interrupteur ; le courant ne circule que si le circuit est fermé"},
  {"notion": "Conducteurs et isolants", "essentiel": "Conducteurs : métaux, graphite, eau salée ; isolants : verre, plastique, bois sec, air"},
  {"notion": "Sens conventionnel", "essentiel": "À l’extérieur du générateur, de la borne + vers la borne −"},
  {"notion": "Effets du courant", "essentiel": "Thermique, lumineux, magnétique, chimique ; magnétique et chimique dépendent du sens"},
  {"notion": "Série ou dérivation", "essentiel": "Série : une seule boucle ; dérivation : plusieurs boucles reliées par des nœuds"},
  {"notion": "Intensité", "essentiel": "En ampères (A), ampèremètre en série ; même valeur partout en série ; I = I₁ + I₂ en dérivation"},
  {"notion": "Tension", "essentiel": "En volts (V), voltmètre en dérivation ; U = U₁ + U₂ en série ; même tension en dérivation"},
  {"notion": "Conversions", "essentiel": "1 A = 1 000 mA ; 1 V = 1 000 mV ; 1 kV = 1 000 V"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque grandeur ou appareil à ce qui lui correspond.",
    "donnees": {
      "gauche": ["Intensité du courant", "Tension électrique", "Ampèremètre", "Voltmètre"],
      "droite": ["Se branche en dérivation", "Se mesure en volts (V)", "Se branche en série", "Se mesure en ampères (A)"]
    },
    "reponse": {
      "Intensité du courant": "Se mesure en ampères (A)",
      "Tension électrique": "Se mesure en volts (V)",
      "Ampèremètre": "Se branche en série",
      "Voltmètre": "Se branche en dérivation"
    },
    "corrige": "L’intensité se mesure en ampères avec un ampèremètre branché en série ; la tension se mesure en volts avec un voltmètre branché en dérivation.",
    "indice": "Relis « Intensité » et « Tension » dans À retenir."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces matériaux en conducteurs et en isolants : fer, cuivre, verre, graphite, matière plastique, aluminium, bois sec.",
    "donnees": {"categories": {"conducteurs": "Conducteurs", "isolants": "Isolants"}},
    "reponse": {"conducteurs": ["fer", "cuivre", "graphite", "aluminium"], "isolants": ["verre", "matière plastique", "bois sec"]},
    "corrige": "Les métaux (fer, cuivre, aluminium) et le graphite laissent passer le courant : ce sont des conducteurs. Le verre, la matière plastique et le bois sec ne le laissent pas passer : ce sont des isolants.",
    "indice": "Les métaux et la mine de crayon font briller la lampe."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Convertis : 0,420 A en mA ; 2,6 mA en A ; 50 mV en V ; 7,32 kV en V.",
    "donnees": null,
    "reponse": {"a_mA": 420, "b_A": 0.0026, "c_V": 0.05, "d_V": 7320},
    "corrige": "0,420 A = 0,420 × 1 000 = 420 mA ; 2,6 mA = 2,6 ÷ 1 000 = 0,0026 A ; 50 mV = 50 ÷ 1 000 = 0,05 V ; 7,32 kV = 7,32 × 1 000 = 7 320 V.",
    "indice": "1 A = 1 000 mA, 1 V = 1 000 mV et 1 kV = 1 000 V."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux lampes L₁ et L₂ sont branchées en dérivation. Le générateur débite un courant de 0,54 A ; l’intensité dans L₁ vaut 0,32 A. Quelle est l’intensité (en A) dans L₂ ?",
    "donnees": null,
    "reponse": {"intensite_L2_A": 0.22},
    "corrige": "Loi des nœuds : I = I₁ + I₂, donc I₂ = I − I₁ = 0,54 − 0,32 = 0,22 A.",
    "indice": "Dans un circuit en dérivation, l’intensité principale est la somme des intensités des branches."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un circuit en série comprend un générateur, un interrupteur fermé et deux lampes. Les tensions aux bornes des lampes valent 2,5 V et 2 V. Quelle est la tension (en V) aux bornes du générateur ? Un ampèremètre branché avant la première lampe indique 0,3 A : quelle intensité (en A) traverse la deuxième lampe ?",
    "donnees": null,
    "reponse": {"tension_generateur_V": 4.5, "intensite_lampe2_A": 0.3},
    "corrige": "En série, les tensions s’additionnent : U = 2,5 + 2 = 4,5 V. L’intensité est la même en tout point : la deuxième lampe est traversée par 0,3 A.",
    "indice": "En série : tensions additionnées, intensité unique."
  },
  {
    "type": "calcul",
    "niveau": "je_reflechis",
    "enonce": "Un ampèremètre a un cadran de 100 divisions. Sur le calibre 1 A, l’aiguille s’arrête sur la division 50. Quelle intensité (en A) mesure-t-il ? On veut ensuite mesurer une intensité d’environ 15 mA ; parmi les calibres 2 mA, 20 mA, 200 mA et 2 A, lequel choisir (en mA) ?",
    "donnees": null,
    "reponse": {"intensite_A": 0.5, "calibre_mA": 20},
    "corrige": "I = calibre × division lue / nombre de divisions = 1 × 50 / 100 = 0,5 A. Pour 15 mA, on prend le plus petit calibre supérieur à 15 mA : 20 mA (le calibre 2 mA est trop petit, les autres donneraient une lecture moins précise).",
    "indice": "I = calibre × division lue / nombre total de divisions ; le calibre doit être juste au-dessus de la valeur."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans une maison, la télévision, le réfrigérateur et les lampes sont branchés en dérivation et non en série. Explique pourquoi.",
    "donnees": null,
    "reponse": null,
    "corrige": "En dérivation, chaque appareil a sa propre branche : il reçoit la tension du secteur (220 V) prévue pour son fonctionnement, et on peut l’allumer ou l’éteindre sans toucher aux autres. Si une lampe grille, les autres appareils continuent de fonctionner. En série, éteindre ou griller un seul appareil couperait tout le circuit, et la tension se partagerait entre les appareils.",
    "indice": "Que se passe-t-il pour les autres appareils si l’un d’eux est éteint, dans chaque type de circuit ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de sciences physiques 4ème (P5 « Introduction à l’électricité », p. 22 : partie A, généralités sur le courant ; partie B, intensité et tension) ; Sunudaara, « Introduction à l’électricité, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié. Exercices 3, 4, 5 et 6 repris des données d’exercices du fascicule.

## Points à vérifier

```json
[
  "Le chapitre est-il traité en une seule leçon en classe, ou en deux (circuit, puis intensité et tension) comme les parties A et B du fascicule ?",
  "La lecture d’un ampèremètre à aiguille (calibre et divisions) est-elle au programme de 4ème ?",
  "La diode est-elle étudiée en 4ème ?"
]
```
