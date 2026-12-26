// « Installer SamaClasse » (D48).

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/installation.dart';

import '../outils/faux_depot.dart';

void main() {
  testWidgets('hors du web ou déjà installée : aucun lien', (tester) async {
    for (final chemin in ['/', '/a-propos']) {
      await lancerApp(tester, depot: FauxDepot(), chemin: chemin, taille: const Size(390, 3000));
      await tester.pumpAndSettle();
      expect(find.text('Installer SamaClasse'), findsNothing, reason: chemin);
    }
  });

  testWidgets('le lien de l’accueil ouvre les étapes de l’iPhone', (tester) async {
    await lancerApp(tester,
        depot: FauxDepot(), taille: const Size(390, 3000), installation: FausseInstallation(AppareilWeb.iphone));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Installer SamaClasse'));
    await tester.pumpAndSettle();
    expect(find.textContaining('Safari'), findsOneWidget);
    expect(find.textContaining('Sur l’écran d’accueil'), findsOneWidget);
    expect(find.text('Étape 4'), findsOneWidget);
    expect(find.text('Installer'), findsNothing);
    await tester.tap(find.text('Mes cours'));
    await tester.pumpAndSettle();
    expect(classeAffichee('4ème'), findsOneWidget);
  });

  testWidgets('le lien est aussi dans « À propos »', (tester) async {
    await lancerApp(tester,
        depot: FauxDepot(),
        chemin: '/a-propos',
        taille: const Size(390, 3000),
        installation: FausseInstallation(AppareilWeb.android));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Installer SamaClasse'));
    await tester.pumpAndSettle();
    expect(find.textContaining('trois points'), findsOneWidget);
  });

  testWidgets('bouton quand le navigateur le permet, puis « installée »', (tester) async {
    final installation = FausseInstallation(AppareilWeb.android);
    await lancerApp(tester, depot: FauxDepot(), chemin: '/installer', installation: installation);
    await tester.pumpAndSettle();
    expect(find.text('Étape 1'), findsOneWidget);
    // Le navigateur devient prêt pendant que la page est ouverte.
    installation.etat.value = const EtatInstallation(proposee: true, directe: true, appareil: AppareilWeb.android);
    await tester.pumpAndSettle();
    expect(find.text('Étape 1'), findsNothing);
    await tester.tap(find.text('Installer'));
    await tester.pumpAndSettle();
    expect(installation.demandes, 1);
    expect(find.textContaining('est installée sur cet appareil'), findsOneWidget);
  });

  for (final appareil in AppareilWeb.values) {
    testWidgets('sans débordement à 200 % (${appareil.name})', (tester) async {
      await lancerApp(tester,
          depot: FauxDepot(), chemin: '/installer', echelleTexte: 2, installation: FausseInstallation(appareil));
      await tester.pumpAndSettle();
      expect(find.text('Étape 1'), findsOneWidget);
    });
  }
}
