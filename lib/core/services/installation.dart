// « Installer SamaClasse » depuis le navigateur (D48).
//
// Sur Android et ordinateur, le navigateur peut proposer l'installation à la
// demande de la page ; ailleurs (iPhone surtout), on explique les gestes.
// Derrière une interface, comme Partage : la version web parle au navigateur,
// les autres plateformes ne proposent rien (l'application y est installée).

import 'package:flutter/animation.dart' show AlwaysStoppedAnimation;
import 'package:flutter/foundation.dart';

import 'installation_autre.dart' if (dart.library.js_interop) 'installation_web.dart' as plateforme;

enum AppareilWeb { android, iphone, ordinateur }

@immutable
class EtatInstallation {
  const EtatInstallation({this.proposee = false, this.directe = false, this.appareil = AppareilWeb.ordinateur});

  /// L'aide a un sens ici : sur le web, et pas déjà dans l'application installée.
  final bool proposee;

  /// Le navigateur accepte d'ouvrir lui-même sa fenêtre d'installation.
  final bool directe;

  /// Pour choisir les gestes à expliquer.
  final AppareilWeb appareil;
}

abstract class Installation {
  const Installation();

  /// Change quand le navigateur devient prêt, ou une fois l'application installée.
  ValueListenable<EtatInstallation> get etat;

  /// Ouvre la fenêtre d'installation du navigateur. À appeler seulement si
  /// [EtatInstallation.directe] ; vrai si l'utilisateur a accepté.
  Future<bool> installer();
}

/// L'installation proposée par la plateforme : une seule pour toute l'application.
final Installation installationSysteme = plateforme.creerInstallation();

/// Ne propose rien : Android, iOS, et valeur par défaut des tests.
class SansInstallation extends Installation {
  const SansInstallation();

  @override
  ValueListenable<EtatInstallation> get etat => const AlwaysStoppedAnimation(EtatInstallation());

  @override
  Future<bool> installer() async => false;
}
