// Accueil en pile de cahiers (D47) : ordre des matières, compteurs de
// leçons lues, dernière leçon, écran large. Les quatre états sont dans
// ecrans_test.dart, la première ouverture dans choix_classe_test.dart.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/accueil/outils_accueil.dart';

import '../outils/faux_depot.dart';

MatiereDeClasse _matiere(String slug, {int id = 1, int lecons = 0}) =>
    MatiereDeClasse(classeId: 1, matiereId: id, slug: slug, nom: slug, nbChapitres: 5, nbLecons: lecons);

const _derniere = DerniereLecon(
  id: 1,
  titre: 'La traite négrière : naissance, mécanisme et évolution',
  matiere: 'Sciences physiques',
  matiereSlug: 'sciences-physiques',
  classe: '4ème',
);

void main() {
  group('ordonnerMatieres', () {
    test('mathématiques et français d’abord, quel que soit l’ordre reçu', () {
      final slugs = ordonnerMatieres([
        _matiere('anglais'),
        _matiere('francais'),
        _matiere('histoire'),
        _matiere('mathematiques'),
      ]).map((m) => m.slug);
      expect(slugs, ['mathematiques', 'francais', 'histoire', 'anglais']);
    });

    test('matières inconnues à la fin, dans l’ordre reçu', () {
      final slugs = ordonnerMatieres([_matiere('zoologie'), _matiere('arabe'), _matiere('svt')]).map((m) => m.slug);
      expect(slugs, ['svt', 'zoologie', 'arabe']);
    });
  });

  test('detailCahier : accords et leçons lues', () {
    expect(detailCahier(_matiere('svt')), 'Pas encore de leçon');
    expect(detailCahier(_matiere('svt', lecons: 1)), '1 leçon');
    expect(detailCahier(_matiere('svt', lecons: 17)), '17 leçons');
    expect(detailCahier(_matiere('svt', lecons: 17), lues: 1), '1 lue sur 17');
    expect(detailCahier(_matiere('svt', lecons: 17), lues: 6), '6 lues sur 17');
  });

  test('compterLues : seulement les leçons de ces chapitres', () {
    Chapitre chapitre(List<int> lecons) => Chapitre.fromJson({
          'id': lecons.first,
          'numero': 1,
          'titre': 'Chapitre',
          'partie': null,
          'statut': 'officiel',
          'remarque': null,
          'lecons': [
            for (final id in lecons) {'id': id, 'numero': 1, 'titre': 'Leçon $id'},
          ],
        });
    expect(compterLues([chapitre([1, 2]), chapitre([3])], {2, 3, 99}), 2);
    expect(compterLues([chapitre([1])], const {}), 0);
  });

  testWidgets('lire une leçon met à jour son cahier au retour', (tester) async {
    final preferences = FaussesPreferences(classe: 1);
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences);
    await tester.pumpAndSettle();
    expect(find.text('1 leçon'), findsOneWidget);

    await tester.ensureVisible(find.text('Sciences physiques'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Sciences physiques'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Introduction aux sciences physiques'));
    await tester.pumpAndSettle();
    expect(preferences.lues, {1});

    await tester.tap(find.byIcon(Icons.chevron_left_rounded).last);
    await tester.pumpAndSettle();
    await tester.tap(find.text('Mes cours'));
    await tester.pumpAndSettle();
    expect(find.text('1 lue sur 1'), findsOneWidget);
    expect(find.text('Tu en étais là : Sciences physiques, 4ème'), findsOneWidget);
  });

  testWidgets('leçons lues illisibles : les cahiers restent, sans compteur', (tester) async {
    final preferences = FaussesPreferences(classe: 1)..lues.add(1);
    await lancerApp(tester, depot: FauxDepot()..pannes['chapitres'] = 1, preferences: preferences);
    await tester.pumpAndSettle();
    expect(find.text('1 leçon'), findsOneWidget);
    expect(find.text('Impossible de charger'), findsNothing);
  });

  testWidgets('téléphone : deux cahiers par ligne ; écran large : reprise à gauche', (tester) async {
    final preferences = FaussesPreferences(classe: 1, derniere: _derniere);
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: const Size(360, 2000));
    await tester.pumpAndSettle();
    final maths = tester.getTopLeft(find.text('Mathématiques'));
    final francais = tester.getTopLeft(find.text('Français'));
    expect(francais.dy, maths.dy);
    expect(francais.dx, greaterThan(maths.dx));

    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: tailleWeb);
    await tester.pumpAndSettle();
    expect(tester.getTopLeft(find.text('Tes cahiers')).dx, greaterThan(tester.getTopRight(find.text('M’exercer')).dx));
  });

  for (final (nom, taille) in [('téléphone', const Size(360, 5000)), ('web large', tailleWeb)]) {
    testWidgets('accueil complet à 200 % sans débordement : $nom', (tester) async {
      await lancerApp(
        tester,
        depot: FauxDepot(),
        preferences: FaussesPreferences(
          classe: 2,
          derniere: _derniere,
          enfant: const EnfantActif(id: 1, prenom: 'Aminata Fatou Bintou'),
        )..lues.add(1),
        taille: taille,
        echelleTexte: 2,
      );
      await tester.pumpAndSettle();
      expect(find.text('Tes cahiers'), findsOneWidget);
    });
  }

  testWidgets('cibles tactiles assez grandes et nommées', (tester) async {
    await lancerApp(tester, depot: FauxDepot(), preferences: FaussesPreferences(classe: 1, derniere: _derniere));
    await tester.pumpAndSettle();
    await expectLater(tester, meetsGuideline(iOSTapTargetGuideline));
    await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
  });
}
