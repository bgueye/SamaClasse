// « Leçons à vérifier » (phase 4) : logique pure, puis l'écran sur la vraie
// application avec une fausse rédaction qui reproduit les règles de la base.

import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/validation/outils_validation.dart';
import 'package:supabase_flutter/supabase_flutter.dart' show PostgrestException;

import '../outils/faux_depot.dart';

LeconAVerifier _lecon(int id, String titre, List<String> points,
        {String classe = '4ème', int ordre = 9, String matiere = 'SVT', String? artefact}) =>
    LeconAVerifier(
      id: id,
      titre: titre,
      classe: classe,
      ordreClasse: ordre,
      matiere: matiere,
      matiereSlug: 'svt',
      points: points,
      artefactUrl: artefact,
    );

PointLeve _leve(int id, int leconId, String point) =>
    PointLeve(id: id, leconId: leconId, point: point, leveLe: DateTime(2026, 11, 15));

final _digestion = _lecon(2, 'La digestion et l’absorption', ['Étapes gastrique et intestinale ?', 'Origine des exercices ?']);
final _ecosysteme = _lecon(10, 'La structure d’un écosystème', ['Peuplement animal à rédiger.'],
    classe: 'Seconde L', ordre: 11);

/// Touche le point [texte], écrit [reponse] dans la fenêtre « Lever ce
/// point » et valide.
Future<void> _lever(WidgetTester tester, String texte, {String reponse = ''}) async {
  await tester.tap(find.text(texte));
  await tester.pumpAndSettle();
  expect(find.text('Lever ce point'), findsOneWidget);
  if (reponse.isNotEmpty) await tester.enterText(find.byType(TextField), reponse);
  await tester.tap(find.text('Lever le point'));
  await tester.pumpAndSettle();
}

void main() {
  group('classe d’une leçon pour les rédacteurs (D42)', () {
    Map<String, dynamic> chapitre(String programme, List<(String, int)> classes) => {
          'matieres': {'nom': 'Mathématiques', 'slug': 'mathematiques'},
          'programmes': {
            'libelle': programme,
            'classes_programmes': [
              for (final (libelle, ordre) in classes) {'classes': {'libelle': libelle, 'ordre': ordre}},
            ],
          },
        };

    test('programme d’une seule classe : la classe', () {
      expect(classeDuChapitre(chapitre('Mathématiques, 4ème', [('4ème', 9)]), 'Mathématiques'), ('4ème', 9));
    });

    test('programme partagé : son libellé sans la matière, la plus petite année', () {
      final c = chapitre('Mathématiques, Terminale S1 et S3', [('Terminale S3', 13), ('Terminale S1', 13)]);
      expect(classeDuChapitre(c, 'Mathématiques'), ('Terminale S1 et S3', 13));
    });

    test('ancienne forme (classe du chapitre) encore comprise', () {
      expect(
        classeDuChapitre({'classes': {'libelle': 'Seconde L', 'ordre': 11}}, 'Histoire'),
        ('Seconde L', 11),
      );
    });

    test('LeconAVerifier lue avec la nouvelle forme', () {
      final l = LeconAVerifier.fromJson({
        'id': 7,
        'titre': 'Les vecteurs',
        'points_a_verifier': ['Un point ?'],
        'artefact_url': null,
        'chapitres': chapitre('Mathématiques, Seconde L', [('Seconde L', 11)]),
      });
      expect(libelleClasseMatiere(l), 'Seconde L, Mathématiques');
      expect(l.ordreClasse, 11);
    });
  });


  group('Réponses aux points', () {
    test('une question finit par « ? »', () {
      expect(estQuestion('Les exercices viennent-ils du cahier ?'), isTrue);
      expect(estQuestion('Les exercices viennent-ils du cahier ?  '), isTrue);
      expect(estQuestion('Climat guinéen complété.'), isFalse);
    });

    test('réponse obligatoire pour une question, facultative sinon', () {
      expect(erreurReponse('Viennent-ils du cahier ?', '  '), isNotNull);
      expect(erreurReponse('Viennent-ils du cahier ?', 'Oui, page 12.'), isNull);
      expect(erreurReponse('Climat complété.', ''), isNull);
      expect(erreurReponse('Climat complété.', 'x' * 501), isNotNull);
      expect(nettoyerReponse('  Oui.  '), 'Oui.');
      expect(nettoyerReponse('   '), isNull);
    });
  });

  group('Logique pure', () {
    test('points restants : comparés au texte, leçon par leçon', () {
      final leves = [_leve(1, 2, 'Origine des exercices ?'), _leve(2, 10, 'Origine des exercices ?')];
      expect(pointsRestants(_digestion, leves), ['Étapes gastrique et intestinale ?']);
      expect(pointsRestants(_ecosysteme, leves), ['Peuplement animal à rédiger.']);
    });

    test('pastille', () {
      expect(libellePastille(0), 'Prête');
      expect(libellePastille(1), '1 point');
      expect(libellePastille(4), '4 points');
    });

    test('résumé accordé', () {
      expect(resumeValidation([], []), 'Aucune leçon n’attend ta relecture pour l’instant.');
      expect(resumeValidation([_digestion, _ecosysteme], []),
          startsWith('2 leçons attendent ta relecture, 3 points à lever avec les cahiers.'));
      expect(resumeValidation([_ecosysteme], []), startsWith('1 leçon attend ta relecture, 1 point à lever'));
      expect(resumeValidation([_ecosysteme], [_leve(1, 10, 'Peuplement animal à rédiger.')]),
          startsWith('1 leçon attend ta relecture, tous les points sont levés.'));
    });

    test('tri : classe, puis matière, puis titre', () {
      final histoire = _lecon(6, 'L’Afrique de l’Ouest', [], matiere: 'Géographie');
      expect(trierLecons([_ecosysteme, _digestion, histoire]).map((l) => l.id), [6, 2, 10]);
    });

    test('messages d’erreur', () {
      expect(messageErreurRedaction(const PostgrestException(message: 'Il reste 1 point(s) à vérifier.', code: 'P0001')),
          'Il reste 1 point(s) à vérifier.');
      expect(messageErreurRedaction(const PostgrestException(message: 'denied', code: '42501')), contains('droits de rédacteur'));
      expect(messageErreurRedaction(const SocketException('réseau')), contains('Pas de connexion'));
    });

    test('lecture d’une ligne de la base', () {
      final l = LeconAVerifier.fromJson({
        'id': 2,
        'titre': 'La digestion',
        'points_a_verifier': ['a', 'b'],
        'artefact_url': 'https://claude.ai/artifact/x',
        'chapitres': {
          'classes': {'libelle': '4ème', 'ordre': 9},
          'matieres': {'nom': 'SVT', 'slug': 'svt'},
        },
      });
      expect((l.classe, l.ordreClasse, l.matiere, l.artefactUrl), ('4ème', 9, 'SVT', 'https://claude.ai/artifact/x'));
      expect(l.points, ['a', 'b']);
      expect(libelleClasseMatiere(l), '4ème, SVT');
    });
  });

  group('Écran', () {
    FauxCompte connecte() => FauxCompte(connecte: 'redacteur@exemple.sn');

    testWidgets('sans connexion : réservé aux rédacteurs', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/validation');
      await tester.pumpAndSettle();
      expect(find.text('Réservé aux rédacteurs'), findsOneWidget);
      expect(find.text('Aller à l’espace parents'), findsOneWidget);
    });

    testWidgets('compte non rédacteur : réservé, et aucun accès visible ailleurs', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), chemin: '/validation');
      await tester.pumpAndSettle();
      expect(find.text('Réservé aux rédacteurs'), findsOneWidget);

      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), chemin: '/compte');
      await tester.pumpAndSettle();
      expect(find.text('Leçons à vérifier'), findsNothing);
    });

    testWidgets('lever les points, puis publier', (tester) async {
      final redaction = FausseRedaction(redacteur: true, lecons: [_digestion, _ecosysteme]);
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      expect(find.textContaining('2 leçons attendent ta relecture, 3 points'), findsOneWidget);
      expect(find.text('2 points'), findsOneWidget);
      expect(find.text('4ème, SVT'), findsOneWidget);

      await tester.tap(find.text('La digestion et l’absorption'));
      await tester.pumpAndSettle();
      expect(find.text('Coche tous les points pour publier'), findsOneWidget);
      // Bouton inactif tant qu'il reste des points.
      expect(tester.widget<FilledButton>(find.widgetWithText(FilledButton, 'Coche tous les points pour publier')).onPressed, isNull);

      await _lever(tester, 'Étapes gastrique et intestinale ?', reponse: 'Non : III raccourci dans l’artefact.');
      expect(find.text('1 point'), findsNWidgets(2), reason: 'cette leçon et l’autre');
      expect(find.text('Ta réponse : Non : III raccourci dans l’artefact.'), findsOneWidget);
      await _lever(tester, 'Origine des exercices ?', reponse: 'Ils viennent du cahier.');
      expect(redaction.leves.map((p) => p.point), ['Étapes gastrique et intestinale ?', 'Origine des exercices ?']);
      expect(redaction.leves.map((p) => p.commentaire), ['Non : III raccourci dans l’artefact.', 'Ils viennent du cahier.']);
      expect(find.text('Prête'), findsOneWidget);

      await tester.tap(find.text('Publier la leçon'));
      await tester.pumpAndSettle();
      expect(find.text('Publier « La digestion et l’absorption » ?'), findsOneWidget);
      await tester.tap(find.widgetWithText(FilledButton, 'Publier'));
      await tester.pumpAndSettle();

      expect(redaction.publiees, [2]);
      expect(find.text('Publiée'), findsOneWidget);
      expect(find.text('Leçon publiée'), findsOneWidget);
      expect(find.textContaining('est publiée. Les élèves la verront'), findsOneWidget);
      expect(find.textContaining('1 leçon attend ta relecture'), findsOneWidget);
    });

    testWidgets('décocher annule le point (avant publication)', (tester) async {
      final redaction = FausseRedaction(
        redacteur: true,
        lecons: [_ecosysteme],
        leves: [_leve(7, 10, 'Peuplement animal à rédiger.')],
      );
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      await tester.tap(find.text('La structure d’un écosystème'));
      await tester.pumpAndSettle();
      expect(find.text('Publier la leçon'), findsOneWidget);

      await tester.tap(find.text('Peuplement animal à rédiger.'));
      await tester.pumpAndSettle();
      expect(redaction.leves, isEmpty);
      expect(find.text('Coche tous les points pour publier'), findsOneWidget);
    });

    testWidgets('erreur en levant un point : message, case inchangée', (tester) async {
      final redaction = FausseRedaction(redacteur: true, lecons: [_ecosysteme])..pannes['lever'] = 1;
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      await tester.tap(find.text('La structure d’un écosystème'));
      await tester.pumpAndSettle();
      await _lever(tester, 'Peuplement animal à rédiger.');
      expect(find.textContaining('Pas de connexion'), findsOneWidget);
      expect(redaction.leves, isEmpty);
      expect(tester.widget<CheckboxListTile>(find.byType(CheckboxListTile)).value, isFalse);
    });

    testWidgets('question sans réponse : refusée, la fenêtre reste ouverte', (tester) async {
      final redaction = FausseRedaction(redacteur: true, lecons: [_digestion]);
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      await tester.tap(find.text('La digestion et l’absorption'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Origine des exercices ?'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Lever le point'));
      await tester.pumpAndSettle();
      expect(find.text('Écris ta réponse à cette question pour lever le point.'), findsOneWidget);
      expect(redaction.leves, isEmpty);

      // « Annuler » ferme sans rien lever.
      await tester.tap(find.text('Annuler'));
      await tester.pumpAndSettle();
      expect(find.text('Lever ce point'), findsNothing);
      expect(redaction.leves, isEmpty);
    });

    testWidgets('annuler un point qui a une réponse demande confirmation', (tester) async {
      final redaction = FausseRedaction(
        redacteur: true,
        lecons: [_ecosysteme],
        leves: [
          PointLeve(
            id: 7,
            leconId: 10,
            point: 'Peuplement animal à rédiger.',
            leveLe: DateTime(2026, 11, 15),
            commentaire: 'Partie rédigée à partir du cahier.',
          ),
        ],
      );
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      await tester.tap(find.text('La structure d’un écosystème'));
      await tester.pumpAndSettle();
      expect(find.text('Ta réponse : Partie rédigée à partir du cahier.'), findsOneWidget);

      await tester.tap(find.text('Peuplement animal à rédiger.'));
      await tester.pumpAndSettle();
      expect(find.text('Annuler ce point ?'), findsOneWidget);
      await tester.tap(find.text('Garder'));
      await tester.pumpAndSettle();
      expect(redaction.leves, hasLength(1));

      await tester.tap(find.text('Peuplement animal à rédiger.'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Annuler le point'));
      await tester.pumpAndSettle();
      expect(redaction.leves, isEmpty);
    });

    testWidgets('chargement en erreur, puis « Réessayer »', (tester) async {
      final redaction = FausseRedaction(redacteur: true, lecons: [_ecosysteme])..pannes['lecons'] = 1;
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation');
      await tester.pumpAndSettle();
      expect(find.text('Réessayer'), findsOneWidget);
      await tester.tap(find.text('Réessayer'));
      await tester.pumpAndSettle();
      expect(find.text('La structure d’un écosystème'), findsOneWidget);
    });

    testWidgets('rien à vérifier', (tester) async {
      await lancerApp(tester,
          depot: FauxDepot(), compte: connecte(), redaction: FausseRedaction(redacteur: true), chemin: '/validation');
      await tester.pumpAndSettle();
      expect(find.text('Rien à vérifier'), findsOneWidget);
    });

    testWidgets('rédacteur : accès depuis l’espace parents et depuis le suivi', (tester) async {
      final redaction = FausseRedaction(redacteur: true, lecons: [_ecosysteme]);
      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/compte');
      await tester.pumpAndSettle();
      // Compte rédacteur sans profil enfant : le bouton est là quand même.
      await tester.tap(find.text('Leçons à vérifier'));
      await tester.pumpAndSettle();
      expect(find.text('La structure d’un écosystème'), findsOneWidget);

      await lancerApp(tester, depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/suivi');
      await tester.pumpAndSettle();
      await tester.tap(find.byTooltip('Leçons à vérifier'));
      await tester.pumpAndSettle();
      expect(find.text('La structure d’un écosystème'), findsOneWidget);
    });

    group('pas de débordement à 200 %', () {
      for (final (nom, taille) in [('téléphone', tailleTelephone), ('web large', tailleWeb)]) {
        testWidgets(nom, (tester) async {
          final redaction = FausseRedaction(redacteur: true, lecons: [
            _lecon(6, 'L’Afrique de l’Ouest : étude de situation', [
              '6 000 km d’ouest en est : chiffre qui paraît trop élevé (plutôt 3 500 à 4 000 km). Vérifier.',
              'Latitudes absentes du cahier.',
            ], matiere: 'Géographie', artefact: 'https://claude.ai/artifact/x'),
            _ecosysteme,
          ]);
          await lancerApp(tester,
              depot: FauxDepot(), compte: connecte(), redaction: redaction, chemin: '/validation', taille: taille, echelleTexte: 2);
          await tester.pumpAndSettle();
          // À 200 %, la liste commence sous le bas de l'écran.
          final titre = find.text('L’Afrique de l’Ouest : étude de situation');
          await tester.scrollUntilVisible(titre, 200, scrollable: find.byType(Scrollable).first);
          await tester.ensureVisible(titre);
          await tester.pumpAndSettle();
          await tester.tap(titre);
          await tester.pumpAndSettle();
          await tester.scrollUntilVisible(find.text('Ouvrir la leçon pour la corriger'), 200,
              scrollable: find.byType(Scrollable).first);
          expect(find.text('Ouvrir la leçon pour la corriger'), findsOneWidget);
        });
      }
    });
  });
}
