// Choix de la voix du navigateur (« Écouter la leçon » sur le web, D48).

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/core/services/moteur_vocal.dart';

void main() {
  test('Chrome sur Android écrit « fr_FR » : la voix est trouvée', () {
    const voix = [(langue: 'en_US', locale: true), (langue: 'fr_FR', locale: true)];
    expect(choisirVoix('fr-FR', voix), 1);
    expect(choisirVoix('fr', voix), 1);
    expect(choisirVoix('en-GB', voix), isNull);
  });

  test('jamais une autre langue, même au début semblable', () {
    expect(choisirVoix('fr', const [(langue: 'fry-NL', locale: true)]), isNull);
    expect(choisirVoix('es-ES', const [(langue: 'fr-FR', locale: true)]), isNull);
    expect(choisirVoix('fr-FR', const []), isNull);
  });

  test('la voix de l’appareil passe devant la voix en ligne', () {
    const voix = [(langue: 'fr-FR', locale: false), (langue: 'fr-FR', locale: true)];
    expect(choisirVoix('fr-FR', voix), 1);
    expect(choisirVoix('fr-FR', voix.sublist(0, 1)), 0);
  });
}
