# Dipôles passifs (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 4 « Dipôles passifs » (`chapitre_id` 504)
- Statut prévu : `a_verifier`

## Titre

Dipôles passifs : loi d’Ohm, associations de résistors, diodes

## Objectifs

- Distinguer dipôle passif et dipôle actif
- Tracer et exploiter la caractéristique d’un dipôle
- Appliquer la loi d’Ohm et la formule R = ρ × ℓ ÷ S
- Calculer la résistance équivalente d’une association série ou parallèle
- Décrire le comportement d’une diode, d’une diode Zener et d’une varistance

## Introduction

Dans un chargeur de téléphone, une radio ou un ventilateur, on trouve de petits cylindres colorés (des résistors) et des composants marqués d’un anneau (des diodes). Ils ne produisent pas de courant : ils le reçoivent et le contrôlent. Ce sont des **dipôles passifs**. Dans cette leçon, tu apprends à décrire leur comportement par une courbe appelée **caractéristique**.

## Corps

## 1. Rappel : la tension

La **tension** U_AB entre deux points A et B d’un circuit se mesure en **volt (V)** avec un **voltmètre** branché **en dérivation** entre A et B (borne V du côté de A, borne COM du côté de B). On la note aussi U_AB = V_A − V_B : c’est une différence de potentiel, donc U_BA = −U_AB.

- **Additivité :** pour des dipôles en série entre A et D, U_AD = U_AB + U_BC + U_CD.
- **Dérivation :** des dipôles branchés entre les deux mêmes points ont la même tension à leurs bornes.

## 2. Dipôle passif, dipôle actif

- Un dipôle est **passif** si, branché **seul** aux bornes d’un voltmètre, il n’indique **aucune tension** : lampe, résistor, diode, moteur à l’arrêt.
- Il est **actif** s’il y a une tension à ses bornes même seul : pile, batterie, photopile éclairée.

## 3. La caractéristique d’un dipôle

On fait varier le courant avec un **rhéostat** ou un **potentiomètre**, et on note pour chaque réglage l’intensité I (ampèremètre en série) et la tension U (voltmètre en dérivation). La courbe U = f(I), ou I = f(U), est la **caractéristique** du dipôle.

**Potentiomètre :** c’est un résistor muni d’un curseur C. Alimenté par une tension fixe U_AB, il fournit entre C et B une tension réglable de 0 (curseur en B) à U_AB (curseur en A).

## 4. Le résistor et la loi d’Ohm

La caractéristique d’un **résistor** (conducteur ohmique) est une **droite passant par l’origine** : c’est un dipôle **linéaire**. Elle est la même si l’on retourne le résistor : il est **symétrique**.

**Loi d’Ohm :** **U = R × I**, avec U en volt, I en ampère et **R**, la **résistance**, en **ohm (Ω)**. R est le coefficient directeur de la droite U = f(I). On note aussi **G = 1 ÷ R**, la **conductance**, en siemens (S) : I = G × U.

*Exemple :* mesures (I ; U) = (0,05 A ; 1,5 V) et (0,10 A ; 3,0 V) : R = (3,0 − 1,5) ÷ (0,10 − 0,05) = **30 Ω**.

**Résistance d’un fil :** pour un fil homogène de longueur ℓ et de section S :

**R = ρ × ℓ ÷ S**, avec ρ la **résistivité** du matériau, en Ω·m. *Exemples :* cuivre ρ ≈ 1,7 × 10⁻⁸ Ω·m ; fer ρ ≈ 1,0 × 10⁻⁷ Ω·m. Un fil long et fin résiste davantage qu’un fil court et épais : c’est pourquoi les câbles de forte puissance sont épais.

## 5. Associations de résistors

- **En série :** la résistance équivalente est la **somme** des résistances : **R_éq = R₁ + R₂ + … + Rₙ**. Pour n résistors identiques : R_éq = n × R.
- **En parallèle (dérivation) :** les **conductances** s’ajoutent : **1 ÷ R_éq = 1 ÷ R₁ + 1 ÷ R₂ + …**. Pour deux résistors : R_éq = R₁ × R₂ ÷ (R₁ + R₂). Pour n résistors identiques : R_éq = R ÷ n.

*Exemple :* 20 Ω et 30 Ω en parallèle : R_éq = 600 ÷ 50 = **12 Ω**, plus petite que chacune. En série : 50 Ω.

## 6. Dipôles passifs non linéaires

**Diode à jonction.** Elle ne laisse passer le courant que dans **un sens**, de l’anode vers la cathode (repérée par un anneau). Dans le **sens direct**, elle conduit dès que la tension dépasse une **tension de seuil** U_s (environ 0,6 à 0,7 V pour une diode au silicium). Dans le **sens inverse**, elle est bloquée : I = 0. Une diode idéale a un seuil nul. Usage : protéger un appareil contre une pile branchée à l’envers, redresser un courant alternatif.

**Diode Zener.** Dans le sens direct, elle se comporte comme une diode ordinaire. Dans le sens inverse, elle conduit dès que la tension inverse dépasse sa **tension Zener** U_z. Elle sert à maintenir une tension constante (stabilisation).

**Varistance (VDR).** Sa caractéristique est **symétrique** mais **non linéaire** : sa résistance diminue fortement quand la tension augmente. Elle protège les appareils contre les surtensions.

*[Schéma : caractéristiques intensité-tension d’un résistor, droite passant par l’origine, et d’une diode à jonction, nulle en sens inverse et qui monte brusquement après la tension de seuil]*

Tout dipôle a des **valeurs limites** (tension, intensité, puissance) indiquées par le fabricant, à ne pas dépasser.

## À retenir

```json
[
  {"notion": "Passif ou actif", "essentiel": "Passif : aucune tension à ses bornes quand il est seul ; actif : il y en a une"},
  {"notion": "Loi d’Ohm", "essentiel": "U = R × I ; caractéristique d’un résistor : droite passant par l’origine"},
  {"notion": "Résistance d’un fil", "essentiel": "R = ρ × ℓ ÷ S"},
  {"notion": "Associations", "essentiel": "Série : R_éq = R₁ + R₂ ; parallèle : 1 ÷ R_éq = 1 ÷ R₁ + 1 ÷ R₂"},
  {"notion": "Diodes", "essentiel": "Diode : conduit dans le sens direct au-delà du seuil, bloquée en inverse ; Zener : conduit aussi en inverse au-delà de U_z"}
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
      {"q": "La caractéristique d’un résistor est :", "choix": ["une droite passant par l’origine", "une courbe qui ne passe pas par l’origine", "une droite horizontale"]},
      {"q": "Une diode branchée en sens inverse :", "choix": ["conduit toujours", "est bloquée", "conduit mieux qu’en sens direct"]},
      {"q": "Deux résistors en parallèle ont une résistance équivalente :", "choix": ["plus grande que chacune", "plus petite que chacune", "égale à leur somme"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Le résistor est un dipôle linéaire : U = R × I. 2. En sens inverse, une diode ordinaire ne laisse pas passer le courant. 3. Les conductances s’ajoutent : la résistance équivalente diminue.",
    "indice": "En parallèle, on offre plus de chemins au courant."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un résistor est traversé par 25 mA sous une tension de 5,5 V. Calcule sa résistance R en Ω et sa conductance G en S.",
    "donnees": null,
    "reponse": {"R_ohm": 220, "G_S": 0.0045},
    "corrige": "I = 25 mA = 0,025 A. R = U ÷ I = 5,5 ÷ 0,025 = 220 Ω. G = 1 ÷ R = 1 ÷ 220 ≈ 0,0045 S.",
    "indice": "Convertis les milliampères en ampères."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un fil de cuivre a une longueur de 50 m et une section de 1,7 mm². La résistivité du cuivre est ρ = 1,7 × 10⁻⁸ Ω·m. Calcule sa résistance R en Ω.",
    "donnees": null,
    "reponse": {"R_ohm": 0.5},
    "corrige": "S = 1,7 mm² = 1,7 × 10⁻⁶ m². R = ρ × ℓ ÷ S = 1,7 × 10⁻⁸ × 50 ÷ 1,7 × 10⁻⁶ = 0,5 Ω.",
    "indice": "1 mm² = 10⁻⁶ m²."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "On associe R₁ = 20 Ω et R₂ = 30 Ω en parallèle, puis on place cet ensemble en série avec R₃ = 18 Ω. Calcule la résistance de l’ensemble parallèle R_p, puis la résistance équivalente totale R_eq, en Ω.",
    "donnees": null,
    "reponse": {"R_p_ohm": 12, "R_eq_ohm": 30},
    "corrige": "R_p = R₁ × R₂ ÷ (R₁ + R₂) = 600 ÷ 50 = 12 Ω. En série avec R₃ : R_eq = 12 + 18 = 30 Ω.",
    "indice": "Commence par la partie en parallèle."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Un générateur de 6 V alimente en série un résistor de 100 Ω et une diode au silicium (seuil 0,6 V, résistance négligeable au-delà du seuil). Calcule l’intensité quand la diode est en sens direct. Que se passe-t-il si on la retourne ?",
    "donnees": null,
    "reponse": null,
    "corrige": "En sens direct, la diode conduit et garde environ 0,6 V à ses bornes. Par additivité des tensions, le résistor a 6 − 0,6 = 5,4 V à ses bornes. Loi d’Ohm : I = 5,4 ÷ 100 = 0,054 A, soit 54 mA. Si on retourne la diode, elle est bloquée : I = 0, toute la tension de 6 V se retrouve aux bornes de la diode et le résistor n’est plus traversé.",
    "indice": "Utilise l’additivité des tensions, puis la loi d’Ohm pour le résistor."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Dipôles passifs » (Seconde S).
- Erreurs de la source non reprises : la conductivité donnée en « sm », un numéro de paragraphe répété, et un calcul de R qui utilise des points (60 mA ; 1,75 V) et (110 mA ; 3,25 V) absents de son tableau.
- Rédaction originale, aucun passage recopié. Le rappel sur la tension (voltmètre, additivité) est ajouté, car la liste des chapitres de Seconde S n’a pas de chapitre propre à la tension.

## Points à vérifier

```json
[
  "La tension (voltmètre, additivité, loi des mailles) est-elle vue dans ce chapitre ou dans un autre en Seconde S ?",
  "Les valeurs de résistivité (cuivre 1,7 × 10⁻⁸ Ω·m, fer 1,0 × 10⁻⁷ Ω·m) sont arrondies ; à confirmer avec le cahier.",
  "La varistance et la diode Zener sont-elles exigées ou seulement présentées ?"
]
```
