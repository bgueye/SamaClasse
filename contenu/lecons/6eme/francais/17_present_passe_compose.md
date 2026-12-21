# Le présent et le passé composé de l’indicatif (6ème, français)

Brouillon rédigé le 21/12/2026 **à partir des sources, sans cahier** (D45). Rien en base.

- Chapitre : 6ème, français, n° 17 « Le présent et le passé composé de l’indicatif » (`chapitre_id` 896)
- Statut prévu : `a_verifier`

## Titre

Le présent et le passé composé de l’indicatif

## Objectifs

- Reconnaître le groupe d’un verbe
- Conjuguer au présent les verbes des trois groupes et les auxiliaires
- Former le passé composé avec avoir ou être
- Choisir le bon auxiliaire et accorder le participe passé avec être

## Introduction

« Aujourd’hui, je **cours** au stade. » « Hier, j’**ai couru** au stade. » Le **présent** dit ce qui se passe maintenant ; le **passé composé** dit ce qui s’est passé et qui est terminé. Le présent est un temps **simple** (un seul mot) ; le passé composé est un temps **composé** (deux mots : un auxiliaire et un participe passé).

## Corps

## 1. Les trois groupes de verbes

| Groupe | Infinitif | Exemples |
| --- | --- | --- |
| 1er groupe | en **-er** (sauf aller) | chanter, changer, manger |
| 2e groupe | en **-ir**, avec **-issons** à « nous » | finir (nous finissons), grossir, grandir |
| 3e groupe | tous les autres | courir, partir, prendre, voir, aller, faire |

## 2. Le présent de l’indicatif

| | changer (1er) | grossir (2e) | courir (3e) |
| --- | --- | --- | --- |
| je | change | grossis | cours |
| tu | changes | grossis | cours |
| il, elle, on | change | grossit | court |
| nous | changeons | grossissons | courons |
| vous | changez | grossissez | courez |
| ils, elles | changent | grossissent | courent |

**Terminaisons** :
- 1er groupe : **-e, -es, -e, -ons, -ez, -ent** ;
- 2e groupe : **-is, -is, -it, -issons, -issez, -issent** ;
- 3e groupe (le plus souvent) : **-s, -s, -t (ou -d), -ons, -ez, -ent**.

Quelques verbes du 3e groupe se conjuguent comme ceux du 1er : *ouvrir, offrir, couvrir, cueillir, souffrir* → j’ouvre, tu ouvres, il ouvre.

**Les auxiliaires** (à savoir par cœur) :

| | être | avoir |
| --- | --- | --- |
| je, j’ | suis | ai |
| tu | es | as |
| il, elle, on | est | a |
| nous | sommes | avons |
| vous | êtes | avez |
| ils, elles | sont | ont |

## 3. Le passé composé

**Formation** : auxiliaire **avoir** ou **être** au **présent** + **participe passé** du verbe.

| | chanter (avec avoir) | partir (avec être) |
| --- | --- | --- |
| je, j’ | ai chanté | suis parti(e) |
| tu | as chanté | es parti(e) |
| il, elle | a chanté | est parti / partie |
| nous | avons chanté | sommes partis / parties |
| vous | avez chanté | êtes partis / parties |
| ils, elles | ont chanté | sont partis / parties |

- La plupart des verbes se conjuguent avec **avoir**.
- Quelques verbes de mouvement ou de changement d’état se conjuguent avec **être** : aller, venir, partir, arriver, entrer, sortir, monter, descendre, tomber, rester, naître, mourir, et les verbes pronominaux (se laver).
- Les auxiliaires eux-mêmes se conjuguent avec **avoir** : j’**ai été**, j’**ai eu**.

**Accord** : avec **être**, le participe passé s’accorde avec le **sujet** : *Awa est partie. Les garçons sont arrivés.* Avec **avoir**, il ne s’accorde pas avec le sujet : *Awa a chanté.*

## À retenir

```json
[
  {"notion": "Trois groupes", "essentiel": "1er : -er ; 2e : -ir avec -issons ; 3e : tous les autres"},
  {"notion": "Présent", "essentiel": "-e, -es, -e, -ons, -ez, -ent (1er) ; -is, -is, -it, -issons (2e) ; -s, -s, -t (3e)"},
  {"notion": "Auxiliaires", "essentiel": "Être : suis, es, est, sommes, êtes, sont ; avoir : ai, as, a, avons, avez, ont"},
  {"notion": "Passé composé", "essentiel": "Avoir ou être au présent + participe passé : j’ai chanté, je suis parti"},
  {"notion": "Accord avec être", "essentiel": "Le participe s’accorde avec le sujet : elles sont arrivées"}
]
```

## Exercices

```json
[
  {
    "type": "tableau",
    "niveau": "je_connais",
    "enonce": "Classe ces verbes selon leur groupe : jouer, finir, prendre, grandir, danser, voir.",
    "donnees": {"categories": {"g1": "1er groupe", "g2": "2e groupe", "g3": "3e groupe"}},
    "reponse": {"g1": ["jouer", "danser"], "g2": ["finir", "grandir"], "g3": ["prendre", "voir"]},
    "corrige": "1er groupe (-er) : jouer, danser. 2e groupe (-ir, nous finissons, nous grandissons) : finir, grandir. 3e groupe : prendre, voir.",
    "indice": "Pour un verbe en -ir, essaie « nous …issons »."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis la bonne forme du présent.",
    "donnees": {"questions": [
      {"q": "Le soleil (briller) fort.", "choix": ["brille", "brilles", "brillent"]},
      {"q": "Nous (réussir) nos exercices.", "choix": ["réussons", "réussissons", "réussirons"]},
      {"q": "Tu (courir) vite.", "choix": ["court", "coures", "cours"]},
      {"q": "Mes parents (être) au marché.", "choix": ["sont", "ont", "est"]}
    ]},
    "reponse": [0, 1, 2, 0],
    "corrige": "1. brille : 1er groupe, 3e personne du singulier (-e). 2. réussissons : 2e groupe (-issons). 3. cours : 3e groupe, 2e personne (-s). 4. sont : être, 3e personne du pluriel.",
    "indice": "Trouve d’abord le groupe du verbe, puis la personne."
  },
  {
    "type": "tableau",
    "niveau": "j_applique",
    "enonce": "Mets ces phrases au passé composé, dans l’ordre : Je mange du riz. — Elle arrive à l’heure. — Nous finissons le travail. — Les enfants sortent dans la cour.",
    "donnees": null,
    "reponse": ["J’ai mangé du riz.", "Elle est arrivée à l’heure.", "Nous avons fini le travail.", "Les enfants sont sortis dans la cour."],
    "corrige": "J’ai mangé (avoir) ; elle est arrivée (être, accord au féminin) ; nous avons fini (avoir) ; les enfants sont sortis (être, accord au masculin pluriel).",
    "indice": "Arriver et sortir se conjuguent avec être."
  },
  {
    "type": "qcm",
    "niveau": "j_applique",
    "enonce": "Choisis l’auxiliaire qui convient.",
    "donnees": {"questions": [
      {"q": "Ma tante ... venue nous voir.", "choix": ["a", "est"]},
      {"q": "Les élèves ... lu le texte.", "choix": ["ont", "sont"]},
      {"q": "Je ... tombé dans l’escalier.", "choix": ["ai", "suis"]},
      {"q": "Il ... été malade.", "choix": ["a", "est"]}
    ]},
    "reponse": [1, 0, 1, 0],
    "corrige": "1. est : venir se conjugue avec être. 2. ont : lire se conjugue avec avoir. 3. suis : tomber se conjugue avec être. 4. a : le verbe être se conjugue avec avoir (il a été).",
    "indice": "Les verbes de mouvement comme venir et tomber prennent être."
  },
  {
    "type": "redaction",
    "niveau": "je_reflechis",
    "enonce": "Raconte en cinq phrases au passé composé ce que tu as fait dimanche dernier. Emploie au moins deux verbes avec l’auxiliaire être et accorde bien les participes passés.",
    "donnees": null,
    "reponse": null,
    "corrige": "Exemple : « Dimanche dernier, je me suis levé tôt. J’ai aidé ma mère à préparer le petit déjeuner. Ensuite, mes cousines sont arrivées de Thiès. Nous sommes allés à la plage. Le soir, nous avons regardé un match de lutte. » Vérifie : auxiliaire au présent + participe passé, accord avec le sujet quand l’auxiliaire est être.",
    "indice": "Aller, arriver, partir, rentrer prennent être."
  }
]
```

## Sources et fidélité

- Programme : Nomad Education 6e Sénégal, « Le présent et le passé composé de l’indicatif ».
- Rédaction originale ; le tableau du présent (changer, grossir, courir), les terminaisons, les verbes du 3e groupe conjugués comme le 1er et la formation du passé composé suivent la source.
- Les tableaux des auxiliaires et du passé composé de la source sont des images illisibles : ils sont rédigés sans source, ainsi que la liste des verbes conjugués avec être et la règle d’accord.

## Points à vérifier

```json
[
  "Le cahier donne-t-il une liste des verbes conjugués avec être en 6ème ?",
  "L’accord du participe passé avec être est-il vu dans ce chapitre ?"
]
```
