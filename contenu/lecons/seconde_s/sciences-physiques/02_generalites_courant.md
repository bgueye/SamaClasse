# Généralités sur le courant électrique (Seconde S, sciences physiques)

Brouillon rédigé le 14/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : Seconde S, sciences physiques, n° 2 « Généralités sur le courant électrique » (`chapitre_id` 506)
- Statut prévu : `a_verifier`

## Titre

Le circuit électrique, les effets et la nature du courant

## Objectifs

- Identifier générateurs, récepteurs et dipôles d’un circuit et le schématiser
- Distinguer circuit série et circuit en dérivation (nœuds, branches)
- Connaître les effets du courant et savoir lesquels dépendent de son sens
- Connaître le sens conventionnel du courant et la nature des porteurs de charges

## Introduction

Une lampe torche, le phare d’une moto Jakarta, une installation solaire dans un village du Ferlo : tous ces montages reposent sur un **circuit électrique**. Dans cette leçon, tu revois comment on construit et schématise un circuit, et tu découvres ce qui circule vraiment dans les fils et dans les solutions.

## Corps

## 1. Le circuit électrique

Un circuit comprend au moins un **générateur** (pile, batterie, dynamo, panneau solaire), qui fournit l’énergie électrique, et des **récepteurs** (lampe, moteur, résistor, électrolyseur), qui la reçoivent. Ils sont reliés par des **fils conducteurs**, souvent avec un **interrupteur**.

Chaque élément possède deux bornes : c’est un **dipôle**. On représente un circuit par un **schéma normalisé**, avec un symbole pour chaque dipôle.

Le courant ne circule que si le circuit est **fermé** et formé de **conducteurs** : une boucle conductrice ininterrompue relie les deux bornes du générateur.

## 2. Circuit série et circuit en dérivation

- **Circuit série :** les dipôles sont placés les uns à la suite des autres, en **une seule boucle**. Si un dipôle est retiré ou grillé, le courant s’arrête partout.
- **Circuit en dérivation (en parallèle) :** il comporte **plusieurs boucles**. Un **nœud** est un point où aboutissent au moins trois fils ; une **branche** est une portion de circuit entre deux nœuds. La branche qui contient le générateur est la **branche principale** ; les autres sont les **branches dérivées**. Si une lampe d’une branche dérivée grille, les autres continuent de fonctionner.

C’est pourquoi les prises et les lampes d’une maison sont montées en dérivation.

**Circuit d’une bicyclette :** la dynamo n’est reliée aux lampes que par un seul fil chacune. Le circuit se referme par le **cadre métallique**, qui est conducteur : on dit qu’il se ferme par la **masse**.

## 3. Les effets du courant

- **Effet thermique (calorifique) :** un conducteur traversé par un courant s’échauffe : filament d’une lampe, fer à repasser, chauffe-eau.
- **Effet chimique :** un courant qui traverse certaines solutions provoque des réactions aux électrodes (dégagements gazeux, dépôts) : c’est l’**électrolyse**.
- **Effet magnétique :** un fil parcouru par un courant fait dévier une aiguille aimantée placée à proximité, comme le ferait un aimant.
- **Effet lumineux :** une diode électroluminescente (DEL) émet de la lumière.

Si l’on **inverse les bornes** du générateur, l’aiguille aimantée dévie dans l’autre sens et les produits de l’électrolyse s’échangent entre les électrodes : les effets magnétique et chimique dépendent du **sens** du courant. L’effet thermique, lui, n’en dépend pas.

## 4. Le sens conventionnel du courant

Par convention, à l’**extérieur du générateur**, le courant circule de la **borne positive (+)** vers la **borne négative (−)**. On l’indique par une flèche sur le fil.

## 5. Nature du courant électrique

**Dans les métaux,** le courant est un déplacement d’**électrons libres**. Les électrons, négatifs, se déplacent **en sens inverse** du sens conventionnel : ils sortent par la borne − du générateur et y reviennent par la borne +.

**Dans les solutions ioniques (électrolytes),** le courant est un double déplacement d’**ions** :
- les **cations** (ions positifs) se déplacent dans le sens conventionnel, vers l’électrode reliée à la borne −, la **cathode** ;
- les **anions** (ions négatifs) se déplacent en sens inverse, vers l’**anode**, reliée à la borne +.

*Expérience classique :* une goutte d’une solution contenant des ions cuivre(II) Cu²⁺ (bleus) et des ions dichromate Cr₂O₇²⁻ (orangés) est déposée au milieu d’un papier humide relié à un générateur. La tache bleue migre vers la cathode et la tache orangée vers l’anode.

Le sens conventionnel est donc celui du déplacement des **porteurs de charge positive**.

## À retenir

```json
[
  {"notion": "Circuit", "essentiel": "Générateur, récepteurs et fils formant une boucle fermée de conducteurs"},
  {"notion": "Série et dérivation", "essentiel": "Série : une seule boucle ; dérivation : plusieurs boucles, avec nœuds, branche principale et branches dérivées"},
  {"notion": "Effets", "essentiel": "Thermique, chimique, magnétique, lumineux ; les effets chimique et magnétique dépendent du sens du courant"},
  {"notion": "Sens conventionnel", "essentiel": "À l’extérieur du générateur, de la borne + vers la borne −"},
  {"notion": "Porteurs de charges", "essentiel": "Métaux : électrons, en sens inverse du sens conventionnel ; solutions : cations vers la cathode, anions vers l’anode"}
]
```

## Exercices

```json
[
  {
    "type": "relier",
    "niveau": "je_connais",
    "enonce": "Relie chaque situation à l’effet du courant qu’elle illustre.",
    "donnees": {"gauche": ["Le fer à repasser chauffe", "Une aiguille aimantée dévie près d’un fil", "Des bulles se forment aux électrodes d’un électrolyseur", "Une DEL s’allume"], "droite": ["effet magnétique", "effet chimique", "effet lumineux", "effet thermique"]},
    "reponse": {"Le fer à repasser chauffe": "effet thermique", "Une aiguille aimantée dévie près d’un fil": "effet magnétique", "Des bulles se forment aux électrodes d’un électrolyseur": "effet chimique", "Une DEL s’allume": "effet lumineux"},
    "corrige": "Échauffement : effet thermique. Déviation de l’aiguille : effet magnétique. Réactions aux électrodes : effet chimique. Émission de lumière par la DEL : effet lumineux.",
    "indice": "Pense à ce que l’on observe : chaleur, aimant, réaction, lumière."
  },
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "Choisis la bonne réponse.",
    "donnees": {"questions": [
      {"q": "À l’extérieur du générateur, le sens conventionnel du courant va :", "choix": ["de la borne − vers la borne +", "de la borne + vers la borne −"]},
      {"q": "Dans un fil de cuivre, les porteurs de charges sont :", "choix": ["des électrons", "des ions positifs", "des protons"]},
      {"q": "Dans un électrolyte, les anions se dirigent vers :", "choix": ["la cathode", "l’anode"]}
    ]},
    "reponse": [1, 0, 1],
    "corrige": "1. De + vers −, par convention. 2. Dans les métaux, ce sont les électrons libres. 3. Les anions, négatifs, vont vers l’anode, reliée à la borne +.",
    "indice": "Les charges négatives sont attirées par la borne +."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Dans un circuit série, si une lampe grille, les autres restent allumées.",
      "Les électrons se déplacent dans le sens conventionnel du courant.",
      "Si l’on inverse les bornes de la pile, l’effet thermique change de sens.",
      "Un nœud relie au moins trois fils."
    ]},
    "reponse": [false, false, false, true],
    "corrige": "1. Faux : en série, la boucle unique est coupée, tout s’éteint. 2. Faux : ils vont en sens inverse. 3. Faux : l’effet thermique ne dépend pas du sens du courant. 4. Vrai : c’est la définition d’un nœud.",
    "indice": "Seuls les effets chimique et magnétique dépendent du sens."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces dipôles : pile, lampe, panneau solaire, moteur, dynamo, électrolyseur.",
    "donnees": {"categories": ["Générateur", "Récepteur"]},
    "reponse": {"Générateur": ["pile", "panneau solaire", "dynamo"], "Récepteur": ["lampe", "moteur", "électrolyseur"]},
    "corrige": "La pile, le panneau solaire et la dynamo fournissent l’énergie électrique : ce sont des générateurs. La lampe, le moteur et l’électrolyseur la reçoivent : ce sont des récepteurs.",
    "indice": "Un générateur fournit l’énergie électrique."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Sur une bicyclette, la dynamo n’est reliée au phare que par un seul fil, et pourtant le phare s’allume. Explique. Que se passe-t-il si une peinture épaisse isole le phare du cadre ?",
    "donnees": null,
    "reponse": null,
    "corrige": "Le circuit se ferme par le cadre métallique, qui est conducteur : l’une des bornes de la dynamo et l’une des bornes du phare sont reliées au cadre (la masse). Le fil et le cadre forment la boucle fermée. Si une peinture isolante coupe le contact entre le phare et le cadre, le circuit est ouvert et le phare ne s’allume plus.",
    "indice": "Le cadre est en métal."
  }
]
```

## Sources et fidélité

- Programme : Sunudaara, cours « Généralités sur le courant électrique » (Seconde S).
- Erreur de la source non reprise : son tableau d’expérience donne la lampe éteinte avec le fil de fer, puis conclut que le fer laisse passer le courant ; je ne reprends pas ce tableau.
- Rédaction originale, aucun passage recopié. L’effet lumineux (DEL) est ajouté.

## Points à vérifier

```json
[
  "L’expérience de migration des ions (Cu²⁺ et Cr₂O₇²⁻) est-elle faite en classe ou seulement décrite ?",
  "Le tube de Crookes (déviation du faisceau d’électrons), cité par la source, est-il au programme ? Je ne l’ai pas repris."
]
```
