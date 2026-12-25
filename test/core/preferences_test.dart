// Leçons lues gardées sur le téléphone (D47), avec les vraies préférences
// sur un stockage en mémoire.

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/preferences.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Stockage en mémoire : seules les méthodes utilisées par [Preferences].
class _Memoire implements SharedPreferencesAsync {
  final valeurs = <String, Object>{};

  @override
  Future<String?> getString(String key) async => valeurs[key] as String?;
  @override
  Future<List<String>?> getStringList(String key) async => valeurs[key] as List<String>?;
  @override
  Future<void> setString(String key, String value) async => valeurs[key] = value;
  @override
  Future<void> setStringList(String key, List<String> value) async => valeurs[key] = value;
  @override
  Future<void> remove(String key) async => valeurs.remove(key);
  @override
  dynamic noSuchMethod(Invocation invocation) => throw StateError('stockage en panne');
}

class _EnPanne implements SharedPreferencesAsync {
  @override
  dynamic noSuchMethod(Invocation invocation) => throw StateError('stockage en panne');
}

void main() {
  test('une leçon lue deux fois ne compte qu’une fois', () async {
    final preferences = Preferences(_Memoire());
    expect(await preferences.leconsLues(), isEmpty);
    await preferences.noterLeconLue(12);
    await preferences.noterLeconLue(30);
    await preferences.noterLeconLue(12);
    expect(await preferences.leconsLues(), {12, 30});
  });

  test('chaque enfant a ses leçons lues ; l’oublier efface les siennes', () async {
    final preferences = Preferences(_Memoire());
    await preferences.noterLeconLue(1); // sans profil
    const awa = EnfantActif(id: 7, prenom: 'Awa');
    const moussa = EnfantActif(id: 8, prenom: 'Moussa');
    await preferences.choisirEnfant(awa);
    await preferences.noterLeconLue(2);
    await preferences.choisirEnfant(moussa);
    expect(await preferences.leconsLues(), isEmpty);
    await preferences.choisirEnfant(awa);
    expect(await preferences.leconsLues(), {2});

    await preferences.choisirEnfant(null);
    expect(await preferences.leconsLues(), {1});
    await preferences.choisirEnfant(awa);
    expect(await preferences.leconsLues(), isEmpty);
  });

  test('stockage en panne : aucune erreur, rien de lu', () async {
    final preferences = Preferences(_EnPanne());
    await preferences.noterLeconLue(1);
    expect(await preferences.leconsLues(), isEmpty);
  });
}
