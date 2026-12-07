// Carte « Aujourd'hui » de l'accueil (D44) : les cours du jour (ou du
// prochain jour de classe) de l'enfant de ce téléphone, avec le prochain
// cours mis en avant. Toucher la carte ouvre l'emploi du temps complet.
//
// Elle n'apparaît que si le téléphone a un profil enfant et que cet enfant
// a un emploi du temps : l'accueil passe une liste non vide.

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../core/theme/theme.dart';
import '../../data/data.dart';
import 'outils_emploi.dart';

class CarteAujourdhui extends StatelessWidget {
  const CarteAujourdhui({super.key, required this.creneaux, required this.matieres, required this.onTap});

  /// Emploi du temps de l'enfant, non vide.
  final List<Creneau> creneaux;

  /// Matières de la classe affichée, pour leurs noms et couleurs.
  final Map<int, MatiereDeClasse> matieres;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final maintenant = horlogeEmploi();
    final jour = prochainJourDeClasse(creneaux, maintenant);
    if (jour == null) return const SizedBox.shrink();
    final cours = coursDuJour(creneaux, jour);
    final titre = libelleJourRelatif(jour, maintenant);
    final annonce = annonceProchainCours(creneaux, jour, maintenant, matieres);
    // Cours mis en avant : le prochain d'aujourd'hui, sinon le premier.
    final enAvant = jour == maintenant.weekday ? prochainCours(creneaux, maintenant) : cours.first;
    return Padding(
      padding: const EdgeInsets.fromLTRB(24, 0, 24, 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Semantics(header: true, child: Text(titre, style: Styles.sectionTitre)),
          const SizedBox(height: 10),
          Semantics(
            button: true,
            label: '$titre. $annonce. ${cours.length} cours. Ouvrir l’emploi du temps',
            excludeSemantics: true,
            child: Material(
              color: Couleurs.papier,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(18),
                side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
              ),
              clipBehavior: Clip.antiAlias,
              child: InkWell(
                onTap: onTap,
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(18, 16, 12, 12),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Text(annonce, style: Styles.cahier(taille: 19)),
                      const SizedBox(height: 10),
                      for (final c in cours)
                        _LigneCours(creneau: c, matieres: matieres, enAvant: c == enAvant),
                      const SizedBox(height: 4),
                      const Align(
                        alignment: Alignment.centerRight,
                        child: Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            // Flexible : à 200 %, le texte passe à la ligne
                            // au lieu de déborder.
                            Flexible(
                              child: Text(
                                'Voir l’emploi du temps',
                                textAlign: TextAlign.end,
                                style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: Couleurs.encre),
                              ),
                            ),
                            Icon(Icons.chevron_right_rounded, color: Couleurs.encre),
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// « 8h00   Français ». Le cours mis en avant est en gras, avec une flèche :
/// pas seulement une couleur (DESIGN.md).
class _LigneCours extends StatelessWidget {
  const _LigneCours({required this.creneau, required this.matieres, required this.enAvant});

  final Creneau creneau;
  final Map<int, MatiereDeClasse> matieres;
  final bool enAvant;

  @override
  Widget build(BuildContext context) {
    final matiere = creneau.matiereId == null ? null : matieres[creneau.matiereId];
    final style = TextStyle(
      fontSize: 15,
      fontWeight: enAvant ? FontWeight.w700 : FontWeight.w400,
      color: enAvant ? Couleurs.encre : Couleurs.texte,
    );
    // La flèche et la barre de couleur suivent la taille du texte : à 200 %,
    // elles restent visibles à côté de lettres deux fois plus grandes.
    final echelle = MediaQuery.textScalerOf(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.center,
        children: [
          SizedBox(
            width: echelle.scale(20),
            child: enAvant ? Icon(Icons.arrow_right_rounded, size: echelle.scale(20), color: Couleurs.encre) : null,
          ),
          Padding(
            padding: const EdgeInsets.only(right: 8),
            child: SizedBox(
              width: 4,
              height: echelle.scale(16),
              child: ColoredBox(color: couleurMatiere(matiere?.slug)),
            ),
          ),
          // Largeur fixe pour aligner les heures, mais qui suit la taille
          // du texte (à 200 %, « 12h15 » ne doit pas être coupé).
          SizedBox(
            width: MediaQuery.textScalerOf(context).scale(52),
            child: Text(creneau.debut.libelle, style: style),
          ),
          Expanded(child: Text(nomCours(creneau, matieres), style: style)),
        ],
      ),
    );
  }
}
