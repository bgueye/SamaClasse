# Programme de 3ème : brouillon (phase 6, D40)

Brouillon préparé le 06/12/2026, **à relire par Bocar avant toute écriture
en base**. Rien n'est en base.

## Ce qui sera ajouté

- Classe : `3e`, « 3ème », cycle `moyen`, `ordre` 10.
- Un programme par matière (« Mathématiques, 3ème »…), propre à la 3ème
  (une seule série au collège, rien de partagé).
- Chapitres au statut indiqué, avec leur source (`chapitres.source_id`).
- Nouvelle source : « Nomad Education 3e Sénégal »
  (https://www.nomadeducation.fr/revisions/3e-sn-tout-le-programme-lb3eae33),
  fiabilité « Site privé, à recouper », comme la source de la 4ème.
- Source ADEM : la ligne existante « ADEM-Dakar (MEN/AFD) » (id 4), déjà
  utilisée pour la 4ème.

## Sources consultées

| Source | Fiabilité | Statut des chapitres |
| --- | --- | --- |
| Fascicules ADEM-Dakar 3ème (MEN/AFD, v10.17) : [maths](https://apprendre.auf.org/wp-content/uploads/2021/08/fascicule_adem_math_3e.pdf), [sciences physiques](https://apprendre.auf.org/wp-content/uploads/2021/08/fascicule_adem_sciences_physiques_3e.pdf), [SVT](https://apprendre.auf.org/wp-content/uploads/2021/08/fascicule_adem-_svt_3e.pdf) | conformes au programme en vigueur (« couvre tout le programme… de la classe de troisième ») | `source` |
| [Nomad Education 3e Sénégal](https://www.nomadeducation.fr/revisions/3e-sn-tout-le-programme-lb3eae33) | site privé, à recouper | `a_valider` |

Écartés : les « Programmes éducatifs » de maths et de sciences physiques
hébergés sur le même site de l'AUF sont **ivoiriens** (« l'école
ivoirienne »), pas sénégalais. Le fascicule ADEM de français couvre la 6ème
à la 3ème par types de textes (raconter, décrire, argumenter, de
l'argumentaire à la dissertation) : il ne donne pas de liste de chapitres
propre à la 3ème.

Les sources se recoupent : Nomad Education reprend les titres des
fascicules ADEM pour les maths, les sciences physiques et la SVT.

---

## Mathématiques : 13 chapitres, `source` (ADEM)

Ordre et titres du fascicule ADEM. Nomad Education donne les mêmes
chapitres dans un autre ordre, **sans « Transformations du plan »**.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Activités numériques | Racine carrée |
| 2 | Activités numériques | Équations et inéquations à une inconnue |
| 3 | Activités numériques | Équations et systèmes d'équations à deux inconnues |
| 4 | Activités numériques | Inéquations et systèmes d'inéquations à deux inconnues |
| 5 | Activités numériques | Statistique |
| 6 | Activités numériques | Applications affines et applications affines par intervalles |
| 7 | Activités géométriques | Théorème de Thalès |
| 8 | Activités géométriques | Angles inscrits |
| 9 | Activités géométriques | Relations trigonométriques dans un triangle rectangle |
| 10 | Activités géométriques | Géométrie dans l'espace |
| 11 | Activités géométriques | Vecteurs |
| 12 | Activités géométriques | Repérage dans le plan |
| 13 | Activités géométriques | Transformations du plan |

## Sciences physiques : 11 chapitres, `source` (ADEM)

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Physique | Lentilles minces |
| 2 | Physique | Dispersion de la lumière |
| 3 | Physique | Forces |
| 4 | Physique | Travail et puissance |
| 5 | Physique | Électrisation par frottement ; courant électrique |
| 6 | Physique | Résistance électrique |
| 7 | Physique | Transformation d'énergies |
| 8 | Chimie | Solutions aqueuses |
| 9 | Chimie | Acides et bases |
| 10 | Chimie | Propriétés chimiques des métaux usuels |
| 11 | Chimie | Hydrocarbures |

## SVT : 15 chapitres, `source` (ADEM)

Titres du fascicule ADEM. Parties : thèmes du fascicule, sauf « Fonction de
nutrition », reprise de Nomad Education (le sommaire ADEM passe du thème 1
au thème 3 et range les leçons 3 à 6 sous « Fonction de relation » : le
thème 2 y manque).

Deux coquilles du sommaire ADEM corrigées (à confirmer) : « exécution
urinaire » → « excrétion urinaire » (leçon 6), « spécialité
immunologique » → « spécificité immunologique » (leçon 9), comme chez Nomad.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Fonction de relation | Le fonctionnement du système nerveux |
| 2 | Fonction de relation | Étude de la vision |
| 3 | Fonction de nutrition | La respiration chez l'espèce humaine |
| 4 | Fonction de nutrition | Phénomènes énergétiques accompagnant la respiration |
| 5 | Fonction de nutrition | La fermentation, un autre moyen de se procurer de l'énergie |
| 6 | Fonction de nutrition | Le rôle du rein dans l'excrétion urinaire et la régulation du milieu intérieur |
| 7 | Immunité et VIH/sida | L'immunité et la réponse immunitaire |
| 8 | Immunité et VIH/sida | Le système immunitaire |
| 9 | Immunité et VIH/sida | Un autre exemple de spécificité immunologique : les groupes sanguins |
| 10 | Immunité et VIH/sida | Aide à l'immunité |
| 11 | Immunité et VIH/sida | Dysfonctionnement du système immunitaire : cas de l'infection au VIH/sida |
| 12 | Tectonique des plaques et roches métamorphiques | La tectonique des plaques |
| 13 | Tectonique des plaques et roches métamorphiques | La formation des roches métamorphiques |
| 14 | Le cycle des roches | Le cycle des roches |
| 15 | La chronologie | La chronologie en géologie |

(Partie « Immunité et VIH/sida » : titre du thème raccourci ; titre complet
du fascicule : « Immunité / Dysfonctionnement du système immunitaire : cas
de l'infection au VIH/SIDA ». Même chose pour la partie 12-13.)

## Histoire : 19 chapitres, `a_valider` (Nomad)

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | La deuxième révolution industrielle et ses conséquences | Les découvertes scientifiques et les mutations économiques |
| 2 | La deuxième révolution industrielle et ses conséquences | Le développement du capitalisme et les mutations sociales |
| 3 | La deuxième révolution industrielle et ses conséquences | Les doctrines sociales : syndicalisme et socialisme |
| 4 | L'impérialisme en Afrique | Les missions et explorations |
| 5 | L'impérialisme en Afrique | Les rivalités coloniales : le congrès de Berlin et ses conséquences |
| 6 | L'impérialisme en Afrique | Les résistances : formes, exemples et bilan |
| 7 | L'impérialisme en Afrique | Les systèmes coloniaux : exemples français et britanniques |
| 8 | L'impérialisme dans le reste du monde | L'impérialisme japonais |
| 9 | L'impérialisme dans le reste du monde | L'impérialisme européen en Asie |
| 10 | L'impérialisme dans le reste du monde | L'impérialisme américain |
| 11 | Conflits et révolutions au XXe siècle | Les révolutions chinoises de Sun Wen à Mao Zedong |
| 12 | Conflits et révolutions au XXe siècle | La Première Guerre mondiale : causes et conséquences en Afrique et au Sénégal |
| 13 | Conflits et révolutions au XXe siècle | La révolution russe et la consolidation du régime (1917-1928) |
| 14 | Conflits et révolutions au XXe siècle | La crise des années 1930 |
| 15 | Conflits et révolutions au XXe siècle | La Deuxième Guerre mondiale : causes et conséquences |
| 16 | Conflits et révolutions au XXe siècle | Les relations Est-Ouest de 1945 aux années 1990 |
| 17 | Décolonisation et naissance du tiers-monde | Causes et formes de la décolonisation |
| 18 | Décolonisation et naissance du tiers-monde | La vie politique au Sénégal de 1944 à 1962 |
| 19 | Décolonisation et naissance du tiers-monde | Bandoeng et l'émergence du tiers-monde |

À confirmer : Nomad écrit « (1915-1928) » pour la révolution russe ; la
révolution date de 1917, d'où « 1917-1928 » ici. Chapitre 12 : « causes et
ses conséquences » corrigé en « causes et conséquences ».

## Géographie : 10 chapitres, `a_valider` (Nomad)

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | La Terre, une planète du système solaire | Étude de situation et caractéristiques de la Terre |
| 2 | La Terre, une planète du système solaire | Potentiel et équilibres de la Terre dans le système solaire |
| 3 | La Terre, une planète menacée | La surexploitation des ressources et ses conséquences |
| 4 | La Terre, une planète menacée | Les conséquences climatiques de l'exploitation économique de la planète |
| 5 | La Terre, une planète divisée | Inégalités de développement |
| 6 | La Terre, une planète divisée | Les systèmes économiques : structures économiques et sociales et leur évolution |
| 7 | La Terre, une planète solidaire ? | La coopération bilatérale |
| 8 | La Terre, une planète solidaire ? | La coopération multilatérale |
| 9 | La Terre, une planète solidaire ? | Les formes et problèmes de communication |
| 10 | La Terre, une planète solidaire ? | La planète Terre, un village ? |

## Français : 24 chapitres, `a_valider` (Nomad)

Nomad range les 13 premiers chapitres sous « La poésie », manifestement une
erreur de rubrique (ce sont des chapitres de grammaire) : partie
« Grammaire » proposée ici.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Grammaire | Les classes grammaticales |
| 2 | Grammaire | Les fonctions dans la phrase : les fonctions nominales |
| 3 | Grammaire | Les fonctions verbales : le sujet, le complément d'agent et le COD |
| 4 | Grammaire | Les fonctions verbales : les attributs et les compléments circonstanciels |
| 5 | Grammaire | Voix, formes et tournures de la phrase |
| 6 | Grammaire | Les mots de liaison : conjonctions de coordination et de subordination |
| 7 | Grammaire | Les rapports grammaticaux |
| 8 | Grammaire | Les propositions subordonnées complétives |
| 9 | Grammaire | Les moyens d'exprimer le temps |
| 10 | Grammaire | Les moyens d'exprimer la cause, la conséquence et le but |
| 11 | Grammaire | Les moyens d'exprimer l'opposition et la concession |
| 12 | Grammaire | Les moyens d'exprimer la comparaison et la condition |
| 13 | Grammaire | La subordonnée participiale |
| 14 | Vocabulaire | Les rapports sémantiques et analogiques |
| 15 | Vocabulaire | Les champs lexicaux et sémantiques |
| 16 | Vocabulaire | Le vocabulaire appréciatif et dépréciatif |
| 17 | Orthographe | Les accords du participe passé |
| 18 | Orthographe | Cas particuliers d'accord du participe passé avec l'auxiliaire avoir |
| 19 | Orthographe | L'accord du participe passé des verbes pronominaux |
| 20 | Orthographe | La finale -ant : participe présent ou adjectif verbal |
| 21 | Orthographe | Les homophones « parce que / par ce que », « quoique / quoi que », « quelque / quel que » |
| 22 | Orthographe | Demi, nu, mi et semi |
| 23 | Conjugaison | Les terminaisons du présent de l'indicatif |
| 24 | Expression écrite | De l'argumentation à la dissertation |

## Anglais : 16 chapitres, `a_valider` (Nomad)

Nomad n'a qu'une partie, « Étude de la langue ». Les titres 5 et 10 sont
très longs sur le site : version raccourcie proposée ici (à confirmer).

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Étude de la langue | Exprimer l'habitude au présent et au passé, et une action en cours |
| 2 | Étude de la langue | Exprimer des actions passées |
| 3 | Étude de la langue | Exprimer la simultanéité et l'interruption d'une action au passé et au présent |
| 4 | Étude de la langue | Poser correctement les questions |
| 5 | Étude de la langue | Exprimer le futur : décision, promesse, intention, prédiction |
| 6 | Étude de la langue | Exprimer la cause, la condition ou la supposition |
| 7 | Étude de la langue | Faire des comparaisons |
| 8 | Étude de la langue | Utiliser les déterminants et quantifier correctement |
| 9 | Étude de la langue | Exprimer ce que l'on aime, ce que l'on déteste et la préférence |
| 10 | Étude de la langue | Exprimer un souhait, un regret et demander pardon |
| 11 | Étude de la langue | Exprimer la capacité, l'incapacité et faire une demande |
| 12 | Étude de la langue | Exprimer l'obligation, l'interdiction et la nécessité |
| 13 | Étude de la langue | Exprimer le but, la conséquence et le contraste |
| 14 | Étude de la langue | Donner un ordre, un conseil et faire une suggestion |
| 15 | Étude de la langue | La voix passive, le discours direct et indirect |
| 16 | Étude de la langue | La formation des mots et les dérivations |

## Espagnol : 5 chapitres, `a_valider` (Nomad)

Corrigé le 06/12/2026 avec l'accord de Bocar : les thèmes « Cultures et civilisations… » ont été retirés. La page de Nomad avertit qu'elle propose « en attendant » les contenus **du programme français**, d'où viennent ces thèmes ; seule l'« Étude de la langue » est gardée, comme en 4ème.

| N° | Partie | Titre |
| --- | --- | --- |
| 1 | Étude de la langue | Ser et estar |
| 2 | Étude de la langue | Le conditionnel : l'hypothèse et le doute |
| 3 | Étude de la langue | Les temps du passé |
| 4 | Étude de la langue | Passé simple des verbes réguliers |
| 5 | Étude de la langue | Futur de l'indicatif des verbes réguliers et irréguliers |

## Éducation civique : rien pour l'instant

Aucune source trouvée (ni ADEM ni Nomad). Proposition : ne pas créer le
programme tant qu'on n'a pas de source ou de cahier ; la matière
n'apparaîtra pas en 3ème d'ici là.

---

**Total : 113 chapitres, 8 matières** (39 `source`, 74 `a_valider`) après la correction du 06/12/2026 (117 au premier ajout).
