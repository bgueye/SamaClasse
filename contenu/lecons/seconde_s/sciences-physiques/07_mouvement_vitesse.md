# Généralités sur le mouvement : vitesse (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 7 « Généralités sur le mouvement : vitesse » (`chapitre_id` 501)
- Statut prévu : `a_verifier`

## Titre

Mouvement, référentiel, trajectoire et vitesse

## Objectifs

- Expliquer la relativité du mouvement et choisir un référentiel
- Repérer un mobile dans l’espace (abscisse curviligne, coordonnées) et dans le temps
- Calculer une vitesse moyenne et une vitesse instantanée
- Exploiter un enregistrement (chronophotographie)
- Reconnaître un mouvement rectiligne uniforme et utiliser son équation horaire

## Introduction

Assis dans le TER entre Dakar et Diamniadio, tu es immobile par rapport à ton siège, mais tu files à plus de 100 km/h par rapport aux quais. Qui a raison ? Les deux : le mouvement dépend de l’objet par rapport auquel on l’observe. Dans cette leçon, tu apprends à décrire un mouvement avec précision et à calculer une vitesse.

## Corps

## 1. Relativité du mouvement

Un corps est **en mouvement** s’il change de position au cours du temps **par rapport à un autre corps**. Le mouvement et le repos sont donc **relatifs** : le voyageur du TER est au repos par rapport au wagon et en mouvement par rapport à la gare.

## 2. Référentiels

Un **référentiel** est l’objet (ou l’ensemble d’objets) par rapport auquel on étudie le mouvement.

- **Référentiel terrestre :** le sol, un mur, une table de laboratoire. On l’utilise pour les mouvements de la vie courante.
- **Référentiel géocentrique :** centre de la Terre et trois directions d’étoiles lointaines. On l’utilise pour les satellites de la Terre.
- **Référentiel héliocentrique :** centre du Soleil et trois directions d’étoiles lointaines. On l’utilise pour les planètes.

## 3. Repérer un mobile

Si les dimensions d’un objet sont petites devant la distance parcourue, on l’assimile à un **point mobile**.

**Repère d’espace :** on lie au référentiel un repère (O ; i⃗, j⃗). La position du mobile M est donnée par ses **coordonnées** (x ; y), ou par le vecteur position OM⃗.

**Abscisse curviligne :** quand la trajectoire est connue, on choisit une origine M₀ et un sens positif sur la trajectoire ; la position de M est donnée par la longueur s, mesurée le long de la trajectoire, de l’arc M₀M (comme une borne kilométrique sur une route).

**Repère de temps :** on choisit une **origine des dates** (t = 0) et une unité, la seconde. Une **date** t repère un instant ; une **durée** Δt = t₂ − t₁ sépare deux instants.

**Trajectoire :** c’est l’ensemble des positions successives du mobile. Elle peut être **rectiligne** (droite), **circulaire** ou **curviligne**. Elle dépend du référentiel : la valve d’une roue de vélo décrit un cercle par rapport au vélo, mais une courbe en arceaux (cycloïde) par rapport à la route.

## 4. La vitesse

**Vitesse moyenne :** si le mobile parcourt la distance d pendant la durée Δt :

**v_m = d ÷ Δt**, en m/s dans le Système international. On convertit : **1 m/s = 3,6 km/h**.

*Exemple :* le TER parcourt les 36 km de Dakar à Diamniadio en 45 min, soit 0,75 h : v_m = 36 ÷ 0,75 = **48 km/h**, soit environ 13,3 m/s. Cette vitesse moyenne tient compte des arrêts en gare.

**Vitesse instantanée :** c’est la vitesse à une date précise, celle qu’indique le compteur. On l’approche par la vitesse moyenne sur une durée très courte, encadrant cette date. Sur un enregistrement où les positions M₀, M₁, M₂… sont prises à intervalles réguliers τ :

**v(Mᵢ) ≈ Mᵢ₋₁Mᵢ₊₁ ÷ (2τ)**.

Le **vecteur vitesse** v⃗ en un point a pour direction la **tangente** à la trajectoire, pour sens celui du mouvement, et pour longueur la valeur de la vitesse à l’échelle choisie.

## 5. Exploiter un enregistrement

Une **chronophotographie** (ou un enregistrement sur table à coussin d’air) montre les positions du mobile à intervalles de temps égaux τ.

- Écarts **égaux** entre positions : la vitesse est constante, le mouvement est **uniforme**.
- Écarts **croissants** : mouvement **accéléré**.
- Écarts **décroissants** : mouvement **ralenti** (décéléré).

*[Schéma : trois enregistrements de positions à intervalles de temps égaux ; écarts égaux pour un mouvement uniforme, croissants pour un mouvement accéléré, décroissants pour un mouvement ralenti]*

## 6. Le mouvement rectiligne uniforme

Un mouvement est **rectiligne uniforme** si la trajectoire est une droite **et** la vitesse est constante : le vecteur vitesse est constant.

Sur un axe Ox, l’abscisse du mobile suit l’**équation horaire** :

**x = v × t + x₀**, où x₀ est l’abscisse à t = 0.

*Exemple :* une pirogue part de x₀ = 200 m à t = 0 et avance à v = 5 m/s. À t = 60 s, elle est en x = 5 × 60 + 200 = **500 m**.

Si un mobile tourne sur un cercle avec une vitesse constante, son mouvement est **circulaire uniforme** : la valeur de la vitesse est constante, mais pas sa direction.

## À retenir

```json
[
  {"notion": "Relativité", "essentiel": "Un mouvement se décrit toujours par rapport à un référentiel (terrestre, géocentrique, héliocentrique)"},
  {"notion": "Trajectoire", "essentiel": "Ensemble des positions successives du mobile ; elle dépend du référentiel"},
  {"notion": "Vitesse moyenne", "essentiel": "v_m = d ÷ Δt ; 1 m/s = 3,6 km/h"},
  {"notion": "Vitesse instantanée", "essentiel": "v(Mᵢ) ≈ Mᵢ₋₁Mᵢ₊₁ ÷ 2τ ; vecteur vitesse tangent à la trajectoire"},
  {"notion": "Mouvement rectiligne uniforme", "essentiel": "Trajectoire droite, vitesse constante ; x = v × t + x₀"}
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
      {"q": "Pour étudier le mouvement d’un satellite autour de la Terre, on choisit le référentiel :", "choix": ["terrestre", "géocentrique", "héliocentrique"]},
      {"q": "Sur un enregistrement, les écarts entre positions successives diminuent. Le mouvement est :", "choix": ["uniforme", "accéléré", "ralenti"]},
      {"q": "Le vecteur vitesse est dirigé :", "choix": ["vers le centre de la trajectoire", "selon la tangente à la trajectoire", "toujours verticalement"]}
    ]},
    "reponse": [1, 2, 1],
    "corrige": "1. Le référentiel géocentrique sert pour les satellites de la Terre. 2. Des écarts qui diminuent pendant des durées égales : la vitesse baisse, le mouvement est ralenti. 3. Le vecteur vitesse est tangent à la trajectoire.",
    "indice": "Des durées égales, des distances de plus en plus petites."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un car « Ndiaga Ndiaye » relie Thiès à Touba (environ 135 km) en 2 h 15 min. Calcule sa vitesse moyenne en km/h, puis en m/s.",
    "donnees": null,
    "reponse": {"v_kmh": 60, "v_ms": 16.7},
    "corrige": "2 h 15 min = 2,25 h. v_m = 135 ÷ 2,25 = 60 km/h. En m/s : 60 ÷ 3,6 ≈ 16,7 m/s.",
    "indice": "15 min = 0,25 h ; divise par 3,6 pour passer en m/s."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Sur un enregistrement, les positions sont prises toutes les τ = 40 ms. On mesure M₂M₄ = 3,2 cm. Calcule la vitesse instantanée au point M₃, en m/s.",
    "donnees": null,
    "reponse": {"v3_ms": 0.4},
    "corrige": "v(M₃) ≈ M₂M₄ ÷ (2τ) = 0,032 ÷ (2 × 0,040) = 0,032 ÷ 0,080 = 0,4 m/s.",
    "indice": "Convertis en mètres et en secondes : 3,2 cm = 0,032 m et 40 ms = 0,040 s."
  },
  {
    "type": "calcul",
    "niveau": "j_applique",
    "enonce": "Un cycliste roule en ligne droite à vitesse constante. À t = 0, il est à x₀ = −50 m ; à t = 20 s, il est à x = 150 m. Calcule sa vitesse v, puis sa position x à t = 45 s.",
    "donnees": null,
    "reponse": {"v_ms": 10, "x_m": 400},
    "corrige": "v = (150 − (−50)) ÷ 20 = 200 ÷ 20 = 10 m/s. Équation horaire : x = 10t − 50. À t = 45 s : x = 450 − 50 = 400 m.",
    "indice": "v = Δx ÷ Δt, puis x = v × t + x₀."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Moussa, assis dans le TER, laisse tomber ses clés verticalement. Décris la trajectoire des clés vue par Moussa, puis vue par Awa, debout sur le quai, quand le train passe à vitesse constante. Pourquoi ces deux descriptions sont-elles toutes deux justes ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Pour Moussa, dans le référentiel du train, les clés tombent en ligne droite verticale à ses pieds. Pour Awa, dans le référentiel terrestre, les clés avancent avec le train pendant qu’elles tombent : leur trajectoire est une courbe (un arc de parabole) orientée vers l’avant. Les deux descriptions sont justes parce que la trajectoire dépend du référentiel : le mouvement est relatif.",
    "indice": "Pendant la chute, les clés avancent aussi vite que le train."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Généralités sur le mouvement : vitesse » (Seconde S).
- Rédaction originale, aucun passage recopié. Exemples sénégalais ajoutés (TER, car Ndiaga Ndiaye, pirogue). La distance Dakar–Diamniadio (36 km) et la durée du trajet sont des valeurs arrondies.

## Points à vérifier

```json
[
  "L’abscisse curviligne et les coordonnées polaires, évoquées par la source, sont-elles exigées en Seconde S ?",
  "La distance et la durée du TER Dakar–Diamniadio (36 km, 45 min arrêts compris) sont arrondies ; à ajuster si besoin.",
  "Le mouvement circulaire uniforme (vitesse angulaire ω) est-il traité dans ce chapitre ? Je l’ai seulement cité."
]
```
