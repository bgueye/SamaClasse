# Programme de Terminale (L1, L2, S1, S2) : brouillon (phase 6, D40, D42)

Brouillon préparé le 06/12/2026, **validé par Bocar le 06/12/2026** :
nouvelle matière « Philosophie » (couleur vert forêt #2E7D4F), philosophie
en quatre domaines, anglais laissé pour plus tard.

## Ce qui sera ajouté

- Quatre classes, cycle `secondaire`, `ordre` 13 : `tle-L1` « Terminale
  L1 », `tle-L2` « Terminale L2 », `tle-S1` « Terminale S1 », `tle-S2`
  « Terminale S2 ».
- Un programme par matière et par groupe de séries (entre crochets) ; un
  programme suivi par plusieurs séries est partagé (D42).
- **Nouvelle matière : « Philosophie »** (`philosophie`), avec une couleur
  de protège-cahier à ajouter dans l'application
  (`lib/core/theme/matieres.dart`, sinon gris par défaut).
- Nouvelles sources (programmes de l'Office du Bac, fiabilité « Officiel ») :
  - Nouvelle source [Maths OB] : « Office du Bac – programme Mathématiques » (https://officedubac.sn/wp-content/uploads/2026/01/Programme_Maths-LS.pdf), fiabilité « Officiel »
  - Nouvelle source [PC OB] : « Office du Bac – programme Sciences physiques » (https://officedubac.sn/wp-content/uploads/2026/01/Programme_Sciences-Physiques_Tle_LS.pdf), fiabilité « Officiel »
  - Nouvelle source [Philosophie OB] : « Office du Bac – programme Philosophie » (https://officedubac.sn/wp-content/uploads/2026/01/Programme_Philosophie_Tle.pdf), fiabilité « Officiel »
  - Nouvelle source [Français OB] : « Office du Bac – programme Français » (https://officedubac.sn/wp-content/uploads/2026/01/Programme_Francais_Tle_LS.pdf), fiabilité « Officiel »

## Sources

Tout vient des **programmes officiels** publiés par l'Office du Bac (et du
programme SVT 2016, déjà en base) : statut `officiel` partout.

| Matière | Programmes officiels | Séries |
| --- | --- | --- |
| Histoire, géographie | « Classe de Terminale », un seul programme | toutes |
| Français | « Niveau 3 : classe de Terminale, séries L1, L'1, L2, S1, S2 » | toutes |
| Philosophie | programme « Toutes séries L » et programme des séries S (mêmes quatre domaines, horaires différents) | L / S |
| Mathématiques | « Terminale L » (2006), « Terminales S1 et S3 », « Terminales S2 et S4 » | L / S1 / S2 |
| Sciences physiques | « Terminale L2 », « Terminales S1 et S2 » | L2 / S1 et S2 |
| SVT | Terminale L2, S1, S2 (programme 2016) | L2 / S1 / S2 |

**Non repris** : **anglais** (le PDF officiel est une image scannée, sans
texte lisible ; repris plus tard, décision de Bocar) ; espagnol, éducation civique.

Les titres reprennent ceux des programmes, raccourcis quand ils portent une
liste de sous-points ; les sous-leçons d'un même numéro sont réunies.

---

## Histoire : 19 chapitres, `officiel` (Histoire OB) [L1, L2, S1, S2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Le monde au lendemain de la Seconde Guerre mondiale (1945-1990) | Les conséquences de la guerre et les règlements du conflit |
| 2 | Le monde au lendemain de la Seconde Guerre mondiale (1945-1990) | Les relations Est-Ouest : les blocs, les crises, du rapprochement à la chute du mur de Berlin |
| 3 | Le monde au lendemain de la Seconde Guerre mondiale (1945-1990) | La Chine de 1945 aux années 1990 |
| 4 | Décolonisation et affirmation du tiers-monde | Causes générales de la décolonisation |
| 5 | Décolonisation et affirmation du tiers-monde | Les formes de la décolonisation |
| 6 | Décolonisation et affirmation du tiers-monde | La décolonisation en Asie : Inde et Indochine |
| 7 | Décolonisation et affirmation du tiers-monde | La décolonisation au Proche-Orient : la question palestinienne et les relations israélo-arabes |
| 8 | Décolonisation et affirmation du tiers-monde | La décolonisation au Maghreb : l'Algérie |
| 9 | Décolonisation et affirmation du tiers-monde | La décolonisation en Afrique noire : Gold Coast, Sénégal, Guinée-Bissau et Angola |
| 10 | Étude des civilisations | Introduction à l'étude des civilisations : le concept de civilisation |
| 11 | Les civilisations négro-africaines | Cadre géographique et étude historique |
| 12 | Les civilisations négro-africaines | Organisation sociale, politique et économique |
| 13 | Les civilisations négro-africaines | Les religions traditionnelles |
| 14 | Les civilisations négro-africaines | L'évolution du monde négro-africain : influence de l'islam, du christianisme et de la décolonisation |
| 15 | La civilisation musulmane | La naissance de l'islam : l'Arabie préislamique, Mohamed |
| 16 | La civilisation musulmane | Le Coran et les fondements de l'islam |
| 17 | La civilisation musulmane | La constitution du monde musulman : expansion et organisation |
| 18 | La civilisation musulmane | La culture musulmane : pensée religieuse, vie intellectuelle et artistique |
| 19 | La civilisation musulmane | Unité et diversité du monde musulman : tendances historiques et actuelles |

## Géographie : 18 chapitres, `officiel` (Géographie OB) [L1, L2, S1, S2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Introduction | Le système-monde : des espaces interdépendants |
| 2 | L'espace nord-américain | Atouts et handicaps de la nature |
| 3 | L'espace nord-américain | Populations, villes et sociétés |
| 4 | L'espace nord-américain | La construction de l'espace économique : États-Unis, Canada et Mexique |
| 5 | L'espace nord-américain | Le modèle économique américain : caractéristiques et problèmes |
| 6 | L'espace européen | Milieux naturels et populations |
| 7 | L'espace européen | La construction européenne : réalités et perspectives |
| 8 | L'espace européen | Étude économique de la France ou de l'Allemagne |
| 9 | L'Asie-Pacifique | Les facteurs d'émergence et leurs limites |
| 10 | L'Asie-Pacifique | Le modèle économique japonais : caractéristiques et problèmes |
| 11 | L'Asie-Pacifique | La Chine : les problèmes démographiques |
| 12 | L'Asie-Pacifique | La Chine : le modèle de développement économique et social |
| 13 | L'Amérique latine | Milieux naturels et populations |
| 14 | L'Amérique latine | Le Brésil : une puissance du tiers-monde |
| 15 | L'Afrique | Les problèmes et perspectives de développement du continent africain |
| 16 | L'Afrique | Le Sénégal : milieux naturels et populations |
| 17 | L'Afrique | Le Sénégal : la question de l'eau |
| 18 | L'Afrique | Le Sénégal : problèmes économiques et politiques de développement |

## Français : 4 chapitres, `officiel` (Français OB) [L1, L2, S1, S2]

Le programme officiel donne un mouvement (le surréalisme) et l'esthétique
des genres, avec une œuvre française et une œuvre africaine par genre.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Mouvements littéraires | Le surréalisme |
| 2 | Esthétique des genres | La poésie |
| 3 | Esthétique des genres | Le roman |
| 4 | Esthétique des genres | Le théâtre |

## Philosophie : 4 chapitres, `officiel` (Philosophie OB) [L1, L2]

Programme « Toutes séries L », organisé en quatre domaines (70, 70, 30 et
25 heures).

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Domaines du programme | La réflexion philosophique |
| 2 | Domaines du programme | La vie sociale |
| 3 | Domaines du programme | L'épistémologie |
| 4 | Domaines du programme | L'esthétique |

## Philosophie : 4 chapitres, `officiel` (Philosophie OB) [S1, S2]

Programme des séries S : mêmes domaines, horaires réduits (25, 20, 25 et
10 heures).

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Domaines du programme | La réflexion philosophique |
| 2 | Domaines du programme | La vie sociale |
| 3 | Domaines du programme | L'épistémologie |
| 4 | Domaines du programme | L'esthétique |

## Mathématiques : 12 chapitres, `officiel` (Maths OB) [L1, L2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Algèbre | Composition d'applications |
| 2 | Algèbre | Factorisation des polynômes |
| 3 | Probabilité | Dénombrement |
| 4 | Probabilité | Probabilité |
| 5 | Statistique | Statistique à deux variables |
| 6 | Analyse | Limites et continuité |
| 7 | Analyse | Dérivabilité |
| 8 | Analyse | Étude de fonctions |
| 9 | Analyse | Fonction logarithme népérien |
| 10 | Analyse | Fonction exponentielle |
| 11 | Analyse | Suites numériques |
| 12 | Analyse | Calcul intégral |

## Mathématiques : 14 chapitres, `officiel` (Maths OB) [S1]

Programme des Terminales S1 et S3.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Probabilités | Probabilités |
| 2 | Algèbre | Nombres complexes |
| 3 | Algèbre | Arithmétique |
| 4 | Analyse | Suites numériques |
| 5 | Analyse | Fonctions numériques : limites et continuité |
| 6 | Analyse | Dérivation et étude de fonctions |
| 7 | Analyse | Fonctions logarithme et exponentielle |
| 8 | Analyse | Calcul intégral |
| 9 | Analyse | Équations différentielles |
| 10 | Géométrie plane | Barycentres, isométries et similitudes directes planes |
| 11 | Géométrie dans l'espace | Produit vectoriel et produit mixte |
| 12 | Géométrie dans l'espace | Transformations élémentaires de l'espace |
| 13 | Courbes planes | Courbes paramétrées |
| 14 | Courbes planes | Coniques |

## Mathématiques : 10 chapitres, `officiel` (Maths OB) [S2]

Programme des Terminales S2 et S4.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Analyse | Fonctions : limites et continuité |
| 2 | Analyse | Dérivées et primitives |
| 3 | Analyse | Fonctions logarithmes et exponentielles |
| 4 | Analyse | Suites numériques |
| 5 | Analyse | Calcul intégral |
| 6 | Analyse | Équations différentielles linéaires |
| 7 | Organisation de données | Statistiques |
| 8 | Organisation de données | Probabilités |
| 9 | Algèbre et géométrie | Nombres complexes |
| 10 | Algèbre et géométrie | Similitudes planes directes |

## Sciences physiques : 10 chapitres, `officiel` (PC OB) [L2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Physique – Énergie | Production, transport et utilisation de l'énergie électrique |
| 2 | Physique – Énergie | Énergie nucléaire : réactions spontanées, fusion et fission |
| 3 | Physique – Phénomènes vibratoires | Généralités sur les signaux et ondes mécaniques |
| 4 | Physique – Phénomènes vibratoires | Aspect ondulatoire de la lumière |
| 5 | Physique – Phénomènes vibratoires | Aspect corpusculaire de la lumière, dualité onde-corpuscule |
| 6 | Chimie – Matières plastiques et textiles | Matières plastiques |
| 7 | Chimie – Matières plastiques et textiles | Les textiles |
| 8 | Chimie – Composés oxygénés | Les savons |
| 9 | Chimie – Composés oxygénés | Les lessives, les antiseptiques et les désinfectants |
| 10 | Chimie – Pollution | La pollution de l'air et de l'eau |

## Sciences physiques : 24 chapitres, `officiel` (PC OB) [S1, S2]

Programme des Terminales S1 et S2 (commun).

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Physique – Cinématique et dynamique | Cinématique du point |
| 2 | Physique – Cinématique et dynamique | Bases de la dynamique |
| 3 | Physique – Cinématique et dynamique | Applications des bases de la dynamique |
| 4 | Physique – Cinématique et dynamique | Gravitation universelle |
| 5 | Physique – Électromagnétisme | Généralités sur les champs magnétiques, champs magnétiques des courants |
| 6 | Physique – Électromagnétisme | Mouvement d'une particule chargée dans un champ magnétique uniforme |
| 7 | Physique – Électromagnétisme | Loi de Laplace |
| 8 | Physique – Électromagnétisme | Induction magnétique, étude d'un dipôle (R, L) |
| 9 | Physique – Électromagnétisme | Étude du dipôle (R, C) |
| 10 | Physique – Oscillations et optique | Oscillations électriques libres et oscillations électriques forcées |
| 11 | Physique – Oscillations et optique | Oscillations mécaniques libres |
| 12 | Physique – Oscillations et optique | Interférences lumineuses |
| 13 | Physique – Phénomènes corpusculaires | Effet photoélectrique : mise en évidence et interprétation |
| 14 | Physique – Phénomènes corpusculaires | Niveaux d'énergie de l'atome |
| 15 | Physique – Phénomènes corpusculaires | Réactions nucléaires |
| 16 | Chimie | Alcools |
| 17 | Chimie | Amines |
| 18 | Chimie | Acides carboxyliques et dérivés |
| 19 | Chimie | Cinétique chimique |
| 20 | Chimie | Autoprotolyse de l'eau, pH d'une solution aqueuse, indicateurs colorés |
| 21 | Chimie | Acide fort, base forte : réaction et dosage |
| 22 | Chimie | Acides et bases faibles, couples acide-base, constante d'acidité |
| 23 | Chimie | Réaction acide faible-base forte, effet tampon |
| 24 | Chimie | Acides α-aminés : éléments de stéréochimie |

## SVT : 11 chapitres, `officiel` (SVT 2016) [L2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Organisation du système nerveux cérébro-spinal | Organisation de l'encéphale |
| 2 | Organisation du système nerveux cérébro-spinal | Organisation de la moelle épinière |
| 3 | Activité cardiaque et pression artérielle | Régulation de la pression artérielle |
| 4 | Régulation de la glycémie | Régulation de la glycémie |
| 5 | Immunologie | Le système immunitaire |
| 6 | Immunologie | La réponse immunitaire |
| 7 | Immunologie | Dysfonctionnement du système immunitaire : cas de l'infection au VIH/sida |
| 8 | Reproduction chez les mammifères | La fécondation |
| 9 | Reproduction chez les mammifères | Régulation du fonctionnement des appareils reproducteurs |
| 10 | Génétique | Lois statistiques de la transmission des caractères héréditaires |
| 11 | Génétique | L'hérédité chez l'espèce humaine |

## SVT : 19 chapitres, `officiel` (SVT 2016) [S1]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Organisation du système nerveux cérébro-spinal | Organisation de l'encéphale |
| 2 | Organisation du système nerveux cérébro-spinal | Organisation de la moelle épinière |
| 3 | Le tissu nerveux et ses propriétés | Structure du tissu nerveux vu au microscope |
| 4 | Le tissu nerveux et ses propriétés | Propriétés du tissu nerveux |
| 5 | Le tissu nerveux et ses propriétés | Phénomènes électriques en rapport avec l'influx nerveux |
| 6 | Le tissu nerveux et ses propriétés | Conduction de l'influx nerveux |
| 7 | Le tissu nerveux et ses propriétés | Transmission de l'influx nerveux |
| 8 | Activité du muscle strié squelettique | Structure du muscle strié squelettique |
| 9 | Activité du muscle strié squelettique | Différents aspects du fonctionnement du muscle squelettique |
| 10 | Activité cardiaque et régulation de la pression artérielle | Régulation de la pression artérielle |
| 11 | Régulation de la glycémie | Régulation de la glycémie |
| 12 | Immunologie | Le système immunitaire |
| 13 | Immunologie | La réponse immunitaire |
| 14 | Immunologie | Dysfonctionnement du système immunitaire : cas de l'infection au VIH/sida |
| 15 | Reproduction chez les mammifères | La gamétogenèse |
| 16 | Reproduction chez les mammifères | La fécondation |
| 17 | Reproduction chez les mammifères | Régulation du fonctionnement des appareils reproducteurs |
| 18 | Génétique | Lois statistiques de la transmission des caractères héréditaires |
| 19 | Hérédité humaine | L'hérédité chez l'espèce humaine |

## SVT : 30 chapitres, `officiel` (SVT 2016) [S2]

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Organisation du système nerveux cérébro-spinal | Organisation de l'encéphale |
| 2 | Organisation du système nerveux cérébro-spinal | Organisation de la moelle épinière |
| 3 | Le tissu nerveux et ses propriétés | Structure du tissu nerveux vu au microscope |
| 4 | Le tissu nerveux et ses propriétés | Propriétés du tissu nerveux |
| 5 | Le tissu nerveux et ses propriétés | Phénomènes électriques en rapport avec l'influx nerveux |
| 6 | Le tissu nerveux et ses propriétés | Conduction de l'influx nerveux |
| 7 | Le tissu nerveux et ses propriétés | Notion de synapse |
| 8 | Rôle du système nerveux dans le comportement moteur | Mouvements involontaires ou réflexes |
| 9 | Rôle du système nerveux dans le comportement moteur | Mouvements volontaires ou spontanés |
| 10 | Activité du muscle strié squelettique | Structure du muscle strié squelettique |
| 11 | Activité du muscle strié squelettique | Différents aspects du fonctionnement du muscle squelettique |
| 12 | Activité cardiaque et régulation de la pression artérielle | Automatisme cardiaque |
| 13 | Activité cardiaque et régulation de la pression artérielle | Activité cardiaque et pression artérielle |
| 14 | Le milieu intérieur | Composition et rôles du milieu intérieur |
| 15 | Le milieu intérieur | Régulation de la constance du milieu intérieur ou homéostasie |
| 16 | Régulation de la glycémie | Régulation de la glycémie |
| 17 | Immunologie | Le système immunitaire |
| 18 | Immunologie | La réponse immunitaire |
| 19 | Immunologie | Dysfonctionnement du système immunitaire : cas de l'infection au VIH/sida |
| 20 | Immunologie | Aides à la réponse immunitaire |
| 21 | Reproduction chez les mammifères | Organes reproducteurs, gamètes et gamétogenèse |
| 22 | Reproduction chez les mammifères | Fécondation et problèmes liés à la fécondation |
| 23 | Reproduction chez les mammifères | Régulation du fonctionnement des appareils reproducteurs |
| 24 | Reproduction chez les mammifères | Gestation et accouchement |
| 25 | Reproduction chez les mammifères | Lactation |
| 26 | Reproduction chez les mammifères | Quelques méthodes contraceptives |
| 27 | Reproduction chez les spermaphytes | Reproduction des spermaphytes |
| 28 | Génétique | Lois statistiques de la transmission des caractères héréditaires |
| 29 | Hérédité humaine | L'hérédité chez l'espèce humaine |
| 30 | Biotechnologies | Biotechnologies |

---

**Par classe** :

| Classe | Matières | Chapitres |
| --- | --- | --- |
| Terminale L1 | histoire, géographie, français, philosophie (L), maths (L) | 57 |
| Terminale L2 | les mêmes + sciences physiques (L2), SVT (L2) | 78 |
| Terminale S1 | histoire, géographie, français, philosophie (S), maths (S1), sciences physiques (S), SVT (S1) | 102 |
| Terminale S2 | histoire, géographie, français, philosophie (S), maths (S2), sciences physiques (S), SVT (S2) | 109 |

**179 chapitres distincts, tous `officiel`**, dont 41 partagés par les
quatre séries (histoire, géographie, français).
