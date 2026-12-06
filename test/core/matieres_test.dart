// Couleurs de protège-cahier des matières (DESIGN.md) : chaque matière en
// base a sa couleur, et deux matières n'ont jamais la même.

import 'package:flutter/painting.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/theme/matieres.dart';

/// Les slugs de la table `matieres` (à compléter à chaque matière ajoutée).
const _slugsEnBase = [
  'mathematiques',
  'sciences-physiques',
  'svt',
  'francais',
  'histoire',
  'geographie',
  'anglais',
  'espagnol',
  'education-civique',
  'economie',
  'philosophie',
];

void main() {
  const grisParDefaut = Color(0xFF8A93A8);

  test('chaque matière en base a sa propre couleur', () {
    for (final slug in _slugsEnBase) {
      expect(couleurMatiere(slug), isNot(grisParDefaut), reason: slug);
    }
    final couleurs = {for (final slug in _slugsEnBase) couleurMatiere(slug)};
    expect(couleurs, hasLength(_slugsEnBase.length));
  });

  test('matière inconnue ou absente : gris par défaut', () {
    expect(couleurMatiere('inconnue'), grisParDefaut);
    expect(couleurMatiere(null), grisParDefaut);
  });

  test('philosophie (Terminale) : vert forêt', () {
    expect(couleurMatiere('philosophie'), const Color(0xFF2E7D4F));
  });
}
