# Voix active et voix passive (5ème, français)

Brouillon rédigé le 20/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 5ème, français, n° 10 « Voix active et voix passive » (`chapitre_id` 662)
- Statut prévu : `a_verifier`

## Titre

Voix active et voix passive

## Objectifs

- Distinguer la voix active et la voix passive
- Reconnaître le complément d’agent
- Transformer une phrase active en phrase passive, à tous les temps
- Connaître les cas où la transformation est impossible ou maladroite

## Introduction

« Le pêcheur répare le filet. » / « Le filet est réparé par le pêcheur. » Les deux phrases racontent le même fait. Mais dans la première, le sujet **fait** l’action ; dans la seconde, le sujet la **subit**. On dit que le verbe est à la **voix active** dans la première phrase et à la **voix passive** dans la seconde.

## Corps

## 1. Les deux voix

- **Voix active** : le sujet **fait** l’action. Il en est l’**agent**. *Les agents enregistrent les réservations.*
- **Voix passive** : le sujet **subit** l’action. Le verbe se conjugue avec l’auxiliaire **être** suivi du **participe passé**. *Les réservations sont enregistrées par les agents.*

Celui qui fait l’action, à la voix passive, est le **complément d’agent**. Il est introduit par **par** (parfois **de** : *Il est aimé **de** tous*).

## 2. Passer de l’actif au passif

Trois changements :

1. Le **COD** de la phrase active devient **sujet**.
2. Le **sujet** de la phrase active devient **complément d’agent**.
3. Le verbe devient **être + participe passé**. L’auxiliaire **être** se met **au temps du verbe actif**, et le participe passé **s’accorde avec le nouveau sujet**.

| Temps | Voix active | Voix passive |
| --- | --- | --- |
| Présent | Le maire inaugure le marché. | Le marché **est inauguré** par le maire. |
| Imparfait | Le maire inaugurait le marché. | Le marché **était inauguré** par le maire. |
| Futur | Le maire inaugurera le marché. | Le marché **sera inauguré** par le maire. |
| Passé composé | Le maire a inauguré le marché. | Le marché **a été inauguré** par le maire. |
| Passé simple | Le maire inaugura la route. | La route **fut inaugurée** par le maire. |

**Attention** : *Le marché est inauguré* (passif, présent) n’est pas un passé composé : c’est **être** qui porte le temps.

## 3. Les cas particuliers

- **Seul un verbe qui a un COD** peut être mis au passif. *Il dort* ou *Il va au marché* ne se transforment pas. Exceptions : *obéir*, *désobéir* et *pardonner*, qui ont un COI, acceptent le passif : *Les parents sont obéis par leurs enfants.*
- Quand le sujet actif est **on**, la phrase passive n’a **pas de complément d’agent** : *On a identifié le voleur. → Le voleur a été identifié.*
- On évite le passif quand le complément d’agent serait un pronom comme *moi* ou *lui* : « Des arbres ont été plantés par moi » est maladroit ; on garde *J’ai planté des arbres.*

## 4. Pourquoi choisir le passif ?

Le passif permet de **mettre en valeur** ce qui subit l’action, ou de **ne pas nommer** l’auteur (inconnu ou sans importance) : *La route a été goudronnée l’an dernier.* C’est fréquent dans les journaux et les comptes rendus.

## À retenir

```json
[
  {"notion": "Voix active", "essentiel": "Le sujet fait l’action : le pêcheur répare le filet"},
  {"notion": "Voix passive", "essentiel": "Le sujet subit l’action ; verbe être + participe passé : le filet est réparé"},
  {"notion": "Complément d’agent", "essentiel": "Celui qui fait l’action au passif, introduit par « par » ou « de »"},
  {"notion": "Transformation", "essentiel": "COD → sujet ; sujet → complément d’agent ; être au temps du verbe actif + participe passé accordé"},
  {"notion": "Cas particuliers", "essentiel": "Il faut un COD (sauf obéir, pardonner) ; avec « on », pas de complément d’agent"}
]
```

## Exercices

```json
[
  {
    "type": "qcm",
    "niveau": "je_connais",
    "enonce": "La phrase est-elle à la voix active ou passive ?",
    "donnees": {"questions": [
      {"q": "Le troupeau est conduit par le berger.", "choix": ["active", "passive"]},
      {"q": "Les élèves sont partis en excursion.", "choix": ["active", "passive"]},
      {"q": "Les invités seront accueillis par la famille.", "choix": ["active", "passive"]},
      {"q": "Le vent a renversé la clôture.", "choix": ["active", "passive"]}
    ]},
    "reponse": [1, 0, 1, 0],
    "corrige": "1. Passive : le troupeau subit l’action, complément d’agent « par le berger ». 2. Active : « sont partis » est le passé composé de partir ; les élèves font l’action. 3. Passive. 4. Active : le vent fait l’action.",
    "indice": "Le sujet fait-il l’action ou la subit-il ? Attention, être + participe n’est pas toujours un passif."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne transformation passive.",
    "donnees": {"questions": [
      {"q": "Le jury récompense les meilleurs élèves.", "choix": ["Les meilleurs élèves sont récompensés par le jury.", "Les meilleurs élèves ont récompensé le jury.", "Les meilleurs élèves étaient récompensés par le jury."]},
      {"q": "La tempête a détruit les cases.", "choix": ["Les cases sont détruites par la tempête.", "Les cases ont été détruites par la tempête.", "Les cases furent détruites par la tempête."]},
      {"q": "On fermera le marché à 18 heures.", "choix": ["Le marché sera fermé à 18 heures.", "Le marché sera fermé par on à 18 heures.", "Le marché est fermé à 18 heures."]}
    ]},
    "reponse": [0, 1, 0],
    "corrige": "1. Présent → « sont récompensés ». 2. Passé composé → « ont été détruites », accordé avec « les cases ». 3. Futur → « sera fermé », sans complément d’agent car le sujet actif est « on ».",
    "indice": "Mets l’auxiliaire être au même temps que le verbe actif."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Classe ces phrases selon qu’elles peuvent être mises au passif ou non : « Le chat attrape la souris. », « Le bébé dort. », « Mon frère va au marché. », « L’enfant obéit à ses parents. », « Le menuisier fabrique une table. »",
    "donnees": {"categories": {"possible": "Passif possible", "impossible": "Passif impossible"}},
    "reponse": {"possible": ["Le chat attrape la souris.", "L’enfant obéit à ses parents.", "Le menuisier fabrique une table."], "impossible": ["Le bébé dort.", "Mon frère va au marché."]},
    "corrige": "Possible : attraper et fabriquer ont un COD ; obéir accepte le passif (les parents sont obéis par l’enfant). Impossible : dormir et aller n’ont pas de COD.",
    "indice": "Cherche le COD ; souviens-toi de l’exception « obéir »."
  },
  {
    "type": "vrai_faux",
    "niveau": "j_applique",
    "enonce": "Vrai ou faux ?",
    "donnees": {"affirmations": [
      "Au passif, le complément d’agent est toujours exprimé.",
      "« Le marché est inauguré » est au présent de la voix passive.",
      "Au passif, le participe passé s’accorde avec le sujet.",
      "Dans « Il est aimé de tous », « de tous » est complément d’agent."
    ]},
    "reponse": [false, true, true, true],
    "corrige": "1. Faux : il peut manquer, par exemple quand le sujet actif est « on ». 2. Vrai : l’auxiliaire « est » est au présent. 3. Vrai. 4. Vrai : le complément d’agent peut être introduit par « de ».",
    "indice": "C’est le temps de l’auxiliaire « être » qui donne le temps du verbe passif."
  },
  {
    "type": "question_cours",
    "niveau": "je_reflechis",
    "enonce": "Mets ces phrases à la voix passive, puis dis pour chacune ce que tu as changé : 1. « Les pompiers éteignirent l’incendie. » 2. « On a volé ma bicyclette. »",
    "donnees": null,
    "reponse": null,
    "corrige": "1. « L’incendie fut éteint par les pompiers. » Le COD « l’incendie » devient sujet ; le sujet « les pompiers » devient complément d’agent introduit par « par » ; le verbe est au passé simple, donc l’auxiliaire être aussi (fut) + participe passé « éteint », accordé avec « incendie » (masculin singulier). 2. « Ma bicyclette a été volée. » Le COD devient sujet ; le verbe actif est au passé composé, donc être aussi (a été) + « volée », accordé au féminin ; il n’y a pas de complément d’agent, car le sujet actif était « on ».",
    "indice": "Commence par trouver le COD et le temps du verbe actif."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 5e Sénégal, « Voix active et voix passive ».
- Rédaction originale, aucun passage recopié. L’exemple de transformation de Nomad est une image illisible ; le tableau par temps est ajouté. L’exemple de Nomad « Les aînés ont été pardonnés par les enfants » est remplacé par un exemple avec « obéir ».

## Points à vérifier

```json
[
  "Le passif du passé simple et le complément d’agent introduit par « de » sont-ils vus en 5ème ?",
  "Le cahier parle-t-il de « voix » ou de « forme » active et passive ?"
]
```
