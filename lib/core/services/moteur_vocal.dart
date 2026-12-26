// Synthèse vocale du téléphone, pour « Écouter la leçon ».
//
// Derrière une interface, comme ChoixImage : `flutter_tts` passe par un canal
// natif absent de `flutter test`. Les tests passent un faux moteur à
// `AppScope` et vérifient ainsi tout le comportement du lecteur (ordre des
// passages, changement de voix, pause, saut d'une langue absente) sans
// téléphone.

import 'package:flutter/foundation.dart';
import 'package:flutter_tts/flutter_tts.dart';

import 'moteur_vocal_autre.dart' if (dart.library.js_interop) 'moteur_vocal_web.dart' as plateforme;

/// Ce dont le lecteur de leçon a besoin d'un moteur de synthèse vocale.
abstract class MoteurVocal {
  /// Réglages faits une fois, avant la première lecture.
  Future<void> preparer({required double vitesse});

  /// `true` si une voix existe pour [langue] (code BCP-47, ex. `en-GB`).
  Future<bool> langueDisponible(String langue);

  Future<void> choisirLangue(String langue);

  /// Lit [texte] et ne se termine qu'à la fin de la lecture (ou à [arreter]).
  Future<void> dire(String texte);

  Future<void> arreter();
}

/// Le moteur de la plateforme : `flutter_tts` sur Android et iOS, la voix du
/// navigateur sur le web.
MoteurVocal creerMoteurVocalSysteme() => plateforme.creerMoteurVocal();

/// Rang, dans [voix], de la voix à utiliser pour [langue], ou `null`.
///
/// Les navigateurs n'écrivent pas tous les langues pareil (« fr-FR »,
/// « fr_FR ») : la comparaison ignore le séparateur et les majuscules. Une
/// langue sans région (« fr ») accepte toutes ses variantes. À égalité, une
/// voix de l'appareil passe devant une voix en ligne : elle marche aussi sans
/// internet.
int? choisirVoix(String langue, List<({String langue, bool locale})> voix) {
  String normaliser(String l) => l.toLowerCase().replaceAll('_', '-');
  final voulue = normaliser(langue);
  int? enLigne;
  for (final (i, v) in voix.indexed) {
    final l = normaliser(v.langue);
    if (l != voulue && (voulue.contains('-') || !l.startsWith('$voulue-'))) continue;
    if (v.locale) return i;
    enLigne ??= i;
  }
  return enLigne;
}

/// Moteur d'Android et d'iOS : la synthèse vocale du système (paquet
/// `flutter_tts`), voix à installer dans les réglages de synthèse vocale.
class MoteurFlutterTts implements MoteurVocal {
  MoteurFlutterTts();

  // Créé au premier usage : construire FlutterTts branche le canal natif,
  // inutile tant que l'élève n'a pas appuyé sur Lecture.
  late final FlutterTts _tts = FlutterTts();

  @override
  Future<void> preparer({required double vitesse}) async {
    // Sans cela, `speak` rend la main tout de suite et les passages se
    // couperaient les uns les autres.
    await _tts.awaitSpeakCompletion(true);
    await _tts.setSpeechRate(vitesse);
    if (defaultTargetPlatform == TargetPlatform.iOS) {
      // iOS : la catégorie par défaut se tait quand le téléphone est en mode
      // silencieux. « playback » lit quand même, comme une vidéo : l'élève a
      // appuyé lui-même sur Lecture. Un échec ne doit pas empêcher la lecture.
      try {
        await _tts.setIosAudioCategory(IosTextToSpeechAudioCategory.playback, const []);
      } catch (_) {}
    }
  }

  @override
  Future<bool> langueDisponible(String langue) async {
    try {
      return await _tts.isLanguageAvailable(langue) == true;
    } catch (_) {
      // Plateforme qui ne sait pas répondre : on suppose la langue
      // disponible plutôt que de ne rien lire du tout.
      return true;
    }
  }

  @override
  Future<void> choisirLangue(String langue) => _tts.setLanguage(langue);

  @override
  Future<void> dire(String texte) => _tts.speak(texte);

  @override
  Future<void> arreter() => _tts.stop();
}
