// Profil enseignant (D49) : première ouverture, réglages, « Mes classes »,
// programme à cocher, retour à l'accueil élève.
//
// Jeu enregistré : 4ème (1) et Seconde L (2) ; sciences physiques (2) en 4ème
// a 12 chapitres, dont le premier a une leçon (id 1) ; histoire (5) en a 21.

import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:samaclasse/data/data.dart';
import 'package:supabase_flutter/supabase_flutter.dart' show PostgrestException;

import '../outils/faux_depot.dart';

const _pc = MatiereEnseignee(id: 2, slug: 'sciences-physiques', nom: 'Sciences physiques');
const _histoire = MatiereEnseignee(id: 5, slug: 'histoire', nom: 'Histoire');

ProfilEnseignant _profil({bool actif = true, Map<int, DateTime> faites = const {}}) => ProfilEnseignant(
      actif: actif,
      matieres: const [_pc, _histoire],
      classes: [
        ClasseEnseignee(id: 1, classeId: 1, nom: '4ème A', faites: faites),
        const ClasseEnseignee(id: 2, classeId: 1, nom: '4ème B'),
        const ClasseEnseignee(id: 3, classeId: 2, nom: 'Seconde L'),
      ],
    );

const _grand = Size(390, 2600);

/// Téléphone d'enfant lié à un parent : session anonyme (D32).
class _FauxCompteLie extends FauxCompte {
  @override
  bool get estAnonyme => true;
}

Future<void> _toucher(WidgetTester tester, Finder f) async {
  await tester.ensureVisible(f);
  await tester.pumpAndSettle();
  await tester.tap(f);
  await tester.pumpAndSettle();
}

void main() {
  testWidgets('un élève ne voit aucun bouton enseignant', (tester) async {
    for (final preferences in [FaussesPreferences(), FaussesPreferences(classe: 1)]) {
      await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: _grand);
      await tester.pumpAndSettle();
      expect(find.textContaining('nseignant'), findsNothing);
      expect(find.text('Mes classes'), findsNothing);
      expect(find.text('À propos de SamaClasse'), findsOneWidget);
    }
  });

  testWidgets('code : incomplet, faux, trop d’essais, sans réseau ; rien ne s’ouvre', (tester) async {
    final acces = FauxAccesEnseignant();
    final preferences = FaussesPreferences(classe: 1);
    await lancerApp(tester,
        depot: FauxDepot(), preferences: preferences, accesEnseignant: acces, chemin: '/enseignant/reglages');
    await tester.pumpAndSettle();
    expect(find.text('Ajouter une classe'), findsNothing);
    Future<void> essayer(String code) async {
      await tester.enterText(find.byType(TextField), code);
      await _toucher(tester, find.text('Valider le code'));
    }

    await essayer('ABC');
    expect(find.text('Le code a 8 lettres et chiffres.'), findsOneWidget);
    expect(acces.essais, isEmpty, reason: 'un code incomplet ne coûte pas d’essai');
    await essayer('ZZZZ-9999');
    expect(find.textContaining('Ce code n’est pas le bon'), findsOneWidget);
    acces.erreur = const PostgrestException(message: 'x', code: 'P0001');
    await essayer('ZZZZ-9999');
    expect(find.text('Trop d’essais. Réessayez dans une heure.'), findsOneWidget);
    acces.erreur = const SocketException('test');
    await essayer('ABCD-2345');
    expect(find.textContaining('Pas de connexion internet'), findsOneWidget);
    expect(preferences.acces, isFalse);
    expect(find.text('Ajouter une classe'), findsNothing);
  });

  testWidgets('téléphone d’enfant lié : ni lien, ni code, ni « Mes classes »', (tester) async {
    for (final chemin in ['/', '/a-propos', '/enseignant/reglages']) {
      await lancerApp(
        tester,
        depot: FauxDepot(),
        preferences: FaussesPreferences(classe: 1, profil: _profil()),
        compte: _FauxCompteLie(),
        chemin: chemin,
        taille: _grand,
      );
      await tester.pumpAndSettle();
      expect(find.text('Mes classes'), findsNothing);
      expect(find.text('Espace enseignant'), findsNothing);
      expect(find.byType(TextField), findsNothing);
    }
    expect(find.text('Réservé aux enseignants'), findsOneWidget);
  });

  testWidgets('première ouverture : À propos, code, classe, matière, puis « Mes classes »', (tester) async {
    final preferences = FaussesPreferences();
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences);
    await tester.pumpAndSettle();
    await _toucher(tester, find.text('À propos de SamaClasse'));
    await _toucher(tester, find.text('Espace enseignant'));
    await tester.enterText(find.byType(TextField), 'abcd-2345');
    await _toucher(tester, find.text('Valider le code'));
    expect(find.text('Vos matières'), findsNothing, reason: 'd’abord une classe');

    await _toucher(tester, find.text('Ajouter une classe'));
    expect(find.text('Choisissez une classe'), findsOneWidget);
    await tester.tap(find.text('4ème').last);
    await tester.pumpAndSettle();
    await tester.enterText(find.byType(TextField), '4ème A');
    await tester.tap(find.text('Valider'));
    await tester.pumpAndSettle();
    expect(find.text('Programme de 4ème'), findsOneWidget);

    // Le même nom est refusé.
    await _toucher(tester, find.text('Ajouter une classe'));
    await tester.tap(find.text('4ème').last);
    await tester.pumpAndSettle();
    await tester.enterText(find.byType(TextField), '4ème a');
    await tester.tap(find.text('Valider'));
    await tester.pumpAndSettle();
    expect(find.text('Une de vos classes a déjà ce nom.'), findsOneWidget);
    await tester.tap(find.text('Annuler'));
    await tester.pumpAndSettle();

    final valider = find.widgetWithText(FilledButton, 'Voir mes classes');
    expect(tester.widget<FilledButton>(valider).onPressed, isNull);
    await _toucher(tester, find.text('Sciences physiques'));
    await _toucher(tester, valider);

    expect(find.text('Mes classes'), findsOneWidget);
    expect(find.text('4ème A'), findsOneWidget);
    expect(find.text('Introduction aux sciences physiques'), findsOneWidget);
    expect(preferences.enseignant.value!.matieres.single.nom, 'Sciences physiques');
  });

  testWidgets('« Leçon faite » avance une seule classe, et s’annule', (tester) async {
    final preferences = FaussesPreferences(profil: _profil());
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: _grand);
    await tester.pumpAndSettle();
    expect(find.text('0 faite sur 12'), findsNWidgets(2));
    expect(find.text('Introduction aux sciences physiques'), findsNWidgets(2));

    await tester.tap(find.text('Leçon faite').first);
    await tester.pumpAndSettle();
    expect(find.text('1 faite sur 12'), findsOneWidget);
    expect(find.text('Grandeurs physiques et mesures'), findsOneWidget);
    expect(find.text('Pas encore de leçon ici'), findsWidgets);
    expect(preferences.enseignant.value!.classes[1].faites, isEmpty);

    await tester.tap(find.text('Annuler'));
    await tester.pumpAndSettle();
    expect(find.text('0 faite sur 12'), findsNWidgets(2));
  });

  testWidgets('enregistrement refusé : l’enseignant est prévenu', (tester) async {
    final preferences = FaussesPreferences(profil: _profil())..stockageEnseignant = false;
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: _grand);
    await tester.pumpAndSettle();
    await tester.tap(find.text('Leçon faite').first);
    await tester.pumpAndSettle();
    expect(find.textContaining('n’a pas pu enregistrer votre avancement'), findsOneWidget);
  });

  testWidgets('changer de matière change les prochaines leçons', (tester) async {
    await lancerApp(tester, depot: FauxDepot(), preferences: FaussesPreferences(profil: _profil()), taille: _grand);
    await tester.pumpAndSettle();
    await tester.tap(find.text('Histoire'));
    await tester.pumpAndSettle();
    expect(find.text('L\'Afrique au XVIe siècle'), findsNWidgets(2));
    expect(find.text('0 faite sur 21'), findsNWidgets(2));
  });

  testWidgets('chargement, puis une classe en panne se recharge sans gêner les autres', (tester) async {
    final depot = FauxDepot()..pannes['chapitres'] = 1;
    await lancerApp(tester, depot: depot, preferences: FaussesPreferences(profil: _profil()), taille: _grand);
    await tester.pumpAndSettle();
    expect(find.textContaining('Impossible de charger le programme'), findsOneWidget);
    expect(find.text('0 faite sur 12'), findsOneWidget);
    await tester.tap(find.text('Réessayer'));
    await tester.pumpAndSettle();
    expect(find.text('0 faite sur 12'), findsNWidgets(2));
  });

  testWidgets('matière absente du programme, et programme terminé', (tester) async {
    final profil = ProfilEnseignant(
      matieres: const [MatiereEnseignee(id: 9, slug: 'education-civique', nom: 'Éducation civique')],
      classes: [
        ClasseEnseignee(id: 1, classeId: 1, nom: '4ème', faites: {111: DateTime(2026, 12, 10)}),
        const ClasseEnseignee(id: 2, classeId: 2, nom: 'Seconde L'),
      ],
    );
    await lancerApp(tester, depot: FauxDepot(), preferences: FaussesPreferences(profil: profil), taille: _grand);
    await tester.pumpAndSettle();
    expect(find.textContaining('Programme terminé'), findsOneWidget);
    expect(find.textContaining('n’est pas au programme'), findsOneWidget);
  });

  testWidgets('programme : cocher, dater, changer de classe', (tester) async {
    final preferences = FaussesPreferences(profil: _profil(faites: {15: DateTime(2026, 12, 10)}));
    await lancerApp(
      tester,
      depot: FauxDepot(),
      preferences: preferences,
      chemin: '/enseignant/programme?matiere=2&classe=1',
      taille: _grand,
    );
    await tester.pumpAndSettle();
    expect(find.text('Programme de sciences physiques'), findsOneWidget);
    expect(find.text('Faite le 10 déc.'), findsOneWidget);
    expect(find.text('Prochaine leçon, pas encore de leçon ici'), findsOneWidget);

    await tester.tap(find.byType(Checkbox).at(1));
    await tester.pumpAndSettle();
    expect(find.textContaining('4ème A : 2 leçons faites sur 12.'), findsOneWidget);
    expect(preferences.enseignant.value!.classes.first.faites.keys, {15, 16});

    await tester.tap(find.text('4ème B'));
    await tester.pumpAndSettle();
    expect(find.textContaining('4ème B : 0 leçon faite sur 12.'), findsOneWidget);
  });

  testWidgets('programme ouvert sans profil sur cet appareil : on explique', (tester) async {
    await lancerApp(
      tester,
      depot: FauxDepot(),
      preferences: FaussesPreferences(classe: 1),
      chemin: '/enseignant/programme?matiere=2&classe=1',
    );
    await tester.pumpAndSettle();
    expect(find.text('Classe introuvable'), findsOneWidget);
  });

  testWidgets('écran large : tableau par classe ; projeter, imprimer, envoyer', (tester) async {
    final impression = FausseImpression();
    await lancerApp(
      tester,
      depot: FauxDepot(),
      preferences: FaussesPreferences(profil: _profil()),
      impression: impression,
      taille: const Size(1280, 1600),
    );
    await tester.pumpAndSettle();
    expect(find.text('Programme de sciences physiques, 4ème A et 4ème B'), findsOneWidget);
    expect(find.byType(Checkbox), findsNWidgets(24));

    await tester.tap(find.byTooltip('Envoyer : Introduction aux sciences physiques'));
    await tester.pumpAndSettle();
    expect(find.text('Envoyer cette leçon'), findsOneWidget);
    await tester.tapAt(const Offset(10, 10));
    await tester.pumpAndSettle();

    await tester.runAsync(() async {
      await tester.tap(find.byTooltip('Imprimer la fiche : Introduction aux sciences physiques'));
      for (var i = 0; i < 100 && impression.documents.isEmpty; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 50));
      }
    });
    expect(impression.noms, hasLength(1));

    await tester.tap(find.byTooltip('Projeter : Introduction aux sciences physiques'));
    await tester.pumpAndSettle();
    expect(find.text('Mes classes'), findsNothing);
  });

  testWidgets('leçon ouverte par l’enseignant : ni compteur élève, ni suivi de l’enfant', (tester) async {
    const awa = EnfantActif(id: 1, prenom: 'Awa');
    final preferences = FaussesPreferences(classe: 1, enfant: awa, profil: _profil());
    final envoi = FauxEnvoi();
    await lancerApp(
      tester,
      depot: FauxDepot(),
      preferences: preferences,
      compte: FauxCompte(connecte: 'parent@exemple.sn'),
      envoi: envoi,
      taille: _grand,
    );
    await tester.pumpAndSettle();
    await tester.tap(find.text('Ouvrir').first);
    await tester.pumpAndSettle();
    expect(find.byTooltip('Projeter la leçon'), findsOneWidget, reason: 'même sur un téléphone');
    expect(preferences.lues, isEmpty);
    expect(preferences.derniere, isNull);
    expect(envoi.lecturesRecues, isEmpty);
    expect(preferences.classeEnseignee, 1);
  });

  testWidgets('vue élève et retour à « Mes classes », sans rien perdre', (tester) async {
    final preferences = FaussesPreferences(classe: 1, profil: _profil(faites: {15: DateTime(2026, 12, 10)}));
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: _grand);
    await tester.pumpAndSettle();
    await _toucher(tester, find.text('Voir l’application comme un élève'));
    expect(find.text('Tes cahiers'), findsOneWidget);
    await tester.tap(find.text('Mes classes'));
    await tester.pumpAndSettle();
    expect(find.text('1 faite sur 12'), findsOneWidget);
  });

  testWidgets('réglages : retirer une classe entamée demande confirmation ; supprimer le profil', (tester) async {
    final preferences = FaussesPreferences(classe: 1, profil: _profil(faites: {15: DateTime(2026, 12, 10)}));
    await lancerApp(tester, depot: FauxDepot(), preferences: preferences, taille: _grand);
    await tester.pumpAndSettle();
    await tester.tap(find.text('Modifier'));
    await tester.pumpAndSettle();

    await tester.tap(find.byTooltip('Retirer 4ème A'));
    await tester.pumpAndSettle();
    expect(find.textContaining('seront perdues'), findsOneWidget);
    await tester.tap(find.text('Annuler'));
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Retirer 4ème B'));
    await tester.pumpAndSettle();
    await _toucher(tester, find.text('Enregistrer'));
    expect(preferences.enseignant.value!.classes.map((c) => c.nom), ['4ème A', 'Seconde L']);
    expect(preferences.enseignant.value!.classes.first.faites, isNotEmpty);

    await tester.tap(find.text('Modifier'));
    await tester.pumpAndSettle();
    await _toucher(tester, find.text('Supprimer le profil enseignant'));
    await tester.tap(find.text('Supprimer'));
    await tester.pumpAndSettle();
    expect(preferences.enseignant.value, isNull);
    expect(find.text('Tes cahiers'), findsOneWidget);
  });

  testWidgets('réglages hors connexion : erreur, puis « Réessayer »', (tester) async {
    await lancerApp(
      tester,
      depot: FauxDepot()..pannes['classes'] = 2,
      preferences: FaussesPreferences(profil: _profil()),
      chemin: '/enseignant/reglages',
      taille: _grand,
    );
    await tester.pumpAndSettle();
    expect(find.text('Vérifiez votre connexion internet, puis réessayez.'), findsOneWidget);
    await tester.tap(find.text('Réessayer'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Réessayer'));
    await tester.pumpAndSettle();
    expect(find.text('Qu’enseignez-vous\u00A0?'), findsOneWidget);
  });

  for (final chemin in ['/', '/enseignant/programme?matiere=2&classe=1', '/enseignant/reglages']) {
    for (final taille in [const Size(360, 5000), tailleWeb]) {
      testWidgets('200 % sans débordement : $chemin, ${taille.width.toInt()} px', (tester) async {
        await lancerApp(
          tester,
          depot: FauxDepot(),
          preferences: FaussesPreferences(profil: _profil(faites: {15: DateTime(2026, 12, 10)})),
          chemin: chemin,
          taille: taille,
          echelleTexte: 2,
        );
        await tester.pumpAndSettle();
        expect(tester.takeException(), isNull);
      });
    }

    testWidgets('cibles tactiles assez grandes et nommées : $chemin', (tester) async {
      await lancerApp(
        tester,
        depot: FauxDepot(),
        preferences: FaussesPreferences(profil: _profil()),
        chemin: chemin,
        taille: _grand,
      );
      await tester.pumpAndSettle();
      await expectLater(tester, meetsGuideline(iOSTapTargetGuideline));
      await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
    });
  }
}
