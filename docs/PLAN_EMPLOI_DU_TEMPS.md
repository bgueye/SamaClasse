# Plan : emploi du temps des enfants

Plan rédigé le 07/12/2026 à la demande de Bocar. **Réalisé le 07/12/2026**
(étapes 1 à 5, décision D44), essayé sur le téléphone : bon.
Décisions de Bocar : grille saisie seule (pas de photo gardée), salle dans
une note libre, carte « Aujourd'hui » à l'accueil. Une fois le plan validé,
il devient la décision D44 dans `DECISIONS.md` et une étape de
`FEUILLE_DE_ROUTE.md`.

## 1. Le besoin

- Le **parent** saisit l'emploi du temps de chacun de ses enfants.
- Le **parent et l'enfant** le consultent : le parent depuis son compte,
  l'enfant sur son téléphone lié par un code (D32), même hors connexion.
- Les emplois du temps réels sont très variés (photos de `docs/photos/`) :
  créneaux de 55 min ou de 2 h, samedi travaillé ou non, trous dans la
  journée, matières absentes de l'application (EPS, arabe), cours « tous les
  15 jours », récréation différente selon le jour, emploi du temps
  « provisoire ».

## 2. Principes

- **Donnée sensible** : un emploi du temps dit où se trouve un enfant à
  chaque heure. On ne garde que le jour, l'heure, la matière et une note
  courte : **ni photo, ni nom d'école, ni nom de professeur**.
- **Privé** : le parent écrit et lit ; le téléphone lié de l'enfant lit
  seulement ; personne d'autre (règles RLS).
- **Simple** : pas de nouvelle dépendance, pas de nouvelle couche. Les
  heures sont des heures locales (pas de fuseau horaire).
- **Hors connexion** : la consultation marche sans réseau (dernière copie
  gardée sur l'appareil) ; la saisie demande une connexion, comme les
  profils enfants.

## 3. Base de données (migration à valider)

### Table `creneaux`

| Colonne | Type | Notes |
| --- | --- | --- |
| `id` | bigint identité | |
| `enfant_id` | bigint, `references enfants on delete cascade` | supprimer l'enfant ou le compte efface son emploi du temps |
| `jour` | smallint, `check (jour between 1 and 7)` | 1 = lundi … 7 = dimanche, comme `DateTime.weekday` en Dart |
| `debut` | time | |
| `fin` | time, `check (fin > debut)` | |
| `matiere_id` | smallint, `references matieres`, facultatif | lien vers la matière de l'application |
| `libelle` | text, facultatif, 1 à 30 caractères | pour une matière absente de l'application (EPS, arabe) |
| `note` | text, facultatif, 40 caractères au plus | « Salle 07 », « Tous les 15 jours » |

- Contrainte : `matiere_id` ou `libelle` renseigné (une case vide n'est pas
  enregistrée).
- `unique (enfant_id, jour, debut)` et index sur `enfant_id`.
- Les **horaires de l'école** ne sont pas une table à part : ce sont les
  couples (début, fin) déjà présents. Moins de données, rien à synchroniser.

### Règles RLS

- **Parent** : lit, ajoute, modifie et supprime les créneaux de ses enfants
  (`exists (select 1 from enfants e where e.id = enfant_id and e.parent_id = auth.uid())`),
  comme pour `lectures`.
- **Téléphone lié** : lit seulement les créneaux de son enfant
  (`enfant_id = enfant_de_cet_appareil()`), comme pour `lectures`.
- **Session anonyme** : aucune écriture (règle restrictive, comme pour
  `enfants`).
- **anon** (sans session) : rien.

### Fonction `enregistrer_emploi_du_temps(p_enfant_id, p_creneaux jsonb)`

Remplace d'un coup tout l'emploi du temps d'un enfant (suppression puis
insertion dans une même transaction) : le parent enregistre sa grille en
une fois, sans état à moitié écrit. Elle est en **`security invoker`**, si
bien que les règles RLS s'appliquent : elle ne contourne rien.
Conséquence attendue pour le conseiller de sécurité : aucune alerte
nouvelle (pas de `security definer`).

### Essais avant d'appliquer

Dans un bloc `do $$ … raise exception $$` (tout est annulé) : un parent A
écrit et relit ses créneaux ; un parent B ne voit rien de A ; le téléphone
lié lit ceux de son enfant mais ne peut rien écrire ; `anon` ne voit rien ;
supprimer l'enfant efface ses créneaux. Puis conseillers de sécurité.

## 4. Données et logique (Dart)

- `lib/data/emploi_du_temps.dart` :
  - modèle `Creneau` (`fromJson`/`toJson`) ;
  - **logique pure, testée** :
    - `coursDuJour(creneaux, jour)` (triés par heure) ;
    - `prochainCours(creneaux, maintenant)` ;
    - `prochainJourDeClasse(creneaux, maintenant)` ;
    - `horairesDe(creneaux)` (les lignes de la grille) ;
    - `copierJour(creneaux, de, vers)` ;
    - `chevauchements(creneaux)` (refus d'enregistrer deux cours qui se recouvrent) ;
    - `libelleHeure` (« 8h00 ») ;
    - `libelleJour` (« Lundi »).
- Accès aux données : deux méthodes de plus dans `Compte`, qui gère déjà
  les enfants et les appareils :
  - `emploiDuTemps(enfantId)` ;
  - `enregistrerEmploiDuTemps(enfantId, creneaux)`.
- **Copie locale** : la dernière version lue est gardée sur l'appareil
  (`SharedPreferencesAsync`, une clé par enfant), relue sans réseau, puis
  rafraîchie au lancement, à l'actualisation et après un enregistrement.
- Faux pour les tests : `FauxCompte` complété (`test/outils/faux_depot.dart`).

## 5. Écrans

### a. Espace parents

Sur la carte de chaque enfant, un bouton **« Emploi du temps »** (ou
« Ajouter l'emploi du temps » s'il est vide).

### b. « Emploi du temps d'Awa » (consultation)

Route `/emploi-du-temps/:enfantId`.

- Téléphone : onglets des jours de classe (Lun, Mar… défilants, ouverts
  sur aujourd'hui), puis une carte par cours : heures, matière (couleur et
  icône de la matière, comme ailleurs), note.
- Web large : la grille complète, jours en colonnes.
- Toucher un cours d'une matière de l'application ouvre cette matière
  (ses leçons) ; un cours « Autre » (EPS) n'est pas cliquable.
- Bouton « Modifier » pour le parent connecté seulement.
- Lecteur d'écran : « Lundi, de 8 h 00 à 8 h 55, français, salle 07 ».
- Quatre états :
  - chargement ;
  - erreur avec « Réessayer » ;
  - vide : « Pas encore d'emploi du temps », avec « Ajouter » pour le
    parent et « Demande à ton parent de l'ajouter » sur le téléphone de
    l'enfant ;
  - contenu.

### c. Saisie (parent)

Route `/emploi-du-temps/:enfantId/modifier`, en deux étapes :

1. **Horaires et jours** : lignes début–fin (ajouter, modifier, retirer,
   avec un sélecteur d'heure), jours de classe à cocher (samedi compris).
2. **La grille** : un onglet par jour ; toucher une case ouvre une fenêtre
   avec les matières de la classe de l'enfant, « Autre… » (libellé libre),
   « Pas cours », et la note (« Salle ou remarque »).
   - Boutons « Copier ce jour sur… » et « Vider ce jour ».
   - « Enregistrer » envoie tout d'un coup.
   - Quitter sans enregistrer demande confirmation.
   - Un chevauchement est signalé avant l'envoi.

### d. Carte « Aujourd'hui » (accueil)

Visible seulement si le téléphone a un profil enfant (« Bonjour Awa ! ») et
que cet enfant a un emploi du temps.

- Jour de classe : les cours du jour en une ligne chacun, le **prochain
  cours** mis en avant (« À 12h15 : Anglais »).
- Après les cours, le week-end ou un jour sans cours : « Demain » ou le
  prochain jour de classe.
- Toucher la carte ouvre l'emploi du temps.
- Placée sous l'en-tête, avant « Reprendre où tu t'es arrêté ».

Respect de `DESIGN.md` : couleurs via `Couleurs` et la palette des
matières, styles via `Styles`, cibles de 44 px, contraste 4,5:1, affichage
à 200 % et sur le web large.

## 6. Tests

- Logique pure : tous les cas ci-dessus.
  - Prochain cours un samedi, après le dernier cours, un jour sans cours ;
    emploi du temps vide.
  - Copie de jour, détection des chevauchements.
- Écrans (`test/features/emploi_du_temps_test.dart`) :
  - les quatre états ;
  - parent et téléphone lié ;
  - saisie complète puis enregistrement ;
  - confirmation en quittant ;
  - carte « Aujourd'hui » ;
  - 200 % et web large.
- `flutter analyze` sans problème, `flutter test` vert.
- Coup d'œil avec `tool/captures/captures_test.dart`, puis essai sur le
  téléphone (parent, puis téléphone lié).

## 7. Documents à mettre à jour

- `DECISIONS.md` : D44.
- `BASE_DE_DONNEES.md` : table, règles, fonction.
- `ARCHITECTURE.md` : écrans et routes.
- `FEUILLE_DE_ROUTE.md`.
- `CLAUDE.md` : migrations, tests, écrans livrés.
- Page de confidentialité du site (`samaclasse.app`) : nouvelle donnée,
  visible du parent et du téléphone lié seulement, effacée avec le compte.
- `PLAY_STORE.md` : fiche « Sécurité des données », à revoir avant le test
  fermé.

## 8. Étapes et commits

1. **Migration** : proposée avec son SQL, essayée à blanc, appliquée
   **après accord**, puis recopiée dans `supabase/migrations/`.
2. **Données et logique**, avec leurs tests.
3. **Consultation** et **carte « Aujourd'hui »**, avec leurs tests.
4. **Saisie**, avec ses tests.
5. **Documents et confidentialité**, puis essai sur le téléphone.

Un commit par étape, en français ; push seulement sur demande.

## 9. Pour plus tard (hors de ce plan)

- Lire automatiquement une photo d'emploi du temps (service d'IA externe :
  coût, envoi de la photo à un tiers).
- Rappels (« Demain : SVT, révise la leçon ») : notifications, donc une
  dépendance et des autorisations.
- Semaines A / B : pour l'instant, une note « tous les 15 jours » suffit.
