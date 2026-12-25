// Recherche d'une leçon (D47) : logique pure, puis écran et ses états.

import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/recherche/outils_recherche.dart';

import '../outils/faux_depot.dart';

EntreeRecherche _entree(int id, String titre, {String matiere = 'Histoire', String chapitre = '', int? exercices}) =>
    EntreeRecherche(
      lecon: LeconResume(id: id, numero: 1, titre: titre, nbExercices: exercices),
      matiere: MatiereDeClasse(classeId: 1, matiereId: 1, slug: 'x', nom: matiere, nbChapitres: 1, nbLecons: 1),
      chapitre: chapitre,
    );

final _entrees = [
  _entree(1, 'La traite négrière : naissance, mécanisme et évolution'),
  _entree(2, 'L’Afrique au XVIe siècle', chapitre: 'La traite et ses origines'),
  _entree(3, 'La traite au Sénégal'),
  _entree(4, 'Triangle rectangle : cercle circonscrit', matiere: 'Mathématiques'),
  _entree(5, 'Médiatrices, hauteurs et bissectrices d’un triangle', matiere: 'Mathématiques'),
  _entree(6, 'Le cœur et la circulation', matiere: 'SVT'),
];

List<int> _ids(String demande) => [for (final e in chercherLecons(_entrees, demande)) e.lecon.id];

void main() {
  group('chercherLecons', () {
    test('titre d’abord, puis chapitre, dans l’ordre du programme', () => expect(_ids('traite'), [1, 3, 2]));
    test('sans accents ni majuscules', () => expect(_ids('SENEGAL'), [3]));
    test('pluriel ou singulier', () => expect(_ids('triangles'), [4, 5]));
    test('début de mot, pendant la frappe', () => expect(_ids('trian'), [4, 5]));
    test('tous les mots, sans les mots courants', () => expect(_ids('la traite au sénégal'), [3]));
    test('par matière', () => expect(_ids('mathématiques'), [4, 5]));
    test('matière et mot du titre', () => expect(_ids('maths triangle'), [4, 5]));
    test('« œ » écrit « oe »', () => expect(_ids('coeur'), [6]));
    test('rien à chercher', () {
      expect(_ids(''), isEmpty);
      expect(_ids(' ?! '), isEmpty);
    });
    test('aucun résultat', () => expect(_ids('volcan'), isEmpty));
  });

  test('detailResultat', () {
    expect(detailResultat(_entree(1, 'x', exercices: 5)), 'Histoire, 5 exercices');
    expect(detailResultat(_entree(1, 'x', exercices: 1)), 'Histoire, 1 exercice');
    expect(detailResultat(_entree(1, 'x')), 'Histoire');
  });

  group('Écran', () {
    testWidgets('de l’accueil à la leçon', (tester) async {
      await lancerApp(tester, depot: FauxDepot());
      await tester.pumpAndSettle();
      await tester.tap(find.text('Chercher une leçon de 4ème'));
      await tester.pumpAndSettle();
      expect(find.textContaining('marche aussi sans internet'), findsOneWidget);

      await tester.enterText(find.byType(TextField), 'physique');
      await tester.pumpAndSettle();
      expect(find.text('1 leçon en 4ème'), findsOneWidget);
      await tester.tap(find.text('Introduction aux sciences physiques'));
      await tester.pumpAndSettle();
      expect(find.text('À retenir'), findsWidgets);
    });

    testWidgets('aucun résultat, puis « Effacer »', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/recherche?classe=1');
      await tester.pumpAndSettle();
      await tester.enterText(find.byType(TextField), 'dinosaure');
      await tester.pumpAndSettle();
      expect(find.text('Aucune leçon trouvée en 4ème'), findsOneWidget);
      await tester.tap(find.byTooltip('Effacer'));
      await tester.pumpAndSettle();
      expect(find.textContaining('marche aussi sans internet'), findsOneWidget);
    });

    testWidgets('chargement, erreur, « Réessayer »', (tester) async {
      final depot = FauxDepot()
        ..attente = Completer<void>()
        // L'accueil, construit dessous, demande aussi les matières.
        ..pannes['matieres'] = 2;
      await lancerApp(tester, depot: depot, chemin: '/recherche?classe=1');
      await tester.pump();
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      depot.attente!.complete();
      await tester.pumpAndSettle();
      expect(find.text('Impossible de charger'), findsOneWidget);
      await tester.tap(find.text('Réessayer'));
      await tester.pumpAndSettle();
      expect(find.textContaining('marche aussi sans internet'), findsOneWidget);
    });

    testWidgets('classe sans leçon publiée', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/recherche?classe=2');
      await tester.pumpAndSettle();
      expect(find.text('Pas encore de leçon'), findsOneWidget);
    });

    for (final (nom, taille, echelle) in [('téléphone à 200 %', const Size(360, 640), 2.0), ('web large', tailleWeb, 1.0)]) {
      testWidgets('sans débordement : $nom', (tester) async {
        await lancerApp(tester, depot: FauxDepot(), chemin: '/recherche', taille: taille, echelleTexte: echelle);
        await tester.pumpAndSettle();
        await tester.enterText(find.byType(TextField), 'physique');
        await tester.pumpAndSettle();
        expect(find.text('1 leçon en 4ème'), findsOneWidget);
      });
    }
  });
}
