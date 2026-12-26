// Copie locale quand la place manque (D48) : sur le web, le navigateur limite
// ce que le site peut garder.

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/copie_locale.dart';
import 'package:samaclasse/data/instantane.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Stockage en mémoire qui refuse un texte trop long, comme un navigateur.
class _Limite implements SharedPreferencesAsync {
  _Limite([this.maximum]);

  final int? maximum;

  // Dans une liste : la classe d'origine est déclarée immuable.
  final _valeurs = <String>[];
  final refuses = <String>[];

  String? get valeur => _valeurs.lastOrNull;
  int get refus => refuses.length;

  @override
  Future<String?> getString(String key) async => valeur;

  @override
  Future<void> setString(String key, String value) async {
    if (maximum != null && value.length > maximum!) {
      refuses.add(key);
      throw StateError('QuotaExceededError');
    }
    _valeurs.add(value);
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => throw UnimplementedError();
}

/// Classes 1 à [nombre], téléchargées dans cet ordre, une leçon d'environ
/// 10 000 caractères chacune.
CopieContenu _copie(int nombre) => CopieContenu(
      telechargeeLe: DateTime(2026, 12, 26),
      contenu: Instantane(
        classesBrutes: [for (var i = 1; i <= nombre; i++) {'id': i, 'libelle': 'Classe $i'}],
        matieresBrutes: [for (var i = 1; i <= nombre; i++) {'classe_id': i, 'matiere_id': 1}],
        chapitresBruts: [for (var i = 1; i <= nombre; i++) {'id': 100 + i, 'classe_id': i, 'matiere_id': 1}],
        leconsBrutes: [for (var i = 1; i <= nombre; i++) {'id': 200 + i, 'chapitre_id': 100 + i, 'corps': 'a' * 10000}],
      ),
    );

void main() {
  test('ordre : la classe consultée, puis de la plus récente à la plus ancienne', () {
    expect(classesParPriorite([1, 2, 3], 1), [1, 3, 2]);
    expect(classesParPriorite([1, 2, 3], null), [3, 2, 1]);
    // Classe consultée pas encore téléchargée : elle n'est pas inventée.
    expect(classesParPriorite([1, 2, 3], 9), [3, 2, 1]);
  });

  test('sans limite (Android, iOS), tout est gardé', () async {
    final stockage = _Limite();
    await CopieLocale(stockage: stockage).ecrire(_copie(4));
    expect((await CopieLocale(stockage: stockage).lire())!.contenu.classesTelechargees, [1, 2, 3, 4]);
  });

  test('au-delà de la limite connue, la plus ancienne part, jamais la classe consultée', () async {
    final stockage = _Limite();
    final copie = CopieLocale(stockage: stockage, limite: 25000, classePreferee: () async => 1);
    await copie.ecrire(_copie(4));
    final relue = (await copie.lire())!.contenu;
    expect(relue.classesTelechargees, [1, 4]);
    expect(relue.leconsBrutes.map((l) => l['id']), [201, 204]);
    expect(relue.matieresBrutes, hasLength(2));
    // La liste de toutes les classes reste : on peut toujours en choisir une autre.
    expect(relue.classesBrutes, hasLength(4));
    expect(stockage.refus, 0);
  });

  test('refus du navigateur (Safari, moins de place) : on réessaie avec moins de classes', () async {
    final stockage = _Limite(15000);
    final copie = CopieLocale(stockage: stockage, limite: 35000, classePreferee: () async => 2);
    await copie.ecrire(_copie(3));
    expect((await copie.lire())!.contenu.classesTelechargees, [2]);
    expect(stockage.refus, 2);
  });

  test('même une seule classe ne tient pas : l’ancienne copie reste, sans erreur', () async {
    final stockage = _Limite(5000).._valeurs.add('ancienne');
    await CopieLocale(stockage: stockage, limite: 5000).ecrire(_copie(2));
    expect(stockage.valeur, 'ancienne');
  });

  test('préférence illisible : la copie est gardée quand même', () async {
    final stockage = _Limite();
    final copie = CopieLocale(stockage: stockage, classePreferee: () async => throw StateError('illisible'));
    await copie.ecrire(_copie(1));
    expect(await copie.lire(), isNotNull);
  });

  test('une leçon partagée reste tant qu’une de ses classes est gardée', () {
    final partage = Instantane(
      classesBrutes: const [],
      matieresBrutes: const [],
      chapitresBruts: [
        {'id': 5, 'classe_id': 1, 'matiere_id': 1},
        {'id': 5, 'classe_id': 2, 'matiere_id': 1},
      ],
      leconsBrutes: [{'id': 9, 'chapitre_id': 5}],
    );
    expect(partage.seulementClasses({2}).leconsBrutes, hasLength(1));
    expect(partage.seulementClasses({3}).leconsBrutes, isEmpty);
  });
}
