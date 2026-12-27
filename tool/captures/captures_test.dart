// Captures d'écran de l'application, pour vérifier l'interface à l'œil :
// alignement sur les lignes Seyès, débordements, rendu des polices.
//
// Lancer :
//   flutter test tool/captures/captures_test.dart
// Images produites dans build/captures/ (ignoré par git).
//
// Ce n'est pas un test de non-régression (rien n'est comparé) : il est rangé
// dans tool/ pour que `flutter test` ne le lance pas à chaque fois. Les
// polices réelles (Atkinson, Playwrite, icônes Material) sont chargées, alors
// que les tests ordinaires utilisent une police de test à chasse fixe.
// Données : le même jeu enregistré que les tests d'écrans.

import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/app.dart';
import 'package:samaclasse/features/accueil/choix_classe.dart';
import 'package:samaclasse/core/services/installation.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:samaclasse/core/theme/theme.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/fiche/contenu_fiche.dart';
import 'package:samaclasse/features/emploi_du_temps/outils_emploi.dart';
import 'package:samaclasse/features/fiche/fiche_pdf.dart';
import 'package:image/image.dart' as img;

import '../../test/outils/faux_depot.dart';
import '../../test/outils/polices.dart';

const _dossier = 'build/captures';

/// Compte avec une semaine de travail pour Awa (leçon 1, exercices 20 à 24).
FauxCompte _compteAvecSuivi() {
  final maintenant = DateTime.now();
  ResultatExercice r(int exercice, int minutes, {bool reussi = true, int? bonnes, int? total}) => ResultatExercice(
        id: 'capture-$exercice-$minutes',
        enfantId: 1,
        exerciceId: exercice,
        reussi: reussi,
        bonnes: bonnes,
        total: total,
        autoEvaluation: bonnes == null,
        faitLe: maintenant.subtract(Duration(minutes: minutes)),
      );
  return FauxCompte(
    connecte: 'parent@exemple.sn',
    enfants: _enfants,
    lectures: [LectureLecon(enfantId: 1, leconId: 1, lueLe: maintenant)],
    resultats: [
      r(20, 9),
      r(21, 8, reussi: false, bonnes: 4, total: 6),
      r(22, 6, bonnes: 6, total: 6),
      r(23, 4, reussi: false, bonnes: 3, total: 5),
      r(24, 2, reussi: false),
    ],
  );
}

/// Trois leçons à vérifier (textes inspirés des vraies), un point levé.
FausseRedaction _redactionCapture() {
  LeconAVerifier l(int id, String titre, String classe, int ordre, String matiere, String slug, List<String> points) =>
      LeconAVerifier(
        id: id,
        titre: titre,
        classe: classe,
        ordreClasse: ordre,
        matiere: matiere,
        matiereSlug: slug,
        points: points,
        artefactUrl: 'https://claude.ai/artifact/exemple',
      );
  return FausseRedaction(
    redacteur: true,
    lecons: [
      l(2, 'La digestion et l’absorption', '4ème', 9, 'SVT', 'svt', [
        'Le III ne détaille que l’étape buccale : les étapes gastrique et intestinale figurent-elles dans le cahier ?',
        'Les exercices de la fiche viennent-ils du cahier ou ont-ils été ajoutés ?',
      ]),
      l(6, 'L’Afrique de l’Ouest : étude de situation', '4ème', 9, 'Géographie', 'geographie', [
        'Latitudes : le cahier ne donne pas les valeurs.',
        '6 000 km d’ouest en est : chiffre qui paraît trop élevé.',
        'Climat guinéen complété.',
      ]),
      l(10, 'La structure d’un écosystème', 'Seconde L', 11, 'SVT', 'svt', [
        'La partie sur le peuplement animal reste à rédiger.',
      ]),
    ],
    leves: [
      PointLeve(
        id: 1,
        leconId: 2,
        point: 'Les exercices de la fiche viennent-ils du cahier ou ont-ils été ajoutés ?',
        leveLe: DateTime(2026, 11, 15),
      ),
    ],
  );
}

/// Profils de l'espace parents pour les captures.
const _enfants = [
  Enfant(id: 1, prenom: 'Awa', classeId: 1),
  Enfant(id: 2, prenom: 'Moussa', classeId: 2),
];

/// Les vraies données publiques de la 4ème (relever_donnees.py).
Map<String, dynamic> _donnees4eme() =>
    jsonDecode(File('tool/captures/donnees_4eme.json').readAsStringSync()) as Map<String, dynamic>;

/// Un lundi de 4ème : histoire (5) à 10h, puis SVT (3) et anglais (7).
/// Les identifiants de matières sont ceux de la base.
final _emploiAwa = [
  for (final (matiere, debut, fin) in [(5, '10:00', '10:55'), (3, '11:00', '11:55'), (7, '12:00', '12:55')])
    Creneau.fromJson({'jour': 1, 'debut': debut, 'fin': fin, 'matiere_id': matiere}),
];

/// Awa a lu les premières leçons de quelques matières.
FaussesPreferences _preferencesAwa() {
  final preferences = FaussesPreferences(
    classe: 1,
    enfant: const EnfantActif(id: 1, prenom: 'Awa', lie: true),
    derniere: const DerniereLecon(
      id: 1,
      titre: 'Factorisation d’une expression littérale',
      matiere: 'Mathématiques',
      matiereSlug: 'mathematiques',
      classe: '4ème',
    ),
  );
  final chapitres = _donnees4eme()['chapitres'] as Map<String, dynamic>;
  var combien = 11;
  for (final liste in chapitres.values) {
    final ids = [
      for (final c in (liste as List).cast<Map<String, dynamic>>())
        for (final l in (c['lecons'] as List).cast<Map<String, dynamic>>()) (l['id'] as num).toInt(),
    ];
    preferences.lues.addAll(ids.take(combien));
    combien = combien > 2 ? combien - 2 : 0;
  }
  return preferences;
}

/// Enregistre l'écran entier en PNG.
Future<void> _capturer(WidgetTester tester, String nom) async {
  await tester.pumpAndSettle();
  await tester.runAsync(() async {
    final image = await captureImage(find.byType(SamaClasseApp).evaluate().single);
    final octets = await image.toByteData(format: ui.ImageByteFormat.png);
    File('$_dossier/$nom.png')
      ..createSync(recursive: true)
      ..writeAsBytesSync(octets!.buffer.asUint8List());
  });
}

/// Fait défiler la zone défilante principale (la dernière construite).
Future<void> _defiler(WidgetTester tester, double distance) async {
  await tester.drag(find.byType(Scrollable).last, Offset(0, -distance));
  await tester.pumpAndSettle();
}

void main() {
  setUpAll(chargerPolicesReelles);

  for (final (suffixe, echelle) in [('', 1.0), ('_200', 2.0)]) {
    testWidgets('téléphone$suffixe', (tester) async {
      Future<void> ouvrir(String chemin) =>
          lancerApp(tester, depot: FauxDepot(), chemin: chemin, echelleTexte: echelle);

      await ouvrir('/');
      await _capturer(tester, 'tel${suffixe}_01_accueil');

      await ouvrir('/classe/1/matiere/2');
      await _capturer(tester, 'tel${suffixe}_02_matiere');

      await ouvrir('/lecon/1');
      await _capturer(tester, 'tel${suffixe}_03_lecon_a');
      for (final lettre in ['b', 'c', 'd', 'e', 'f']) {
        await _defiler(tester, 600);
        await _capturer(tester, 'tel${suffixe}_03_lecon_$lettre');
      }

      await ouvrir('/lecon/1');
      await tester.pumpAndSettle();
      await tester.tap(find.text('À retenir').first);
      await _capturer(tester, 'tel${suffixe}_04_a_retenir');

      await ouvrir('/lecon/1/exercices');
      await tester.pumpAndSettle();
      for (var i = 1; i <= 5; i++) {
        await _capturer(tester, 'tel${suffixe}_05_exercice${i}_a');
        final valider = find.text('Valider');
        await tester.tap(valider.evaluate().isNotEmpty ? valider : find.text('Voir le corrigé'));
        await _capturer(tester, 'tel${suffixe}_05_exercice${i}_b_corrige');
        // Bas de l'exercice corrigé : corrigé, « Avais-tu juste ? »…
        await _defiler(tester, 3000);
        await _capturer(tester, 'tel${suffixe}_05_exercice${i}_c_bas');
        await tester.tap(find.text(i == 5 ? 'Voir mon résultat' : 'Exercice suivant'));
        await tester.pumpAndSettle();
      }
      await _capturer(tester, 'tel${suffixe}_06_bilan');

      await ouvrir('/a-propos');
      await _capturer(tester, 'tel${suffixe}_07_a_propos');
      for (final appareil in AppareilWeb.values) {
        await lancerApp(tester,
            depot: FauxDepot(), chemin: '/installer', echelleTexte: echelle, installation: FausseInstallation(appareil));
        await _capturer(tester, 'tel${suffixe}_07_installer_${appareil.name}');
      }

      // Espace parents (phase 2) : connexion, puis profils enfants.
      await ouvrir('/compte');
      await _capturer(tester, 'tel${suffixe}_08_connexion');
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(connecte: 'parent@exemple.sn', enfants: _enfants),
        preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
        chemin: '/compte',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_09_mes_enfants');
      await tester.ensureVisible(find.text('Ajouter un enfant'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Ajouter un enfant'));
      await _capturer(tester, 'tel${suffixe}_10_fiche_enfant');
      await lancerApp(
        tester,
        depot: FauxDepot(),
        preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_11_accueil_profil');

      // Suivi de mes enfants (phase 3).
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: _compteAvecSuivi(),
        preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
        chemin: '/suivi',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_12_suivi');

      // Leçons à vérifier (phase 4), une leçon dépliée avec un point levé.
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(connecte: 'redacteur@exemple.sn'),
        redaction: _redactionCapture(),
        chemin: '/validation',
        echelleTexte: echelle,
      );
      await tester.pumpAndSettle();
      await tester.tap(find.text('La digestion et l’absorption'));
      await _capturer(tester, 'tel${suffixe}_13_validation');
      // Fenêtre « Lever ce point » sur une question, réponse en cours.
      final question = find.textContaining('Le III ne détaille');
      await tester.ensureVisible(question);
      await tester.pumpAndSettle();
      await tester.tap(question);
      await tester.pumpAndSettle();
      await tester.enterText(find.byType(TextField), 'Non : le cahier ne traite que l’étape buccale. III raccourci.');
      await _capturer(tester, 'tel${suffixe}_14_lever_point');
    });
  }

  // Polices de secours (D17) mêlées au texte : exposants, flèches, grec,
  // symboles mathématiques et phonétiques, dans le texte courant et en cursive.
  // Choix de la classe avec tout le cursus (D40) : bouton puis fenêtre.
  for (final (nom, taille, echelle) in [
    ('tel', tailleTelephone, 1.0),
    ('tel_200', tailleTelephone, 2.0),
    ('web', tailleWeb, 1.0),
  ]) {
    testWidgets('choix de classe : $nom', (tester) async {
      Map<String, Object?> ligne(int id, String libelle, String cycle, int ordre) =>
          {'id': id, 'code': 'c$id', 'libelle': libelle, 'cycle': cycle, 'ordre': ordre};
      final cursus = {
        ...donneesReelles,
        'classes': [
          ligne(10, '6ème', 'moyen', 7),
          ligne(11, '5ème', 'moyen', 8),
          ligne(1, '4ème', 'moyen', 9),
          ligne(12, '3ème', 'moyen', 10),
          ligne(2, 'Seconde L', 'secondaire', 11),
          ligne(13, 'Seconde S', 'secondaire', 11),
          ligne(14, 'Première L1', 'secondaire', 12),
          ligne(15, 'Première L2', 'secondaire', 12),
          ligne(16, 'Première S1', 'secondaire', 12),
          ligne(17, 'Première S2', 'secondaire', 12),
          ligne(18, 'Terminale L1', 'secondaire', 13),
          ligne(19, 'Terminale L2', 'secondaire', 13),
          ligne(20, 'Terminale S1', 'secondaire', 13),
          ligne(21, 'Terminale S2', 'secondaire', 13),
        ],
      };
      await lancerApp(
        tester,
        depot: FauxDepot(cursus),
        preferences: FaussesPreferences(classe: 1),
        taille: taille,
        echelleTexte: echelle,
      );
      await _capturer(tester, '${nom}_20_choix_classe_bouton');
      await tester.tap(find.byType(PastilleChoixClasse));
      await _capturer(tester, '${nom}_21_choix_classe_fenetre');
    });
  }

  // Emploi du temps (D44) : carte « Aujourd'hui » de l'accueil, puis l'écran
  // (onglets sur téléphone, grille sur le web). Seconde L, photo docs/photos.
  for (final (nom, taille, echelle) in [
    ('tel', tailleTelephone, 1.0),
    ('tel_200', tailleTelephone, 2.0),
    ('web', tailleWeb, 1.0),
  ]) {
    testWidgets('emploi du temps : $nom', (tester) async {
      horlogeEmploi = () => DateTime(2026, 12, 7, 10, 30); // un lundi
      addTearDown(() => horlogeEmploi = DateTime.now);
      Creneau c(int jour, String debut, String fin, {int? matiere, String? libelle, String? note}) =>
          Creneau(jour: jour, debut: Heure.parse(debut), fin: Heure.parse(fin), matiereId: matiere, libelle: libelle, note: note);
      final emploi = [
        c(1, '08:00', '08:55', matiere: 4),
        c(1, '08:55', '09:55', matiere: 4),
        c(1, '12:15', '13:10', libelle: 'Anglais', note: 'Salle 07'),
        c(1, '13:10', '14:05', libelle: 'Anglais', note: 'Salle 07'),
        c(1, '14:15', '15:10', matiere: 2),
        c(2, '10:00', '10:55', matiere: 5),
        c(2, '10:55', '11:50', matiere: 5),
        c(2, '12:15', '13:10', libelle: 'Espagnol'),
        c(3, '08:00', '08:55', libelle: 'Anglais'),
        c(3, '10:00', '10:55', matiere: 6),
        c(4, '08:00', '08:55', matiere: 3),
        c(4, '12:15', '13:10', matiere: 4),
        c(5, '08:00', '08:55', libelle: 'EPS'),
        c(5, '10:00', '10:55', matiere: 10),
        c(5, '12:15', '13:10', matiere: 1),
      ];
      const moussa = Enfant(id: 2, prenom: 'Moussa', classeId: 2);
      final compte = FauxCompte(lieA: moussa, emplois: {2: emploi});
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: compte,
        preferences: FaussesPreferences(classe: 2, enfant: const EnfantActif(id: 2, prenom: 'Moussa', lie: true)),
        taille: taille,
        echelleTexte: echelle,
      );
      await _capturer(tester, '${nom}_40_accueil_aujourdhui');
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: compte,
        chemin: '/emploi-du-temps/2?prenom=Moussa&classe=2',
        taille: taille,
        echelleTexte: echelle,
      );
      await _capturer(tester, '${nom}_41_emploi_du_temps');

      // Saisie par le parent (étape 4) : les cours, une case, les horaires.
      final parent = FauxCompte(connecte: 'parent@exemple.sn', enfants: const [moussa], emplois: {2: emploi});
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: parent,
        chemin: '/emploi-du-temps/2/modifier?prenom=Moussa&classe=2',
        taille: taille,
        echelleTexte: echelle,
      );
      await _capturer(tester, '${nom}_42_saisie_cours');
      await tester.tap(find.text('Français').first);
      await _capturer(tester, '${nom}_43_saisie_case');
      await tester.tapAt(const Offset(10, 10));
      await tester.pumpAndSettle();
      await tester.tap(find.text('1. Horaires et jours'));
      await _capturer(tester, '${nom}_44_saisie_horaires');
      await tester.ensureVisible(find.text('Ajouter un horaire'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Ajouter un horaire'));
      await _capturer(tester, '${nom}_45_saisie_fenetre_horaire');
    });
  }

  testWidgets('symboles', (tester) async {
    await lancerApp(tester, depot: FauxDepot(), chemin: '/lecon/1');
    await tester.pumpAndSettle();
    final contexte = tester.element(find.byType(Scaffold).first);
    // Pas de `await` : push ne se termine qu'à la fermeture de la page.
    Navigator.of(contexte).push(MaterialPageRoute<void>(
      builder: (_) => Scaffold(
        body: SafeArea(
          child: ListView(
            padding: const EdgeInsets.all(24),
            children: [
              for (final style in [Styles.lecon, Styles.lecon.copyWith(fontWeight: FontWeight.w700), Styles.cahier(taille: 20)])
                Text(
                  '10⁻³ m ; 10ⁿ × 10ᵐ = 10ⁿ⁺ᵐ ; x ∈ ℝ ; a ≤ b ; a ≈ 3,14 ; '
                  'liquide → gaz ; R = 12 Ω ; Δt ; π ; µg ; [ʃ] [ʒ] [ɛ] [ɑ̃]',
                  style: style,
                ),
            ],
          ),
        ),
      ),
    ));
    await _capturer(tester, 'symboles');
  });

  // Schémas de la leçon (rédacteurs, phase 5) : liste, puis fenêtre d'ajout.
  testWidgets('schemas', (tester) async {
    // Faux « schéma du cahier » : fond blanc, lignes et un cercle.
    final dessin = img.Image(width: 900, height: 600)..clear(img.ColorRgb8(255, 255, 255));
    for (var y = 40; y < 600; y += 40) {
      img.drawLine(dessin, x1: 0, y1: y, x2: 899, y2: y, color: img.ColorRgb8(200, 210, 240));
    }
    img.drawCircle(dessin, x: 450, y: 300, radius: 150, color: img.ColorRgb8(30, 60, 200));
    final photo = img.encodeJpg(dessin);
    for (final (echelle, suffixe) in [(1.0, ''), (2.0, '_200')]) {
      final redaction = FausseRedaction(
        redacteur: true,
        textes: {
          1: const TexteLecon(
            id: 1,
            titre: 'Introduction aux sciences physiques',
            publiee: true,
            introduction: 'Les sciences physiques étudient la matière et ses transformations.',
            corps: 'Ce premier chapitre présente les deux grandes familles de phénomènes.\n\n'
                '## Les phénomènes physiques\n\n'
                'Un phénomène physique ne change pas la nature de la matière : la glace qui fond reste de l’eau.\n\n'
                '## Les phénomènes chimiques\n\n'
                'Un phénomène chimique crée de nouvelles substances.',
          ),
        },
        schemas: [
          SchemaLecon(
            id: 7,
            leconId: 1,
            champ: ChampLecon.corps,
            chemin: 'lecons/1/fichier-7.jpg',
            description: 'Les trois états de la matière et les changements d’état entre eux',
            ajouteLe: DateTime(2026, 11, 16),
          ),
        ],
      );
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(connecte: 'redacteur@exemple.sn'),
        redaction: redaction,
        choixImage: FauxChoixImage(octets: photo),
        chemin: '/lecon/1/schemas',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_15_schemas');
      await tester.ensureVisible(find.text('Ajouter un schéma'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Ajouter un schéma'));
      await _capturer(tester, 'tel${suffixe}_16_schemas_source');
      await tester.tap(find.text('Choisir dans la galerie'));
      await tester.pumpAndSettle();
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 300)));
      await _capturer(tester, 'tel${suffixe}_17_fiche_schema_a');
      await tester.enterText(find.byType(TextField), 'Les deux familles de phénomènes');
      await tester.scrollUntilVisible(find.text('Où le placer ?'), 300,
          scrollable: find.descendant(of: find.byType(ListView).last, matching: find.byType(Scrollable)).first);
      await _capturer(tester, 'tel${suffixe}_17_fiche_schema_b');
    }
  });

  // Liaison du téléphone d'un enfant (D32) : enfant, téléphone lié, parent.
  testWidgets('liaison', (tester) async {
    const awa = Enfant(id: 1, prenom: 'Awa', classeId: 1);
    const moussa = Enfant(id: 2, prenom: 'Moussa', classeId: 2);
    for (final (echelle, suffixe) in [(1.0, ''), (2.0, '_200')]) {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/lier', echelleTexte: echelle);
      await tester.enterText(find.byType(TextField), '111 111');
      await tester.tap(find.widgetWithText(FilledButton, 'Lier ce téléphone'), warnIfMissed: false);
      await _capturer(tester, 'tel${suffixe}_18_lier');

      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(lieA: awa),
        preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa', lie: true)),
        chemin: '/compte',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_19_telephone_lie');

      final compte = FauxCompte(
        connecte: 'parent@exemple.sn',
        enfants: [awa, moussa],
        appareils: [AppareilLie(id: 't', enfantId: 1, appareil: 'Android', lieLe: DateTime(2026, 11, 16))],
      );
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: '/compte', echelleTexte: echelle);
      final lier = find.bySemanticsLabel('Lier le téléphone d’Awa');
      await tester.scrollUntilVisible(lier, 200, scrollable: find.byType(Scrollable).first);
      await tester.pumpAndSettle();
      await _capturer(tester, 'tel${suffixe}_20_enfants_telephones');
      await tester.tap(lier);
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 400));
      // Pas de pumpAndSettle : le compte à rebours tourne.
      await tester.runAsync(() async {
        final image = await captureImage(find.byType(SamaClasseApp).evaluate().single);
        final octets = await image.toByteData(format: ui.ImageByteFormat.png);
        File('$_dossier/tel${suffixe}_21_code_liaison.png')
          ..createSync(recursive: true)
          ..writeAsBytesSync(octets!.buffer.asUint8List());
      });
      await tester.tap(find.text('Fermer'));
      await tester.pumpAndSettle();
    }
  });

  // Corrections et versions (D33).
  testWidgets('corrections', (tester) async {
    final correction = CorrectionLecon(
      id: 50,
      leconId: 1,
      titreEnLigne: 'Introduction aux sciences physiques',
      classe: '4ème',
      ordreClasse: 9,
      matiere: 'Sciences physiques',
      matiereSlug: 'sciences-physiques',
      texte: const TexteRedige(
        titre: 'Introduction aux sciences physiques',
        objectifs: ['Distinguer un phénomène physique d’un phénomène chimique'],
        introduction: 'Les sciences physiques étudient la matière et ses transformations.',
        corps: '## I. Les phénomènes physiques\n\nLa glace qui fond reste de l’eau.',
        aRetenir: [ElementARetenir(notion: 'Phénomène physique', essentiel: 'La matière ne change pas de nature.')],
      ),
      points: const ['La date du cours est-elle le 12/11 ?', 'Le titre du I est-il juste ?'],
      motif: 'La date du cours est fausse',
      demandeeLe: DateTime(2026, 11, 16, 10),
      modifieeLe: DateTime(2026, 11, 16, 12),
      parMoi: false,
    );
    VersionLecon version(int id, int numero, String motif) => VersionLecon(
          id: id,
          leconId: 1,
          numero: numero,
          motif: motif,
          publieeLe: DateTime(2026, 11, 14 + numero),
          texte: correction.texte,
        );
    for (final (echelle, suffixe) in [(1.0, ''), (2.0, '_200')]) {
      final redaction = FausseRedaction(
        redacteur: true,
        textes: {1: const TexteLecon(id: 1, titre: 'Introduction aux sciences physiques', publiee: true, corps: 'C')},
        corrections: [correction],
        leves: [PointLeve(id: 1, leconId: 1, point: 'La date du cours est-elle le 12/11 ?', leveLe: DateTime(2026, 11, 16), commentaire: 'Oui, page 3.', correctionId: 50)],
        versions: [version(1, 1, 'Version en ligne au 16/11/2026'), version(2, 2, 'Schéma des états ajouté')],
      );
      Future<void> ouvrir(String chemin) => lancerApp(
            tester,
            depot: FauxDepot(),
            compte: FauxCompte(connecte: 'redacteur@exemple.sn'),
            redaction: redaction,
            chemin: chemin,
            echelleTexte: echelle,
          );
      await ouvrir('/validation');
      await tester.pumpAndSettle();
      final titre = find.text('Introduction aux sciences physiques');
      await tester.scrollUntilVisible(titre, 200, scrollable: find.byType(Scrollable).first);
      await tester.pumpAndSettle();
      await tester.tap(titre);
      await _capturer(tester, 'tel${suffixe}_22_correction_carte');
      await ouvrir('/lecon/1/correction');
      await _capturer(tester, 'tel${suffixe}_23_correction_apercu');
      await ouvrir('/lecon/1/versions');
      await _capturer(tester, 'tel${suffixe}_24_versions');
      redaction.corrections.clear();
      await ouvrir('/lecon/1/versions');
      await tester.pumpAndSettle();
      await tester.tap(find.text('Version 1'));
      await _capturer(tester, 'tel${suffixe}_25_version');
      await ouvrir('/lecon/1');
      await tester.pumpAndSettle();
      await tester.tap(find.byTooltip('Outils du rédacteur'));
      await _capturer(tester, 'tel${suffixe}_26_outils');
      await tester.tap(find.text('Demander une correction'));
      await _capturer(tester, 'tel${suffixe}_27_demande');
    }
  });

  // Nouvel accueil (D47) avec les vraies données de la 4ème : accueil d'un
  // profil avec emploi du temps, première ouverture, recherche.
  for (final (nom, taille, echelle) in [
    ('tel', const Size(390, 844), 1.0),
    ('tel360', const Size(360, 1100), 1.0),
    ('tel_200', const Size(390, 2600), 2.0),
    ('web', tailleWeb, 1.0),
  ]) {
    testWidgets('accueil : $nom', (tester) async {
      horlogeEmploi = () => DateTime(2026, 12, 21, 9, 30); // un lundi
      addTearDown(() => horlogeEmploi = DateTime.now);
      await lancerApp(tester,
          depot: FauxDepot(_donnees4eme()),
          preferences: _preferencesAwa(),
          compte: FauxCompte(lieA: const Enfant(id: 1, prenom: 'Awa', classeId: 1), emplois: {1: _emploiAwa}),
          taille: taille,
          echelleTexte: echelle);
      await _capturer(tester, '${nom}_50_accueil');
      await lancerApp(tester,
          depot: FauxDepot(_donnees4eme()), preferences: FaussesPreferences(), taille: taille, echelleTexte: echelle);
      await _capturer(tester, '${nom}_51_premiere_ouverture');
      await lancerApp(tester,
          depot: FauxDepot(_donnees4eme()), chemin: '/recherche?classe=1', taille: taille, echelleTexte: echelle);
      await tester.pumpAndSettle();
      await tester.enterText(find.byType(TextField), 'triangle');
      await _capturer(tester, '${nom}_52_recherche');
    });
  }

  // Téléphone en paysage : en-tête de la leçon sur une seule ligne.
  // Profil enseignant (D49) : deux 4ème qui n'avancent pas au même rythme.
  // Vraies données publiques ; l'avancement et les dates sont fictifs.
  for (final (nom, taille, echelle) in [
    ('tel', const Size(390, 1100), 1.0),
    ('tel_200', const Size(390, 1900), 2.0),
    ('web', const Size(1280, 1100), 1.0),
  ]) {
    testWidgets('enseignant : $nom', (tester) async {
      final histoire = ((_donnees4eme()['chapitres'] as Map)['1-5'] as List).cast<Map<String, dynamic>>();
      Map<int, DateTime> faites(int n) => {
            for (final (i, c) in histoire.take(n).indexed)
              (c['id'] as num).toInt(): DateTime(2026, 10, 8).add(Duration(days: 7 * i)),
          };
      final profil = ProfilEnseignant(
        matieres: const [
          MatiereEnseignee(id: 5, slug: 'histoire', nom: 'Histoire'),
          MatiereEnseignee(id: 6, slug: 'geographie', nom: 'Géographie'),
        ],
        classes: [
          ClasseEnseignee(id: 1, classeId: 1, nom: '4ème A', faites: faites(9)),
          ClasseEnseignee(id: 2, classeId: 1, nom: '4ème B', faites: faites(6)),
        ],
      );
      Future<void> ouvrir(String chemin) async {
        await lancerApp(tester,
            depot: FauxDepot(_donnees4eme()),
            preferences: FaussesPreferences(profil: profil),
            chemin: chemin,
            taille: taille,
            echelleTexte: echelle);
        await tester.pumpAndSettle();
      }

      await ouvrir('/');
      await _capturer(tester, '${nom}_60_mes_classes');
      await ouvrir('/enseignant/programme?matiere=5&classe=1');
      await _capturer(tester, '${nom}_61_programme');
      await ouvrir('/enseignant/reglages');
      await _capturer(tester, '${nom}_62_reglages');
      await lancerApp(tester,
          depot: FauxDepot(), chemin: '/enseignant/reglages', taille: taille, echelleTexte: echelle);
      await _capturer(tester, '${nom}_63_code_enseignant');
    });
  }

  testWidgets('paysage', (tester) async {
    for (final (echelle, nom) in [(1.0, 'paysage_03_lecon'), (2.0, 'paysage_200_03_lecon')]) {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/lecon/1', taille: const Size(844, 390), echelleTexte: echelle);
      await _capturer(tester, nom);
    }
  });

  testWidgets('web large', (tester) async {
    for (final (chemin, nom) in [
      ('/', 'web_01_accueil'),
      ('/classe/1/matiere/2', 'web_02_matiere'),
      ('/lecon/1', 'web_03_lecon'),
      ('/lecon/1/exercices', 'web_05_exercice'),
      ('/compte', 'web_08_connexion'),
    ]) {
      await lancerApp(tester, depot: FauxDepot(), chemin: chemin, taille: tailleWeb);
      await _capturer(tester, nom);
    }
    await lancerApp(
      tester,
      depot: FauxDepot(),
      compte: FauxCompte(connecte: 'parent@exemple.sn', enfants: _enfants),
      preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
      chemin: '/compte',
      taille: tailleWeb,
    );
    await _capturer(tester, 'web_09_mes_enfants');
    await lancerApp(
      tester,
      depot: FauxDepot(),
      compte: _compteAvecSuivi(),
      preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
      chemin: '/suivi',
      taille: tailleWeb,
    );
    await _capturer(tester, 'web_12_suivi');
    await lancerApp(
      tester,
      depot: FauxDepot(),
      compte: FauxCompte(connecte: 'redacteur@exemple.sn'),
      redaction: _redactionCapture(),
      chemin: '/validation',
      taille: tailleWeb,
    );
    await tester.pumpAndSettle();
    await tester.tap(find.text('La digestion et l’absorption'));
    await _capturer(tester, 'web_13_validation');
  });

  // « Interroge-moi » (D35) : recto, verso, mode parent, bilan, encart du suivi.
  testWidgets('cartes', (tester) async {
    for (final (echelle, suffixe) in [(1.0, ''), (2.0, '_200')]) {
      await lancerApp(tester, depot: FauxDepot(), chemin: '/lecon/1/reviser', echelleTexte: echelle);
      await _capturer(tester, 'tel${suffixe}_30_cartes_recto');
      final retourner = find.text('Retourner la carte');
      await tester.ensureVisible(retourner);
      await tester.pumpAndSettle();
      await tester.tap(retourner);
      await _capturer(tester, 'tel${suffixe}_31_cartes_verso');

      await lancerApp(tester, depot: FauxDepot(), chemin: '/lecon/1/reviser?mode=parent', echelleTexte: echelle);
      await _capturer(tester, 'tel${suffixe}_32_cartes_parent');
      // Toutes les questions, la première ratée : bilan avec « à revoir ».
      var premiere = true;
      while (find.text('Bien répondu').evaluate().isNotEmpty) {
        final bouton = find.text(premiere ? 'À revoir' : 'Bien répondu');
        premiere = false;
        await tester.ensureVisible(bouton);
        await tester.pumpAndSettle();
        await tester.tap(bouton);
        await tester.pumpAndSettle();
      }
      await _capturer(tester, 'tel${suffixe}_33_cartes_bilan_parent');

      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(
          connecte: 'parent@exemple.sn',
          enfants: [const Enfant(id: 1, prenom: 'Awa', classeId: 1)],
          lectures: [LectureLecon(enfantId: 1, leconId: 1, lueLe: DateTime.now())],
        ),
        chemin: '/suivi',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_34_suivi_ce_soir');
    }
  });

  // « Fiche à imprimer » (D35) : le PDF de la leçon 1, à ouvrir à l'œil.
  testWidgets('fiche', (tester) async {
    final lecon = Lecon.fromJson((donneesReelles['lecons'] as Map)['1'] as Map<String, dynamic>);
    final octets = await tester.runAsync(() async => fabriquerFichePdf(contenuFiche(lecon), await chargerPolicesFiche()));
    File('$_dossier/fiche_lecon_1.pdf')
      ..createSync(recursive: true)
      ..writeAsBytesSync(octets!);
  });

  // Mode projection (D35) : ouverture et une partie du cours, en web large.
  testWidgets('projection', (tester) async {
    await lancerApp(tester, depot: FauxDepot(), chemin: '/lecon/1/projection', taille: tailleWeb);
    await _capturer(tester, 'web_20_projection_ouverture');
    await tester.tap(find.byTooltip('Partie suivante'));
    await _capturer(tester, 'web_21_projection_partie');
  });

  // Captures pour la fiche Google Play (docs/PLAY_STORE.md) : 1080 × 1920
  // (360 × 640 à la densité 3), le rapport 9:16 que Google accepte, dans
  // build/captures/play/. La leçon 1 reçoit son vrai script « À retenir » et
  // ses vrais indices, lus dans les brouillons du dépôt (contenu/), comme en
  // base : le jeu enregistré date d'avant ces colonnes.
  testWidgets('play_store', (tester) async {
    const taille = Size(360, 640);
    final donnees = jsonDecode(jsonEncode(donneesReelles)) as Map<String, dynamic>;
    final lecon = (donnees['lecons'] as Map)['1'] as Map<String, dynamic>;
    lecon['script_retenir'] = jsonDecode(File('contenu/scripts_retenir/lecon_1.json').readAsStringSync());
    final indices = jsonDecode(File('contenu/indices/lecon_1.json').readAsStringSync()) as Map<String, dynamic>;
    for (final e in (lecon['exercices'] as List).cast<Map<String, dynamic>>()) {
      e['indice'] = indices['${e['id']}'];
    }
    // Classes, matières et chapitres d'aujourd'hui (relever_donnees.py, à
    // relancer avant de refaire les captures) : le jeu enregistré date
    // d'avant les publications et afficherait « Pas encore de leçon ».
    donnees.addAll(_donnees4eme());
    Future<void> ouvrir(String chemin, {Compte? compte, Preferences? preferences}) => lancerApp(
          tester,
          depot: FauxDepot(donnees),
          chemin: chemin,
          taille: taille,
          compte: compte,
          preferences: preferences,
        );
    Future<void> capturer(String nom) async {
      await tester.pumpAndSettle();
      await tester.runAsync(() async {
        final image = await captureImage(find.byType(SamaClasseApp).evaluate().single);
        expect((image.width, image.height), (1080, 1920), reason: 'format exigé par Google Play');
        final octets = await image.toByteData(format: ui.ImageByteFormat.png);
        File('$_dossier/play/$nom.png')
          ..createSync(recursive: true)
          ..writeAsBytesSync(octets!.buffer.asUint8List());
      });
    }

    await ouvrir('/', preferences: _preferencesAwa());
    await capturer('1_accueil');

    await ouvrir('/classe/1/matiere/2');
    await capturer('2_matiere');

    await ouvrir('/lecon/1');
    await capturer('3_lecon');

    await ouvrir('/lecon/1');
    await tester.pumpAndSettle();
    await tester.tap(find.text('À retenir').first);
    await capturer('4_a_retenir');

    await ouvrir('/lecon/1/exercices');
    await tester.pumpAndSettle();
    final bouton = find.text('Voir un indice');
    await tester.ensureVisible(bouton);
    await tester.pumpAndSettle();
    await tester.tap(bouton);
    await capturer('5_exercice_indice');
    await tester.tap(find.text('Voir le corrigé'));
    await tester.pumpAndSettle();
    // Le corrigé s'ajoute sous l'indice : on fait défiler jusqu'à lui.
    await tester.drag(find.byType(Scrollable).first, const Offset(0, -650));
    await capturer('6_exercice_corrige');

    await ouvrir('/lecon/1/reviser');
    await capturer('7_interroge_moi');

    await ouvrir(
      '/suivi',
      compte: _compteAvecSuivi(),
      preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 1, prenom: 'Awa')),
    );
    await capturer('8_suivi');
  });

  // « Un indice avant le corrigé » (D39) : bouton, puis encadré ouvert.
  for (final (suffixe, echelle) in [('', 1.0), ('_200', 2.0)]) {
    testWidgets('indice$suffixe', (tester) async {
      final donnees = jsonDecode(jsonEncode(donneesReelles)) as Map<String, dynamic>;
      final lecon = (donnees['lecons'] as Map)['1'] as Map<String, dynamic>;
      ((lecon['exercices'] as List).first as Map<String, dynamic>)['indice'] =
          'Relis la notion « Phénomène physique » dans **À retenir** : la nature du corps change-t-elle ?';
      await lancerApp(tester, depot: FauxDepot(donnees), chemin: '/lecon/1/exercices', echelleTexte: echelle);
      await _capturer(tester, 'tel${suffixe}_45_indice_bouton');
      final bouton = find.text('Voir un indice');
      if (bouton.evaluate().isEmpty) {
        await tester.scrollUntilVisible(bouton, 200, scrollable: find.byType(Scrollable).first);
      }
      await tester.ensureVisible(bouton);
      await tester.pumpAndSettle();
      await tester.tap(bouton);
      await _capturer(tester, 'tel${suffixe}_46_indice_ouvert');
    });
  }

  // « Signaler une erreur » (D38) : fenêtre depuis un exercice (formulaire
  // rempli, erreur, merci), à 100 % et 200 %, puis la section des rédacteurs.
  for (final (suffixe, echelle) in [('', 1.0), ('_200', 2.0)]) {
    testWidgets('signalement$suffixe', (tester) async {
      Future<void> montrer(Finder cible) async {
        if (cible.evaluate().isEmpty) {
          await tester.scrollUntilVisible(cible, 200, scrollable: find.byType(Scrollable).first);
        }
        await tester.ensureVisible(cible);
        await tester.pumpAndSettle();
      }

      final envoi = FauxSignalement()..enPanne = true;
      await lancerApp(tester, depot: FauxDepot(), signalement: envoi, chemin: '/lecon/1/exercices', echelleTexte: echelle);
      await tester.pumpAndSettle();
      await montrer(find.text('Signaler une erreur'));
      await _capturer(tester, 'tel${suffixe}_40_signaler_bouton');
      await tester.tap(find.text('Signaler une erreur'));
      await _capturer(tester, 'tel${suffixe}_41_signaler_vide');
      await tester.tap(find.text('Le corrigé me semble faux'));
      // L'exercice a ses propres champs : on vise celui de la fenêtre.
      await tester.enterText(
        find.descendant(of: find.byType(BottomSheet), matching: find.byType(TextField)),
        'Dans mon cahier, le résultat est 12.',
      );
      await tester.pumpAndSettle();
      await tester.ensureVisible(find.text('Envoyer'));
      await tester.tap(find.text('Envoyer'));
      await _capturer(tester, 'tel${suffixe}_42_signaler_erreur');
      envoi.enPanne = false;
      await tester.ensureVisible(find.text('Envoyer'));
      await tester.tap(find.text('Envoyer'));
      await _capturer(tester, 'tel${suffixe}_43_signaler_merci');

      Signalement s(int id, int? exercice, int? ordre, String motif, String? precision) => Signalement.fromJson({
            'id': id,
            'lecon_id': 1,
            'exercice_id': exercice,
            'motif': motif,
            'precision_texte': precision,
            'recu_le': '2026-11-21T19:15:00+00:00',
            'lecons': {'titre': 'Introduction aux sciences physiques'},
            'exercices': ordre == null ? null : {'ordre': ordre},
          });
      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(connecte: 'redacteur@exemple.sn'),
        redaction: FausseRedaction(redacteur: true, signalements: [
          s(1, 22, 3, 'corrige_faux', 'Dans mon cahier, le résultat est 12.'),
          s(2, null, null, 'faute', null),
        ]),
        chemin: '/validation',
        echelleTexte: echelle,
      );
      await _capturer(tester, 'tel${suffixe}_44_signalements_redacteur');
    });
  }
}
