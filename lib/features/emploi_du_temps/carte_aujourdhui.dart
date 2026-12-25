// « Aujourd'hui » à l'accueil (D44, resserré par D47) : le cours en cours ou
// le prochain de l'enfant de ce téléphone (ou le premier du prochain jour de
// classe). Toucher la carte ouvre directement le cahier de la matière ;
// « Emploi du temps » ouvre la semaine complète.
//
// Elle n'apparaît que si le téléphone a un profil enfant et que cet enfant
// a un emploi du temps : l'accueil passe une liste non vide.

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../data/data.dart';
import 'outils_emploi.dart';

class CarteAujourdhui extends StatelessWidget {
  const CarteAujourdhui({
    super.key,
    required this.creneaux,
    required this.matieres,
    required this.onEmploi,
    required this.onMatiere,
  });

  /// Emploi du temps de l'enfant, non vide.
  final List<Creneau> creneaux;

  /// Matières de la classe affichée, pour leurs noms.
  final Map<int, MatiereDeClasse> matieres;
  final VoidCallback onEmploi;
  final ValueChanged<MatiereDeClasse> onMatiere;

  @override
  Widget build(BuildContext context) {
    final maintenant = horlogeEmploi();
    final jour = prochainJourDeClasse(creneaux, maintenant);
    if (jour == null) return const SizedBox.shrink();
    final (:cours, :phrase) = annonceCours(creneaux, jour, maintenant, matieres);
    final nom = nomCours(cours, matieres);
    final matiere = matieres[cours.matiereId];
    // Un cours sans cahier (EPS) : la semaine complète.
    void ouvrir() => matiere == null ? onEmploi() : onMatiere(matiere);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Wrap : à 200 %, le bouton passe sous le titre au lieu de le couper.
        Wrap(
          alignment: WrapAlignment.spaceBetween,
          crossAxisAlignment: WrapCrossAlignment.center,
          children: [
            Semantics(
              header: true,
              child: Text(
                libelleJourRelatif(jour, maintenant),
                style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700),
              ),
            ),
            TextButton(
              onPressed: onEmploi,
              style: TextButton.styleFrom(padding: const EdgeInsets.symmetric(horizontal: 2)),
              child: const Text('Emploi du temps'),
            ),
          ],
        ),
        const SizedBox(height: 4),
        Semantics(
          button: true,
          label: 'À ${cours.debut.libelleLecteur}, $nom. $phrase. '
              '${matiere == null ? 'Ouvrir l’emploi du temps' : 'Ouvrir la matière'}',
          onTap: ouvrir,
          excludeSemantics: true,
          child: Material(
            color: Couleurs.papier,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(14),
              side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
            ),
            clipBehavior: Clip.antiAlias,
            child: InkWell(
              onTap: ouvrir,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(14, 12, 10, 12),
                child: Row(
                  children: [
                    Text(
                      cours.debut.libelle,
                      style: const TextStyle(fontSize: 21, fontWeight: FontWeight.w700, color: Couleurs.encre),
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(nom, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700)),
                          const SizedBox(height: 2),
                          Text(phrase, style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                        ],
                      ),
                    ),
                    const Icon(Icons.chevron_right_rounded, color: Couleurs.texteSecondaire),
                  ],
                ),
              ),
            ),
          ),
        ),
      ],
    );
  }
}
