// « Tu en étais là » (D47) : la dernière leçon ouverte, sur un morceau de
// page de cahier, avec deux gestes directs : continuer la lecture ou faire
// les exercices.

import 'package:flutter/material.dart';

import '../../core/services/preferences.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/page_seyes.dart';

class CarteReprise extends StatelessWidget {
  const CarteReprise({super.key, required this.lecon, required this.onContinuer, required this.onExercer});

  final DerniereLecon lecon;
  final VoidCallback onContinuer;
  final VoidCallback onExercer;

  @override
  Widget build(BuildContext context) {
    final echelle = MediaQuery.textScalerOf(context).scale(1);
    final boutons = [
      FilledButton(onPressed: onContinuer, child: const Text('Continuer')),
      OutlinedButton(onPressed: onExercer, child: const Text('M’exercer')),
    ];
    return Material(
      color: Couleurs.papier,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(18),
        side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          ExtraitCahier(etiquette: 'Tu en étais là : ${lecon.matiere}, ${lecon.classe}', titre: lecon.titre),
          const Divider(color: Couleurs.bordureCarte),
          Padding(
            padding: const EdgeInsets.all(14),
            // Côte à côte, ou l'un sous l'autre quand le texte est agrandi.
            child: echelle > 1.4
                ? Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [boutons[0], const SizedBox(height: 10), boutons[1]],
                  )
                : Row(
                    children: [
                      Expanded(child: boutons[0]),
                      const SizedBox(width: 10),
                      Expanded(child: boutons[1]),
                    ],
                  ),
          ),
        ],
      ),
    );
  }
}

/// Morceau de page de cahier : une étiquette et un titre écrit à la main.
/// Sert à « Tu en étais là » et à la prochaine leçon d'une classe (D49).
class ExtraitCahier extends StatelessWidget {
  const ExtraitCahier({super.key, required this.etiquette, required this.titre});

  final String etiquette;
  final String titre;

  @override
  Widget build(BuildContext context) {
    // Texte agrandi : les lignes ne tomberaient plus sous les mots, on garde
    // seulement la marge rouge.
    final surLignes = (MediaQuery.textScalerOf(context).scale(1) - 1).abs() < 0.01;
    final styleEtiquette = Styles.etiquette.copyWith(height: surLignes ? interligne / Styles.etiquette.fontSize! : 1.4);
    final styleTitre = Styles.cahier(taille: 18, hauteurLigne: surLignes ? interligne : null);
    final reperes = DefaultTextStyle.of(context).style.merge(Styles.lecon);
    return CustomPaint(
      painter: _PeintreExtrait(premiereLigne: surLignes ? 4 + ligneDeBase(reperes) : null),
      child: Padding(
        padding: const EdgeInsets.fromLTRB(_PeintreExtrait.marge + 14, 4, 16, 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Semantics(header: true, child: _poser(styleEtiquette, etiquette, surLignes)),
            _poser(styleTitre, titre, surLignes),
          ],
        ),
      ),
    );
  }
}

/// Un texte, posé sur les lignes quand elles sont tracées.
Widget _poser(TextStyle style, String texte, bool surLignes) =>
    surLignes ? SurLigneSeyes(style: style, child: Text(texte, style: style)) : Text(texte, style: style);

/// Lignes fortes (tous les 32 px) et marge rouge, sans les lignes fines : à
/// cette taille, elles gêneraient la lecture du titre.
class _PeintreExtrait extends CustomPainter {
  const _PeintreExtrait({required this.premiereLigne});

  static const marge = 28.0;

  /// Hauteur de la première ligne, ou `null` pour ne tracer que la marge.
  final double? premiereLigne;

  @override
  void paint(Canvas canvas, Size size) {
    final trait = Paint()
      ..color = Couleurs.ligneSeyes
      ..strokeWidth = 1;
    if (premiereLigne != null) {
      for (var y = premiereLigne! + 1; y < size.height; y += interligne) {
        canvas.drawLine(Offset(0, y), Offset(size.width, y), trait);
      }
    }
    canvas.drawRect(Rect.fromLTWH(marge, 0, 2, size.height), Paint()..color = Couleurs.marge);
  }

  @override
  bool shouldRepaint(_PeintreExtrait ancien) => ancien.premiereLigne != premiereLigne;
}
