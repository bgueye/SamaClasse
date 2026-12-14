# Calcul dans ℝ (Seconde S, mathématiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, mathématiques, n° 1 « Calcul dans ℝ » (`chapitre_id` 520)
- Statut prévu : `a_verifier`

## Titre

Calcul dans ℝ : ensembles de nombres, puissances, racines, valeur absolue

## Objectifs

- Situer un nombre dans les ensembles ℕ, ℤ, 𝔻, ℚ et ℝ
- Calculer avec les puissances et les identités remarquables
- Simplifier des racines carrées et rendre un dénominateur rationnel
- Utiliser la valeur absolue, comparer et encadrer des réels

## Introduction

En Seconde S, le calcul devient l’outil de tous les chapitres : résoudre une équation, étudier une fonction, calculer une distance. Ce chapitre rassemble les règles à maîtriser sans hésiter : les ensembles de nombres, les puissances, les identités remarquables, les racines carrées, la valeur absolue et les encadrements. Chaque règle a ses pièges ; l’objectif est de les reconnaître.

## Corps

## 1. Les ensembles de nombres

| Ensemble | Nom | Exemples |
|---|---|---|
| ℕ | entiers naturels | 0 ; 7 ; √49 |
| ℤ | entiers relatifs | −3 ; 0 ; 12 |
| 𝔻 | nombres décimaux (a ÷ 10ⁿ, a ∈ ℤ) | 1,75 = 7/4 ; −0,2 |
| ℚ | nombres rationnels (p ÷ q, q ≠ 0) | 1/3 ; −3/7 |
| ℝ | nombres réels | √2 ; π |

On a **ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ**. Un réel qui n’est pas rationnel (√2, π) est dit **irrationnel**. 1/3 est rationnel mais pas décimal : son écriture 0,333… ne s’arrête pas.

## 2. Puissances

Pour a ≠ 0 et n entier : a⁰ = 1, aⁿ = a × a × … × a (n facteurs), a⁻ⁿ = 1 ÷ aⁿ.

- aⁿ × aᵐ = aⁿ⁺ᵐ ; aⁿ ÷ aᵐ = aⁿ⁻ᵐ ; (aⁿ)ᵐ = aⁿᵐ ;
- (ab)ⁿ = aⁿbⁿ ; (a/b)ⁿ = aⁿ/bⁿ ;
- attention : −aⁿ ≠ (−a)ⁿ en général. (−a)ⁿ = aⁿ si n est pair, −aⁿ si n est impair.

**Notation scientifique** : tout décimal non nul s’écrit a × 10ⁿ avec 1 ≤ a < 10. *Exemple :* 0,000 52 = 5,2 × 10⁻⁴.

## 3. Identités remarquables

- (a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b² ; (a + b)(a − b) = a² − b² ;
- (a + b)³ = a³ + 3a²b + 3ab² + b³ ; (a − b)³ = a³ − 3a²b + 3ab² − b³ ;
- a³ − b³ = (a − b)(a² + ab + b²) ; a³ + b³ = (a + b)(a² − ab + b²).

Elles servent dans les deux sens : **développer** et **factoriser**. *Exemple :* x² − 9 = (x − 3)(x + 3).

## 4. Racines carrées

Pour a ≥ 0, √a est le réel **positif** dont le carré vaut a.

- √(ab) = √a × √b et √(a/b) = √a ÷ √b (a ≥ 0, b > 0) ;
- **√(a²) = |a|** pour tout réel a ;
- attention : √(a + b) ≠ √a + √b. *Exemple :* √(9 + 16) = 5, alors que √9 + √16 = 7.

**Rendre un dénominateur rationnel** :
- 6/√3 = 6√3/3 = **2√3** ;
- avec l’expression conjuguée : 1/(√2 − 1) = (√2 + 1)/((√2 − 1)(√2 + 1)) = (√2 + 1)/(2 − 1) = **√2 + 1**.

## 5. Valeur absolue et distance

|a| = a si a ≥ 0, et |a| = −a si a < 0. Sur une droite graduée, **|a − b|** est la **distance** entre les points d’abscisses a et b.

- |a| ≥ 0 ; |−a| = |a| ; |ab| = |a| × |b| ; |a + b| ≤ |a| + |b| (inégalité triangulaire) ;
- pour r > 0 : |x − a| ≤ r ⇔ a − r ≤ x ≤ a + r.

*Exemple :* |2 − √9| = |2 − 3| = 1.

## 6. Ordre et encadrements

- On peut **ajouter** un même nombre aux deux membres d’une inégalité.
- On peut **multiplier** par un nombre **positif** ; si le nombre est **négatif**, on **change le sens** : a < b ⇒ −a > −b.
- On peut **additionner** deux inégalités de même sens, mais **jamais les soustraire** : pour encadrer x − y, on encadre −y puis on additionne.
- Pour des nombres **positifs**, on peut multiplier deux encadrements membre à membre.
- Si 0 < a < b, alors 1/a > 1/b.

*Exemple :* 1 ≤ x ≤ 2 et 3 ≤ y ≤ 5. Alors 4 ≤ x + y ≤ 7 ; −5 ≤ −y ≤ −3 donc −4 ≤ x − y ≤ −1 ; 3 ≤ xy ≤ 10 ; 1/5 ≤ 1/y ≤ 1/3 donc 1/5 ≤ x/y ≤ 2/3.

## À retenir

```json
[
  {"notion": "Ensembles", "essentiel": "ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ; √2 et π sont irrationnels"},
  {"notion": "Puissances", "essentiel": "aⁿ × aᵐ = aⁿ⁺ᵐ ; (aⁿ)ᵐ = aⁿᵐ ; a⁻ⁿ = 1/aⁿ ; (−a)ⁿ dépend de la parité de n"},
  {"notion": "Identités", "essentiel": "(a ± b)², (a + b)(a − b), (a ± b)³, a³ ± b³"},
  {"notion": "Racines", "essentiel": "√(ab) = √a√b ; √(a²) = |a| ; √(a + b) ≠ √a + √b ; expression conjuguée pour rendre un dénominateur rationnel"},
  {"notion": "Valeur absolue", "essentiel": "|a − b| est une distance ; |x − a| ≤ r ⇔ a − r ≤ x ≤ a + r"},
  {"notion": "Encadrements", "essentiel": "On additionne des inégalités, on ne les soustrait jamais ; multiplier par un négatif change le sens"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis le plus petit ensemble qui contient chaque nombre.",
    "donnees": {"questions": [
      {"q": "√49 appartient d’abord à :", "choix": ["ℕ", "ℚ", "ℝ"]},
      {"q": "7/4 appartient d’abord à :", "choix": ["ℤ", "𝔻", "ℚ"]},
      {"q": "−3/7 appartient d’abord à :", "choix": ["𝔻", "ℚ", "ℝ"]}
    ]},
    "reponse": [0, 1, 1],
    "corrige": "1. √49 = 7, entier naturel : ℕ. 2. 7/4 = 1,75, décimal : 𝔻. 3. −3/7 = −0,428 571… sans fin : rationnel non décimal, ℚ.",
    "indice": "Calcule d’abord la valeur du nombre."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Calcule A = 2⁵ × 2⁻³, B = (√5 − 1)(√5 + 1) et C = |2 − √9|.",
    "donnees": null,
    "reponse": {"A": 4, "B": 4, "C": 1},
    "corrige": "A = 2⁵⁻³ = 2² = 4. B = (√5)² − 1² = 5 − 1 = 4 (identité (a − b)(a + b)). C = |2 − 3| = |−1| = 1.",
    "indice": "Pour B, reconnais une identité remarquable."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Rends les dénominateurs rationnels : 6/√3 = a√3 et 1/(√2 − 1) = b + c√2. Donne a, b et c.",
    "donnees": null,
    "reponse": {"a": 2, "b": 1, "c": 1},
    "corrige": "6/√3 = 6√3/3 = 2√3, donc a = 2. 1/(√2 − 1) = (√2 + 1)/((√2)² − 1) = √2 + 1, donc b = 1 et c = 1.",
    "indice": "Multiplie par √3, puis par l’expression conjuguée √2 + 1."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "(a + b)² = a² + b² pour tous réels a et b.",
      "√(a²) = |a| pour tout réel a.",
      "Si a < b, alors −a > −b.",
      "0,000 52 = 5,2 × 10⁻⁴."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : il manque le terme 2ab. 2. Vrai : par exemple √((−3)²) = 3. 3. Vrai : multiplier par −1 change le sens. 4. Vrai.",
    "indice": "Teste avec des nombres simples, par exemple a = 1 et b = 2."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "On sait que 1 ≤ x ≤ 2 et 3 ≤ y ≤ 5. Encadre x + y, x − y, xy et x/y en justifiant chaque étape.",
    "donnees": null,
    "reponse": null,
    "corrige": "x + y : on additionne, 4 ≤ x + y ≤ 7. x − y : on ne soustrait pas les encadrements ; on écrit −5 ≤ −y ≤ −3 (multiplication par −1, le sens change), puis on additionne : −4 ≤ x − y ≤ −1. xy : tous les nombres sont positifs, on multiplie membre à membre : 3 ≤ xy ≤ 10. x/y : y est positif, donc 1/5 ≤ 1/y ≤ 1/3 (la fonction inverse change le sens), puis 1 × 1/5 ≤ x × 1/y ≤ 2 × 1/3, soit 1/5 ≤ x/y ≤ 2/3.",
    "indice": "Écris x − y = x + (−y) et x/y = x × 1/y."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Calcul dans ℝ » (Seconde) ; SunuMaths, extrait de la collection XY Maths, Seconde S. Plan suivi ; contenu vérifié sur les connaissances usuelles.
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Les identités du troisième degré, (a ± b)³ et a³ ± b³, sont-elles exigées en Seconde S ?",
  "Le cours traite-t-il la notation scientifique et les arrondis ici ou dans le chapitre « Intervalles et calcul approché » ?"
]
```
