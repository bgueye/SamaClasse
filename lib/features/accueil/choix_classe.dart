// Choix de la classe à l'accueil (D40 : tout le cursus, toutes les séries).
//
// Avec deux ou trois classes, le sélecteur à segments des maquettes reste le
// plus direct : toutes les classes sont visibles d'un coup. Au-delà, les
// segments deviennent illisibles sur un téléphone de 390 px. On affiche alors
// un bouton « Classe : 4ème / Changer de classe » qui ouvre une fenêtre où les classes
// sont rangées par cycle (Collège, Lycée), puis par année : les séries d'une
// même année (Première L1, L2, S1, S2…) sont côte à côte sur une ligne.

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';
import '../../data/data.dart';

/// Au-delà de ce nombre de classes, le sélecteur à segments laisse la place
/// au bouton et à la fenêtre de choix.
const maxClassesEnSegments = 3;

/// Les classes d'un cycle, par année. Chaque année est une liste : une
/// seule classe (« 4ème ») ou plusieurs séries (« Seconde L », « Seconde S »).
class GroupeCycle {
  const GroupeCycle({required this.titre, required this.annees});

  final String titre;
  final List<List<Classe>> annees;
}

/// Nom affiché d'un cycle (colonne `classes.cycle`).
String libelleCycle(String cycle) => switch (cycle) {
      'elementaire' => 'Élémentaire',
      'moyen' => 'Collège',
      'secondaire' => 'Lycée',
      _ => cycle,
    };

/// Range [classes] par cycle puis par année (même `ordre`, D40).
///
/// L'ordre reçu est conservé : le serveur trie déjà par `ordre` puis par
/// libellé. Les cycles apparaissent dans l'ordre de leur première classe,
/// et deux classes de même `ordre` sont regroupées même si elles ne se
/// suivent pas (par prudence, au cas où le tri changerait).
List<GroupeCycle> regrouperClasses(List<Classe> classes) {
  final parCycle = <String, Map<int, List<Classe>>>{};
  for (final c in classes) {
    parCycle.putIfAbsent(c.cycle, () => {}).putIfAbsent(c.ordre, () => []).add(c);
  }
  return [
    for (final MapEntry(key: cycle, value: annees) in parCycle.entries)
      GroupeCycle(titre: libelleCycle(cycle), annees: annees.values.toList()),
  ];
}

/// Le choix de la classe de l'accueil : segments pour peu de classes, bouton
/// et fenêtre au-delà.
class ChoixClasse extends StatelessWidget {
  const ChoixClasse({super.key, required this.classes, required this.classeId, required this.onChanged});

  final List<Classe> classes;
  final int? classeId;
  final ValueChanged<int> onChanged;

  @override
  Widget build(BuildContext context) {
    if (classes.length <= maxClassesEnSegments) {
      return ControleSegmente<int>(
        libelleGroupe: 'Choisir la classe',
        options: [for (final c in classes) (c.id, c.libelle)],
        valeur: classeId,
        onChanged: onChanged,
      );
    }
    final actuelle = classes.where((c) => c.id == classeId).firstOrNull ?? classes.first;
    return _BoutonClasse(
      libelle: actuelle.libelle,
      onTap: () async {
        final choix = await afficherChoixClasse(context, classes: classes, classeId: actuelle.id);
        if (choix != null) onChanged(choix);
      },
    );
  }
}

/// « Classe : 4ème », avec « Changer de classe » dessous. Même fond que les segments,
/// pour rester reconnaissable comme l'endroit où l'on choisit sa classe.
class _BoutonClasse extends StatelessWidget {
  const _BoutonClasse({required this.libelle, required this.onTap});

  final String libelle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      // Lu par TalkBack en une phrase, sans « Changer » répété à part.
      label: 'Classe : $libelle. Changer de classe',
      excludeSemantics: true,
      child: Material(
        color: Couleurs.segment,
        borderRadius: BorderRadius.circular(14),
        child: InkWell(
          borderRadius: BorderRadius.circular(14),
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 52),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
              // Deux lignes plutôt qu'une : avec un texte système à 200 %,
              // « Classe : Terminale S1 » et « Changer » ne tiennent pas côte
              // à côte sur 390 px.
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text.rich(
                          TextSpan(
                            text: 'Classe : ',
                            style: const TextStyle(fontSize: 15, color: Couleurs.texteSecondaire),
                            children: [
                              TextSpan(
                                text: libelle,
                                style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700, color: Couleurs.encre),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(height: 2),
                        const Text(
                          'Changer de classe',
                          style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: Couleurs.encre),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(width: 8),
                  const Icon(Icons.expand_more_rounded, color: Couleurs.encre),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// Fenêtre « Choisis ta classe ». Renvoie l'identifiant choisi, ou `null`
/// si elle est fermée sans choix.
Future<int?> afficherChoixClasse(BuildContext context, {required List<Classe> classes, required int classeId}) {
  return showModalBottomSheet<int>(
    context: context,
    isScrollControlled: true,
    showDragHandle: true,
    backgroundColor: Couleurs.papier,
    builder: (context) => _FenetreChoixClasse(groupes: regrouperClasses(classes), classeId: classeId),
  );
}

class _FenetreChoixClasse extends StatelessWidget {
  const _FenetreChoixClasse({required this.groupes, required this.classeId});

  final List<GroupeCycle> groupes;
  final int classeId;

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: ConstrainedBox(
        // Jamais plus haute que les trois quarts de l'écran : le haut de la
        // page reste visible, on comprend qu'il s'agit d'une fenêtre.
        constraints: BoxConstraints(maxHeight: MediaQuery.sizeOf(context).height * 0.75),
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(20, 0, 20, 20),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Semantics(
                header: true,
                child: const Text(
                  'Choisis ta classe',
                  style: TextStyle(fontSize: 20, fontWeight: FontWeight.w700, color: Couleurs.texte),
                ),
              ),
              for (final groupe in groupes) ...[
                const SizedBox(height: 18),
                Semantics(header: true, child: Text(groupe.titre.toUpperCase(), style: Styles.etiquette)),
                for (final annee in groupe.annees) ...[
                  const SizedBox(height: 10),
                  Wrap(
                    spacing: 8,
                    runSpacing: 8,
                    children: [
                      for (final c in annee)
                        _PastilleClasse(
                          libelle: c.libelle,
                          choisie: c.id == classeId,
                          onTap: () => Navigator.of(context).pop(c.id),
                        ),
                    ],
                  ),
                ],
              ],
            ],
          ),
        ),
      ),
    );
  }
}

/// Une classe dans la fenêtre. La classe actuelle est signalée par une
/// coche et un trait plus épais, pas seulement par la couleur (DESIGN.md).
class _PastilleClasse extends StatelessWidget {
  const _PastilleClasse({required this.libelle, required this.choisie, required this.onTap});

  final String libelle;
  final bool choisie;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      selected: choisie,
      inMutuallyExclusiveGroup: true,
      child: Material(
        color: choisie ? Couleurs.selection : Couleurs.papier,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: BorderSide(color: choisie ? Couleurs.encre : Couleurs.bordureForte, width: choisie ? 2 : 1.5),
        ),
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 48, minWidth: 64),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  if (choisie) ...[
                    const ExcludeSemantics(child: Icon(Icons.check_rounded, size: 20, color: Couleurs.encre)),
                    const SizedBox(width: 6),
                  ],
                  Flexible(
                    child: Text(
                      libelle,
                      style: TextStyle(
                        fontSize: 15,
                        fontWeight: choisie ? FontWeight.w700 : FontWeight.w500,
                        color: choisie ? Couleurs.encre : Couleurs.texte,
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
