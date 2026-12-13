# Le circuit électrique (Seconde L, sciences physiques)

Brouillon rédigé le 13/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde L, sciences physiques, n° 4 « Le circuit électrique » (`chapitre_id` 184)
- Statut prévu : `a_verifier`

## Titre

Le circuit électrique et le courant

## Objectifs

- Reconnaître les éléments d’un circuit et leurs symboles
- Distinguer un circuit en série d’un circuit en dérivation
- Connaître les effets, le sens conventionnel et la nature du courant électrique
- Connaître les dangers du courant et les règles de sécurité

## Introduction

Une lampe torche, un ventilateur, la sonnerie du lycée : tous fonctionnent grâce à un **courant électrique** qui circule dans un **circuit**. Pour comprendre un appareil, ou le réparer sans danger, il faut savoir comment un circuit est construit et ce que fait le courant qui le traverse.

## Corps

## 1. Les éléments d’un circuit

Un **circuit électrique** est une boucle formée d’au moins :

- un **générateur**, qui fournit le courant (pile, batterie, panneau solaire, prise du secteur) ;
- un ou plusieurs **récepteurs**, qui utilisent le courant (lampe, moteur, résistor, sonnerie) ;
- des **fils de connexion** ; souvent un **interrupteur**.

Chaque élément qui a deux bornes est un **dipôle**. Le courant ne circule que si le circuit est **fermé** (boucle complète). Si le circuit est **ouvert** (interrupteur ouvert, fil coupé, lampe grillée), aucun courant ne passe.

Dans un **schéma**, chaque dipôle est remplacé par son **symbole normalisé** : pile (un grand trait pour la borne +, un petit trait épais pour la borne −), lampe (cercle barré d’une croix), interrupteur, moteur (cercle avec M), résistor (rectangle), diode (triangle et trait).

## 2. Conducteurs et isolants

- Un **conducteur** laisse passer le courant : les **métaux** (cuivre, fer, aluminium), le graphite, l’eau salée, le corps humain.
- Un **isolant** ne le laisse pas passer : plastique, verre, bois sec, caoutchouc, air sec.

Les fils électriques ont une âme en cuivre (conducteur) entourée d’une gaine en plastique (isolant).

## 3. Série et dérivation

- **Circuit en série** : les dipôles sont placés les uns à la suite des autres, sur **une seule boucle**. Si une lampe grille, les autres s’éteignent.
- **Circuit en dérivation** : le circuit comprend plusieurs boucles. Les points où se rejoignent au moins trois fils sont des **nœuds** ; une portion de circuit entre deux nœuds est une **branche**. La branche qui contient le générateur est la **branche principale**, les autres sont des **branches dérivées**. Si une lampe grille, les autres continuent de briller : c’est le montage des installations de la maison.

*[Schéma : circuit en dérivation, une pile et un interrupteur dans la branche principale, deux lampes L₁ et L₂ dans deux branches dérivées reliées aux nœuds A et B ; le sens conventionnel du courant indiqué par des flèches]*

## 4. Effets, sens et nature du courant

**Effets du courant :**
- effet **thermique** : il chauffe (fer à repasser, bouilloire, filament de la lampe) ;
- effet **lumineux** : il produit de la lumière (lampe, DEL) ;
- effet **chimique** : il décompose certaines solutions (électrolyse, charge d’une batterie) ;
- effet **magnétique** : il fait dévier une boussole et fait tourner les moteurs.

**Sens conventionnel :** à l’extérieur du générateur, le courant va de la **borne +** vers la **borne −**.

**Nature du courant :**
- dans les **métaux**, le courant est un déplacement d’**électrons**, qui vont en sens **inverse** du sens conventionnel (de la borne − vers la borne +) ;
- dans les **solutions** (électrolytes), c’est un déplacement d’**ions** dans les deux sens.

## 5. Les dangers du courant

- **Électrisation** : le courant traverse le corps, ce qui provoque des brûlures et des chocs. **Électrocution** : électrisation mortelle.
- Le corps humain est conducteur, surtout mouillé. La tension du secteur (220 V au Sénégal) est dangereuse ; on considère qu’au-dessus d’environ **24 V** en milieu humide le contact peut être dangereux.
- **Court-circuit** : on relie directement les deux bornes d’un générateur par un fil. Le courant devient très intense, les fils chauffent : risque d’incendie. Les **fusibles** et **disjoncteurs** coupent alors le courant.

**Règles de sécurité :** ne jamais toucher un fil dénudé ; ne pas manipuler d’appareil électrique les mains mouillées ; couper le courant avant toute réparation ; ne pas surcharger une multiprise.

## À retenir

```json
[
  {"notion": "Circuit", "essentiel": "Générateur + récepteurs + fils ; le courant ne passe que si la boucle est fermée"},
  {"notion": "Série et dérivation", "essentiel": "Série : une seule boucle ; dérivation : plusieurs branches reliées par des nœuds"},
  {"notion": "Effets du courant", "essentiel": "Thermique, lumineux, chimique, magnétique"},
  {"notion": "Sens et nature", "essentiel": "Sens conventionnel de + vers − hors du générateur ; électrons en sens inverse dans les métaux, ions dans les solutions"},
  {"notion": "Sécurité", "essentiel": "Le corps est conducteur ; danger d’électrisation, d’électrocution et de court-circuit"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces matériaux : cuivre, plastique, eau salée, verre, aluminium, bois sec, graphite, caoutchouc.",
    "donnees": {"categories": {"conducteur": "Conducteur", "isolant": "Isolant"}},
    "reponse": {"conducteur": ["cuivre", "eau salée", "aluminium", "graphite"], "isolant": ["plastique", "verre", "bois sec", "caoutchouc"]},
    "corrige": "Conducteurs : cuivre, aluminium (métaux), eau salée (solution), graphite. Isolants : plastique, verre, bois sec, caoutchouc.",
    "indice": "Les métaux et les solutions salées conduisent le courant."
  },
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque appareil à l’effet du courant qu’il utilise surtout.",
    "donnees": {"gauche": ["fer à repasser", "ventilateur", "électrolyse de l’eau", "DEL"], "droite": ["effet chimique", "effet lumineux", "effet magnétique", "effet thermique"]},
    "reponse": {"fer à repasser": "effet thermique", "ventilateur": "effet magnétique", "électrolyse de l’eau": "effet chimique", "DEL": "effet lumineux"},
    "corrige": "Le fer à repasser chauffe (thermique) ; le moteur du ventilateur tourne grâce à l’effet magnétique ; l’électrolyse décompose l’eau (chimique) ; la DEL éclaire (lumineux).",
    "indice": "Que produit chaque appareil : chaleur, lumière, mouvement ou transformation chimique ?"
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans un circuit en série, si une lampe grille, les autres restent allumées.",
      "Les lampes d’une maison sont montées en dérivation.",
      "Hors du générateur, le courant conventionnel va de la borne − vers la borne +.",
      "Dans un fil de cuivre, les électrons se déplacent en sens inverse du sens conventionnel."
    ]},
    "reponse": [false, true, false, true],
    "corrige": "1. Faux : le circuit est ouvert, toutes s’éteignent. 2. Vrai : chaque lampe peut fonctionner seule. 3. Faux : il va de + vers −. 4. Vrai.",
    "indice": "Série : une seule boucle ; dérivation : plusieurs branches."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Dans un circuit en dérivation, une pile alimente deux lampes placées dans deux branches. Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "Combien ce circuit a-t-il de nœuds ?", "choix": ["un", "deux", "trois"]},
      {"q": "On dévisse la lampe L₁. La lampe L₂ :", "choix": ["s’éteint", "reste allumée"]},
      {"q": "On relie les deux bornes de la pile par un simple fil. C’est :", "choix": ["un court-circuit", "un circuit en série", "un circuit ouvert"]}
    ]},
    "reponse": [1, 1, 0],
    "corrige": "1. Deux nœuds, où se séparent et se rejoignent les branches. 2. L₂ reste allumée : sa branche est toujours fermée. 3. C’est un court-circuit, dangereux pour la pile et les fils.",
    "indice": "Un nœud relie au moins trois fils."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Pendant l’hivernage, un voisin veut réparer une prise électrique pieds nus sur un sol mouillé, sans couper le courant. Explique les dangers et ce qu’il doit faire.",
    "donnees": null,
    "reponse": null,
    "corrige": "Le corps humain est conducteur, encore plus quand il est mouillé. En touchant un fil sous 220 V, le voisin ferait passer le courant à travers son corps jusqu’au sol : électrisation, brûlures, arrêt du cœur possible (électrocution). Il doit d’abord couper le courant au disjoncteur, travailler au sec avec des chaussures isolantes, utiliser des outils à manche isolant, et faire appel à un électricien en cas de doute.",
    "indice": "Le corps humain est-il conducteur ? Que faut-il faire avant toute réparation ?"
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Le circuit électrique » (Seconde L).
- Rédaction originale, aucun passage recopié.

## Points à vérifier

```json
[
  "Quelle tension de sécurité le cours retient-il : 24 V (choix retenu, comme la source) ou 50 V en milieu sec ?",
  "Les symboles normalisés sont décrits en mots ; faut-il ajouter un schéma de tous les symboles (déjà fait en 4ème) ?",
  "Un schéma à dessiner : un circuit en dérivation avec ses nœuds et ses branches."
]
```
