// Page d'accueil (`/`) : « Mes classes » pour un enseignant (D49), l'accueil
// élève pour tous les autres. Le profil est écouté : passer d'une vue à
// l'autre, ou finir les réglages, change la page sans navigation.

import 'package:flutter/material.dart';

import '../../core/app_scope.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../enseignant/accueil_enseignant.dart';
import 'accueil_screen.dart';

class AiguillageAccueil extends StatefulWidget {
  const AiguillageAccueil({super.key});

  @override
  State<AiguillageAccueil> createState() => _AiguillageAccueilState();
}

class _AiguillageAccueilState extends State<AiguillageAccueil> {
  Future<ProfilEnseignant?>? _lecture;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _lecture ??= AppScope.of(context).preferences.chargerEnseignant();
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder(
      future: _lecture,
      builder: (context, lecture) {
        // Lecture locale, quasi immédiate : évite de montrer un instant
        // l'accueil élève à un enseignant.
        if (lecture.connectionState != ConnectionState.done) return const Scaffold(body: Chargement());
        final scope = AppScope.of(context);
        return ListenableBuilder(
          listenable: Listenable.merge([scope.preferences.enseignant, scope.compte]),
          builder: (context, _) {
            final profil = scope.preferences.enseignant.value;
            // Téléphone d'enfant lié : toujours l'accueil élève (D50).
            return profil != null && profil.actif && !scope.compte.estAnonyme
                ? AccueilEnseignant(profil: profil)
                : const AccueilScreen();
          },
        );
      },
    );
  }
}
