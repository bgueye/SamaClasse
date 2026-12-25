// Emploi du temps (D44), étape 3 : outils d'affichage (logique pure), écran
// de consultation (quatre états, parent et téléphone lié, jours, lien vers la
// matière, 200 %, web large), carte « Aujourd'hui » de l'accueil et bouton de
// l'espace parents, dans la vraie application, sans réseau.

import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:samaclasse/data/data.dart';
import 'package:samaclasse/features/emploi_du_temps/outils_emploi.dart';

import '../outils/faux_depot.dart';

Creneau _c(int jour, String debut, String fin, {int? matiere, String? libelle, String? note}) => Creneau(
      jour: jour,
      debut: Heure.parse(debut),
      fin: Heure.parse(fin),
      matiereId: matiere,
      libelle: libelle,
      note: note,
    );

/// Emploi du temps de Seconde L, d'après la photo de docs/photos (extrait).
/// Matières du jeu de test pour la Seconde L (classe 2) : français 4,
/// histoire 5, mathématiques 1, SVT 3, économie 10.
final _secondeL = [
  _c(1, '08:00', '08:55', matiere: 4),
  _c(1, '08:55', '09:55', matiere: 4, note: 'Salle 07'),
  _c(1, '12:15', '13:10', libelle: 'Anglais'),
  _c(2, '10:00', '10:55', matiere: 5),
  _c(5, '08:00', '08:55', libelle: 'EPS'),
  _c(5, '12:15', '13:10', matiere: 1),
];

const _awa = Enfant(id: 7, prenom: 'Awa', classeId: 2);

/// Lundi 7 décembre 2026 à l'heure donnée.
DateTime _lundi(int heure, [int minute = 0]) => DateTime(2026, 12, 7, heure, minute);

const _adresse = '/emploi-du-temps/7?prenom=Awa&classe=2';

MatiereDeClasse _matiere(int id, String nom, String slug) =>
    MatiereDeClasse(classeId: 2, matiereId: id, slug: slug, nom: nom, nbChapitres: 0, nbLecons: 0);

void main() {
  tearDown(() => horlogeEmploi = DateTime.now);

  group('Outils d’affichage', () {
    final matieres = {4: _matiere(4, 'Français', 'francais'), 1: _matiere(1, 'Mathématiques', 'mathematiques')};

    test('adresse avec prénom et classe, encodée', () {
      expect(adresseEmploiDuTemps(enfantId: 7, prenom: 'Awa', classeId: 2), _adresse);
      expect(adresseEmploiDuTemps(enfantId: 3, prenom: 'Mame Diarra', classeId: 1),
          '/emploi-du-temps/3?prenom=Mame+Diarra&classe=1');
    });

    test('nom du cours : matière, libellé, sinon « Cours »', () {
      expect(nomCours(_c(1, '08:00', '09:00', matiere: 4), matieres), 'Français');
      expect(nomCours(_c(1, '08:00', '09:00', libelle: 'EPS'), matieres), 'EPS');
      expect(nomCours(_c(1, '08:00', '09:00', matiere: 99), matieres), 'Cours');
    });

    test('plage horaire et phrase du lecteur d’écran', () {
      final c = _c(1, '08:55', '09:55', matiere: 4, note: 'Salle 07');
      expect(plageHoraire(c), '8h55 – 9h55');
      expect(libelleLecteurCours(c, 'Français'), 'Lundi, de 8 heures 55 à 9 heures 55, Français, Salle 07');
      expect(libelleLecteurCours(_c(2, '10:00', '11:00', libelle: 'EPS'), 'EPS', avecJour: false),
          'de 10 heures à 11 heures, EPS');
    });

    test('annonce : en ce moment, prochain cours, premier cours d’un autre jour', () {
      (String, String) annonce(int jour, DateTime maintenant) {
        final (:cours, :phrase) = annonceCours(_secondeL, jour, maintenant, matieres);
        return ('${cours.debut.libelle} ${nomCours(cours, matieres)}', phrase.split('. ').first);
      }

      expect(annonce(1, _lundi(8, 30)), ('8h00 Français', 'En ce moment'));
      expect(annonce(1, _lundi(10, 30)), ('12h15 Anglais', 'Ton prochain cours'));
      expect(annonce(2, _lundi(14)), ('10h00 Cours', 'Ton premier cours'));
      expect(annonce(5, _lundi(14)), ('8h00 EPS', 'Ton premier cours'));
      // Les cours d'après, dans l'ordre ; rien après le dernier.
      expect(annonceCours(_secondeL, 1, _lundi(8, 30), matieres).phrase, startsWith('En ce moment. Ensuite : '));
      expect(annonceCours(_secondeL, 1, _lundi(8, 30), matieres).phrase, contains('Anglais'));
    });
  });

  group('Écran « Emploi du temps »', () {
    testWidgets('parent : jour ouvert sur aujourd’hui, cours, note, cours en cours', (tester) async {
      horlogeEmploi = () => _lundi(8, 30);
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps d’Awa'), findsOneWidget);
      expect(find.text('Aujourd’hui'), findsOneWidget);
      expect(find.text('8h00 – 8h55'), findsOneWidget);
      expect(find.text('Salle 07'), findsOneWidget);
      expect(find.text('Anglais'), findsOneWidget);
      // Cours en cours : écrit, pas seulement une bordure.
      expect(find.text('En ce moment'), findsOneWidget);
      // Onglets des jours de classe seulement (lundi, mardi, vendredi).
      expect(find.text('Lun'), findsOneWidget);
      expect(find.text('Mar'), findsOneWidget);
      expect(find.text('Ven'), findsOneWidget);
      expect(find.text('Mer'), findsNothing);
      expect(find.bySemanticsLabel('Lundi, aujourd’hui'), findsOneWidget);
    });

    testWidgets('changer de jour ; samedi soir : ouvert sur lundi', (tester) async {
      horlogeEmploi = () => DateTime(2026, 12, 12, 19); // samedi
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Lundi'), findsOneWidget);
      expect(find.text('Français'), findsNWidgets(2));
      await tester.tap(find.text('Ven'));
      await tester.pumpAndSettle();
      expect(find.text('Vendredi'), findsOneWidget);
      expect(find.text('EPS'), findsOneWidget);
      expect(find.text('Mathématiques'), findsOneWidget);
      expect(find.text('Français'), findsNothing);
    });

    testWidgets('un cours de la classe ouvre la matière ; « EPS » ne s’ouvre pas', (tester) async {
      horlogeEmploi = () => DateTime(2026, 12, 11, 7); // vendredi matin
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.bySemanticsLabel(RegExp(r'^de 8 heures à 8 heures 55, EPS$')), findsOneWidget);
      await tester.tap(find.text('Mathématiques'));
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps d’Awa'), findsNothing);
      expect(find.text('Mathématiques'), findsWidgets); // écran de la matière
    });

    testWidgets('téléphone lié : lit l’emploi du temps de son enfant', (tester) async {
      horlogeEmploi = () => _lundi(10, 30);
      final compte = FauxCompte(lieA: _awa, emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Anglais'), findsOneWidget);
    });

    testWidgets('vide : parent (vouvoiement) et enfant (tutoiement)', (tester) async {
      await lancerApp(tester, depot: FauxDepot(), compte: FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa]), chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Pas encore d’emploi du temps'), findsOneWidget);
      expect(find.text('L’emploi du temps d’Awa n’a pas encore été ajouté.'), findsOneWidget);

      await lancerApp(tester, depot: FauxDepot(), compte: FauxCompte(lieA: _awa), chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Demande à ton parent de l’ajouter depuis son espace parents.'), findsOneWidget);
    });

    testWidgets('chargement, puis erreur avec « Réessayer »', (tester) async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL})
        ..attente = Completer<void>()
        ..pannes['emploiDuTemps'] = 1;
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse);
      await tester.pump();
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      compte.attente!.complete();
      compte.attente = null;
      await tester.pumpAndSettle();
      expect(find.text('Impossible de charger'), findsOneWidget);
      await tester.tap(find.text('Réessayer'));
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps d’Awa'), findsOneWidget);
      expect(find.text('Impossible de charger'), findsNothing);
    });

    testWidgets('sans réseau : la copie du téléphone, avec une mention', (tester) async {
      horlogeEmploi = () => _lundi(9);
      final stockage = FauxStockageEmplois()..textes[7] = encoderCreneaux(_secondeL);
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa])..pannes['emploiDuTemps'] = 1;
      await lancerApp(tester, depot: FauxDepot(), compte: compte, stockageEmplois: stockage, chemin: _adresse);
      await tester.pumpAndSettle();
      expect(find.text('Version gardée sur ce téléphone (pas de connexion).'), findsOneWidget);
      expect(find.text('Salle 07'), findsOneWidget);
    });

    testWidgets('téléphone à 200 % : onglets et cartes sans débordement', (tester) async {
      horlogeEmploi = () => _lundi(8, 30);
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse, echelleTexte: 2);
      await tester.pumpAndSettle();
      // La liste des cours (pas les onglets des jours, qui défilent aussi).
      final liste = find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)).first;
      await tester.scrollUntilVisible(find.text('Anglais'), 100, scrollable: liste);
      expect(find.text('Anglais'), findsOneWidget);
      await tester.scrollUntilVisible(find.text('Ven'), -100, scrollable: liste);
      await tester.tap(find.text('Ven'));
      await tester.pumpAndSettle();
      expect(find.text('EPS'), findsOneWidget);
    });

    testWidgets('web large : la grille de la semaine', (tester) async {
      horlogeEmploi = () => _lundi(9);
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: _adresse, taille: tailleWeb);
      await tester.pumpAndSettle();
      expect(find.byType(Table), findsOneWidget);
      expect(find.text('Horaires'), findsOneWidget);
      for (final jour in ['Lundi', 'Mardi', 'Vendredi']) {
        expect(find.text(jour), findsOneWidget);
      }
      expect(find.text('12h15 – 13h10'), findsOneWidget);
      expect(find.text('Lun'), findsNothing);
    });

    testWidgets('adresse sans prénom ni classe : s’affiche quand même', (tester) async {
      horlogeEmploi = () => _lundi(9);
      final compte = FauxCompte(lieA: _awa, emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: '/emploi-du-temps/7');
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps de ton enfant'), findsOneWidget);
      // Sans classe, pas de nom de matière : « Cours », et les libellés libres.
      expect(find.text('Anglais'), findsOneWidget);
      expect(find.text('Cours'), findsWidgets);
    });
  });

  group('Carte « Aujourd’hui » (accueil)', () {
    testWidgets('téléphone lié, un lundi matin : cours du jour, prochain cours', (tester) async {
      horlogeEmploi = () => _lundi(10, 30);
      final compte = FauxCompte(lieA: _awa, emplois: {7: _secondeL});
      final preferences = FaussesPreferences(classe: 2, enfant: const EnfantActif(id: 7, prenom: 'Awa', lie: true));
      await lancerApp(tester, depot: FauxDepot(), compte: compte, preferences: preferences);
      await tester.pumpAndSettle();
      expect(find.text('Aujourd’hui'), findsOneWidget);
      expect(find.text('12h15'), findsOneWidget);
      expect(find.textContaining('Ton prochain cours'), findsOneWidget);
      await tester.tap(find.text('Emploi du temps'));
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps d’Awa'), findsOneWidget);
    });

    testWidgets('après les cours : le prochain jour de classe', (tester) async {
      horlogeEmploi = () => _lundi(16);
      final compte = FauxCompte(lieA: _awa, emplois: {7: _secondeL});
      final preferences = FaussesPreferences(classe: 2, enfant: const EnfantActif(id: 7, prenom: 'Awa', lie: true));
      await lancerApp(tester, depot: FauxDepot(), compte: compte, preferences: preferences);
      await tester.pumpAndSettle();
      expect(find.text('Demain'), findsOneWidget);
      expect(find.text('10h00'), findsOneWidget);
      expect(find.textContaining('Ton premier cours'), findsOneWidget);

      // Toucher le cours ouvre directement la matière.
      await tester.tap(find.text('10h00'));
      await tester.pumpAndSettle();
      expect(find.textContaining('Seconde L, '), findsOneWidget);
    });

    testWidgets('sans réseau : la copie du téléphone suffit', (tester) async {
      horlogeEmploi = () => _lundi(7);
      final compte = FauxCompte(lieA: _awa)..pannes['emploiDuTemps'] = 1;
      final stockage = FauxStockageEmplois()..textes[7] = encoderCreneaux(_secondeL);
      final preferences = FaussesPreferences(classe: 2, enfant: const EnfantActif(id: 7, prenom: 'Awa', lie: true));
      await lancerApp(tester, depot: FauxDepot(), compte: compte, preferences: preferences, stockageEmplois: stockage);
      await tester.pumpAndSettle();
      expect(find.text('8h00'), findsOneWidget);
      expect(find.textContaining('Ton prochain cours'), findsOneWidget);
    });

    testWidgets('pas de carte sans profil enfant, ni sans emploi du temps', (tester) async {
      horlogeEmploi = () => _lundi(9);
      await lancerApp(tester, depot: FauxDepot(), compte: FauxCompte(lieA: _awa, emplois: {7: _secondeL}));
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps'), findsNothing);

      await lancerApp(
        tester,
        depot: FauxDepot(),
        compte: FauxCompte(lieA: _awa),
        preferences: FaussesPreferences(classe: 1, enfant: const EnfantActif(id: 7, prenom: 'Awa', lie: true)),
      );
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps'), findsNothing);
    });

    testWidgets('carte à 200 % sans débordement', (tester) async {
      horlogeEmploi = () => _lundi(8, 30);
      final compte = FauxCompte(lieA: _awa, emplois: {7: _secondeL});
      final preferences = FaussesPreferences(classe: 2, enfant: const EnfantActif(id: 7, prenom: 'Awa', lie: true));
      await lancerApp(tester, depot: FauxDepot(), compte: compte, preferences: preferences, echelleTexte: 2);
      await tester.pumpAndSettle();
      expect(find.textContaining('En ce moment'), findsOneWidget);
    });
  });

  group('Espace parents', () {
    testWidgets('bouton « Emploi du temps » sur la carte de l’enfant', (tester) async {
      horlogeEmploi = () => _lundi(9);
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [_awa], emplois: {7: _secondeL});
      await lancerApp(tester, depot: FauxDepot(), compte: compte, chemin: '/compte');
      await tester.pumpAndSettle();
      expect(find.bySemanticsLabel('Emploi du temps d’Awa'), findsOneWidget);
      await tester.tap(find.text('Emploi du temps'));
      await tester.pumpAndSettle();
      expect(find.text('Emploi du temps d’Awa'), findsOneWidget);
      expect(find.text('Salle 07'), findsOneWidget);
    });
  });
}
