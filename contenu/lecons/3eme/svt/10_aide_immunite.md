# Aide à l'immunité (3ème, SVT)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, SVT, n° 10 « Aide à l'immunité » (`chapitre_id` 349, statut `source`)
- Statut prévu : `a_verifier`

## Titre

La vaccination et la sérothérapie

## Objectifs

- Raconter les découvertes à l'origine de la vaccination et de la sérothérapie
- Expliquer le principe de la vaccination et l'importance des rappels
- Expliquer le principe de la sérothérapie
- Comparer le vaccin et le sérum

## Introduction

Au Sénégal, les bébés reçoivent plusieurs vaccins pendant leur première année : contre la tuberculose, la rougeole, la poliomyélite… Et après une morsure de serpent, on peut recevoir un **sérum**. Vaccin et sérum aident l'organisme à se défendre, mais de façons très différentes.

## Corps

## 1. Les découvertes de la vaccination

- En **1796**, le médecin anglais **Edward Jenner** remarque que les fermières qui ont attrapé la « variole de la vache », une maladie bénigne, n'attrapent pas la variole humaine, souvent mortelle. Il inocule la variole de la vache à un enfant, qui est ensuite protégé contre la variole.
- En **1885**, le Français **Louis Pasteur** met au point un vaccin contre la **rage**, avec des microbes **atténués** (rendus inoffensifs).

## 2. Le principe de la vaccination

Un **vaccin** contient des microbes **tués** ou **atténués**, ou leurs toxines rendues inoffensives. Ils gardent leurs **antigènes** mais ne rendent pas malade.

Le vaccin provoque une **réponse primaire** : l'organisme fabrique des anticorps et garde une **mémoire immunitaire**. Lors d'un contact avec le vrai microbe, la **réponse secondaire**, rapide et forte, l'élimine avant que la maladie ne se déclare.

**Les rappels :** la quantité d'anticorps diminue avec le temps. Une nouvelle injection (**rappel**) provoque une réponse secondaire qui renforce et prolonge la protection. C'est pourquoi il faut respecter le **calendrier vaccinal**.

La vaccination est **préventive** : on vaccine avant la maladie. Elle a permis d'**éradiquer** la variole dans le monde (1980).

## 3. La sérothérapie

En **1890**, **Emil von Behring** et **Shibasaburo Kitasato** montrent que le sérum d'un animal immunisé contre la **diphtérie** ou le **tétanos** protège un autre animal. Le Français **Émile Roux** produit ensuite du sérum antidiphtérique à partir de chevaux.

Un **sérum** contient des **anticorps tout faits**, produits par un autre organisme (souvent un cheval). Injecté à un malade, il agit **immédiatement**. Mais ces anticorps sont éliminés en quelques semaines : la protection est **temporaire**, et il n'y a pas de mémoire.

La sérothérapie est **curative** : on l'utilise en urgence (tétanos, morsure de serpent, diphtérie).

## 4. Vaccin et sérum comparés

| | **Vaccin** | **Sérum** |
|---|---|---|
| Contient | des antigènes (microbes tués ou atténués) | des anticorps tout faits |
| Rôle | **préventif** | **curatif** |
| Action | lente (quelques jours à semaines) | **immédiate** |
| Durée | **longue** (avec rappels) | **courte** (quelques semaines) |
| Mémoire immunitaire | **oui** | non |
| Immunité | **active** (l'organisme fabrique ses anticorps) | **passive** (anticorps reçus) |

## À retenir

```json
[
  {"notion": "Découvertes", "essentiel": "Jenner (1796, variole), Pasteur (1885, rage), Behring et Kitasato (1890, sérum)"},
  {"notion": "Vaccin", "essentiel": "Antigènes inoffensifs ; l’organisme fabrique ses anticorps et garde une mémoire ; préventif et durable"},
  {"notion": "Rappels", "essentiel": "Provoquent une réponse secondaire qui renforce la protection"},
  {"notion": "Sérum", "essentiel": "Anticorps tout faits ; action immédiate mais courte ; curatif"},
  {"notion": "Immunité", "essentiel": "Vaccin : active ; sérum : passive"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces caractéristiques : contient des anticorps, préventif, action immédiate, crée une mémoire immunitaire, protection courte, contient des antigènes.",
    "donnees": {"categories": {"vaccin": "Vaccin", "serum": "Sérum"}},
    "reponse": {"vaccin": ["préventif", "crée une mémoire immunitaire", "contient des antigènes"], "serum": ["contient des anticorps", "action immédiate", "protection courte"]},
    "corrige": "Vaccin : préventif, mémoire, antigènes. Sérum : anticorps, action immédiate, protection courte.",
    "indice": "Relis le tableau de comparaison."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque savant à sa découverte.",
    "donnees": {
      "gauche": ["Edward Jenner", "Louis Pasteur", "Emil von Behring"],
      "droite": ["Vaccin contre la rage", "Sérothérapie", "Premier vaccin contre la variole"]
    },
    "reponse": {"Edward Jenner": "Premier vaccin contre la variole", "Louis Pasteur": "Vaccin contre la rage", "Emil von Behring": "Sérothérapie"},
    "corrige": "Jenner : variole (1796). Pasteur : rage (1885). Behring : sérothérapie (1890).",
    "indice": "Relis les parties 1 et 3."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Que faut-il utiliser dans chaque cas ?",
    "donnees": {"questions": [
      {"q": "Un enfant en bonne santé, pour le protéger de la rougeole :", "choix": ["un vaccin", "un sérum"]},
      {"q": "Un homme mordu par un serpent venimeux :", "choix": ["un vaccin", "un sérum"]},
      {"q": "Un blessé non vacciné, avec une plaie souillée de terre, risque le tétanos tout de suite :", "choix": ["un vaccin seulement", "un sérum, puis un vaccin"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. Vaccin : prévention durable. 2. Sérum : il faut des anticorps immédiatement. 3. Le sérum protège tout de suite ; le vaccin assure ensuite une protection durable.",
    "indice": "Prévenir ou guérir en urgence ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Un vaccin rend malade pour protéger.",
      "Les rappels de vaccin renforcent la protection.",
      "Un sérum protège pendant toute la vie.",
      "La variole a été éradiquée grâce à la vaccination."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : les microbes sont tués ou atténués. 2. Vrai : réponse secondaire. 3. Faux : quelques semaines. 4. Vrai (1980).",
    "indice": "Relis À retenir."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "La maman de Fatou ne veut pas faire le rappel du vaccin de sa fille, car « elle a déjà été vaccinée ». Que lui expliques-tu ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Après la première injection, la quantité d’anticorps diminue avec le temps et la protection peut devenir insuffisante. Le rappel provoque une réponse secondaire, rapide et forte, qui augmente beaucoup la quantité d’anticorps et prolonge la protection. Il faut donc respecter le calendrier vaccinal.",
    "indice": "Que devient la quantité d’anticorps avec le temps ? Que provoque une deuxième injection ?"
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de SVT 3ème (leçon 10, objectifs : textes historiques sur la vaccination et la sérothérapie, rappels, différences vaccin et sérum) ;
  [Sunudaara, SVT 3e](https://www.sunudaara.com/cours).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les antibiotiques font-ils partie de cette leçon en 3ème ?",
  "Calendrier vaccinal sénégalais (PEV) à citer ?"
]
```
