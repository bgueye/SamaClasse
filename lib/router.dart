import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import 'core/widgets/composants.dart';
import 'core/widgets/etats.dart';
import 'data/data.dart';
import 'features/a_propos/a_propos_screen.dart';
import 'features/emploi_du_temps/emploi_du_temps_screen.dart';
import 'features/emploi_du_temps/saisie_emploi_screen.dart';
import 'features/accueil/aiguillage_accueil.dart';
import 'features/compte/compte_screen.dart';
import 'features/correction/correction_screen.dart';
import 'features/correction/versions_screen.dart';
import 'features/enseignant/programme_screen.dart';
import 'features/enseignant/reglages_screen.dart';
import 'features/exercices/exercices_screen.dart';
import 'features/lecon/lecon_screen.dart';
import 'features/installation/installation_screen.dart';
import 'features/liaison/lier_screen.dart';
import 'features/matiere/matiere_screen.dart';
import 'features/projection/projection_screen.dart';
import 'features/recherche/recherche_screen.dart';
import 'features/revision/cartes_screen.dart';
import 'features/revision/outils_cartes.dart';
import 'features/schemas/schemas_screen.dart';
import 'features/suivi/suivi_screen.dart';
import 'features/validation/validation_screen.dart';

/// Routes de l'application. Les adresses fonctionnent aussi sur le web :
///   /                               accueil (classes et matières)
///   /recherche?classe=1             recherche d'une leçon dans une classe (D47)
///   /classe/1/matiere/5             chapitres d'une matière
///   /lecon/12                       une leçon
///   /lecon/12/exercices             ses exercices
///   /lecon/12/reviser               « Interroge-moi » : cartes de révision (D35),
///                                   `?mode=parent` pour faire réciter un enfant
///   /lecon/12/projection            mode projection, partie par partie (D35)
///   /lecon/12/schemas               ses schémas : ajout, retrait (rédacteurs)
///   /lecon/12/correction            texte de sa correction en cours (rédacteurs, D33)
///   /lecon/12/versions              ses versions publiées (rédacteurs, D33)
///   /a-propos                       présentation, version, licences
///   /installer                      aide « Installer SamaClasse » (web, D48)
///   /compte                         espace parents : connexion, profils enfants
///   /lier                           téléphone d'un enfant : code du parent (D32)
///   /suivi                          suivi de mes enfants (parents connectés)
///   /enseignant/reglages            matières et classes de l'enseignant (D49)
///   /enseignant/programme?matiere=5&classe=1
///                                   programme à cocher (classe : celle de
///                                   l'enseignant, sur cet appareil)
///   /validation                     leçons à vérifier et publication (rédacteurs)
///
/// [emplacementInitial] sert aux tests (ouvrir directement `/lecon/1`, comme
/// une adresse tapée sur le web) ; l'application démarre toujours sur `/`.
GoRouter creerRouteur({String emplacementInitial = '/'}) => GoRouter(
      initialLocation: emplacementInitial,
      routes: [
        GoRoute(
          path: '/',
          builder: (context, state) => const AiguillageAccueil(),
          routes: [
            GoRoute(path: 'a-propos', builder: (context, state) => const AProposScreen()),
            GoRoute(path: 'installer', builder: (context, state) => const InstallationScreen()),
            GoRoute(
              path: 'recherche',
              builder: (context, state) =>
                  RechercheScreen(classeId: int.tryParse(state.uri.queryParameters['classe'] ?? '')),
            ),
            GoRoute(path: 'compte', builder: (context, state) => const CompteScreen()),
            GoRoute(path: 'lier', builder: (context, state) => const LierScreen()),
            GoRoute(path: 'suivi', builder: (context, state) => const SuiviScreen()),
            GoRoute(path: 'enseignant/reglages', builder: (context, state) => const ReglagesEnseignantScreen()),
            GoRoute(
              path: 'enseignant/programme',
              builder: (context, state) => ProgrammeScreen(
                matiereId: int.tryParse(state.uri.queryParameters['matiere'] ?? ''),
                classeId: int.tryParse(state.uri.queryParameters['classe'] ?? ''),
              ),
            ),
            GoRoute(path: 'validation', builder: (context, state) => const ValidationScreen()),
            // Emploi du temps d'un enfant (D44). Prénom et classe dans l'adresse :
            // l'écran s'affiche sans relire le profil, même hors connexion.
            GoRoute(
              path: 'emploi-du-temps/:enfantId',
              builder: (context, state) {
                final enfantId = int.tryParse(state.pathParameters['enfantId'] ?? '');
                if (enfantId == null) return const PageIntrouvable();
                final prenom = state.uri.queryParameters['prenom']?.trim();
                return EmploiDuTempsScreen(
                  enfantId: enfantId,
                  prenom: prenom == null || prenom.isEmpty ? 'ton enfant' : prenom,
                  classeId: int.tryParse(state.uri.queryParameters['classe'] ?? ''),
                );
              },
              routes: [
                // Saisie par le parent (D44, étape 4).
                GoRoute(
                  path: 'modifier',
                  builder: (context, state) {
                    final enfantId = int.tryParse(state.pathParameters['enfantId'] ?? '');
                    if (enfantId == null) return const PageIntrouvable();
                    final prenom = state.uri.queryParameters['prenom']?.trim();
                    return SaisieEmploiScreen(
                      enfantId: enfantId,
                      prenom: prenom == null || prenom.isEmpty ? 'votre enfant' : prenom,
                      classeId: int.tryParse(state.uri.queryParameters['classe'] ?? ''),
                    );
                  },
                ),
              ],
            ),
            GoRoute(
              path: 'classe/:classeId/matiere/:matiereId',
              builder: (context, state) {
                final classeId = int.tryParse(state.pathParameters['classeId'] ?? '');
                final matiereId = int.tryParse(state.pathParameters['matiereId'] ?? '');
                if (classeId == null || matiereId == null) return const PageIntrouvable();
                return MatiereScreen(classeId: classeId, matiereId: matiereId);
              },
            ),
            GoRoute(
              path: 'lecon/:leconId',
              builder: (context, state) {
                final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                if (id == null) return const PageIntrouvable();
                return LeconScreen(leconId: id);
              },
              routes: [
                GoRoute(
                  path: 'exercices',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    final lecon = state.extra is Lecon ? state.extra as Lecon : null;
                    return ExercicesScreen(leconId: id, lecon: lecon?.id == id ? lecon : null);
                  },
                ),
                GoRoute(
                  path: 'reviser',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    // Mode dans l'adresse (valable sur le web) : un lien
                    // depuis « Suivi » ouvre directement le mode parent.
                    return CartesScreen(
                      leconId: id,
                      mode: ModeCartes.depuisAdresse(state.uri.queryParameters['mode']),
                    );
                  },
                ),
                GoRoute(
                  path: 'projection',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    return ProjectionScreen(leconId: id);
                  },
                ),
                GoRoute(
                  path: 'correction',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    return CorrectionScreen(leconId: id);
                  },
                ),
                GoRoute(
                  path: 'versions',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    return VersionsScreen(leconId: id);
                  },
                ),
                GoRoute(
                  path: 'schemas',
                  builder: (context, state) {
                    final id = int.tryParse(state.pathParameters['leconId'] ?? '');
                    if (id == null) return const PageIntrouvable();
                    return SchemasScreen(leconId: id);
                  },
                ),
              ],
            ),
          ],
        ),
      ],
      errorBuilder: (context, state) => const PageIntrouvable(),
    );

class PageIntrouvable extends StatelessWidget {
  const PageIntrouvable({super.key});

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            Padding(padding: EdgeInsets.fromLTRB(12, 8, 12, 0), child: LienRetour(libelle: 'Mes cours')),
            Expanded(
              child: MessageVide(
                titre: 'Page introuvable',
                texte: 'Cette adresse ne correspond à aucune page de SamaClasse.',
              ),
            ),
          ],
        ),
      ),
    );
  }
}
