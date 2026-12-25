// Choix de la classe à l'accueil avec tout le cursus (D40) : regroupement
// par cycle, type d'enseignement, série et année (logique pure, D43), puis
// bouton, fenêtre et onglets dans la vraie application, sur téléphone à
// 200 % et sur le web large.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/accueil/choix_classe.dart';

import '../outils/faux_depot.dart';

Classe _classe(int id, String libelle, String cycle, int ordre, {String filiere = 'generale', String? serie}) =>
    Classe(id: id, code: 'c$id', libelle: libelle, cycle: cycle, ordre: ordre, filiere: filiere, serie: serie);

Map<String, Object?> _ligne(int id, String libelle, String cycle, int ordre,
        {String filiere = 'generale', String? serie}) =>
    {'id': id, 'code': 'c$id', 'libelle': libelle, 'cycle': cycle, 'ordre': ordre, 'filiere': filiere, 'serie': serie};

/// Les libellés d'un groupe de série, année par année.
List<List<String>> _annees(GroupeSerie s) => [for (final a in s.annees) a.map((c) => c.libelle).toList()];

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
        _ligne(2, 'Seconde L', 'secondaire', 11, serie: 'L'),
        _ligne(18, 'Seconde L-AR', 'secondaire', 11, filiere: 'franco_arabe', serie: 'L'),
        _ligne(13, 'Seconde S', 'secondaire', 11, serie: 'S'),
        _ligne(14, 'Première L1', 'secondaire', 12, serie: 'L'),
        _ligne(15, 'Première S1', 'secondaire', 12, serie: 'S'),
        _ligne(19, 'Première S1A', 'secondaire', 12, filiere: 'franco_arabe', serie: 'S'),
        _ligne(22, 'Première STEG', 'secondaire', 12, filiere: 'technique', serie: 'STEG'),
        _ligne(16, 'Terminale L1', 'secondaire', 13, serie: 'L'),
        _ligne(17, 'Terminale S1', 'secondaire', 13, serie: 'S'),
      ],
    };

void main() {
  group('regrouperClasses', () {
    test('collège : un seul type, sans série, par année', () {
      final groupes = regrouperClasses([
        _classe(1, '4ème', 'moyen', 9),
        _classe(12, '3ème', 'moyen', 10),
      ]);
      final college = groupes.single;
      expect(college.titre, 'Collège');
      expect(college.filieres.single.filiere, 'generale');
      expect(college.filieres.single.series.single.titre, isNull);
      expect(_annees(college.filieres.single.series.single), [
        ['4ème'],
        ['3ème'],
      ]);
    });

    test('lycée : par type, puis série, puis année', () {
      final groupes = regrouperClasses([
        _classe(1, '4ème', 'moyen', 9),
        _classe(2, 'Seconde L', 'secondaire', 11, serie: 'L'),
        _classe(18, 'Seconde L-AR', 'secondaire', 11, filiere: 'franco_arabe', serie: 'L'),
        _classe(13, 'Seconde S', 'secondaire', 11, serie: 'S'),
        _classe(20, 'Première L-AR', 'secondaire', 12, filiere: 'franco_arabe', serie: 'L'),
        _classe(14, 'Première L1', 'secondaire', 12, serie: 'L'),
        _classe(21, 'Première L2', 'secondaire', 12, serie: 'L'),
        _classe(15, 'Première S1', 'secondaire', 12, serie: 'S'),
      ]);
      expect(groupes.map((g) => g.titre), ['Collège', 'Lycée']);
      final lycee = groupes[1];
      expect(lycee.filieres.map((f) => f.titre), ['Général', 'Franco-arabe']);
      final general = lycee.filieres[0];
      expect(general.series.map((s) => s.titre), ['Série L', 'Série S']);
      expect(_annees(general.series[0]), [
        ['Seconde L'],
        ['Première L1', 'Première L2'],
      ]);
      expect(_annees(general.series[1]), [
        ['Seconde S'],
        ['Première S1'],
      ]);
      expect(_annees(lycee.filieres[1].series.single), [
        ['Seconde L-AR'],
        ['Première L-AR'],
      ]);
    });

    test('le général passe toujours en premier, même arrivé après', () {
      final groupes = regrouperClasses([
        _classe(18, 'Seconde L-AR', 'secondaire', 11, filiere: 'franco_arabe', serie: 'L'),
        _classe(30, 'Seconde STEG', 'secondaire', 11, filiere: 'technique', serie: 'STEG'),
        _classe(2, 'Seconde L', 'secondaire', 11, serie: 'L'),
      ]);
      expect(groupes.single.filieres.map((f) => f.filiere), ['generale', 'franco_arabe', 'technique']);
    });

    test('deux classes de même année regroupées même si elles ne se suivent pas', () {
      final groupes = regrouperClasses([
        _classe(14, 'Première L1', 'secondaire', 12, serie: 'L'),
        _classe(2, 'Seconde L', 'secondaire', 11, serie: 'L'),
        _classe(21, 'Première L2', 'secondaire', 12, serie: 'L'),
      ]);
      expect(_annees(groupes.single.filieres.single.series.single), [
        ['Première L1', 'Première L2'],
        ['Seconde L'],
      ]);
    });

    test('onglet de départ : le type de la classe actuelle', () {
      final lycee = regrouperClasses([
        _classe(2, 'Seconde L', 'secondaire', 11, serie: 'L'),
        _classe(19, 'Première S1A', 'secondaire', 12, filiere: 'franco_arabe', serie: 'S'),
      ]).single;
      expect(lycee.filiereDe(19), 'franco_arabe');
      expect(lycee.filiereDe(2), 'generale');
      // Classe d'un autre cycle : le premier type.
      expect(lycee.filiereDe(1), 'generale');
    });

    test('copie d’avant la migration : générale, sans série', () {
      final c = Classe.fromJson({'id': 2, 'code': '2nde-L', 'libelle': 'Seconde L', 'cycle': 'secondaire', 'ordre': 11});
      expect(c.filiere, 'generale');
      expect(c.serie, isNull);
      final groupes = regrouperClasses([c]);
      expect(groupes.single.filieres.single.series.single.titre, isNull);
    });

    test('noms des cycles et des types', () {
      expect(libelleCycle('elementaire'), 'Élémentaire');
      expect(libelleCycle('moyen'), 'Collège');
      expect(libelleCycle('secondaire'), 'Lycée');
      expect(libelleCycle('autre'), 'autre');
      expect(libelleFiliere('generale'), 'Général');
      expect(libelleFiliere('franco_arabe'), 'Franco-arabe');
      expect(libelleFiliere('technique'), 'Technique');
      expect(libelleFiliere('autre'), 'autre');
    });

    test('aucune classe : aucun groupe', () {
      expect(regrouperClasses(const []), isEmpty);
    });
  });

  group('Accueil avec tout le cursus', () {
    testWidgets('première ouverture : la classe est demandée, puis retenue', (tester) async {
      final preferences = FaussesPreferences();
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      expect(find.text('Tu es en quelle classe\u00A0?'), findsOneWidget);
      expect(find.text('Tes cahiers'), findsNothing);
      // Tout le collège et les Secondes générales, sans fenêtre.
      for (final c in ['6ème', '5ème', '4ème', '3ème', 'Seconde L', 'Seconde S']) {
        expect(find.text(c), findsOneWidget);
      }
      expect(find.text('Terminale S1'), findsNothing);
      expect(preferences.classe, isNull);

      await tester.tap(find.text('4ème'));
      await tester.pumpAndSettle();
      expect(classeAffichee('4ème'), findsOneWidget);
      expect(find.text('Tes cahiers'), findsOneWidget);
      expect(preferences.classe, 1);
    });

    testWidgets('première ouverture : les autres classes par la fenêtre', (tester) async {
      final preferences = FaussesPreferences();
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      final autres = find.text('Première, Terminale et autres séries');
      await tester.ensureVisible(autres);
      await tester.pumpAndSettle();
      await tester.tap(autres);
      await tester.pumpAndSettle();
      expect(find.byIcon(Icons.check_rounded), findsNothing);
      await tester.ensureVisible(find.text('Terminale S1'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Terminale S1'));
      await tester.pumpAndSettle();
      expect(classeAffichee('Terminale S1'), findsOneWidget);
      expect(preferences.classe, 17);
    });

    testWidgets('deux classes seulement : pas de bouton « autres séries »', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), preferences: FaussesPreferences());
      await tester.pumpAndSettle();
      expect(find.text('Seconde L'), findsOneWidget);
      expect(find.textContaining('autres séries'), findsNothing);
    });

    for (final (nom, taille, echelle) in [
      ('téléphone à 200 %', const Size(360, 3000), 2.0),
      ('web large', tailleWeb, 1.0),
    ]) {
      testWidgets('première ouverture sans débordement : $nom', (tester) async {
        await lancerApp(tester,
            depot: FauxDepot(_cursus()), preferences: FaussesPreferences(), taille: taille, echelleTexte: echelle);
        await tester.pumpAndSettle();
        expect(find.text('Tu es en quelle classe\u00A0?'), findsOneWidget);
      });
    }

    testWidgets('pastille de classe, fenêtre par cycle, choix retenu', (tester) async {
      final preferences = FaussesPreferences(classe: 10);
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      expect(classeAffichee('6ème'), findsOneWidget);

      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsOneWidget);
      expect(find.text('COLLÈGE'), findsOneWidget);
      expect(find.text('LYCÉE'), findsOneWidget);
      // Le lycée s'ouvre sur l'onglet « Général », rangé par série.
      expect(find.text('Général'), findsOneWidget);
      expect(find.text('Franco-arabe'), findsOneWidget);
      expect(find.text('Série L'), findsOneWidget);
      expect(find.text('Série S'), findsOneWidget);
      expect(find.text('Seconde L-AR'), findsNothing);
      // La classe actuelle est cochée (pas seulement colorée).
      expect(find.byIcon(Icons.check_rounded), findsOneWidget);

      await tester.tap(find.text('Seconde L'));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsNothing);
      expect(classeAffichee('Seconde L'), findsOneWidget);
      expect(find.text('Économie'), findsOneWidget);
      expect(preferences.classe, 2);
    });

    testWidgets('onglet « Franco-arabe » : ses séries, choix retenu', (tester) async {
      final preferences = FaussesPreferences(classe: 1);
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Franco-arabe'));
      await tester.pumpAndSettle();
      expect(find.text('Seconde L-AR'), findsOneWidget);
      expect(find.text('Première S1A'), findsOneWidget);
      expect(find.text('Seconde L'), findsNothing);
      // Le collège ne change pas d'un onglet à l'autre.
      expect(find.text('3ème'), findsOneWidget);

      await tester.tap(find.text('Première S1A'));
      await tester.pumpAndSettle();
      expect(classeAffichee('Première S1A'), findsOneWidget);
      expect(preferences.classe, 19);
    });

    testWidgets('classe franco-arabe actuelle : la fenêtre s’ouvre sur son onglet', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: FaussesPreferences(classe: 19));
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      expect(find.text('Seconde L-AR'), findsOneWidget);
      expect(find.text('Seconde L'), findsNothing);
      expect(find.byIcon(Icons.check_rounded), findsOneWidget);
    });

    testWidgets('trois onglets à 200 % : « Technique » et ses séries', (tester) async {
      final preferences = FaussesPreferences(classe: 1);
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences, echelleTexte: 2);
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      await tester.ensureVisible(find.text('Technique'));
      await tester.tap(find.text('Technique'));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(find.text('Première STEG'), 100, scrollable: find.byType(Scrollable).last);
      expect(find.text('Série STEG'), findsOneWidget);
      expect(find.text('Seconde L'), findsNothing);
      await tester.tap(find.text('Première STEG'));
      await tester.pumpAndSettle();
      expect(classeAffichee('Première STEG'), findsOneWidget);
      expect(preferences.classe, 22);
    });

    testWidgets('fermer la fenêtre sans choisir ne change rien', (tester) async {
      final preferences = FaussesPreferences(classe: 1);
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: preferences);
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      await tester.tapAt(const Offset(195, 20)); // au-dessus de la fenêtre
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsNothing);
      expect(classeAffichee('4ème'), findsOneWidget);
      expect(preferences.classe, 1);
    });

    testWidgets('classe sans programme : « Pas encore de matière »', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: FaussesPreferences(classe: 17));
      await tester.pumpAndSettle();
      expect(classeAffichee('Terminale S1'), findsOneWidget);
      expect(find.text('Pas encore de matière'), findsOneWidget);
    });

    testWidgets('téléphone à 200 % : bouton et fenêtre sans débordement', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), preferences: FaussesPreferences(classe: 1), echelleTexte: 2);
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      // Les onglets tiennent à 200 % et restent utilisables.
      await tester.ensureVisible(find.text('Franco-arabe'));
      await tester.tap(find.text('Franco-arabe'));
      await tester.pumpAndSettle();
      await tester.scrollUntilVisible(find.text('Première S1A'), 100, scrollable: find.byType(Scrollable).last);
      expect(find.text('Première S1A'), findsOneWidget);
      await tester.ensureVisible(find.text('Général'));
      await tester.tap(find.text('Général'));
      await tester.pumpAndSettle();
      // La fenêtre défile : la dernière classe est atteignable.
      await tester.scrollUntilVisible(find.text('Terminale S1'), 100, scrollable: find.byType(Scrollable).last);
      await tester.tap(find.text('Terminale S1'));
      await tester.pumpAndSettle();
      expect(classeAffichee('Terminale S1'), findsOneWidget);
    });

    testWidgets('web large : bouton et fenêtre', (tester) async {
      await lancerApp(tester, depot: FauxDepot(_cursus()), taille: tailleWeb);
      await tester.pumpAndSettle();
      await tester.tap(find.byType(PastilleChoixClasse));
      await tester.pumpAndSettle();
      expect(find.text('Choisis ta classe'), findsOneWidget);
    });
  });
}
