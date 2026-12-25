// Les matières de l'accueil, en pile de cahiers (D47) : la couverture a la
// couleur du protège-cahier, le texte est toujours sur l'étiquette blanche
// (les couleurs de matière n'ont pas assez de contraste pour porter du texte).

import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../data/data.dart';
import 'outils_accueil.dart';

class GrilleCahiers extends StatelessWidget {
  const GrilleCahiers({super.key, required this.matieres, required this.lues, required this.onOuvrir});

  final List<MatiereDeClasse> matieres;

  /// Leçons lues sur ce téléphone, par matière.
  final Map<int, int> lues;
  final ValueChanged<MatiereDeClasse> onOuvrir;

  static const _ecart = 10.0;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, contraintes) {
        // La largeur minimale suit la taille du texte : deux colonnes sur un
        // téléphone, une seule à 200 %, où « Mathématiques » serait coupé.
        final largeurMin = MediaQuery.textScalerOf(context).scale(150);
        final colonnes = math.max(1, ((contraintes.maxWidth + _ecart) / (largeurMin + _ecart)).floor());
        return Column(
          children: [
            for (var debut = 0; debut < matieres.length; debut += colonnes) ...[
              if (debut > 0) const SizedBox(height: _ecart),
              // Même hauteur pour les cahiers d'une ligne, même si un nom
              // (« Sciences physiques ») prend deux lignes.
              IntrinsicHeight(
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    for (var i = debut; i < debut + colonnes; i++) ...[
                      if (i > debut) const SizedBox(width: _ecart),
                      Expanded(
                        child: i < matieres.length
                            ? _Cahier(
                                matiere: matieres[i],
                                lues: lues[matieres[i].matiereId] ?? 0,
                                onTap: () => onOuvrir(matieres[i]),
                              )
                            : const SizedBox.shrink(),
                      ),
                    ],
                  ],
                ),
              ),
            ],
          ],
        );
      },
    );
  }
}

class _Cahier extends StatelessWidget {
  const _Cahier({required this.matiere, required this.lues, required this.onTap});

  final MatiereDeClasse matiere;
  final int lues;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final couleur = couleurMatiere(matiere.slug);
    final detail = detailCahier(matiere, lues: lues);
    return Semantics(
      button: true,
      label: '${matiere.nom}, $detail',
      onTap: onTap,
      excludeSemantics: true,
      child: Material(
        color: couleur,
        borderRadius: const BorderRadius.horizontal(left: Radius.circular(5), right: Radius.circular(14)),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: Container(
            constraints: const BoxConstraints(minHeight: 92),
            // Le dos du cahier : la couverture, plus sombre à gauche.
            decoration: const BoxDecoration(
              border: Border(left: BorderSide(color: Couleurs.ombreDos, width: 10)),
            ),
            padding: const EdgeInsets.fromLTRB(8, 10, 8, 10),
            alignment: Alignment.topLeft,
            child: Container(
              width: double.infinity,
              padding: const EdgeInsets.fromLTRB(9, 7, 7, 9),
              decoration: BoxDecoration(color: Couleurs.papier, borderRadius: BorderRadius.circular(4)),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    matiere.nom,
                    style: const TextStyle(
                      fontSize: 15.5,
                      height: 1.2,
                      fontWeight: FontWeight.w700,
                      color: Couleurs.texte,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(detail, style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                  if (lues > 0 && matiere.nbLecons > 0) ...[
                    const SizedBox(height: 6),
                    // Simple rappel visuel : le texte au-dessus dit déjà tout.
                    ClipRRect(
                      borderRadius: BorderRadius.circular(2),
                      child: Container(
                        height: 4,
                        color: Couleurs.segment,
                        alignment: Alignment.centerLeft,
                        child: FractionallySizedBox(
                          widthFactor: (lues / matiere.nbLecons).clamp(0.0, 1.0),
                          heightFactor: 1,
                          child: ColoredBox(color: couleur),
                        ),
                      ),
                    ),
                  ],
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
