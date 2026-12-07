# Inéquations et systèmes de deux inéquations à une inconnue (4ème, mathématiques)

Brouillon rédigé le 08/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 4ème, mathématiques, n° 4 « Inéquations et systèmes de deux inéquations à une inconnue » (`chapitre_id` 4, statut `source`)
- Statut prévu : `a_verifier`

## Titre

Résoudre une inéquation et un système de deux inéquations

## Objectifs

- Connaître les règles de calcul sur les inégalités
- Résoudre une inéquation du premier degré à une inconnue
- Écrire les solutions sous forme d’intervalle et les représenter sur une droite graduée
- Résoudre un système de deux inéquations à une inconnue

## Introduction

« Avec 2 000 F, combien de beignets à 150 F peut-on acheter au plus ? » La réponse n’est pas un seul nombre : 1, 2, 3… jusqu’à 13 beignets conviennent. On traduit la situation par une **inéquation** : 150x ≤ 2 000. Les solutions d’une inéquation forment souvent tout un **ensemble de nombres**.

## Corps

## 1. Les signes d’inégalité

| Signe | Se lit | Exemple |
|---|---|---|
| < | strictement inférieur à | 3 < 5 |
| > | strictement supérieur à | −1 > −4 |
| ≤ | inférieur ou égal à | x ≤ 7 |
| ≥ | supérieur ou égal à | x ≥ −2 |

## 2. Les règles de calcul

> **Règle 1.** On peut **ajouter** ou **retrancher** un même nombre aux deux membres : le sens de l’inégalité **ne change pas**.
>
> **Règle 2.** On peut **multiplier** ou **diviser** les deux membres par un même nombre **positif** : le sens **ne change pas**.
>
> **Règle 3.** Si l’on **multiplie** ou **divise** les deux membres par un même nombre **négatif**, on **change le sens** de l’inégalité.

*Exemple :* 2 < 5, mais −3 × 2 = −6 et −3 × 5 = −15, et −6 > −15.

## 3. Résoudre une inéquation

*Exemple 1 :* 3x − 4 < 8 ; 3x < 12 ; x < 4 (on divise par 3, positif). **S = ]−∞ ; 4[**.

*Exemple 2 :* −2x + 5 ≤ 11 ; −2x ≤ 6 ; on divise par −2 (négatif), le sens change : **x ≥ −3**. **S = [−3 ; +∞[**.

*Exemple 3 :* 5x + 1 ≥ 2x + 10 ; 3x ≥ 9 ; x ≥ 3. **S = [3 ; +∞[**.

## 4. Intervalles et droite graduée

| Inégalité | Intervalle | Sur la droite graduée |
|---|---|---|
| x < 4 | ]−∞ ; 4[ | 4 exclu : crochet tourné vers l’extérieur |
| x ≥ −3 | [−3 ; +∞[ | −3 compris : crochet tourné vers les solutions |
| −1 < x ≤ 2 | ]−1 ; 2] | −1 exclu, 2 compris |

Le symbole ∞ (« infini ») a toujours un crochet tourné vers l’extérieur.

*[Schéma : droite graduée avec l’intervalle [−3 ; +∞[ ; la partie non solution est hachurée]*

## 5. Système de deux inéquations

Résoudre un **système** de deux inéquations, c’est trouver les nombres qui vérifient **les deux à la fois**.

**Méthode :**

1. On résout **chaque inéquation** séparément.
2. On représente les deux ensembles de solutions sur **la même droite graduée**.
3. Les solutions du système sont les nombres communs : l’**intersection** des deux intervalles.

*Exemple :* le système formé de 2x − 1 > 3 et de x + 4 ≤ 10.

- 2x − 1 > 3 donne 2x > 4, soit x > 2.
- x + 4 ≤ 10 donne x ≤ 6.
- Les nombres qui vérifient les deux : 2 < x ≤ 6. **S = ]2 ; 6]**.

Si les deux intervalles n’ont **aucun nombre commun**, le système n’a pas de solution : S = ∅. *Exemple :* x < 1 et x > 5.

## À retenir

```json
[
  {"notion": "Ajouter, retrancher", "essentiel": "Le sens de l’inégalité ne change pas"},
  {"notion": "Multiplier, diviser par un positif", "essentiel": "Le sens ne change pas"},
  {"notion": "Multiplier, diviser par un négatif", "essentiel": "On change le sens de l’inégalité"},
  {"notion": "Intervalle", "essentiel": "Crochet tourné vers les solutions si la borne est comprise, vers l’extérieur si elle est exclue"},
  {"notion": "Système", "essentiel": "Résoudre chaque inéquation, puis garder les nombres communs (intersection)"}
]
```

## Exercices

```json
[
  {
    "type": "vrai_faux",
    "niveau": "je_connais",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Si x + 3 < 7, alors x < 4.",
      "Si −4x < 12, alors x < −3.",
      "L’inégalité x ≥ 5 s’écrit [5 ; +∞[.",
      "Le nombre −1 appartient à l’intervalle ]−1 ; 3]."
    ]},
    "reponse": [true, false, true, false],
    "corrige": "1. Vrai : on retranche 3. 2. Faux : on divise par −4, le sens change : x > −3. 3. Vrai. 4. Faux : le crochet est tourné vers l’extérieur, −1 est exclu.",
    "indice": "Attention au signe du nombre par lequel tu divises, et au sens des crochets."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’ensemble des solutions.",
    "donnees": {"questions": [
      {"q": "2x + 3 < 9", "choix": ["]−∞ ; 3[", "]3 ; +∞[", "]−∞ ; 6["]},
      {"q": "−3x + 2 ≥ 8", "choix": ["[−2 ; +∞[", "]−∞ ; −2]", "]−∞ ; 2]"]},
      {"q": "x − 1 > 2 et x < 7", "choix": ["]3 ; 7[", "]1 ; 7[", "]−∞ ; 3["]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. 2x < 6, donc x < 3. 2. −3x ≥ 6 ; on divise par −3 et on change le sens : x ≤ −2. 3. x > 3 et x < 7 : S = ]3 ; 7[.",
    "indice": "Pour la 2, le coefficient de x est négatif."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Résous le système formé de 3x − 2 ≥ 4 et de 2x + 1 < 15. Les solutions forment un intervalle : donne sa borne inférieure, puis sa borne supérieure.",
    "donnees": null,
    "reponse": {"borne_inferieure": 2, "borne_superieure": 7},
    "corrige": "3x − 2 ≥ 4 donne 3x ≥ 6, soit x ≥ 2. 2x + 1 < 15 donne 2x < 14, soit x < 7. S = [2 ; 7[ : de 2 (compris) à 7 (exclu).",
    "indice": "Résous chaque inéquation séparément, puis garde les nombres communs."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces nombres selon qu’ils sont solutions ou non de l’inéquation 2x − 5 ≤ 3 : 0, 4, 5, −2, 7, 3.",
    "donnees": {"categories": {"solution": "Solution", "non_solution": "Pas solution"}},
    "reponse": {"solution": ["0", "4", "−2", "3"], "non_solution": ["5", "7"]},
    "corrige": "2x − 5 ≤ 3 donne x ≤ 4. Solutions : 0, 4, −2, 3. Pas solutions : 5 et 7.",
    "indice": "Résous d’abord l’inéquation, puis compare chaque nombre à la borne trouvée."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pour une sortie, une classe loue un car à 25 000 F et paie 1 500 F d’entrée par élève. Le budget ne doit pas dépasser 70 000 F. Combien d’élèves au plus peuvent participer ? Écris l’inéquation, résous-la et conclus.",
    "donnees": null,
    "reponse": null,
    "corrige": "Soit x le nombre d’élèves : 25 000 + 1 500x ≤ 70 000. Donc 1 500x ≤ 45 000, soit x ≤ 30. Au plus 30 élèves peuvent participer.",
    "indice": "Le coût total (car + entrées) doit rester inférieur ou égal au budget."
  }
]
```

## Sources et fidélité

- Programme : fascicule ADEM-Dakar de mathématiques 4ème (p. 22) ; Sunudaara, « Inéquations et système d’inéquations à une inconnue, 4e » ; Nomad Education 4e Sénégal.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Convention de la droite graduée (hachures de la partie non solution) à confirmer avec un cahier.",
  "Un schéma à dessiner (intervalle sur une droite graduée)."
]
```
