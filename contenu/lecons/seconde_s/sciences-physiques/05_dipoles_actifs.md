# Dipôles actifs (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 5 « Dipôles actifs » (`chapitre_id` 503)
- Statut prévu : `a_verifier`

## Titre

Dipôles actifs : caractéristique d’une pile et loi de Pouillet

## Objectifs

- Tracer et exploiter la caractéristique d’une pile
- Déterminer la force électromotrice E et la résistance interne r
- Appliquer la loi d’Ohm pour un générateur : U = E − r × I
- Associer des générateurs en série
- Appliquer la loi de Pouillet à un circuit série

## Introduction

Une pile neuve de 4,5 V ne donne pas toujours 4,5 V : plus elle débite de courant, plus la tension à ses bornes baisse. Les panneaux solaires des toits de Kaffrine ou de Tambacounda, les batteries des motos et les piles des torches sont des **dipôles actifs** : ils font circuler le courant. Dans cette leçon, tu apprends à décrire un générateur par deux grandeurs, sa force électromotrice et sa résistance interne.

## Corps

## 1. Le dipôle actif

Un **dipôle actif**, ou **générateur**, présente une tension à ses bornes même quand il est seul. Un circuit fermé n’est parcouru par un courant que s’il contient au moins un dipôle actif.

Pour un générateur, on note P sa borne positive et N sa borne négative. À l’extérieur du générateur, le courant va de P vers N ; on étudie la tension **U_PN** en fonction de l’intensité **I** qu’il débite (**convention générateur** : les flèches de U et de I sont dans le même sens).

## 2. Caractéristique d’une pile

On branche la pile sur un **rhéostat** en série avec un ampèremètre, et un voltmètre aux bornes de la pile. En réglant le rhéostat, on obtient par exemple :

| I (A) | 0 | 0,2 | 0,4 | 0,6 | 0,8 |
|---|---|---|---|---|---|
| U_PN (V) | 4,5 | 4,2 | 3,9 | 3,6 | 3,3 |

La caractéristique U_PN = f(I) est une **droite décroissante** : la pile est un dipôle actif **linéaire**. Son équation est :

**U_PN = E − r × I**

- **E**, l’ordonnée à l’origine, est la tension quand la pile ne débite pas (I = 0) : c’est la **force électromotrice** (f.é.m.), en volt. Ici E = 4,5 V.
- **r**, l’opposé du coefficient directeur, est la **résistance interne**, en ohm. Ici r = (4,5 − 3,3) ÷ 0,8 = **1,5 Ω**.

La différence E − U_PN = r × I est la tension « perdue » à l’intérieur de la pile, transformée en chaleur.

*[Schéma : caractéristique d’une pile, droite décroissante U = E − r × I coupant l’axe des tensions en E et l’axe des intensités en I_cc]*

**Court-circuit :** si l’on relie directement P à N par un fil sans résistance, U_PN = 0 et la pile débite son intensité maximale, l’**intensité de court-circuit** : **I_cc = E ÷ r**. Ici I_cc = 4,5 ÷ 1,5 = 3 A. Un court-circuit vide et échauffe rapidement le générateur : il faut l’éviter.

**Générateur idéal de tension :** sa résistance interne est nulle ; la tension à ses bornes reste égale à E quelle que soit l’intensité.

## 3. Association de générateurs en série

Si l’on branche des générateurs en série, la borne + de l’un reliée à la borne − du suivant (**série directe**), l’ensemble équivaut à un seul générateur :

**E = E₁ + E₂ + E₃** et **r = r₁ + r₂ + r₃**.

C’est ce que l’on fait en plaçant plusieurs piles bout à bout dans une torche. Si un générateur est monté à l’envers (**en opposition**), sa f.é.m. se **retranche**.

## 4. Loi de Pouillet

Pour un circuit **série** formé de générateurs et de résistors, l’additivité des tensions et la loi d’Ohm donnent :

**I = (somme des f.é.m.) ÷ (somme de toutes les résistances)**,

les résistances internes des générateurs comprises. Une f.é.m. montée en opposition compte avec le signe −.

*Exemple :* une pile (E = 9 V ; r = 1 Ω) alimente un résistor de 17 Ω. I = 9 ÷ (1 + 17) = **0,5 A**, et U_PN = 9 − 1 × 0,5 = 8,5 V.

## 5. Quelques générateurs usuels

- **Piles :** non rechargeables, elles transforment de l’énergie chimique en énergie électrique.
- **Accumulateurs :** piles et batteries **rechargeables** (téléphones, motos, voitures, stockage solaire).
- **Photopiles (cellules photovoltaïques) :** elles transforment la lumière du Soleil en courant continu. Le Sénégal développe ces installations, par exemple la centrale solaire de Bokhol.
- **Alimentations redressées :** le secteur fournit une tension alternative (230 V efficaces) ; un **redresseur** (à diodes) la transforme en tension continue pour les appareils électroniques.

## À retenir

```json
[
  {"notion": "Caractéristique d’une pile", "essentiel": "Droite décroissante : U_PN = E − r × I"},
  {"notion": "Force électromotrice", "essentiel": "E : tension à vide (I = 0), en volt"},
  {"notion": "Résistance interne", "essentiel": "r : opposé du coefficient directeur, en ohm"},
  {"notion": "Court-circuit", "essentiel": "I_cc = E ÷ r ; à éviter"},
  {"notion": "Pouillet", "essentiel": "Circuit série : I = somme des f.é.m. ÷ somme de toutes les résistances"}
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
      {"q": "Quand une pile débite davantage de courant, la tension à ses bornes :", "choix": ["augmente", "diminue", "reste égale à E"]},
      {"q": "La force électromotrice E est la tension aux bornes de la pile quand :", "choix": ["elle est en court-circuit", "elle ne débite pas de courant", "elle débite son courant maximal"]},
      {"q": "Trois piles identiques (E = 1,5 V ; r = 0,5 Ω) en série directe équivalent à :", "choix": ["E = 1,5 V ; r = 0,5 Ω", "E = 4,5 V ; r = 1,5 Ω", "E = 4,5 V ; r = 0,5 Ω"]}
    ]},
    "reponse": [1, 1, 1],
    "corrige": "1. U = E − r × I diminue quand I augmente. 2. Pour I = 0, U = E. 3. Les f.é.m. et les résistances internes s’ajoutent : 4,5 V et 1,5 Ω.",
    "indice": "U = E − r × I."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Une pile a pour caractéristique U = 9 − 2 × I (U en V, I en A). Donne sa f.é.m. E, sa résistance interne r, la tension U quand elle débite 0,5 A, et son intensité de court-circuit I_cc.",
    "donnees": null,
    "reponse": {"E_V": 9, "r_ohm": 2, "U_V": 8, "Icc_A": 4.5},
    "corrige": "Par identification avec U = E − r × I : E = 9 V et r = 2 Ω. Pour I = 0,5 A : U = 9 − 2 × 0,5 = 8 V. Court-circuit : I_cc = E ÷ r = 9 ÷ 2 = 4,5 A.",
    "indice": "Compare avec U = E − r × I."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Pour une pile, on mesure U = 4,2 V quand I = 0,2 A et U = 3,6 V quand I = 0,6 A. Calcule sa résistance interne r et sa f.é.m. E.",
    "donnees": null,
    "reponse": {"r_ohm": 1.5, "E_V": 4.5},
    "corrige": "r = −ΔU ÷ ΔI = (4,2 − 3,6) ÷ (0,6 − 0,2) = 0,6 ÷ 0,4 = 1,5 Ω. Puis E = U + r × I = 4,2 + 1,5 × 0,2 = 4,5 V.",
    "indice": "r est l’opposé de la pente de la droite."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Deux piles (E₁ = 4,5 V ; r₁ = 1 Ω) et (E₂ = 1,5 V ; r₂ = 0,5 Ω) sont montées en série directe avec un résistor de 10,5 Ω. Calcule l’intensité I du courant avec la loi de Pouillet.",
    "donnees": null,
    "reponse": {"I_A": 0.5},
    "corrige": "Somme des f.é.m. : 4,5 + 1,5 = 6 V. Somme des résistances : 1 + 0,5 + 10,5 = 12 Ω. I = 6 ÷ 12 = 0,5 A.",
    "indice": "N’oublie pas les résistances internes."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Dans le circuit précédent, un élève retourne par erreur la pile de 1,5 V. Calcule la nouvelle intensité. Explique pourquoi la lampe d’une torche éclaire moins quand une pile est mise à l’envers.",
    "donnees": null,
    "reponse": null,
    "corrige": "La pile retournée est en opposition : sa f.é.m. se retranche. Somme des f.é.m. : 4,5 − 1,5 = 3 V ; la somme des résistances ne change pas : 12 Ω. I = 3 ÷ 12 = 0,25 A, deux fois moins qu’avant. Dans une torche, une pile à l’envers retire sa f.é.m. au lieu de l’ajouter : l’intensité diminue et la lampe éclaire moins, ou plus du tout.",
    "indice": "Une f.é.m. en opposition compte avec le signe −."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Dipôles actifs » (Seconde S).
- Erreurs de la source non reprises : l’équation finale écrite « U_PN = 4,5 − 1,31 » au lieu de 4,5 − 1,3 I, et un signe + au lieu de − dans l’association en série (« E₁ + E₂ + E₃ + r₁I… »). Le tableau de mesures de la source est remplacé par des valeurs rédigées pour la leçon.
- La centrale solaire de Bokhol est citée comme exemple ; tension du secteur prise à 230 V (la source dit 220 V).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "La tension du secteur au Sénégal : le cahier dit-il 220 V ou 230 V ?",
  "Les récepteurs actifs (moteur, électrolyseur : U = E′ + r′ × I) sont-ils vus en Seconde S ? Je ne les ai pas mis.",
  "L’association de générateurs en parallèle est-elle au programme ?"
]
```
