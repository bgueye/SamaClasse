// Version web : lit l'objet `samaClasseInstallation` préparé par
// web/index.html, qui retient l'événement du navigateur dès le chargement de
// la page (il peut arriver avant le démarrage de Flutter).

import 'dart:js_interop';

import 'package:flutter/foundation.dart';

import 'installation.dart';

extension type _Page._(JSObject _) implements JSObject {
  external bool get directe;
  external bool get installee;
  external JSPromise<JSBoolean> installer();
}

@JS('samaClasseInstallation')
external _Page? get _page;

@JS('window.addEventListener')
external void _ecouter(String evenement, JSFunction rappel);

Installation creerInstallation() => _InstallationWeb();

class _InstallationWeb extends Installation {
  _InstallationWeb() {
    // Fonction sans valeur de retour : JavaScript n'accepte pas un type Dart.
    void actualiser() => _etat.value = _lire();
    _ecouter('samaclasse-installation', actualiser.toJS);
  }

  final _etat = ValueNotifier(_lire());

  static EtatInstallation _lire() {
    final page = _page;
    if (page == null) return const EtatInstallation();
    return EtatInstallation(
      proposee: !page.installee,
      directe: page.directe,
      // Flutter reconnaît aussi l'iPad, qui se présente comme un Mac.
      appareil: switch (defaultTargetPlatform) {
        TargetPlatform.android => AppareilWeb.android,
        TargetPlatform.iOS => AppareilWeb.iphone,
        _ => AppareilWeb.ordinateur,
      },
    );
  }

  @override
  ValueListenable<EtatInstallation> get etat => _etat;

  @override
  Future<bool> installer() async {
    try {
      return (await _page!.installer().toDart).toDart;
    } catch (_) {
      return false; // refusé par le navigateur : les gestes restent affichés
    }
  }
}
