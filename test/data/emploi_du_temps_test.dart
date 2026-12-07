// Emploi du temps (D44) : logique pure (heures, cours du jour, prochain
// cours, horaires de la grille, copie d'un jour, chevauchements, libellés)
// et service avec copie locale, sans réseau.

import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';

import '../outils/faux_depot.dart';

Heure _h(String texte) => Heure.parse(texte);

Creneau _c(int jour, String debut, String fin, {int? matiere, String? libelle, String? note}) => Creneau(
      jour: jour,
      debut: _h(debut),
      fin: _h(fin),
      matiereId: matiere ?? (libelle == null ? 1 : null),
      libelle: libelle,
      note: note,
    );

/// Le lundi 7 décembre 2026, à l'heure donnée (le 7/12/2026 est un lundi).
DateTime _lundi(int heure, [int minute = 0]) => DateTime(2026, 12, 7, heure, minute);

/// Emploi du temps de Seconde L (photo docs/photos) : quelques cours.
final _secondeL = [
  _c(1, '08:00', '08:55', matiere: 3),
  _c(1, '08:55', '09:55', matiere: 3),
  _c(1, '12:15', '13:10', matiere: 4),
  _c(2, '10:00', '10:55', matiere: 5),
  _c(5, '08:00', '08:55', libelle: 'EPS'),
  _c(5, '08:55', '09:55', libelle: 'EPS'),
];

void main() {
  group('Heure', () {
    test('lit la base et le JSON, avec ou sans secondes', () {
      expect(_h('08:05:00'), const Heure(8, 5));
      expect(_h('14:30'), const Heure(14, 30));
      expect(() => _h('8h'), throwsFormatException);
    });

    test('formats : base, affichage, lecteur d’écran', () {
      expect(const Heure(8, 5).pourBase, '08:05');
      expect(const Heure(8, 5).libelle, '8h05');
      expect(const Heure(12, 15).libelle, '12h15');
      expect(const Heure(10, 0).libelleLecteur, '10 heures');
      expect(const Heure(8, 55).libelleLecteur, '8 heures 55');
    });

    test('comparaisons', () {
      expect(const Heure(8, 0) < const Heure(8, 1), isTrue);
      expect(const Heure(9, 0) > const Heure(8, 59), isTrue);
      expect(const Heure(8, 0) <= const Heure(8, 0), isTrue);
      expect(Heure.de(DateTime(2026, 1, 1, 13, 10, 59)), const Heure(13, 10));
    });
  });

  group('Creneau', () {
    test('aller-retour JSON (forme de la fonction et de la copie)', () {
      final c = _c(6, '08:00', '09:55', libelle: 'Arabe', note: 'Tous les 15 jours');
      expect(c.toJson(), {
        'jour': 6,
        'debut': '08:00',
        'fin': '09:55',
        'matiere_id': null,
        'libelle': 'Arabe',
        'note': 'Tous les 15 jours',
      });
      expect(Creneau.fromJson(c.toJson()), c);
    });

    test('lit une ligne de la base (heures avec secondes)', () {
      final c = Creneau.fromJson({'jour': 1, 'debut': '08:00:00', 'fin': '08:55:00', 'matiere_id': 3, 'libelle': null, 'note': 'Salle 07'});
      expect(c.debut, const Heure(8, 0));
      expect(c.matiereId, 3);
      expect(c.note, 'Salle 07');
    });
  });

  group('Cours du jour et jours de classe', () {
    test('cours du jour triés par heure, même donnés dans le désordre', () {
      final lundi = coursDuJour(_secondeL.reversed, 1);
      expect(lundi.map((c) => c.debut.libelle), ['8h00', '8h55', '12h15']);
      expect(coursDuJour(_secondeL, 3), isEmpty);
    });

    test('jours de classe dans l’ordre de la semaine', () {
      expect(joursDeClasse(_secondeL), [1, 2, 5]);
      expect(joursDeClasse(const []), isEmpty);
    });
  });

  group('Prochain cours', () {
    test('avant les cours : le premier', () {
      expect(prochainCours(_secondeL, _lundi(7, 30))?.debut, const Heure(8, 0));
    });

    test('pendant un cours : ce cours, jusqu’à sa dernière minute', () {
      expect(prochainCours(_secondeL, _lundi(8, 30))?.debut, const Heure(8, 0));
      expect(prochainCours(_secondeL, _lundi(8, 54))?.debut, const Heure(8, 0));
      expect(prochainCours(_secondeL, _lundi(8, 55))?.debut, const Heure(8, 55));
    });

    test('dans un trou de la journée : le cours suivant', () {
      expect(prochainCours(_secondeL, _lundi(10, 30))?.debut, const Heure(12, 15));
    });

    test('après le dernier cours, ou un jour sans cours : aucun', () {
      expect(prochainCours(_secondeL, _lundi(13, 10)), isNull);
      expect(prochainCours(_secondeL, DateTime(2026, 12, 9, 9)), isNull); // mercredi
      expect(prochainCours(const [], _lundi(9)), isNull);
    });
  });

  group('Prochain jour de classe (carte « Aujourd’hui »)', () {
    test('aujourd’hui s’il reste un cours', () {
      expect(prochainJourDeClasse(_secondeL, _lundi(12)), 1);
    });

    test('après les cours : le prochain jour qui a cours', () {
      expect(prochainJourDeClasse(_secondeL, _lundi(14)), 2);
      expect(prochainJourDeClasse(_secondeL, DateTime(2026, 12, 8, 18)), 5); // mardi soir → vendredi
    });

    test('le week-end : on fait le tour de la semaine', () {
      expect(prochainJourDeClasse(_secondeL, DateTime(2026, 12, 12, 10)), 1); // samedi → lundi
      expect(prochainJourDeClasse(_secondeL, DateTime(2026, 12, 13, 10)), 1); // dimanche → lundi
    });

    test('samedi travaillé (4ème A) : vendredi soir → samedi', () {
      final avecSamedi = [..._secondeL, _c(6, '08:00', '09:55', matiere: 2)];
      expect(prochainJourDeClasse(avecSamedi, DateTime(2026, 12, 11, 18)), 6);
    });

    test('un seul jour de cours, déjà passé : le même jour la semaine suivante', () {
      final seul = [_c(1, '08:00', '09:00')];
      expect(prochainJourDeClasse(seul, _lundi(10)), 1);
    });

    test('emploi du temps vide : aucun', () {
      expect(prochainJourDeClasse(const [], _lundi(9)), isNull);
    });
  });

  group('Grille de saisie', () {
    test('horaires sans doublon, du plus tôt au plus tard', () {
      final horaires = horairesDe(_secondeL);
      expect(horaires.map((h) => '${h.debut.libelle}-${h.fin.libelle}'), [
        '8h00-8h55',
        '8h55-9h55',
        '10h00-10h55',
        '12h15-13h10',
      ]);
    });

    test('même début, fins différentes : deux lignes', () {
      final horaires = horairesDe([_c(1, '08:00', '08:55'), _c(2, '08:00', '09:55')]);
      expect(horaires, hasLength(2));
      expect(horaires.first.fin, const Heure(8, 55));
    });

    test('copier un jour remplace l’autre jour, sans toucher au reste', () {
      final copie = copierJour(_secondeL, de: 1, vers: 2);
      expect(coursDuJour(copie, 2).map((c) => c.matiereId), [3, 3, 4]);
      expect(coursDuJour(copie, 1), coursDuJour(_secondeL, 1));
      expect(coursDuJour(copie, 5), coursDuJour(_secondeL, 5));
    });

    test('copier un jour sur lui-même ne change rien', () {
      expect(copierJour(_secondeL, de: 1, vers: 1), trierCreneaux(_secondeL));
    });

    test('copier un jour vide vide l’autre jour', () {
      expect(coursDuJour(copierJour(_secondeL, de: 3, vers: 1), 1), isEmpty);
    });
  });

  group('Chevauchements', () {
    test('grille cohérente : aucun (cours qui se suivent à la minute près)', () {
      expect(chevauchements(_secondeL), isEmpty);
    });

    test('deux cours du même jour qui se recouvrent', () {
      final paires = chevauchements([_c(1, '08:00', '09:55'), _c(1, '09:00', '10:00'), _c(2, '09:00', '10:00')]);
      expect(paires, hasLength(1));
      expect(paires.single.$1.debut, const Heure(8, 0));
      expect(paires.single.$2.debut, const Heure(9, 0));
    });

    test('un long cours qui en recouvre deux', () {
      expect(chevauchements([_c(1, '08:00', '12:00'), _c(1, '09:00', '10:00'), _c(1, '10:00', '11:00')]), hasLength(2));
    });
  });

  group('Libellés des jours', () {
    test('noms longs et courts', () {
      expect(libelleJour(1), 'Lundi');
      expect(libelleJour(7), 'Dimanche');
      expect(libelleJourCourt(6), 'Sam');
    });

    test('relatif : aujourd’hui, demain, puis le nom', () {
      expect(libelleJourRelatif(1, _lundi(9)), 'Aujourd’hui');
      expect(libelleJourRelatif(2, _lundi(9)), 'Demain');
      expect(libelleJourRelatif(5, _lundi(9)), 'Vendredi');
      expect(libelleJourRelatif(1, DateTime(2026, 12, 13)), 'Demain'); // dimanche → lundi
    });
  });

  group('EmploisDuTemps (service)', () {
    const awa = Enfant(id: 7, prenom: 'Awa', classeId: 2);

    test('lit par le compte, trie et garde une copie locale', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa], emplois: {7: _secondeL.reversed.toList()});
      final stockage = FauxStockageEmplois();
      final service = EmploisDuTemps(compte: compte, stockage: stockage);
      final lu = await service.charger(7);
      expect(lu.horsLigne, isFalse);
      expect(lu.creneaux, trierCreneaux(_secondeL));
      expect(await service.copieLocale(7), trierCreneaux(_secondeL));
    });

    test('sans réseau : la dernière copie, marquée hors ligne', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa], emplois: {7: _secondeL});
      final stockage = FauxStockageEmplois();
      final service = EmploisDuTemps(compte: compte, stockage: stockage);
      await service.charger(7);
      compte.pannes['emploiDuTemps'] = 1;
      final lu = await service.charger(7);
      expect(lu.horsLigne, isTrue);
      expect(lu.creneaux, hasLength(6));
    });

    test('sans réseau et sans copie : l’erreur remonte (« Réessayer »)', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa])..pannes['emploiDuTemps'] = 1;
      final service = EmploisDuTemps(compte: compte, stockage: FauxStockageEmplois());
      await expectLater(service.charger(7), throwsA(isA<SocketException>()));
    });

    test('copie illisible : ignorée', () async {
      final stockage = FauxStockageEmplois()..textes[7] = 'pas du JSON';
      final service = EmploisDuTemps(compte: FauxCompte(), stockage: stockage);
      expect(await service.copieLocale(7), isNull);
    });

    test('téléphone lié : lit l’emploi du temps de son enfant seulement', () async {
      final compte = FauxCompte(lieA: awa, emplois: {7: _secondeL, 8: [_c(1, '08:00', '09:00')]});
      final service = EmploisDuTemps(compte: compte, stockage: FauxStockageEmplois());
      expect((await service.charger(7)).creneaux, hasLength(6));
      expect((await service.charger(8)).estVide, isTrue);
    });

    test('enregistrer : envoie trié, puis met à jour la copie', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa]);
      final stockage = FauxStockageEmplois();
      final service = EmploisDuTemps(compte: compte, stockage: stockage);
      await service.enregistrer(7, _secondeL.reversed.toList());
      expect(compte.emploisEnregistres.single.$2, trierCreneaux(_secondeL));
      expect(await service.copieLocale(7), trierCreneaux(_secondeL));
    });

    test('enregistrer refuse deux cours qui se recouvrent, sans rien envoyer', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa]);
      final service = EmploisDuTemps(compte: compte, stockage: FauxStockageEmplois());
      await expectLater(
        service.enregistrer(7, [_c(1, '08:00', '09:55'), _c(1, '09:00', '10:00')]),
        throwsA(isA<ChevauchementCreneaux>()),
      );
      expect(compte.emploisEnregistres, isEmpty);
    });

    test('enregistrer sans réseau : l’erreur remonte, la copie ne change pas', () async {
      final compte = FauxCompte(connecte: 'p@exemple.sn', enfants: [awa], emplois: {7: _secondeL});
      final service = EmploisDuTemps(compte: compte, stockage: FauxStockageEmplois());
      await service.charger(7);
      compte.pannes['enregistrerEmploiDuTemps'] = 1;
      await expectLater(service.enregistrer(7, [_c(3, '08:00', '09:00')]), throwsA(isA<SocketException>()));
      expect(await service.copieLocale(7), hasLength(6));
    });
  });
}
