# Architecture

## Vue d'ensemble

```
Écran (StatefulWidget + FutureBuilder)
   │  AppScope.of(context)
   ▼
SamaClasseRepository (contrat)  =  ContenuHorsLigne
   │                                  │  copie locale (shared_preferences)
   │                                  │  + synchronisation en arrière-plan
   │                                  ▼
   │                          TelechargementSupabase ──► Supabase (clé publishable, RLS)
   ▼
Modèles (fromJson)  ──►  fonctions pures (correction, libellés, regroupements)
```

Hors connexion (décisions D16 et D41) : la liste des classes et le contenu
publié des classes ouvertes sur le téléphone sont téléchargés classe par
classe et gardés sur l'appareil ; une classe jamais ouverte est téléchargée
à sa première ouverture, puis tenue à jour. Les écrans lisent cette
copie (affichage immédiat) ; une synchronisation la met à jour au lancement et
quand on tire pour actualiser. Si le contenu a changé, `etat.version` augmente
et les écrans ouverts se rechargent (`RechargeSiNouveauContenu`, sauf l'écran
d'exercices pour ne pas effacer les réponses). Sans réseau, le bandeau
`BandeauHorsConnexion` l'indique. Sans copie ni réseau (premier lancement),
l'écran affiche l'erreur et « Réessayer ».

Trois couches seulement, volontairement :

1. **Données** (`lib/data/`) : modèles immuables construits depuis le JSON de
   Supabase, le contenu hors connexion et son téléchargement, la correction
   des exercices.
2. **Noyau** (`lib/core/`) : configuration, thème, préférences locales,
   composants partagés.
3. **Fonctionnalités** (`lib/features/<nom>/`) : un dossier par écran ou groupe
   d'écrans, avec ses widgets et ses fonctions pures.

Pas de gestionnaire d'état externe. Le compte parent (phase 2) suit la piste
prévue : un `ChangeNotifier` (`Compte`) exposé par `AppScope`, que les écrans
écoutent avec un `ListenableBuilder`. Pour un autre besoin d'état partagé
(progression…), même piste ; en discuter avant d'ajouter une dépendance.

## Arborescence

```
lib/
  main.dart                     Supabase.initialize, AppScope, licences des polices,
                                écran « Configuration manquante » si pas de clés
  app.dart                      MaterialApp.router, thème, localisation fr
  router.dart                   routes go_router + PageIntrouvable
  core/
    config.dart                 SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY (dart-define)
    version.dart                version affichée, à garder égale à pubspec.yaml (testé)
    app_scope.dart              InheritedWidget : repository + preferences + compte + suivi
                                + redaction + choixImage + creerMoteurVocal
                                + partage + impression
    services/preferences.dart   SharedPreferencesAsync : classe choisie, dernière leçon,
                                profil enfant de ce téléphone (EnfantActif)
    theme/couleurs.dart         palette (voir DESIGN.md)
    theme/matieres.dart         couleur de protège-cahier par slug de matière
    theme/theme.dart            ThemeData, Styles, interligne Seyès (32 px)
    widgets/composants.dart     DosCahier, LienRetour, ControleSegmente, LargeurLecture
    widgets/etats.dart          Chargement, MessageErreur, MessageVide
    widgets/page_seyes.dart     page de cahier défilante (lignes + marge)
    widgets/markdown_cahier.dart rendu Markdown des leçons et exercices
    widgets/schema_cahier.dart  schémas insérés dans le Markdown (D15) : filtre d'adresse, description de secours
    services/choix_image.dart   ChoixImage : appareil photo, galerie (image_picker), réduction en isolat
    services/partage.dart       Partage : liste « Envoyer avec… » (share_plus), presse-papiers (D36)
    services/impression.dart    Impression : aperçu d'impression d'un PDF (printing) (D36)
    services/moteur_vocal.dart  MoteurVocal : synthèse vocale (flutter_tts), un faux dans les tests (D34)
    services/reduction_image.dart reduireImage() : JPEG < 150 Ko, redressé, sans métadonnées (D31)
  data/
    models.dart                 Classe, MatiereDeClasse, Chapitre, LeconResume, Lecon,
                                Exercice, ElementARetenir, ContexteLecon + énumérations
    samaclasse_repository.dart  contrat des écrans : classes(), matieres(), chapitres(),
                                lecon(), etat, actualiser() ; EtatContenu
    contenu_hors_ligne.dart     ContenuHorsLigne : copie locale + synchronisation (D16, D41)
    telechargement_supabase.dart liste des classes, contenu d'une classe (colonnes explicites)
    instantane.dart             tout le contenu publié en JSON brut, lecture par écran
    copie_locale.dart           enregistrement sur l'appareil (clé contenu_v1)
    correction.dart             corriger(), estAutoCorrigeable(), normaliser()…
    compte.dart                 Enfant, Compte (contrat, ChangeNotifier), CompteSupabase :
                                connexion par code e-mail (D22), table enfants (D21)
    redaction.dart              Redaction, RedactionSupabase : leçons à vérifier, points
                                levés (D25), publication par publier_lecon (phase 4) ;
                                schémas : TexteLecon, SchemaLecon, dépôt, ajouter_schema,
                                retirer_schema (phase 5, D31)
    suivi.dart                  SuiviResultats : lectures et résultats de l'enfant de ce
                                téléphone, file d'attente locale, envoi au retour du réseau (D24)
    acces_enseignant.dart       AccesEnseignant : code vérifié par la base (D50)
    enseignant.dart             ProfilEnseignant, ClasseEnseignee, prochainChapitre()…
                                (gardé sur l'appareil seulement, D49)
    liaison.dart                téléphones d'enfants liés par un code (D32) : CodeLiaison,
                                AppareilLie, typeAppareil(), verifierTelephoneLie()
    signalement.dart            « Signaler une erreur » (D38) : MotifSignalement, EnvoiSignalement
                                (fonction signaler_erreur), Signalement (vu des rédacteurs),
                                messageErreurSignalement()
    data.dart                   export groupé
  features/
    a_propos/a_propos_screen.dart     présentation, version, licences, crédit (D18)
    accueil/aiguillage_accueil.dart   `/` : « Mes classes » (enseignant) ou accueil élève (D49)
    enseignant/accueil_enseignant.dart    « Mes classes » : prochaine leçon par classe
    enseignant/programme_enseignant.dart  programme à cocher : liste ou tableau
    enseignant/programme_screen.dart      `/enseignant/programme?matiere=&classe=`
    enseignant/reglages_screen.dart       « Qu'enseignez-vous ? »
    enseignant/demande_code.dart          code d'accès, avant les réglages (D50)
    enseignant/outils_enseignant.dart     ChargeurChapitres, cocherChapitre(), ActionsChapitre
    accueil/accueil_screen.dart       recherche, reprise, prochain cours, cahiers (D47),
                                      boutons « Espace parents » et « À propos »
    accueil/premier_choix.dart        première ouverture : « Tu es en quelle classe ? »
    accueil/choix_classe.dart         pastille de classe et fenêtre « Choisis ta classe »
    accueil/cahiers.dart              matières en pile de cahiers
    accueil/carte_reprise.dart        « Tu en étais là » : continuer, s'exercer
    accueil/outils_accueil.dart       ordonnerMatieres(), detailCahier(), compterLues()
    recherche/recherche_screen.dart   recherche d'une leçon, sans réseau (D47)
    recherche/outils_recherche.dart   motsDe(), chercherLecons()
    compte/compte_screen.dart         espace parents : connexion (e-mail puis code),
                                      « Mes enfants » (vouvoiement : public parents)
    compte/fiche_enfant.dart          fiche prénom + classe (boîte de dialogue)
    compte/outils_compte.dart         validation des saisies, messageErreurCompte()
    liaison/lier_screen.dart          « J'ai un code de mon parent » (téléphone de l'enfant, D32)
    liaison/telephone_lie.dart        espace parents d'un téléphone lié : « Ce n'est plus mon téléphone »
    liaison/fiche_code_liaison.dart   code de liaison et temps restant (parent)
    liaison/outils_liaison.dart       code, temps restant, dePrenom(), messages
    correction/correction_screen.dart texte corrigé d'une correction en cours (D33)
    correction/versions_screen.dart   versions d'une leçon, « Revenir à cette version » (validateur)
    correction/fiche_demande_correction.dart « Demander une correction » : raison, points
    correction/apercu_texte.dart      texte d'une leçon sur page Seyès (aperçu, version)
    correction/reserve_redacteurs.dart message « Réservé aux rédacteurs »
    emploi_du_temps/emploi_du_temps_screen.dart « Emploi du temps d'Awa » : onglets des jours, grille (web), D44
    emploi_du_temps/saisie_emploi_screen.dart   saisie par le parent : horaires et jours, puis cours
    emploi_du_temps/grille_saisie.dart          état de la saisie (logique pure) : horaires, cases, copie
    emploi_du_temps/carte_aujourdhui.dart       carte « Aujourd'hui » de l'accueil
    emploi_du_temps/outils_emploi.dart          adresses, nomCours(), annonceCours(), horlogeEmploi
    suivi/suivi_screen.dart           « Suivi de mes enfants » (maquette Parent, phase 3)
    suivi/statistiques.dart           debutSemaine(), bilanSemaine(), derniersExercices()…
    validation/validation_screen.dart « Leçons à vérifier » (maquette Validation, rédacteurs)
    validation/outils_validation.dart pointsRestants(), resumeValidation(), messages d'erreur
    schemas/schemas_screen.dart       « Schémas de la leçon » (rédacteurs, D31) : liste, retrait
    schemas/fiche_schema.dart         fenêtre « Ajouter un schéma » : aperçu, description, endroit
    schemas/outils_schemas.dart       decouperParagraphes() (même règle que la base), reperes(),
                                      apercuParagraphe(), erreurDescription(), messages
    matiere/matiere_screen.dart       chapitres par partie, filtre
    matiere/regroupement.dart         regrouperParPartie(), etatChapitre()
    lecon/lecon_screen.dart           onglets « La leçon » / « À retenir »
    projection/projection_screen.dart mode projection (D35) : partie par partie, texte agrandi, clavier
    projection/outils_projection.dart diapositives() (découpage aux « ## »), agrandissementProjection()
    revision/cartes_screen.dart       « Interroge-moi » (D35) : cartes de « À retenir », modes élève
                                      et parent (`?mode=parent`)
    revision/outils_cartes.dart       SeanceCartes (ordre, verso, bilan, cartes ratées), questionParent()
    lecon/envoi_lecon.dart            « Envoyer cette leçon » (messageEnvoi) et « Fiche à imprimer » (D35)
    fiche/contenu_fiche.dart          contenu de la fiche, sans PDF : blocs par type d'exercice, corrigé
    fiche/fiche_pdf.dart              dessin du PDF A4 (paquet pdf, polices embarquées), corrigé à part
    lecon/lecteur_lecon.dart          « Écouter la leçon » (D34) : LecteurLecon (passages, voix,
                                      pause, sauts), BarreLecteur, languesAEssayer()
    signalement/fiche_signalement.dart « Signaler une erreur » (D38) : BoutonSignaler (leçon,
                                      exercice), fenêtre d'envoi ; traitement dans « Leçons à vérifier »
    exercices/exercices_screen.dart   série d'exercices, bilan
    exercices/outils_exercices.dart   reponseInitiale(), libelleChemin()…
    exercices/saisies/                une zone de réponse par type (voir EXERCICES.md)
test/
  data/                         modèles et correction, sur de vrais exercices
  features/                     fonctions pures des écrans
  features/ecrans_test.dart     les quatre écrans : états, parcours, débordements à 200 %
  features/hors_connexion_test.dart bandeau, mode avion, mise à jour automatique des écrans
  features/puces_test.dart      lisibilité des puces de choix
  features/compte_test.dart     espace parents : saisies, erreurs, écrans, 200 %
  features/liaison_test.dart    liaison : code, vérification au lancement, envoi, écrans, 200 %
  features/corrections_test.dart corrections, versions, validateur : logique, écrans, 200 %
  features/suivi_test.dart      suivi des enfants : semaine, derniers exercices, écran, 200 %
  features/validation_test.dart validation : points, publication, rôle, écran, 200 %
  features/schemas_test.dart    schémas : paragraphes, description, ajout, refus, retrait, 200 %
  features/fiche_test.dart      fiche (blocs, types, PDF réel), envoi, icônes de la leçon, 200 %
  features/projection_test.dart découpage, boutons, clavier, quitter, quatre états, 200 %
  features/indice_test.dart     « Voir un indice » : modèle, bouton, encadré, « Recommencer », 200 %
  features/signalement_test.dart « Signaler une erreur » : motifs, messages, fenêtre (quatre états,
                                leçon et exercice), section des rédacteurs, 200 %
  features/cartes_test.dart     « Interroge-moi » : séance, modes, quatre états, encart du suivi, 200 %
  features/lecteur_lecon_test.dart « Écouter la leçon » : ordre, voix, pause, sauts, langue absente,
                                barre dans l'écran (exercices, retour), 200 %
  data/segment_audio_test.dart  script_audio : lecture tolérante, copie hors connexion
  core/reduction_image_test.dart réduction sous 150 Ko, orientation, transparence, EXIF
  data/contenu_hors_ligne_test.dart synchronisation, copie locale, erreurs réseau
  data/suivi_test.dart          file d'attente du suivi : hors connexion, doublons, refus, écrans
  core/seyes_test.dart          alignement du texte sur les lignes Seyès (vraies polices)
  outils/faux_depot.dart        FauxDepot, FaussesPreferences, FauxCompte, FauxEnvoi, FausseRedaction,
                                FauxStockageFile, FauxMoteurVocal, FauxPartage, FauxSignalement,
                                FausseImpression, lancerApp(),
                                FausseSource, FauxStockage, instantaneReel()
  outils/polices.dart           chargement des vraies polices dans un test
  fixtures/supabase.json        réponses Supabase réelles (rôle anon, sans artefact_url)
  widget_test.dart              composants et zones de réponse
  flutter_test_config.dart      réglage commun : un tap qui manque sa cible fait échouer le test
tool/captures/                  captures d'écran (flutter test tool/captures/…), images dans build/captures/ ;
                                --plain-name play_store : les 8 captures de la fiche Google Play (1080 × 1920)
tool/play/play_store_test.dart  icône 512 × 512 et image de présentation 1024 × 500 → build/play/
tool/indices/generer_requete.ps1 requêtes d'écriture et de contrôle des indices (contenu/indices/)
tool/polices/sous_ensembles.py  fabrique les polices de secours (Python + fontTools, D17)
tool/icone/icone_test.dart      dessine l'icône (D19) → assets/icone/, puis
                                dart run flutter_launcher_icons && dart run flutter_native_splash:create
assets/icone/                   images sources de l'icône et de l'écran de lancement
flutter_launcher_icons.yaml,
flutter_native_splash.yaml      réglages des deux générateurs (dépendances de développement)
web/confidentialite/, web/suppression-compte/
                                pages fixes du site samaclasse.app (D29, D30), copiées dans
                                build/web avec l'application ; style et police dans web/site/
.github/workflows/site.yml      tests, puis publication sur Cloudflare Pages à chaque envoi sur main
tool/pwa/                       service worker du site et script qui l'écrit après la construction (D48)
supabase/migrations/            SQL du schéma, identique à la base
config/supabase.json            URL + clé publishable (publique par nature)
assets/fonts/                   polices embarquées (dont les polices de secours, D17) + licences OFL
```

## Routes

| Adresse | Écran | Données chargées |
| --- | --- | --- |
| `/` | `AccueilScreen` | `classes()`, puis `matieres(classeId)` ; préférences locales |
| `/recherche?classe=1` | `RechercheScreen` | `classes()`, `matieres()`, puis `chapitres()` de chaque matière |
| `/classe/:classeId/matiere/:matiereId` | `MatiereScreen` | `classes()`, `matieres()`, `chapitres()` en parallèle |
| `/lecon/:leconId` | `LeconScreen` | `lecon(id)` ; mémorise la dernière leçon |
| `/lecon/:leconId/exercices` | `ExercicesScreen` | la `Lecon` passée en `extra`, sinon `lecon(id)` |
| `/lecon/:leconId/projection` | `ProjectionScreen` | `lecon(id)` ; mode projection (D35) |
| `/lecon/:leconId/reviser` | `CartesScreen` | `lecon(id)` ; `?mode=parent` ouvre le mode parent (D35) |
| `/a-propos` | `AProposScreen` | aucune (page fixe : présentation, version, licences, D18) |
| `/compte` | `CompteScreen` | connexion si pas de compte ; sinon `compte.enfants()`, `classes()` et `appareils()` ; téléphone lié : `TelephoneLie` |
| `/lier` | `LierScreen` | `compte.lierCeTelephone(code)` (session anonyme, D32) |
| `/lecon/:leconId/correction` | `CorrectionScreen` | `redaction.correctionDe(id)` (D33) |
| `/lecon/:leconId/versions` | `VersionsScreen` | `redaction.versions(id)`, `estValidateur()`, `correctionDe(id)` (D33) |
| `/validation` | `ValidationScreen` | `redaction.estRedacteur()`, puis `leconsAVerifier()` et `pointsLeves()` |
| `/lecon/:leconId/schemas` | `SchemasScreen` | `redaction.estRedacteur()`, puis `texteLecon(id)` et `schemasLecon(id)` (en base, pas la copie locale) |
| `/emploi-du-temps/:enfantId?prenom=&classe=` | `EmploiDuTempsScreen` | `emploisDuTemps.charger(id)` (copie locale sans réseau), `matieres(classe)` (D44) |
| `/emploi-du-temps/:enfantId/modifier?prenom=&classe=` | `SaisieEmploiScreen` | parent connecté ; mêmes données ; `emploisDuTemps.enregistrer()` |
| `/suivi` | `SuiviScreen` | envoie d'abord la file du suivi, puis `compte.enfants()`, `lectures()`, `resultats()`, `classes()`, `lecons()` |

Règles :
- Les identifiants viennent de l'URL ; un identifiant non numérique affiche
  `PageIntrouvable`.
- `extra` n'est qu'un raccourci : l'écran doit savoir recharger ses données
  (ouverture directe d'une adresse sur le web, rechargement de la page).
- Retour : `LienRetour` fait `pop()` s'il y a un écran précédent, sinon `go()`
  vers une adresse de repli.

## Modèle d'écran

```dart
class XScreen extends StatefulWidget { … }

class _XScreenState extends State<XScreen> {
  Future<Donnees>? _chargement;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _chargement ??= _charger();            // une seule fois
  }

  Future<Donnees> _charger() async {
    final repo = AppScope.of(context).repository;   // lu avant tout await
    return …;
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        body: SafeArea(
          child: FutureBuilder<Donnees>(
            future: _chargement,
            builder: (context, instantane) {
              if (instantane.hasError) {
                return MessageErreur(
                  erreur: instantane.error!,
                  onReessayer: () => setState(() { _chargement = _charger(); }),
                );
              }
              if (!instantane.hasData) return const Chargement();
              // contenu, ou MessageVide si la liste est vide
            },
          ),
        ),
      );
}
```

- Envelopper le contenu dans `LargeurLecture` (720 px maximum) pour le web et
  les tablettes.
- Listes longues : `ListView.builder` / `SliverList`, avec `RefreshIndicator`.
- Jamais de `BuildContext` utilisé après un `await` sans vérifier `mounted`.

## Recettes

### Ajouter une requête

1. Ajouter les colonnes ou la table à `TelechargementSupabase.telechargerClasse`
   (sélection explicite des colonnes, jamais de données de rédaction, tri
   explicite avec `order` et `referencedTable`), puis la lecture dans
   `Instantane` (y compris `pourClasse` et `avecClasse`, qui découpent et
   assemblent le contenu par classe) et, si l'écran en a besoin, la méthode dans le contrat
   `SamaClasseRepository` (et `ContenuHorsLigne`, `FauxDepot`).
   Changer la forme de l'instantané impose de passer la clé `contenu_v1` à
   `contenu_v2` dans `copie_locale.dart` (les anciennes copies sont ignorées).
2. Ajouter ou adapter le modèle (`fromJson`) dans `models.dart`.
3. Ajouter un test de `fromJson` avec la forme réelle de la réponse (la relever
   avec `execute_sql` ou dans le tableau de bord).
4. Vérifier en rôle `anon` que la règle RLS laisse passer ce qu'il faut, et
   seulement ça.

### Ajouter un écran

1. Dossier `lib/features/<nom>/`, écran sur le modèle ci-dessus.
2. Route dans `lib/router.dart`, adresse lisible et en français.
3. Fonctions pures dans un fichier à part, avec tests dans `test/features/`.
4. Vérifier les quatre états et l'accessibilité (voir `DESIGN.md`).

### Ajouter un type d'exercice

Voir `EXERCICES.md`, section « Ajouter un type ».

## Configuration et secrets

- `config/supabase.json` est lu par `--dart-define-from-file`. Il contient
  l'URL et la clé **publishable** : elle est faite pour être embarquée, la
  sécurité repose sur les RLS. Il peut rester dans le dépôt.
- Aucune autre clé dans le dépôt. Si une fonction serveur (Edge Function)
  devient nécessaire, ses secrets vont dans les secrets Supabase.
- Sans configuration, `main.dart` affiche un écran d'explication au lieu de
  planter.

### Signature Android

Google Play utilise la « signature d'application par Google Play » : Google
garde la clé de signature finale, nous gardons seulement la **clé d'envoi**
(upload key), qui prouve que le paquet `.aab` vient bien de nous.

- La clé d'envoi est un fichier `.jks` rangé **hors du dépôt**, sur
  l'ordinateur de Bocar (`C:\Users\admin\cles\samaclasse-envoi.jks`), avec
  une copie de secours ailleurs (clé USB ou coffre de mots de passe). Une clé
  perdue se remplace, mais il faut en faire la demande à Google et attendre.
- `android/key.properties` (ignoré par git, comme `*.jks` et `*.keystore`
  dans `android/.gitignore`) indique où est la clé et donne ses mots de
  passe :

  ```properties
  storeFile=C:/Users/admin/cles/samaclasse-envoi.jks
  storePassword=…
  keyAlias=envoi
  keyPassword=…
  ```

  `storeFile` s'écrit avec des `/`, en chemin absolu : un chemin relatif
  partirait de `android/app/`.
- `android/app/build.gradle.kts` lit ce fichier. S'il est absent (autre
  machine, intégration continue), la version « release » est signée avec la
  clé de débogage : elle marche sur un téléphone mais Google Play la refuse.
- Créer la clé (une seule fois, garder les mots de passe dans un coffre).
  `keytool` n'est pas dans le PATH : il est fourni avec Android Studio.

  ```powershell
  $keytool = 'C:\Program Files\Android\Android Studio\jbr\bin\keytool.exe'
  & $keytool -genkeypair -v -keystore C:\Users\admin\cles\samaclasse-envoi.jks `
    -storetype JKS -keyalg RSA -keysize 2048 -validity 10000 -alias envoi
  ```

- Construire le paquet pour Google Play (augmenter d'abord le numéro après
  le `+` dans `version` de `pubspec.yaml`) :

  ```powershell
  flutter build appbundle --dart-define-from-file=config/supabase.json
  ```

  Le fichier est `build/app/outputs/bundle/release/app-release.aab`.
- Vérifier quelle clé a signé le paquet (en anglais : la version française
  de `keytool -printcert` plante sur `MissingFormatArgumentException` ; les
  options `-J…` entre guillemets, sinon PowerShell les coupe au point) :

  ```powershell
  & $keytool '-J-Duser.language=en' '-J-Duser.country=US' -printcert `
    -jarfile build\app\outputs\bundle\release\app-release.aab
  ```

  `Owner` doit être `CN=Bocar Gueye, O=SamaClasse, …` et non
  « Android Debug ». Empreinte SHA-256 de la clé d'envoi (créée le
  21/11/2026, valable jusqu'en 2054) :
  `86:A5:86:3A:36:72:FA:9A:27:E4:4D:86:2B:E8:C5:6A:2A:CD:34:9D:4A:3E:30:B6:F2:B7:9B:5F:A3:AE:B7:CF`.
- L'empreinte SHA-256 de la clé de signature **de Google** (Play Console,
  « Intégrité de l'application ») servira aux App Links (`assetlinks.json`
  sur le site).

## Dépendances

| Paquet | Usage |
| --- | --- |
| `supabase_flutter` ^2.17.1 | Accès à la base. Le code utilise déjà `publishableKey`. La v3 n'existe qu'en préversion (`3.0.0-dev`, au 13/11/2026 ; dernière stable 2.18.3). Migration à planifier à sa sortie stable, voir FEUILLE_DE_ROUTE. |
| `go_router` | Navigation et adresses web |
| `flutter_markdown_plus` | Texte des leçons, énoncés, corrigés |
| `shared_preferences` (`SharedPreferencesAsync`) | Préférences locales |
| `flutter_localizations` | Textes Material en français |

Toute nouvelle dépendance se discute d'abord (poids de l'application, entretien).
