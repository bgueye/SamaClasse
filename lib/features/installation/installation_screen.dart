import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/services/installation.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';

/// Lien « Installer SamaClasse » (D48) : visible seulement dans un navigateur
/// où l'application n'est pas déjà installée. Jamais de fenêtre qui s'ouvre
/// toute seule.
class LienInstaller extends StatelessWidget {
  const LienInstaller({super.key, this.alignement = Alignment.center});

  final Alignment alignement;

  @override
  Widget build(BuildContext context) {
    return ValueListenableBuilder(
      valueListenable: AppScope.of(context).installation.etat,
      builder: (context, etat, _) {
        if (!etat.proposee) return const SizedBox.shrink();
        return Align(
          alignment: alignement,
          child: TextButton.icon(
            onPressed: () => context.push('/installer'),
            icon: const Icon(Icons.install_mobile_rounded, size: 20),
            label: const Text('Installer SamaClasse'),
          ),
        );
      },
    );
  }
}

/// Aide « Installer SamaClasse » (`/installer`) : bouton quand le navigateur
/// le permet, et gestes à faire selon l'appareil. Page fixe, sans chargement.
class InstallationScreen extends StatelessWidget {
  const InstallationScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final installation = AppScope.of(context).installation;
    return Scaffold(
      body: SafeArea(
        child: LargeurLecture(
          child: ListView(
            padding: const EdgeInsets.fromLTRB(12, 8, 24, 32),
            children: [
              const LienRetour(libelle: 'Mes cours'),
              Padding(
                padding: const EdgeInsets.only(left: 12, top: 16),
                child: ValueListenableBuilder(
                  valueListenable: installation.etat,
                  builder: (context, etat, _) => Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Semantics(
                        header: true,
                        child: const Text(
                          'Installer SamaClasse',
                          style: TextStyle(fontSize: 28, fontWeight: FontWeight.w700, color: Couleurs.encre),
                        ),
                      ),
                      const SizedBox(height: 12),
                      if (!etat.proposee)
                        const Text(
                          'SamaClasse est installée sur cet appareil. Ouvre-la avec son icône.',
                          style: _texte,
                        )
                      else ...[
                        const Text(
                          'SamaClasse aura son icône, comme une application. Tu pourras l’ouvrir même sans '
                          'internet et relire les leçons des classes déjà ouvertes.',
                          style: _texte,
                        ),
                        const SizedBox(height: 24),
                        if (etat.directe)
                          FilledButton.icon(
                            onPressed: installation.installer,
                            icon: const Icon(Icons.download_rounded),
                            label: const Text('Installer'),
                          )
                        else
                          for (final (i, e) in _etapes(etat.appareil).indexed)
                            _Etape(numero: i + 1, icone: e.$1, texte: e.$2),
                      ],
                    ],
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

const _texte = TextStyle(fontSize: 16, height: 1.5, color: Couleurs.texteDoux);

/// Les gestes, avec l'icône que l'élève doit reconnaître dans son navigateur.
List<(IconData, String)> _etapes(AppareilWeb appareil) => switch (appareil) {
      AppareilWeb.iphone => const [
          (Icons.explore_outlined, 'Ouvre samaclasse.app dans Safari.'),
          (Icons.ios_share_rounded, 'Touche le bouton « Partager » : un carré avec une flèche vers le haut.'),
          (Icons.add_box_outlined, 'Fais défiler, puis touche « Sur l’écran d’accueil ».'),
          (Icons.check_rounded, 'Touche « Ajouter ».'),
        ],
      AppareilWeb.android => const [
          (Icons.public_rounded, 'Ouvre samaclasse.app dans Chrome.'),
          (Icons.more_vert_rounded, 'Touche le menu, les trois points en haut à droite.'),
          (Icons.add_to_home_screen_rounded, 'Touche « Ajouter à l’écran d’accueil » ou « Installer l’application ».'),
          (Icons.check_rounded, 'Confirme avec « Installer » ou « Ajouter ».'),
        ],
      AppareilWeb.ordinateur => const [
          (Icons.public_rounded, 'Ouvre samaclasse.app dans Chrome ou Edge.'),
          (Icons.install_desktop_rounded, 'Clique sur l’icône d’installation, à droite de la barre d’adresse.'),
          (Icons.check_rounded, 'Confirme avec « Installer ».'),
        ],
    };

class _Etape extends StatelessWidget {
  const _Etape({required this.numero, required this.icone, required this.texte});

  final int numero;
  final IconData icone;
  final String texte;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 16),
      child: MergeSemantics(
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: 48,
              height: 48,
              decoration: BoxDecoration(
                color: Couleurs.papier,
                border: Border.all(color: Couleurs.bordureForte),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Icon(icone, color: Couleurs.encre, size: 26),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Étape $numero', style: Styles.secondaire),
                  Text(texte, style: const TextStyle(fontSize: 16, height: 1.5, color: Couleurs.texte)),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
