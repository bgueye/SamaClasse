// Choix de la classe à l'accueil avec tout le cursus (D40) : regroupement
// par cycle et par année (logique pure), puis bouton et fenêtre de choix
// dans la vraie application, sur téléphone à 200 % et sur le web large.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/accueil/choix_classe.dart';

import '../outils/faux_depot.dart';

Classe _classe(int id, String libelle, String cycle, int ordre) =>
    Classe(id: id, code: 'c$id', libelle: libelle, cycle: cycle, ordre: ordre);

Map<String, Object?> _ligne(int id, String libelle, String cycle, int ordre) =>
    {'id': id, 'code': 'c$id', 'libelle': libelle, 'cycle': cycle, 'ordre': ordre};

/// Le jeu enregistré (4ème = 1, Seconde L = 2) avec d'autres classes du
/// cursus, triées comme le serveur (ordre puis libellé). Les classes
/// ajoutées n'ont pas encore de matière.
Map<String, dynamic> _cursus() => {
      ...donneesReelles,
      'classes': [
        _ligne(10, '6ème', 'moyen', 7),
        _ligne(11, '5ème', 'moyen', 8),
        _ligne(1, '4ème', 'moyen', 9),
        _ligne(12, '3ème', 'moyen', 10),
        _ligne(2, 'Seconde L', 'secondaire', 11),
        _ligne(13, 'Seconde S', 'secondaire', 11),
        _ligne(14, 'Première L1', 'secondaire', 12),
        _ligne(15, 'Première S1', 'secondaire', 12),
        _ligne(16, 'Terminale L1', 'secondaire', 13),
        _ligne(17, 'Terminale S1', 'secondaire', 13),
      ],
    };

void main() {
  group('regrouperClasses', () {
    test('par cycle puis par année, dans l’ordre reçu', () {
      final groupes = regrouperClasses([
        _classe(1, '4ème', 'moyen', 9),
        _classe(12, '3ème', 'moyen', 10),
        _classe(2, 'Seconde L', 'secondaire', 11),
        _classe(13, 'Seconde S', 'secondaire', 11),
        _classe(14, 'Première L1', 'secondaire', 12),
      ]);
      expect(groupes.map((g) => g.titre), ['Collège', 'Lycée']);
      expect(groupes[0].annees.map((a) => a.map((c) => c.libelle).toList()), [
        ['4ème'],
        ['3ème'],
      ]);
      expect(groupes[1].annees.map((a) => a.map((c) => c.libelle).toList()), [
        ['Seconde L', 'Seconde S'],
        ['Première L1'],
      ]);
    });

    test('deux séries de même année regroupées même si elles ne se suivent pas', () {
      final groupes = regrouperClasses([
        _classe(2, 'Seconde L', 'secondaire', 11),
        _classe(14, 'Première L1', 'secondaire', 12),
        _classe(13, 'Seconde S', 'secondaire', 11),
      ]);
      expect(groupes.single.annees.first.map((c) => c.libelle), ['Seconde L', 'Seconde S']);
    });

    test('noms des cycles', () {
      expect(libelleCycle('elementaire'), 'Élémentaire');
      expect(libelleCycle('moyen'), 'Collège');
      expect(libelleCycle('secondaire'), 'Lycée');
      expect(libelleCycle('autre'), 'autre');
    });

    test('aucune classe : aucun groupe', () {
      expect(regrouperClasses(const []), isEmpty);
    });
  });

  group('Accueil avec tout le cursus', () {
    testWidgets('deux classes : toujours les segments', (tester) async {
      await lancerApp(tester, depot: FauxDepot());
      await tester.pumpAndSettle();
      expect(find.text('Seconde L'), findsOneWidget);
      expect(find.text('Changer de classe'), findsNothing);
    });

    testWidgets('bouton « Changer de classe », fenêtre par cycle, choix retenu', (tester) async {
      final preferences = FaussesPreferences();
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      // Le serveur met la 6ème en premier, mais rien n'est retenu : première classe.
      expect(find.text('Tes matières en 6ème'), findsOneWidget);
      expect(find.bySemanticsLabel('Classe : 6ème. Changer de classe'), findsOneWidget);

      await tester.tap(find.text('Changer de classe'));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsOneWidget);
      expect(find.text('COLLÈGE'), findsOneWidget);
      expect(find.text('LYCÉE'), findsOneWidget);
      // La classe actuelle est cochée (pas seulement colorée).
      expect(find.byIcon(Icons.check_rounded), findsOneWidget);

      await tester.tap(find.text('Seconde L'));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsNothing);
      expect(find.text('Tes matières en Seconde L'), findsOneWidget);
      expect(find.text('Économie'), findsOneWidget);
      expect(preferences.classe, 2);
    });

    testWidgets('fermer la fenêtre sans choisir ne change rien', (tester) async {
      final preferences = FaussesPreferences(classe: 1);
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Changer de classe'));
      await tester.pumpAndSettle();
      await tester.tapAt(const Offset(195, 20)); // au-dessus de la fenêtre
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsNothing);
      expect(find.text('Tes matières en 4ème'), findsOneWidget);
      expect(preferences.classe, 1);
    });

    testWidgets('classe sans programme : « Pas encore de matière »', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: FaussesPreferences(classe: 17));
      await tester.pumpAndSettle();
      expect(find.text('Tes matières en Terminale S1'), findsOneWidget);
      expect(find.text('Pas encore de matière'), findsOneWidget);
    });

    testWidgets('téléphone à 200 % : bouton et fenêtre sans débordement', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: FaussesPreferences(classe: 1), echelleTexte: 2);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Changer de classe'));
      await tester.pumpAndSettle();
      // La fenêtre défile : la dernière classe est atteignable.
      await tester.scrollUntilVisible(find.text('Terminale S1'), 100, scrollable: find.byType(Scrollable).last);
      await tester.tap(find.text('Terminale S1'));
      await tester.pumpAndSettle();
      expect(find.text('Tes matières en Terminale S1'), findsOneWidget);
    });

    testWidgets('web large : bouton et fenêtre', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), taille: tailleWeb);
      await tester.pumpAndSettle();
      await tester.tap(find.text('Changer de classe'));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsOneWidget);
    });
  });
}
