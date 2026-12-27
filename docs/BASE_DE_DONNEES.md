# Base de données Supabase

Projet **samaclasse**, ref `earcfeorkfeenqprsxpg`, région Paris (eu-west-3),
organisation « bgueye ». Séparé du projet At-Tijaniya.
URL : `https://earcfeorkfeenqprsxpg.supabase.co`.

Le SQL de référence est dans `supabase/migrations/` :

| Version | Nom | Contenu |
| --- | --- | --- |
| 20261112123201 | `schema_programme_lecons` | énumérations, tables, trigger `updated_at`, RLS |
| 20261112133342 | `vue_matieres_par_classe` | vue des compteurs, index |
| 20261206144406 | `chapitres_sans_classe` | fin de la transition D42 : retrait de `chapitres.classe_id` |
| 20261206140731 | `chapitres_index_programme` | index de `chapitres (programme_id, matiere_id)` |
| 20261206140558 | `programmes_partages` | programmes partagés entre séries (D42) : `programmes`, `classes_programmes`, `chapitres.programme_id`, vue recalculée |

## Contenu au 14/11/2026 (cursus complet de la 6ème à la Terminale le 06/12/2026)

| Classe | Code | Cycle | Ordre | Chapitres | Leçons | Publiées |
| --- | --- | --- | --- | --- | --- | --- |
| 6ème | `6e` | moyen | 7 | 121 | 0 | 0 |
| 5ème | `5e` | moyen | 8 | 108 | 0 | 0 |
| 4ème | `4e` | moyen | 9 | 111 | 8 | 6 |
| 3ème | `3e` | moyen | 10 | 116 | 0 | 0 |
| Seconde L | `2nde-L` | secondaire | 11 | 81 | 5 | 4 |
| Seconde S | `2nde-S` | secondaire | 11 | 101, dont 57 partagés avec la Seconde L | 6 (partagées) | 6 |
| Première L1 | `1ere-L1` | secondaire | 12 | 73 | 0 | 0 |
| Première L2 | `1ere-L2` | secondaire | 12 | 88 | 0 | 0 |
| Première S1 | `1ere-S1` | secondaire | 12 | 109 | 0 | 0 |
| Première S2 | `1ere-S2` | secondaire | 12 | 128 | 0 | 0 |
| Terminale L1 | `tle-L1` | secondaire | 13 | 73 | 0 | 0 |
| Terminale L2 | `tle-L2` | secondaire | 13 | 94 | 0 | 0 |
| Terminale S1 | `tle-S1` | secondaire | 13 | 115 | 0 | 0 |
| Terminale S2 | `tle-S2` | secondaire | 13 | 122 | 0 | 0 |
| Seconde L-AR | `2nde-LAR` | secondaire | 11 | 82 (programmes de la Seconde L, sans espagnol) | partagées | — |
| Seconde SA | `2nde-SA` | secondaire | 11 | 99 (programmes de la Seconde S, sans espagnol) | partagées | — |
| Première L-AR | `1ere-LAR` | secondaire | 12 | 73 (programmes de la Première L1) | 0 | 0 |
| Première S1A | `1ere-S1A` | secondaire | 12 | 109 (programmes de la Première S1) | 0 | 0 |
| Première S2A | `1ere-S2A` | secondaire | 12 | 128 (programmes de la Première S2) | 0 | 0 |
| Terminale L-AR | `tle-LAR` | secondaire | 13 | 73 (programmes de la Terminale L1) | 0 | 0 |
| Terminale S1A | `tle-S1A` | secondaire | 13 | 115 (programmes de la Terminale S1) | 0 | 0 |
| Terminale S2A | `tle-S2A` | secondaire | 13 | 122 (programmes de la Terminale S2) | 0 | 0 |
| Seconde STEG, Seconde STIDD | `2nde-STEG`, `2nde-STIDD` | secondaire | 11 | 10 (français, anglais) | 0 | 0 |
| Première STEG, STIDD1, STIDD2, F6 | `1ere-STEG`, `1ere-STIDD1`, `1ere-STIDD2`, `1ere-F6` | secondaire | 12 | 17 (français, anglais) | 0 | 0 |
| Terminale STEG, STIDD1, STIDD2, F6 | `tle-STEG`, `tle-STIDD1`, `tle-STIDD2`, `tle-F6` | secondaire | 13 | 21 (français, anglais, philosophie) | 0 | 0 |
| Première S3 | `1ere-S3` | secondaire | 12 | 99 (programmes de la Première S1, sans SVT) | 0 | 0 |
| Terminale S3 | `tle-S3` | secondaire | 13 | 96 (programmes de la Terminale S1, sans SVT) | 0 | 0 |

Séries techniques (06/12/2026, brouillon `contenu/programmes/techniques.md`,
`filiere = 'technique'`) : STEG, STIDD et F6 n'ont que les matières
communes (français, anglais de la voie S, philosophie S en Terminale) ;
leurs matières propres attendent une source. La S3 partage les programmes
de la S1, sauf la SVT.

Séries franco-arabes (06/12/2026, brouillon
`contenu/programmes/franco_arabe.md`) : aucun programme propre, elles
partagent ceux de la série générale correspondante ; l'arabe et
l'éducation islamique viendront avec une source.

Premiers programmes partagés (D42) : histoire, géographie, français,
anglais et espagnol, « <Matière>, Seconde L et S ». En Première, histoire,
géographie et français communs aux quatre séries, maths « L1 et L2 »,
sciences physiques « S1 et S2 », anglais officiel « L1 et L2 » et « S1 et
S2 » (comme en Terminale, depuis le 06/12/2026, brouillon
`contenu/programmes/trous.md`).

Une classe s'ajoute à partir d'un brouillon relu par Bocar
(`contenu/programmes/<classe>.md`) : `tool/programmes/generer_requete.dart`
en tire la requête d'ajout (classe, programmes, liens, chapitres, source
nouvelle), testée dans un bloc annulé puis appliquée avec son accord.

10 matières, 11 sources, 63 exercices. 10 leçons publiées par Bocar ; les
3 autres sont au statut `a_verifier`. Les valeurs de `ordre` (4ème = 9, Seconde L = 11) correspondent
à la position dans le cursus complet (CI = 1 … Terminale = 13) : garder cette
numérotation pour les classes ajoutées. Les séries d'une même année
partagent le même `ordre` (D40) : Seconde L et Seconde S = 11, toutes les
Premières = 12, toutes les Terminales = 13.

Matières (`slug` → nom) : `mathematiques`, `sciences-physiques`, `svt`,
`francais`, `histoire`, `geographie`, `anglais`, `espagnol`,
`education-civique`, `economie`, `philosophie` (ajoutée avec la Terminale le 06/12/2026). Le `slug` sert de clé à la couleur de
protège-cahier (`lib/core/theme/matieres.dart`) : une nouvelle matière doit y
recevoir sa couleur.

## Schéma

```
classes ─< classes_programmes >── programmes ─< chapitres      (D42)
            (classe, matière)          │  │         │  (source_id, facultatif)
                                matieres ─┘  sources  └─< lecons ─< exercices
                        └─< lecon_sources >── sources

auth.users ─< enfants >── classes        (phase 2, D21)
auth.users ─── redacteurs                (phase 2, D23)
enfants ─< lectures >── lecons           (phase 3, D24)
enfants ─< resultats >── exercices       (phase 3, D24)
lecons ─< points_leves                   (phase 4, D25)
```

### `classes`
| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | smallint identité | |
| `code` | text, unique | `4e`, `2nde-L` |
| `libelle` | text | affiché : « 4ème », « Seconde L » |
| `cycle` | text | `elementaire`, `moyen` ou `secondaire` (contrainte CHECK) |
| `ordre` | smallint | ordre du cursus |
| `filiere` | text, défaut `generale` | `generale`, `franco_arabe` ou `technique` (contrainte CHECK) : onglets du choix de classe (D43) |
| `serie` | text, facultatif | « L », « S » au lycée (texte libre, pour les séries techniques à venir), vide au collège (D43) |

### `matieres`
`id` smallint identité, `slug` text unique, `nom` text.

### `sources`
`id` smallint identité, `libelle` text unique, `fiabilite` text, `url` text.

### `programmes` (D42)
Liste des chapitres d'une matière, commune à une ou plusieurs classes (les
séries d'une même année qui suivent le même programme).

| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | smallint identité | |
| `matiere_id` | → `matieres`, on delete restrict | unique avec `id` (cible des clés composées) |
| `libelle` | text, unique | « Mathématiques, Terminale S1 et S3 » ; **rédacteurs seulement**, jamais affiché aux élèves |
| `source_id` | → `sources`, facultatif | document d'où vient le programme |
| `remarque` | text | note interne, **ne pas afficher aux élèves** |

### `classes_programmes` (D42)
Clé (`classe_id`, `matiere_id`) : au plus un programme par matière pour une
classe. `programme_id` → (`programmes.id`, `matiere_id`) : la matière du lien
est forcément celle du programme. Un même programme peut être lié à
plusieurs classes.

### `chapitres`
| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | bigint identité | |
| `programme_id` | → (`programmes.id`, `matiere_id`), on delete restrict | D42 ; la matière du chapitre est celle de son programme |
| `matiere_id` | → `matieres`, on delete restrict | |
| `numero` | smallint | unique par programme ; ordre du programme |
| `titre` | text | |
| `partie` | text, facultatif | regroupement affiché dans l'écran matière |
| `statut` | `statut_programme`, défaut `a_valider` | fiabilité de la ligne du programme |
| `source_id` | → `sources`, on delete set null | |
| `remarque` | text | note interne, **ne pas afficher aux élèves** |

### `lecons`
| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | bigint identité | |
| `chapitre_id` | → `chapitres`, on delete cascade | |
| `numero` | smallint, défaut 1 | unique par chapitre |
| `titre` | text | |
| `date_cours` | date, facultatif | date notée dans le cahier |
| `objectifs` | text[] | « Ce que tu vas apprendre » |
| `introduction` | text | Markdown |
| `corps` | text | Markdown, titres de partie en `##` |
| `a_retenir` | jsonb, défaut `[]` | `[{"notion": "...", "essentiel": "..."}]` |
| `points_a_verifier` | text[] | doubles à lever avant publication, **jamais affichés aux élèves** |
| `script_audio` | jsonb, facultatif | « Écouter la leçon » (D34) : `[{"lang": "fr-FR", "texte": "..."}]`, liste ordonnée ; `lang` en BCP-47 (`fr-FR`, `en-GB`, `es-ES`), `texte` rédigé pour l'oral (sans Markdown). `null` : pas de script, pas de barre. Contrainte `lecons_script_audio_is_array` |
| `script_retenir` | jsonb, facultatif | « Écouter l’essentiel » (D37) : le résumé « À retenir » rédigé pour l'oral, même format que `script_audio`. `null` : la barre de l'onglet « À retenir » lit le cours. Contrainte `lecons_script_retenir_is_array` |
| `statut` | `statut_lecon`, défaut `brouillon` | |
| `artefact_url` | text | lien vers la version de travail (artefact claude.ai) |
| `created_at`, `updated_at` | timestamptz | `updated_at` mis à jour par le trigger `lecons_updated_at` |

### `exercices`
| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | bigint identité | |
| `lecon_id` | → `lecons`, on delete cascade | |
| `ordre` | smallint | unique par leçon |
| `niveau` | `niveau_exercice` | |
| `type` | `type_exercice` | |
| `enonce` | text | Markdown |
| `donnees` | jsonb | matériel de l'exercice, selon le type |
| `reponse` | jsonb | réponse attendue, selon le type |
| `corrige` | text | Markdown, affiché après la réponse |
| `indice` | text, facultatif | « Voir un indice » avant le corrigé (D39) : Markdown court, 3 à 500 caractères (contrainte `exercices_indice_longueur`), ne donne jamais la réponse. `null` : pas de bouton. Migration `exercices_indice` (21/11/2026), sans effet sur les règles RLS ; testée en `anon` (lecture d'un exercice publié, aucune modification) |

Formats de `donnees` et `reponse` : voir `EXERCICES.md`.

### `lecon_sources`
Clé (`lecon_id`, `source_id`), `nature` (`nature_source`).

### `enfants` (phase 2, D21)
`id`, `parent_id` (compte parent, rempli par défaut avec `auth.uid()`),
`prenom` (1 à 40 caractères), `classe_id`, `created_at`. 10 profils au plus
par compte (déclencheur `limiter_enfants`). Aucune autre donnée sur l'enfant.

### `redacteurs` (phase 2, D23)
`id` (compte), `ajoute_le`. Ajout à la main seulement :
`insert into public.redacteurs (id) select id from auth.users where email = '…';`

### `lectures` (phase 3, D24)
Clé (`enfant_id`, `lecon_id`), `lue_le` (heure du téléphone, dernière
ouverture). Envoyée en « upsert » : relire une leçon met la date à jour.

### `resultats` (phase 3, D24)
`id` (UUID fabriqué par le téléphone : un envoi répété est sans effet avec
`on conflict (id) do nothing`), `enfant_id`, `exercice_id`, `reussi`,
`bonnes` et `total` (exercice corrigé par l'application) ou
`auto_evaluation = true` sans score (« Avais-tu juste ? »), `fait_le` (heure
du téléphone), `recu_le`. Contraintes : score cohérent, `reussi` égal à
`bonnes = total`. **Aucun texte saisi par l'élève.**

### `points_leves` (phase 4, D25)
`id`, `lecon_id`, `point` (copie du texte du point), `leve_par`, `leve_le`,
`commentaire` (facultatif, 500 caractères au plus). Historique figé une fois
la leçon publiée.

### Publication (phase 4)
Colonnes `lecons.publiee_le` et `lecons.publiee_par`. Fonction
`publier_lecon(id)` (`security definer`, `search_path = ''`) : appelant
rédacteur, leçon « à vérifier », chaque point de `points_a_verifier` présent
dans `points_leves` ; passe la leçon à `publiee`, vide la liste, note qui et
quand. Fonction `est_redacteur()` (security invoker), utilisée par les règles.

### Suppression du compte (phase 5)
Fonction `supprimer_mon_compte()` (`security definer`, sans paramètre) :
supprime le compte de la session. En cascade : profils enfants, leurs
lectures et résultats, rôle rédacteur. Anonymisés (`set null`) :
`points_leves.leve_par`, `lecons.publiee_par`. Testée le 15/11/2026 (compte
fictif annulé) : un autre parent n'est pas touché. Avertissement attendu du
conseiller de sécurité, comme pour `publier_lecon`.

**Le téléchargement de l'application filtre `statut = 'publiee'` lui-même**
(requête, puis `Instantane.seulementPublie`) : un rédacteur connecté lit
aussi les leçons non publiées.

### Corrections, versions et validateur (phase 5, D33)
- `redacteurs.validateur` (booléen, à la main) et `est_validateur()` (jamais
  vrai pour une session anonyme).
- `corrections_lecons` : copie de travail d'une leçon publiée (`titre`,
  `objectifs`, `introduction`, `corps`, `a_retenir`), `points_a_verifier`,
  `motif`, `etat` (`ouverte`, `publiee`, `abandonnee` ; une seule ouverte par
  leçon), `demandee_par/le`, `modifiee_le` (déclencheur), `close_par/le`.
  Lue par les rédacteurs ; écrite par les fonctions et par l'administration
  (texte corrigé).
- `versions_lecons` : journal des versions mises en ligne (`numero` croissant
  par leçon, texte, `motif`, `correction_id`, `publiee_par/le`). La dernière
  est la version en ligne. Lue par les rédacteurs, jamais modifiée.
- `points_leves.correction_id` : point d'une correction (règles : correction
  ouverte, point de sa liste ; annulation tant qu'elle est ouverte).
- `schemas_lecons.correction_id` : schéma ajouté dans une correction.
- Fonctions : `demander_correction(lecon, motif, points)` (rédacteur, leçon
  publiée, 1 à 20 points), `publier_correction(id)` (validateur, tous les
  points levés : remplace le texte en ligne, archive), `abandonner_correction
  (id)` (validateur ou demandeur ; rend les images à supprimer),
  `revenir_a_version(id)` (validateur, pas pendant une correction),
  `publier_lecon` (désormais validateur ; crée la version 1),
  `archiver_version` (interne, inaccessible). `ajouter_schema` et
  `retirer_schema` visent la copie de travail quand une correction est
  ouverte ; en ligne sur une leçon publiée : validateur seulement.

### Téléphones des enfants liés par un code (phase 5, D32)
Téléphone d'enfant = **session anonyme** Supabase (rôle `authenticated`,
`is_anonymous` vrai dans le jeton ; `public.est_anonyme()`).
- `appareils` : `id` (= `auth.users.id` de la session anonyme, `on delete
  cascade`), `enfant_id`, `appareil` (« Android », « iPhone »,
  « Navigateur »), `lie_le`. Lue par le parent de l'enfant et par le
  téléphone lui-même ; écrite seulement par les fonctions.
- `codes_liaison` (un code par enfant : empreinte SHA-256, `expire_le`) et
  `essais_liaison` (essais par téléphone) : aucune règle, accès par les
  fonctions seulement (remarques « RLS sans règle » du conseiller, voulues).
- `creer_code_liaison(enfant)` : parent (non anonyme) de l'enfant ; 6
  chiffres, 10 minutes, remplace le code précédent ; refus au-delà de 3
  téléphones.
- `utiliser_code_liaison(code, appareil)` : session anonyme seulement ;
  rend `{lie, enfant_id, prenom, classe_id}` ou `{lie: false,
  essais_restants}` (pas d'erreur, pour garder le décompte) ; 5 essais par
  heure ; code à usage unique.
- `delier_appareil(id)` : parent de l'enfant ; supprime la session anonyme
  (jamais un compte non anonyme).
- `enfant_de_cet_appareil()` (security definer) : profil du téléphone
  connecté. Règles : le téléphone lit SON enfant (prénom, classe), lit et
  écrit ses `lectures` et `resultats` (contenu publié seulement).
- Règles **restrictives** sur `enfants` : une session anonyme n'ajoute, ne
  modifie ni ne supprime aucun profil. `est_redacteur()` est faux pour une
  session anonyme (migration `redacteur_jamais_anonyme`).
- Le conseiller signale « Anonymous Access Policies » sur toutes les règles
  `authenticated` : vérifié le 16/11/2026, chacune exige d'être parent de
  l'enfant ou rédacteur, ce qu'une session anonyme n'est jamais.

### `schemas_lecons` et schémas ajoutés depuis l'application (phase 5, D31)
`id`, `lecon_id`, `champ` (`introduction` ou `corps`), `chemin` (unique,
`lecons/<id>/<uuid>.jpg|png|webp`), `description` (3 à 300 caractères),
`ligne` (la ligne Markdown exacte écrite dans la leçon), `ajoute_par`,
`ajoute_le`. Lue par les rédacteurs seulement ; écrite seulement par les
fonctions :
- `ajouter_schema(lecon, champ, apres, texte_attendu, chemin, description)`
  (`security definer`) : rédacteur, description sans crochets ni retour à la
  ligne, fichier présent dans l'espace, **texte du champ identique à
  `texte_attendu`** (sinon erreur 40001). Insère `![description](adresse)`
  après `apres` paragraphes (séparateur `\n[ \t]*\n`, le même que
  `decouperParagraphes` dans l'application ; 0 = au début, `null` = à la
  fin) sans réécrire le reste du texte. Rend l'id de la trace.
- `retirer_schema(id)` (`security definer`) : enlève la ligne (et une ligne
  vide autour), efface la trace, rend le chemin du fichier à supprimer.

Avertissements attendus du conseiller de sécurité pour ces deux fonctions,
comme pour `publier_lecon`.

### `signalements` : « Signaler une erreur » (phase 5, D35, D38)
Migration `signalements` (21/11/2026). Tout le monde signale, y compris un
élève sans compte (`anon`).
- `signalements` : `id`, `lecon_id`, `exercice_id` (vide : la leçon
  elle-même ; sinon un exercice **de cette leçon**), `motif` (`faute`,
  `corrige_faux`, `pas_comme_cahier`, `autre`), `precision_texte` (1 à 500
  caractères, facultatif ; `precision` est un mot réservé), `etat`
  (`nouveau`, `traite`, `ecarte`), `recu_le`, `traite_le`, `traite_par`.
  **Aucune identité** de l'envoyeur. Lue par les rédacteurs seulement ;
  écrite seulement par les fonctions.
- `envois_signalements` : compteur par envoyeur, clé = empreinte SHA-256 de
  `compte:<uuid>` (session connectée ou anonyme) ou `ip:<adresse>` (sans
  session : `cf-connecting-ip`, sinon la première adresse de
  `x-forwarded-for`, sinon `ip:inconnue` partagée). Effacé en une heure au
  plus par la tâche planifiée `effacer-empreintes-signalements` (`pg_cron`,
  toutes les 5 minutes, lignes de plus de 55 minutes), en plus du ménage fait
  à chaque envoi. `nettoyer-journal-cron` garde 7 jours du journal de
  `pg_cron`. Le schéma `cron` est fermé à `anon` et `authenticated` : les
  remarques « Anonymous Access Policies » du conseiller sur `cron.job` et
  `cron.job_run_details` sont donc sans effet.
  Aucune règle (remarque « RLS sans règle » du conseiller, voulue).
- `signaler_erreur(lecon, exercice, motif, precision)` (`security definer`,
  `anon` et `authenticated`) : leçon publiée seulement ; 5 envois par heure
  et par envoyeur (P0001 au 6e), 100 par heure en tout. Précision vide ou
  blanche gardée comme `null`.
- `traiter_signalement(id, etat)` (`security definer`) : rédacteur
  seulement ; `nouveau` remet à traiter (efface `traite_le`, `traite_par`).

**Code de l'espace enseignant** (D50, migration `code_acces_enseignant`) :
- `code_enseignant` : une seule ligne, empreinte bcrypt du code en cours.
- `essais_enseignant` : codes refusés, clé = empreinte SHA-256 de
  `ip:<adresse>`. Effacé en une heure au plus par la tâche planifiée
  `effacer-essais-enseignant`.
  Aucune règle sur ces deux tables, et aucun droit pour l'application.
- `verifier_code_enseignant(code)` (`security definer`, `anon` et
  `authenticated`) : vrai ou faux ; P0001 après 10 essais ratés dans l'heure ;
  P0002 tant qu'aucun code n'est créé ; 42501 pour une session anonyme.
- `changer_code_enseignant()` : crée ou remplace le code et le renvoie une
  seule fois. Propriétaire de la base seulement (éditeur SQL).

Tests du 21/11/2026 (leçon fictive annulée) : `anon` signale une leçon et
un exercice ; exercice d'une autre leçon, leçon brouillon, motif inconnu,
501 caractères refusés ; 6e envoi de la même adresse refusé, une autre
adresse passe ; `anon` ne lit ni la table ni les compteurs, n'insère pas, ne
traite pas ; un parent ne voit rien, ne modifie ni ne traite ; une session
anonyme avec l'identifiant d'un rédacteur ne voit rien ; le rédacteur voit,
traite (en son nom) et remet à traiter. Conseiller : avertissement attendu
« Public Can Execute SECURITY DEFINER Function » sur `signaler_erreur`
(voulu : ouvert à tous, contrôles dans la fonction).

### Vue `matieres_par_classe` (security_invoker)
`classe_id`, `matiere_id`, `slug`, `nom`, `nb_chapitres`, `nb_lecons`
(leçons **publiées**). Comme elle applique les RLS de la personne qui lit, les
compteurs sont justes pour un élève.

## Énumérations

| Type | Valeurs |
| --- | --- |
| `statut_programme` | `officiel`, `source`, `cahier`, `a_valider`, `a_completer` |
| `statut_lecon` | `brouillon`, `a_verifier`, `publiee` |
| `niveau_exercice` | `je_connais`, `j_applique`, `je_reflechis` |
| `type_exercice` | `qcm`, `vrai_faux`, `relier`, `tableau`, `question_cours`, `documents`, `experience`, `calcul`, `redaction`, `epreuve` |
| `nature_source` | `cahier`, `complement`, `programme` |

Les énumérations Dart (`lib/data/models.dart`) reprennent ces valeurs ; une
valeur inconnue lève une `FormatException` explicite. Ajouter une valeur en
base impose de l'ajouter côté Dart dans la même livraison.

### `creneaux` : emploi du temps des enfants (D44)
Une ligne par cours : `id`, `enfant_id` (supprimé avec l'enfant), `jour`
(1 = lundi … 7 = dimanche), `debut`, `fin` (`time`, heure locale ;
`fin > debut`), `matiere_id` (facultatif) ou `libelle` (1 à 30 caractères,
matière absente de l'application), `note` (40 caractères au plus).
Contraintes : matière ou libellé ; `unique (enfant_id, jour, debut)`.
Ni photo, ni école, ni professeur.
Fonction `enregistrer_emploi_du_temps(p_enfant_id, p_creneaux jsonb)`,
`security invoker` : supprime puis réinsère toute la grille d'un enfant,
dans la même transaction, sous les règles RLS (elle ne contourne rien) ;
refuse un paramètre qui n'est pas un tableau (22023). Lecture par
l'application : `from('creneaux').select(...).eq('enfant_id', id)`.

## Règles RLS

RLS activée sur toutes les tables. Contenu en lecture seule pour `anon` et
`authenticated` ; comptes (phase 2) réservés à leur propriétaire :

| Table | Qui voit quoi |
| --- | --- |
| `classes`, `matieres`, `sources`, `chapitres`, `programmes`, `classes_programmes` | tout (programme public) |
| `lecons` | `statut = 'publiee'` seulement |
| `exercices`, `lecon_sources` | seulement ceux d'une leçon publiée |
| `enfants` | `authenticated` : ses propres enfants seulement (lecture, ajout, modification, suppression) ; `anon` : rien |
| `redacteurs` | `authenticated` : sa propre ligne (savoir s'il est rédacteur) ; aucune écriture ; `anon` : rien |
| `lectures` | `authenticated` : celles de ses enfants (lecture, ajout, mise à jour), leçons publiées seulement ; pas de suppression ; `anon` : rien |
| `resultats` | `authenticated` : ceux de ses enfants (lecture, ajout), exercices publiés seulement ; ni modification ni suppression ; `anon` : rien |
| `creneaux` (D44) | parent : ceux de ses enfants (lecture, ajout, modification, suppression) ; téléphone lié : lecture de ceux de son enfant ; session anonyme : aucune écriture (règles restrictives) ; `anon` : rien |
| `lecons`, `exercices`, `lecon_sources` (en plus) | rédacteur : tout, quel que soit le statut |
| `points_leves` | rédacteur : lecture, ajout (point réellement à vérifier, en son nom), suppression avant publication ; `anon` et non-rédacteurs : rien |
| `signalements` | rédacteur : lecture ; écriture par `signaler_erreur` (tous) et `traiter_signalement` (rédacteur) seulement ; `anon` et non-rédacteurs : rien en lecture |
| `envois_signalements` | personne (fonction seulement) |

Tests du 14/11/2026 (deux comptes simulés) : un parent ne voit, ne modifie
ni ne supprime les enfants d'un autre, ne peut pas lui en donner un, ne peut
pas se déclarer rédacteur ; le 11e profil est refusé.
Tests du 15/11/2026 (phase 3) : un parent n'écrit ni ne lit les résultats et
lectures d'un autre ; exercice ou leçon non publiés refusés ; score
incohérent refusé ; un résultat ne se modifie ni ne se supprime ; un envoi
répété n'ajoute rien ; supprimer un profil supprime ses données.
Tests du 15/11/2026 (phase 4, leçons fictives annulées) : un parent ou `anon`
ne voit que les leçons publiées, ne lève aucun point, ne publie pas ; un
rédacteur voit tout, ne lève qu'un point réel en son nom, ne publie qu'une
leçon « à vérifier » dont tous les points sont levés, une seule fois.
Tests du 07/12/2026 (D44, deux parents et un téléphone lié fictifs,
annulés) : un parent écrit, relit et remplace l'emploi du temps de son
enfant, ne voit ni n'écrit celui d'un autre ; fin avant le début, case
vide, paramètre mal formé refusés ; le téléphone lié lit sans rien pouvoir
ajouter, modifier ou supprimer ; `anon` ne lit rien et n'appelle pas la
fonction ; supprimer l'enfant efface ses créneaux. Conseiller : `creneaux`
apparaît dans « Anonymous Access Policies » (lecture du téléphone lié),
attendu.
Conseiller de sécurité : avertissement attendu sur `publier_lecon`
(`security definer` exécutable par `authenticated`), voulu, contrôles faits
dans la fonction.

Aucune politique d'écriture sur le contenu : la saisie se fait aujourd'hui par le tableau de
bord ou une connexion d'administration, jamais depuis l'application.
Conséquence pour le code : une leçon non publiée renvoie `null`
(`maybeSingle`), et l'écran affiche « Leçon pas encore disponible ».

## Stockage des schémas (D15)

Espace de stockage **public** `schemas` (migration `stockage_schemas`) :
150 Ko maximum par fichier, PNG, JPEG ou WebP seulement (pas de SVG).
Bocar dépose les images par le tableau de bord, puis les insère dans le
Markdown avec une description obligatoire :
`![Description](https://earcfeorkfeenqprsxpg.supabase.co/storage/v1/object/public/schemas/<chemin>)`.

Un fichier se télécharge par son adresse publique ; `anon` et les parents
ne peuvent ni lister l'espace, ni déposer, remplacer ou supprimer un fichier.
Depuis la migration `schemas_redacteurs` (16/11/2026, D31), trois politiques
sur `storage.objects`, **pour les rédacteurs seulement** :
- dépôt sous `lecons/<id>/<uuid>.jpg|png|webp` uniquement ;
- liste de l'espace (nécessaire à la suppression par l'API) ;
- suppression d'un fichier de `lecons/` qu'aucune ligne de
  `schemas_lecons` n'utilise (retirer d'abord le schéma de la leçon). Les
  fichiers déposés par le tableau de bord ailleurs dans l'espace sont à
  l'abri.

Hors connexion, les images ne sont pas gardées sur le téléphone : la
description s'affiche à leur place (à revoir quand les schémas seront nombreux).

## Requêtes de l'application

Depuis les décisions D16 et D41 (hors connexion, classe par classe),
l'application télécharge la liste de toutes les classes, puis le contenu
publié de chaque classe ouverte sur le téléphone
(`lib/data/telechargement_supabase.dart`), et le garde sur l'appareil :

```dart
// classes, dans l'ordre du cursus ; séries d'une même année par libellé (D40)
from('classes').select('id, code, libelle, cycle, ordre, filiere, serie').order('ordre').order('libelle');

// contenu d'une classe : ses programmes (D42), puis trois requêtes ensemble
from('classes_programmes').select('programme_id').eq('classe_id', classeId);

from('matieres_par_classe')
  .select('classe_id, matiere_id, slug, nom, nb_chapitres, nb_lecons')
  .eq('classe_id', classeId).order('nom');

from('chapitres')   // chaque ligne reçoit ensuite le classe_id de la classe
  .select('id, programme_id, matiere_id, numero, titre, partie, statut, '
          'lecons(id, numero, titre, statut, exercices(count))')
  .inFilter('programme_id', programmes).eq('lecons.statut', 'publiee')
  .order('numero').order('numero', referencedTable: 'lecons');

from('lecons')      // libellé de la classe ajouté par la copie locale (classe consultée)
  .select('id, chapitre_id, numero, titre, date_cours, objectifs, introduction, corps, '
          'a_retenir, script_audio, script_retenir, statut, exercices(…, indice), '
          'chapitres!inner(programme_id, titre, partie, matieres(nom, slug))')
  .eq('statut', 'publiee').inFilter('chapitres.programme_id', programmes)
  .order('ordre', referencedTable: 'exercices');

// classes d'une leçon (lien reçu vers une classe pas encore ouverte)
from('lecons').select('chapitres(programme_id)').eq('id', id).eq('statut', 'publiee').maybeSingle();
from('classes_programmes').select('classe_id').eq('programme_id', programme);
```

Les colonnes de rédaction (`chapitres.remarque`, `lecons.points_a_verifier`,
`lecons.artefact_url`) ne sont pas demandées : elles ne sont donc ni
téléchargées ni gardées sur les téléphones. Limite : 1 000 lignes par requête
(réglage par défaut de PostgREST) ; par classe, on reste loin en dessous
(une centaine de chapitres).

`exercices(count)` renvoie `[{"count": 5}]` : `LeconResume.fromJson` le lit.

## Modifier le schéma

1. Proposer la migration à Bocar (SQL + effet sur les RLS) et attendre son accord.
2. Une migration = un fichier `supabase/migrations/<horodatage>_<nom>.sql`,
   noms en snake_case français (`comptes_et_roles`, `reponses_eleves`).
3. Toute nouvelle table : `enable row level security` + politiques explicites
   dans la même migration. Fonctions : `security definer` seulement si
   indispensable, avec `set search_path = ''`.
4. Vues : `with (security_invoker = true)`.
5. Index sur toutes les clés étrangères.
6. Vérifier : requêtes en `set local role anon` / `authenticated`, puis
   conseillers de sécurité et de performance.
7. Mettre à jour ce document, les modèles Dart et leurs tests.

## Données de travail interdites à l'affichage

`chapitres.remarque`, `lecons.points_a_verifier`, `lecons.artefact_url`,
`sources.fiabilite` sont des informations de rédaction. Elles ne doivent
apparaître que dans les écrans réservés au rédacteur (phase 4).
