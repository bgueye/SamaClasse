// Synthèse vocale du navigateur (API Web Speech), sans `flutter_tts` (D48).
//
// Sa version web ne trouvait pas les voix de Chrome sur Android : elle attend
// « fr-FR » quand Chrome annonce « fr_FR », et n'attend pas la liste des voix,
// que Chrome livre en retard. Elle pouvait aussi rester bloquée après un saut
// de passage ou une erreur.

import 'dart:async';
import 'dart:js_interop';

import 'moteur_vocal.dart';

@JS('speechSynthesis')
external _Synthese? get _synthese;

extension type _Synthese._(JSObject _) implements JSObject {
  external JSArray<_Voix> getVoices();
  external void speak(_Parole parole);
  external void cancel();
  external void pause();
  external void resume();
}

extension type _Voix._(JSObject _) implements JSObject {
  external String get lang;
  external bool get localService;
}

@JS('SpeechSynthesisUtterance')
extension type _Parole._(JSObject _) implements JSObject {
  external _Parole(String texte);
  external set lang(String v);
  external set voice(_Voix? v);
  external set rate(num v);
  external set onend(JSFunction v);
  external set onerror(JSFunction v);
}

MoteurVocal creerMoteurVocal() => _MoteurNavigateur();

class _MoteurNavigateur implements MoteurVocal {
  _MoteurNavigateur() {
    // Demande la liste dès l'ouverture de la leçon : elle est prête quand
    // l'élève appuie sur Lecture (l'iPhone refuse une voix lancée trop
    // longtemps après l'appui).
    _lister();
  }

  double _vitesse = 1;
  String _langue = 'fr-FR';
  _Voix? _voix;

  /// Gardée en mémoire : certains navigateurs n'annoncent pas la fin d'une
  /// parole que plus rien ne référence.
  // ignore: unused_field
  _Parole? _parole;
  Completer<void>? _enCours;
  Timer? _reveil;

  List<_Voix> _lister() => _synthese?.getVoices().toDart ?? const [];

  /// La liste des voix, attendue au plus deux secondes.
  Future<List<_Voix>> _attendreVoix() async {
    var voix = _lister();
    for (var i = 0; voix.isEmpty && i < 20 && _synthese != null; i++) {
      await Future<void>.delayed(const Duration(milliseconds: 100));
      voix = _lister();
    }
    return voix;
  }

  @override
  Future<void> preparer({required double vitesse}) async {
    // 0,5 est la vitesse normale de flutter_tts ; ici, c'est 1.
    _vitesse = vitesse * 2;
  }

  @override
  Future<bool> langueDisponible(String langue) async {
    if (_synthese == null) return false; // navigateur sans synthèse vocale
    final voix = await _attendreVoix();
    // Aucune liste : on laisse le navigateur choisir selon la langue, plutôt
    // que de ne rien lire du tout.
    return voix.isEmpty || choisirVoix(langue, _descriptions(voix)) != null;
  }

  @override
  Future<void> choisirLangue(String langue) async {
    final voix = _lister();
    final rang = choisirVoix(langue, _descriptions(voix));
    _langue = langue;
    _voix = rang == null ? null : voix[rang];
  }

  static List<({String langue, bool locale})> _descriptions(List<_Voix> voix) =>
      [for (final v in voix) (langue: v.lang, locale: v.localService)];

  @override
  Future<void> dire(String texte) {
    _terminer();
    final synthese = _synthese;
    if (synthese == null || texte.trim().isEmpty) return Future.value();
    final fin = _enCours = Completer<void>();
    // Une parole annulée signale sa fin après coup : elle ne doit pas terminer
    // le passage suivant.
    void finir() {
      if (identical(_enCours, fin)) _terminer();
    }

    final parole = _parole = _Parole(texte)
      ..lang = _voix?.lang ?? _langue
      ..rate = _vitesse
      ..onend = finir.toJS
      ..onerror = finir.toJS;
    final voix = _voix;
    if (voix != null) {
      parole.voice = voix;
      // Chrome coupe une voix en ligne après une quinzaine de secondes.
      if (!voix.localService) {
        _reveil = Timer.periodic(const Duration(seconds: 14), (_) => synthese
          ..pause()
          ..resume());
      }
    }
    synthese.speak(parole);
    return fin.future;
  }

  @override
  Future<void> arreter() async {
    _synthese?.cancel();
    _terminer();
  }

  void _terminer() {
    _reveil?.cancel();
    _reveil = null;
    final fin = _enCours;
    _enCours = null;
    fin?.complete();
  }
}
