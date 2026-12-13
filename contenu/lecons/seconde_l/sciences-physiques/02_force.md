# Interactions entre objets : la force (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 2 « Interactions entre objets : la force » (`chapitre_id` 182)
- Statut prévu : `a_verifier`

## Titre

Les interactions et les forces

## Objectifs

- Distinguer une interaction de contact d’une interaction à distance
- Connaître les effets d’une force et ses quatre caractéristiques
- Représenter une force par un vecteur
- Énoncer le principe des actions réciproques et l’appliquer

## Introduction

Le gardien de but arrête le ballon, l’aimant attire le clou, le fil retient la lampe du plafond, la Terre retient la Lune sur son orbite. Dans chaque cas, deux objets **agissent l’un sur l’autre** : on parle d’**interaction**. Pour décrire précisément ces actions, les physiciens utilisent une grandeur : la **force**.

## Corps

## 1. Les interactions

Deux objets sont en **interaction** quand chacun agit sur l’autre.

- **Interaction de contact** : les objets se touchent. *Exemples :* la main qui pousse une brouette, la table qui soutient un livre, le fil qui retient une lampe.
- **Interaction à distance** : les objets ne se touchent pas. *Exemples :* la Terre qui attire une mangue (gravitation), l’aimant qui attire un clou (interaction magnétique), la règle frottée qui attire des bouts de papier (interaction électrique).

## 2. La force

Une **force** modélise l’action mécanique d’un objet sur un autre. Une force peut :

- **mettre en mouvement** un objet (le joueur qui frappe le ballon) ;
- **modifier le mouvement** d’un objet : sa vitesse ou sa direction (le gardien qui détourne le ballon) ;
- **déformer** un objet (la main qui écrase une boule de pâte).

**Les quatre caractéristiques d’une force :**

| Caractéristique | Signification |
|---|---|
| Point d’application | l’endroit où la force agit |
| Direction (droite d’action) | la droite selon laquelle elle agit |
| Sens | vers où elle agit, le long de cette droite |
| Valeur | son intensité, en **newton (N)**, mesurée avec un **dynamomètre** |

On représente une force par un **vecteur** : une flèche qui part du point d’application, suit la direction et le sens de la force, et dont la longueur est proportionnelle à la valeur (selon une échelle). On note la force F⃗ et sa valeur F.

- Une force **localisée** s’exerce en un point (la tension d’un fil).
- Une force **répartie** s’exerce sur une surface ou dans tout le volume (la réaction d’une table, le poids).

## 3. La tension d’un ressort

Un ressort qu’on étire exerce une force, sa **tension T**, proportionnelle à son **allongement** Δl = l − l₀ (l₀ : longueur à vide) :

> **T = k × Δl**   avec T en N, Δl en m et k (raideur du ressort) en **N/m**

C’est le principe du dynamomètre. *Exemple :* un ressort de raideur k = 40 N/m allongé de 5 cm (0,05 m) exerce T = 40 × 0,05 = **2 N**.

## 4. Le principe des actions réciproques

Quand un objet A exerce une force sur un objet B, alors B exerce **en même temps** une force sur A. Ces deux forces ont :

- la **même droite d’action** ;
- des **sens contraires** ;
- la **même valeur**.

On écrit : **F⃗(A sur B) = − F⃗(B sur A)**.

*Exemple :* un livre posé sur une table appuie sur la table ; la table repousse le livre avec une force de même valeur, vers le haut. Le livre est aussi attiré par la Terre (son poids P⃗). Comme le livre reste immobile, la **réaction R⃗** de la table compense exactement son poids : R⃗ et P⃗ ont la même droite d’action, des sens contraires et la même valeur.

*[Schéma : un livre posé sur une table ; son poids P⃗ vertical vers le bas, partant du centre de gravité G, et la réaction R⃗ de la table, verticale vers le haut, de même longueur]*

## À retenir

```json
[
  {"notion": "Interaction", "essentiel": "Deux objets agissent l’un sur l’autre, par contact ou à distance"},
  {"notion": "Effets d’une force", "essentiel": "Mettre en mouvement, modifier un mouvement, déformer"},
  {"notion": "Caractéristiques", "essentiel": "Point d’application, direction, sens, valeur en newton (N)"},
  {"notion": "Ressort", "essentiel": "T = k × Δl ; k en N/m, Δl en m"},
  {"notion": "Actions réciproques", "essentiel": "F⃗(A sur B) = − F⃗(B sur A) : même droite, sens contraires, même valeur"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces actions : la main pousse une porte ; l’aimant attire un clou ; la Terre attire une mangue ; le pied frappe le ballon ; la règle frottée attire un cheveu ; le fil retient une lampe.",
    "donnees": {"categories": {"contact": "Interaction de contact", "distance": "Interaction à distance"}},
    "reponse": {"contact": ["la main pousse une porte", "le pied frappe le ballon", "le fil retient une lampe"], "distance": ["l’aimant attire un clou", "la Terre attire une mangue", "la règle frottée attire un cheveu"]},
    "corrige": "Contact : la main sur la porte, le pied sur le ballon, le fil sur la lampe. À distance : l’aimant (magnétique), la Terre (gravitation), la règle frottée (électrique).",
    "indice": "Les deux objets se touchent-ils ?"
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "La valeur d’une force s’exprime en :", "choix": ["kilogramme", "newton", "mètre"]},
      {"q": "Quand le gardien détourne le ballon, sa force :", "choix": ["déforme seulement le ballon", "modifie le mouvement du ballon", "ne produit aucun effet"]},
      {"q": "La raideur d’un ressort s’exprime en :", "choix": ["N", "N/m", "m/N"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. En newton (N). 2. Elle change la direction du ballon : elle modifie son mouvement. 3. k = T ÷ Δl, donc en N/m.",
    "indice": "Dans T = k × Δl, T est en N et Δl en m."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un ressort mesure 12 cm à vide. Quand on y accroche un objet, il mesure 18 cm. Sa raideur vaut k = 50 N/m. Calcule l’allongement en m, puis la tension du ressort en N.",
    "donnees": null,
    "reponse": {"allongement_m": 0.06, "tension_N": 3},
    "corrige": "Δl = 18 − 12 = 6 cm = 0,06 m. T = k × Δl = 50 × 0,06 = 3 N.",
    "indice": "Convertis l’allongement en mètres avant de calculer."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Un livre de poids 6 N est posé immobile sur une table. Vrai ou faux ?",
    "donnees": {"affirmations": [
      "La table exerce sur le livre une force verticale vers le haut.",
      "La réaction de la table vaut 6 N.",
      "Le poids du livre est une force de contact.",
      "Le livre exerce sur la table une force de même valeur que celle de la table sur le livre."
    ]},
    "reponse": [true, true, false, true],
    "corrige": "1. Vrai : c’est la réaction R⃗. 2. Vrai : elle compense le poids, car le livre est immobile. 3. Faux : le poids est une action à distance de la Terre. 4. Vrai : c’est le principe des actions réciproques.",
    "indice": "Pense au principe des actions réciproques et à l’équilibre du livre."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Une pirogue est amarrée au quai. Un pêcheur debout dans la pirogue pousse le quai avec sa perche. Que se passe-t-il pour la pirogue ? Explique avec le principe des actions réciproques.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le pêcheur, par sa perche, exerce une force sur le quai. D’après le principe des actions réciproques, le quai exerce en même temps sur la perche, donc sur le pêcheur et la pirogue, une force de même droite d’action, de même valeur et de sens contraire. Le quai ne bouge pas (il est fixé au sol), mais la pirogue, qui flotte, est repoussée et s’éloigne du quai.",
    "indice": "Si le pêcheur pousse le quai, que fait le quai sur le pêcheur ?"
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Interactions entre objets : la force » (Seconde L). Erreur de la source non reprise : raideur du ressort donnée en newtons (elle s’exprime en N/m).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La condition d’équilibre d’un solide soumis à deux forces (livre sur la table) est-elle au programme de Seconde L, ou seulement le principe des actions réciproques ?",
  "La notation vectorielle F⃗ est-elle utilisée dans le cours de Seconde L ?",
  "Un schéma à dessiner : le poids et la réaction d’un livre posé sur une table."
]
```
