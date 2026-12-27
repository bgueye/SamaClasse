// Logique du profil enseignant (D49) : prochaine leçon, comptes, libellés,
// aller-retour JSON, et enregistrement dans les vraies préférences.

import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:samaclasse/data/data.dart';
import 'package:shared_preferences/shared_preferences.dart';

class _Memoire implements SharedPreferencesAsync {
  final valeurs = <String, Object>{};
  final refusees = <String>{};

  @override
  Future<String?> getString(String key) async => valeurs[key] as String?;
  @override
  Future<int?> getInt(String key) async => valeurs[key] as int?;
  @override
  Future<void> setString(String key, String value) async {
    if (refusees.contains(key)) throw StateError('plus de place');
    valeurs[key] = value;
  }

  @override
  Future<void> setInt(String key, int value) async => valeurs[key] = value;
  @override
  Future<void> remove(String key) async => valeurs.remove(key);
  @override
  dynamic noSuchMethod(Invocation invocation) => throw StateError('non prévu');
}

Chapitre _chapitre(int id, {List<String> lecons = const []}) => Chapitre.fromJson({
      'id': id,
      'numero': id,
      'titre': 'Chapitre $id',
      'partie': null,
      'statut': 'officiel',
      'remarque': null,
      'lecons': [
        for (final (i, t) in lecons.indexed) {'id': id * 10 + i, 'numero': i + 1, 'titre': t},
      ],
    });

final _jour = DateTime(2026, 12, 10, 9);

final _profil = ProfilEnseignant(
  matieres: const [MatiereEnseignee(id: 5, slug: 'histoire', nom: 'Histoire')],
  classes: [
    ClasseEnseignee(id: 1, classeId: 10, nom: '6ème A', faites: {1: _jour}),
    const ClasseEnseignee(id: 2, classeId: 10, nom: '6ème B'),
  ],
);

void main() {
  test('prochain chapitre : le premier pas fait, même sauté ; null quand tout est fait', () {
    final chapitres = [_chapitre(1), _chapitre(2), _chapitre(3)];
    expect(prochainChapitre(chapitres, const {})?.id, 1);
    expect(prochainChapitre(chapitres, {1: _jour, 3: _jour})?.id, 2);
    expect(prochainChapitre(chapitres, {1: _jour, 2: _jour, 3: _jour}), isNull);
    // Un chapitre d'une autre matière ne compte pas.
    expect(nombreFaits(chapitres, {1: _jour, 99: _jour}), 1);
  });

  test('noter : une seule classe change, et on peut décocher', () {
    final apres = _profil.noter(id: 2, chapitreId: 1, date: _jour);
    expect(apres.classes[1].faites, {1: _jour});
    expect(apres.classes[0].faites, {1: _jour});
    final decoche = apres.noter(id: 1, chapitreId: 1, date: null);
    expect(decoche.classes[0].faites, isEmpty);
    expect(decoche.classes[1].faites, {1: _jour});
  });

  test('titre affiché : la leçon s’il y en a une seule, sinon le chapitre', () {
    expect(titreAffiche(_chapitre(1)), 'Chapitre 1');
    expect(titreAffiche(_chapitre(1, lecons: ['La Nubie antique'])), 'La Nubie antique');
    expect(titreAffiche(_chapitre(1, lecons: ['A', 'B'])), 'Chapitre 1');
  });

  test('nom proposé : jamais un nom déjà pris', () {
    expect(nomPropose('6ème', const []), '6ème');
    expect(nomPropose('6ème', const ['6ème']), '6ème B');
    expect(nomPropose('6ème', const ['6ème', '6ème B']), '6ème C');
  });

  test('dates et titres de programme', () {
    expect(dateCourte(_jour), '10 déc.');
    expect(dateCourte(DateTime(2027, 3)), '1er mars');
    expect(titreProgramme('Histoire'), 'Programme d’histoire');
    expect(titreProgramme('Éducation civique'), 'Programme d’éducation civique');
    expect(titreProgramme('Mathématiques'), 'Programme de mathématiques');
    expect(titreProgramme('SVT'), 'Programme de SVT');
  });

  test('préférences : le profil est retrouvé au lancement suivant, puis effacé', () async {
    final memoire = _Memoire();
    expect(await Preferences(memoire).chargerEnseignant(), isNull);
    final premier = Preferences(memoire);
    await premier.accorderAccesEnseignant();
    expect(await premier.enregistrerEnseignant(_profil), isTrue);

    final relu = Preferences(memoire);
    final profil = await relu.chargerEnseignant();
    expect(profil!.toJson(), _profil.toJson());
    expect(relu.modeEnseignant, isTrue);

    await relu.enregistrerEnseignant(null);
    expect(await Preferences(memoire).chargerEnseignant(), isNull);
    expect(await Preferences(memoire).aAccesEnseignant(), isFalse);
  });

  test('préférences : sans code accepté, un ancien profil est ignoré, puis retrouvé avec le code', () async {
    final memoire = _Memoire()..valeurs['profil_enseignant'] = jsonEncode(_profil.toJson());
    final preferences = Preferences(memoire);
    expect(await preferences.chargerEnseignant(), isNull);
    expect(preferences.modeEnseignant, isFalse);
    expect(await preferences.aAccesEnseignant(), isFalse);
    await preferences.accorderAccesEnseignant();
    expect(preferences.enseignant.value!.classes.first.faites, hasLength(1));
    expect((await Preferences(memoire).chargerEnseignant())!.classes, hasLength(2));
  });

  test('code : tirets, espaces et minuscules acceptés', () {
    expect(nettoyerCodeEnseignant(' abcd-2345 '), 'ABCD2345');
    expect(codeEnseignantComplet('ABCD234'), isFalse);
    expect(codeEnseignantComplet('ABCD2345'), isTrue);
  });

  test('préférences : profil illisible ignoré, écriture refusée signalée', () async {
    final memoire = _Memoire()
      ..valeurs['acces_enseignant'] = 1
      ..valeurs['profil_enseignant'] = '{"classes": 3}';
    final preferences = Preferences(memoire);
    expect(await preferences.chargerEnseignant(), isNull);
    memoire.refusees.add('profil_enseignant');
    expect(await preferences.enregistrerEnseignant(_profil), isFalse);
    expect(preferences.enseignant.value, isNotNull, reason: 'utilisable jusqu’à la fermeture');
  });

  test('classe consultée : celle du cours en mode enseignant, sinon celle de l’élève', () async {
    final preferences = Preferences(_Memoire());
    await preferences.choisirClasse(1);
    preferences.classeEnseignee = 10;
    expect(await preferences.classeConsultee(), 1);
    await preferences.enregistrerEnseignant(_profil);
    expect(await preferences.classeConsultee(), 10);
    await preferences.enregistrerEnseignant(_profil.copyWith(actif: false));
    expect(await preferences.classeConsultee(), 1);
  });
}
