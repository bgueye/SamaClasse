# Inégalités de développement (3ème, géographie)

Brouillon rédigé le 07/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 3ème, géographie, n° 5 « Inégalités de développement » (`chapitre_id` 402, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Un monde inégalement développé

## Objectifs

- Définir le développement et ses indicateurs (PIB par habitant, IDH)
- Distinguer les grands ensembles : pays développés, pays émergents, pays les moins avancés
- Expliquer les causes des inégalités de développement
- Montrer que les inégalités existent aussi à l’intérieur des pays

## Introduction

Un enfant né en Norvège a une espérance de vie de plus de 80 ans ; dans certains pays du Sahel, elle dépasse à peine 60 ans. L’accès à l’école, aux soins, à l’eau potable ou à l’électricité varie énormément d’un pays à l’autre. Le monde est marqué par de fortes **inégalités de développement**.

## Corps

## 1. Qu’est-ce que le développement ?

Le **développement** est l’amélioration des conditions de vie de l’ensemble de la population : revenus, santé, éducation, logement, accès aux services.

Il ne faut pas le confondre avec la **croissance économique**, qui est seulement l’augmentation de la production de richesses.

## 2. Les indicateurs

- Le **PIB par habitant** (produit intérieur brut divisé par le nombre d’habitants) mesure la richesse moyenne produite. Il ne dit rien de sa répartition.
- L’**IDH** (indice de développement humain), créé par le PNUD en 1990, combine trois éléments : la **santé** (espérance de vie), l’**éducation** (durée de scolarisation) et le **niveau de vie** (revenu par habitant). Il va de **0 à 1** : plus il est proche de 1, plus le pays est développé.
- Autres indicateurs : taux d’alphabétisation, mortalité infantile, nombre de médecins pour 10 000 habitants, accès à l’eau potable et à l’électricité.

## 3. Les grands ensembles

| Ensemble | Caractéristiques | Exemples |
|---|---|---|
| **Pays développés** (« Nord ») | revenus élevés, IDH très élevé, économie dominée par les services | États-Unis, pays d’Europe occidentale, Japon, Canada, Australie |
| **Pays émergents** | croissance rapide, industrialisation, mais fortes inégalités internes | Chine, Inde, Brésil, Afrique du Sud |
| **Pays en développement** (« Sud ») | revenus moyens ou faibles | Maroc, Côte d’Ivoire |
| **Pays les moins avancés (PMA)** | revenus très faibles, IDH faible, forte dépendance à l’agriculture et à l’aide | une majorité de pays d’Afrique subsaharienne, dont le Sénégal, Haïti, Afghanistan |

On parle souvent d’une opposition **Nord-Sud**, mais elle est devenue plus complexe avec l’essor des pays émergents.

## 4. Les causes des inégalités

- **Historiques** : traite atlantique, colonisation, économie orientée vers l’exportation de matières premières.
- **Économiques** : dépendance aux exportations de produits bruts dont les prix varient, faible industrialisation, dette.
- **Sociales et démographiques** : forte croissance de la population, faible accès à l’éducation et à la santé.
- **Politiques** : instabilité, conflits, mauvaise gouvernance, corruption.
- **Naturelles** : sécheresses, enclavement, catastrophes (mais elles n’expliquent pas tout).

## 5. Des inégalités à toutes les échelles

Les inégalités existent aussi **à l’intérieur des pays** : entre villes et campagnes, entre régions (au Sénégal, entre Dakar et les régions de l’est ou du sud), entre quartiers riches et quartiers pauvres d’une même ville.

## À retenir

```json
[
  {"notion": "Développement", "essentiel": "Amélioration des conditions de vie de toute la population, à distinguer de la croissance"},
  {"notion": "IDH", "essentiel": "Santé, éducation, niveau de vie ; de 0 à 1 ; créé par le PNUD en 1990"},
  {"notion": "Grands ensembles", "essentiel": "Pays développés, pays émergents, pays en développement, pays les moins avancés (PMA)"},
  {"notion": "Causes", "essentiel": "Historiques (colonisation), économiques (matières premières, dette), sociales, politiques"},
  {"notion": "Échelles", "essentiel": "Inégalités aussi entre régions, villes et campagnes, quartiers"}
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
      {"q": "L’IDH prend en compte :", "choix": ["seulement la richesse", "la santé, l’éducation et le niveau de vie", "le nombre d’habitants"]},
      {"q": "Un IDH proche de 1 indique un pays :", "choix": ["très développé", "très peu développé", "très peuplé"]},
      {"q": "La Chine, l’Inde et le Brésil sont des pays :", "choix": ["les moins avancés", "émergents", "sans industrie"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. Santé, éducation, niveau de vie. 2. Très développé. 3. Émergents.",
    "indice": "Relis les parties 2 et 3."
  },
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces pays : Japon, Inde, Canada, Brésil, Allemagne, Chine.",
    "donnees": {"categories": {"developpe": "Pays développé", "emergent": "Pays émergent"}},
    "reponse": {"developpe": ["Japon", "Canada", "Allemagne"], "emergent": ["Inde", "Brésil", "Chine"]},
    "corrige": "Développés : Japon, Canada, Allemagne. Émergents : Inde, Brésil, Chine.",
    "indice": "Relis le tableau des grands ensembles."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un pays produit 24 milliards de dollars de richesses par an et compte 16 millions d’habitants. Calcule son PIB par habitant (en dollars).",
    "donnees": null,
    "reponse": {"pib_par_habitant": 1500},
    "corrige": "24 000 000 000 ÷ 16 000 000 = 1 500 dollars par habitant.",
    "indice": "Divise la richesse produite par le nombre d’habitants."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Croissance économique et développement signifient exactement la même chose.",
      "Le PIB par habitant indique comment les richesses sont réparties.",
      "Il existe des inégalités de développement à l’intérieur d’un même pays.",
      "La colonisation fait partie des causes historiques des inégalités."
    ]},
    "reponse": [false, false, true, true],
    "corrige": "1. Faux : la croissance est l’augmentation de la production ; le développement concerne les conditions de vie de tous. 2. Faux : c’est une moyenne, qui cache les inégalités. 3. Vrai : villes et campagnes, régions, quartiers. 4. Vrai.",
    "indice": "Relis les parties 1, 2 et 5."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pourquoi l’IDH est-il un meilleur indicateur du développement que le PIB par habitant ? Donne un exemple de ce que le PIB par habitant peut cacher.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le PIB par habitant mesure seulement la richesse moyenne produite. L’IDH ajoute la santé (espérance de vie) et l’éducation (scolarisation) : il mesure mieux les conditions de vie réelles. Le PIB par habitant peut cacher de grandes inégalités : un pays riche en pétrole peut avoir un PIB par habitant élevé alors qu’une grande partie de la population n’a pas accès aux soins ni à l’école, parce que la richesse est concentrée entre peu de mains.",
    "indice": "Que mesure chaque indicateur ? Que ne dit pas une moyenne ?"
  }
]
```

## Sources et fidélité

- Programme : liste des chapitres de Sunudaara, histoire-géographie 3e (« Inégalités de développement ») ; Nomad Education, 1re Sénégal (même notion, niveau supérieur).
- Rédaction originale, aucun passage recopié. Faits vérifiables : IDH créé par le PNUD en 1990 ; le Sénégal figure sur la liste des pays les moins avancés de l’ONU.

## Points à vérifier

```json
[
  "Faut-il donner l’IDH et le rang actuel du Sénégal (données du PNUD à mettre à jour) ?",
  "La classification (développés, émergents, en développement, PMA) est-elle celle du cours ?"
]
```
