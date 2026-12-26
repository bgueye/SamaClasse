import 'moteur_vocal.dart';

/// Android et iOS : la synthèse vocale du système, par `flutter_tts`.
MoteurVocal creerMoteurVocal() => MoteurFlutterTts();
