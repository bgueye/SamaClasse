// Emploi du temps (D44), étape 4 : la saisie par le parent.
// * Logique pure de la grille (horaires, jours, cases, copie, modifications).
// * Parcours dans la vraie application, sans réseau : première saisie,
//   modification, quitter sans enregistrer, chevauchement, erreur réseau,
//   accès refusé sans connexion, 200 % et web large.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/emploi_du_temps/grille_saisie.dart';
import 'package:samaclasse/features/emploi_du_temps/outils_emploi.dart';

import '../outils/faux_depot.dart';

Heure _h(String t) => Heure.parse(t);
Horaire _hor(String debut, String fin) => (debut: _h(debut), fin: _h(fin));

Creneau _c(int jour, String debut, String fin, {int? matiere, String? libelle, String? note}) =>
    Creneau(jour: jour, debut: _h(debut), fin: _h(fin), matiereId: matiere, libelle: libelle, note: note);

const _awa = Enfant(id: 7, prenom: 'Awa', classeId: 2);
const _consultation = '/emploi-du-temps/7?prenom=Awa&classe=2';

/// Emploi du temps existant : français (4) le lundi, EPS le vendredi.
final _existant = [
  _c(1, '08:00', '08:55', matiere: 4),
  _c(1, '08:55', '09:55', matiere: 4, note: 'Salle 07'),
  _c(5, '08:00', '08:55', libelle: 'EPS'),
];

void main() {
  setUp(() => horlogeEmploi = () => DateTime(2026, 12, 7, 7)); // lundi matin
  tearDown(() => horlogeEmploi = DateTime.now);

  group('GrilleSaisie (logique pure)', () {
    test('emploi du temps vide : lundi à vendredi, aucun horaire, non modifiée', () {
      final g = GrilleSaisie.depuis(const []);
      expect(g.jours, [1, 2, 3, 4, 5]);
      expect(g.horaires, isEmpty);
      expect(g.modifiee, isFalse);
      expect(g.versCreneaux(), isEmpty);
    });

    test('emploi du temps existant : horaires, jours et cases retrouvés', () {
      final g = GrilleSaisie.depuis(_existant);
      expect(g.jours, [1, 5]);
      expect(g.horaires, [_hor('08:00', '08:55'), _hor('08:55', '09:55')]);
      expect(g.caseDe(1, _hor('08:55', '09:55')), const ContenuCase(matiereId: 4, note: 'Salle 07'));
      expect(g.caseDe(5, _hor('08:55', '09:55')), isNull);
      expect(g.versCreneaux(), trierCreneaux(_existant));
      expect(g.modifiee, isFalse);
    });

    test('horaire suivant : 8h00 – 8h55, puis à la suite, borné à 23h55', () {
      expect(horaireSuivant(const []), _hor('08:00', '08:55'));
      expect(horaireSuivant([_hor('08:00', '08:55'), _hor('10:00', '10:55')]), _hor('10:55', '11:50'));
      expect(horaireSuivant([_hor('22:00', '23:30')]), _hor('23:30', '23:55'));
    });

    test('ajouter un horaire : trié ; refusé si fin ≤ début ou en double', () {
      final g = GrilleSaisie.depuis(const []);
      expect(g.ajouterHoraire(_hor('10:00', '10:55')), isNull);
      expect(g.ajouterHoraire(_hor('08:00', '08:55')), isNull);
      expect(g.horaires.first, _hor('08:00', '08:55'));
      expect(g.ajouterHoraire(_hor('09:00', '09:00')), 'L’heure de fin doit être après l’heure de début.');
      expect(g.ajouterHoraire(_hor('09:00', '08:00')), isNotNull);
      expect(g.ajouterHoraire(_hor('08:00', '08:55')), 'Cet horaire existe déjà.');
      expect(g.horaires, hasLength(2));
    });

    test('modifier un horaire : ses cases suivent ; refus en double', () {
      final g = GrilleSaisie.depuis(_existant);
      expect(g.modifierHoraire(_hor('08:00', '08:55'), _hor('08:00', '09:00')), isNull);
      expect(g.caseDe(1, _hor('08:00', '09:00'))?.matiereId, 4);
      expect(g.caseDe(5, _hor('08:00', '09:00'))?.libelle, 'EPS');
      expect(g.caseDe(1, _hor('08:00', '08:55')), isNull);
      expect(g.modifierHoraire(_hor('08:00', '09:00'), _hor('08:55', '09:55')), 'Cet horaire existe déjà.');
      expect(g.modifiee, isTrue);
    });

    test('retirer un horaire retire ses cases', () {
      final g = GrilleSaisie.depuis(_existant);
      expect(g.coursSurHoraire(_hor('08:00', '08:55')), 2);
      g.retirerHoraire(_hor('08:00', '08:55'));
      expect(g.horaires, [_hor('08:55', '09:55')]);
      expect(g.versCreneaux(), [_existant[1]]);
    });

    test('décocher un jour : ses cours ne partent pas, mais reviennent si on le recoche', () {
      final g = GrilleSaisie.depuis(_existant);
      g.basculerJour(5);
      expect(g.jours, [1]);
      expect(g.versCreneaux().where((c) => c.jour == 5), isEmpty);
      g.basculerJour(5);
      expect(g.versCreneaux(), trierCreneaux(_existant));
      g.basculerJour(6);
      expect(g.jours, [1, 5, 6]);
    });

    test('remplir et vider une case', () {
      final g = GrilleSaisie.depuis(_existant);
      g.definirCase(5, _hor('08:55', '09:55'), const ContenuCase(libelle: 'Arabe', note: 'Tous les 15 jours'));
      expect(g.versCreneaux(), contains(_c(5, '08:55', '09:55', libelle: 'Arabe', note: 'Tous les 15 jours')));
      g.definirCase(1, _hor('08:00', '08:55'), null);
      expect(g.coursDuJourRemplis(1), 1);
      expect(g.modifiee, isTrue);
    });

    test('copier un jour sur d’autres : remplace leurs cours', () {
      final g = GrilleSaisie.depuis(_existant)..basculerJour(2);
      g.copierJour(1, [2, 5]);
      expect(coursDuJour(g.versCreneaux(), 2).map((c) => c.matiereId), [4, 4]);
      expect(coursDuJour(g.versCreneaux(), 5).map((c) => c.matiereId), [4, 4]);
      expect(coursDuJour(g.versCreneaux(), 5).last.note, 'Salle 07');
    });

    test('vider un jour', () {
      final g = GrilleSaisie.depuis(_existant)..viderJour(1);
      expect(g.coursDuJourRemplis(1), 0);
      expect(g.versCreneaux(), [_existant[2]]);
    });

    test('revenir à l’état de départ : plus modifiée', () {
      final g = GrilleSaisie.depuis(_existant);
      g.definirCase(1, _hor('08:00', '08:55'), null);
      expect(g.modifiee, isTrue);
      g.definirCase(1, _hor('08:00', '08:55'), const ContenuCase(matiereId: 4));
      expect(g.modifiee, isFalse);
    });

    test('message des chevauchements', () {
      final paires = chevauchements([_c(1, '08:00', '09:55', matiere: 4), _c(1, '09:00', '10:00', matiere: 1)]);
      expect(messageChevauchements(paires), 'Lundi : 8h00 – 9h55 et 9h00 – 10h00 se recouvrent.');
    });

    test('texte libre nettoyé : espaces, vide, longueur', () {
      expect(texteNettoye('  Salle   07 ', 40), 'Salle 07');
      expect(texteNettoye('   ', 40), isNull);
      expect(texteNettoye(null, 40), isNull);
      expect(texteNettoye('x' * 50, 30), hasLength(30));
    });
  });

  group('Saisie dans l’application', () {
    /// Ouvre la consultation puis la saisie (pour que « Retour » y revienne).
    Future<FauxCompte> ouvrirSaisie(
      WidgetTester tester, {
      List<Creneau> emploi = const [],
      double echelle = 1,
      Size taille = tailleTelephone,
    }) async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: emploi});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _consultation, echelleTexte: echelle, taille: taille);
      await tester.pumpAndSettle();
      final bouton = emploi.isEmpty ? find.text('Ajouter l’emploi du temps') : find.text('Modifier l’emploi du temps');
      await tester.tap(bouton);
      await tester.pumpAndSettle();
      return compte;
    }

    Future<void> toucher(WidgetTester tester, Finder f) async {
      await tester.ensureVisible(f);
      await tester.pumpAndSettle();
      await tester.tap(f);
      await tester.pumpAndSettle();
    }

    testWidgets('première saisie complète, copie d’un jour, enregistrement', (tester) async {
      final compte = await ouvrirSaisie(tester);
      // Étape 1 : horaires et jours.
      expect(find.text('Jours de classe'), findsOneWidget);
      expect(find.text('Aucun horaire pour l’instant.'), findsOneWidget);
      expect(find.text('Enregistrer'), findsOneWidget);
      await toucher(tester, find.text('Ajouter un horaire'));
      expect(find.text('Nouvel horaire'), findsOneWidget);
      await toucher(tester, find.text('Valider'));
      expect(find.text('8h00 – 8h55'), findsOneWidget);
      await toucher(tester, find.text('Ajouter un horaire'));
      await toucher(tester, find.text('Valider'));
      expect(find.text('8h55 – 9h50'), findsOneWidget);

      // Étape 2 : les cours du lundi.
      await toucher(tester, find.text('Suivant : les cours'));
      expect(find.text('Lundi'), findsOneWidget);
      expect(find.text('Pas cours'), findsNWidgets(2));
      await toucher(tester, find.text('Pas cours').first);
      expect(find.text('Lundi, 8h00 – 8h55'), findsOneWidget);
      await toucher(tester, find.text('Français'));
      await toucher(tester, find.text('Valider'));
      expect(find.text('Français'), findsOneWidget);

      await toucher(tester, find.text('Pas cours'));
      await toucher(tester, find.text('Autre (EPS, arabe…)'));
      await tester.enterText(find.widgetWithText(TextField, 'Nom du cours'), 'EPS');
      await tester.enterText(find.widgetWithText(TextField, 'Salle ou remarque (facultatif)'), ' Terrain ');
      await tester.pumpAndSettle();
      await toucher(tester, find.text('Valider'));
      expect(find.text('EPS'), findsOneWidget);
      expect(find.text('Terrain'), findsOneWidget);

      // Copier lundi sur mardi.
      await toucher(tester, find.text('Copier ce jour sur…'));
      await toucher(tester, find.text('Mardi'));
      await toucher(tester, find.text('Copier'));
      expect(find.text('Lundi copié sur Mardi.'), findsOneWidget);

      await toucher(tester, find.text('Enregistrer'));
      final envoye = compte.emploisEnregistres.single;
      expect(envoye.$1, 7);
      expect(envoye.$2, [
        _c(1, '08:00', '08:55', matiere: 4),
        _c(1, '08:55', '09:50', libelle: 'EPS', note: 'Terrain'),
        _c(2, '08:00', '08:55', matiere: 4),
        _c(2, '08:55', '09:50', libelle: 'EPS', note: 'Terrain'),
      ]);
      // Retour à la consultation, relue.
      expect(find.text('Emploi du temps enregistré.'), findsOneWidget);
      expect(find.text('Modifier l’emploi du temps'), findsOneWidget);
      expect(find.text('Terrain'), findsOneWidget);
    });

    testWidgets('modifier un emploi du temps existant : ouvert sur les cours', (tester) async {
      final compte = await ouvrirSaisie(tester, emploi: _existant);
      expect(find.text('Touchez un horaire pour choisir le cours.'), findsOneWidget);
      expect(find.text('Salle 07'), findsOneWidget);
      // Rien n'a changé : « Enregistrer » inactif.
      expect(tester.widget<FilledButton>(find.widgetWithText(FilledButton, 'Enregistrer')).onPressed, isNull);
      await toucher(tester, find.text('Français').first);
      await toucher(tester, find.text('Pas cours'));
      await toucher(tester, find.text('Valider'));
      await toucher(tester, find.text('Enregistrer'));
      expect(compte.emploisEnregistres.single.$2, [_existant[1], _existant[2]]);
    });

    testWidgets('quitter sans enregistrer : confirmation, rien n’est envoyé', (tester) async {
      final compte = await ouvrirSaisie(tester, emploi: _existant);
      await toucher(tester, find.text('Vider ce jour'));
      await toucher(tester, find.text('Vider'));
      await toucher(tester, find.text('Retour'));
      expect(find.text('Quitter sans enregistrer ?'), findsOneWidget);
      await toucher(tester, find.text('Continuer la saisie'));
      expect(find.text('Touchez un horaire pour choisir le cours.'), findsOneWidget);
      await toucher(tester, find.text('Retour'));
      await toucher(tester, find.text('Quitter'));
      expect(find.text('Modifier l’emploi du temps'), findsOneWidget);
      expect(compte.emploisEnregistres, isEmpty);
      expect(find.text('Salle 07'), findsOneWidget);
    });

    testWidgets('sans changement, « Retour » sort sans confirmation', (tester) async {
      await ouvrirSaisie(tester, emploi: _existant);
      await toucher(tester, find.text('Retour'));
      expect(find.text('Quitter sans enregistrer ?'), findsNothing);
      expect(find.text('Modifier l’emploi du temps'), findsOneWidget);
    });

    testWidgets('des cours qui se recouvrent : signalés, rien n’est envoyé', (tester) async {
      final compte = await ouvrirSaisie(tester, emploi: [
        _c(1, '08:00', '09:55', matiere: 4),
        _c(1, '09:00', '10:00', matiere: 1),
      ]);
      // Une modification pour activer « Enregistrer ».
      await toucher(tester, find.text('Mathématiques'));
      await toucher(tester, find.text('Autre (EPS, arabe…)'));
      await tester.enterText(find.widgetWithText(TextField, 'Nom du cours'), 'Arabe');
      await tester.pumpAndSettle();
      await toucher(tester, find.text('Valider'));
      await toucher(tester, find.text('Enregistrer'));
      expect(find.text('Des cours se recouvrent'), findsOneWidget);
      expect(find.textContaining('Lundi : 8h00 – 9h55 et 9h00 – 10h00 se recouvrent.'), findsOneWidget);
      await toucher(tester, find.text('Corriger'));
      expect(compte.emploisEnregistres, isEmpty);
    });

    testWidgets('erreur réseau à l’enregistrement : message, la saisie reste', (tester) async {
      final compte = await ouvrirSaisie(tester, emploi: _existant);
      compte.pannes['enregistrerEmploiDuTemps'] = 1;
      await toucher(tester, find.text('Vider ce jour'));
      await toucher(tester, find.text('Vider'));
      await toucher(tester, find.text('Enregistrer'));
      expect(find.text('Enregistrement impossible. Vérifiez votre connexion, puis réessayez.'), findsOneWidget);
      expect(find.text('Touchez un horaire pour choisir le cours.'), findsOneWidget);
      // Le réseau revient : on réessaie, une fois le message disparu (il
      // recouvre le bas de l'écran quelques secondes).
      await tester.pump(const Duration(seconds: 5));
      await tester.pumpAndSettle();
      await toucher(tester, find.text('Enregistrer'));
      expect(compte.emploisEnregistres.single.$2, [_existant[2]]);
    });

    testWidgets('horaire : fin avant le début refusée dans la fenêtre', (tester) async {
      await ouvrirSaisie(tester);
      await toucher(tester, find.text('Ajouter un horaire'));
      // Deux listes « 8 h » (début et fin) : on met la fin à 7 h.
      await toucher(tester, find.text('8 h').last);
      await toucher(tester, find.text('7 h').last);
      expect(find.text('L’heure de fin doit être après l’heure de début.'), findsOneWidget);
      expect(tester.widget<FilledButton>(find.widgetWithText(FilledButton, 'Valider')).onPressed, isNull);
    });

    testWidgets('retirer un horaire qui a des cours : confirmation', (tester) async {
      await ouvrirSaisie(tester, emploi: _existant);
      await toucher(tester, find.text('1. Horaires et jours'));
      await toucher(tester, find.byTooltip('Retirer l’horaire de 8 heures à 8 heures 55'));
      expect(find.text('Les 2 cours de cet horaire seront retirés.'), findsOneWidget);
      await toucher(tester, find.text('Retirer'));
      expect(find.text('8h00 – 8h55'), findsNothing);
      expect(find.text('8h55 – 9h55'), findsOneWidget);
    });

    testWidgets('« Cours » refusé sans horaire', (tester) async {
      await ouvrirSaisie(tester);
      await toucher(tester, find.text('2. Cours'));
      expect(find.text('Ajoutez au moins un horaire et un jour de classe.'), findsOneWidget);
      expect(find.text('Jours de classe'), findsOneWidget);
    });

    testWidgets('sans connexion de parent : réservé aux parents', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), compte: FauxCompte(lieA: _awa), chemin: '/emploi-du-temps/7/modifier?prenom=Awa&classe=2');
      await tester.pumpAndSettle();
      expect(find.text('Réservé aux parents'), findsOneWidget);
    });

    testWidgets('consultation sur le téléphone de l’enfant : pas de « Modifier »', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), compte: FauxCompte(lieA: _awa, emplois: {7: _existant}), chemin: _consultation);
      await tester.pumpAndSettle();
      expect(find.text('Modifier l’emploi du temps'), findsNothing);
    });

    testWidgets('téléphone à 200 % : étapes, fenêtre d’une case, sans débordement', (tester) async {
      await ouvrirSaisie(tester, emploi: _existant, echelle: 2);
      // À 200 %, la liste se construit au fil du défilement.
      final liste = find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)).first;
      await tester.scrollUntilVisible(find.text('Français'), 100, scrollable: liste);
      await toucher(tester, find.text('Français').first);
      expect(find.text('Autre (EPS, arabe…)'), findsOneWidget);
      await tester.tapAt(const Offset(195, 10)); // ferme la fenêtre sans valider
      await tester.pumpAndSettle();
      await toucher(tester, find.text('1. Horaires et jours'));
      expect(find.text('Jours de classe'), findsOneWidget);
      await toucher(tester, find.text('Ajouter un horaire'));
      expect(find.text('Nouvel horaire'), findsOneWidget);
    });

    testWidgets('web large', (tester) async {
      await ouvrirSaisie(tester, emploi: _existant, taille: tailleWeb);
      expect(find.text('Touchez un horaire pour choisir le cours.'), findsOneWidget);
    });
  });
}
