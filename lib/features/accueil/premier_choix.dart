// Première ouverture (D47) : « Tu es en quelle classe ? ». Avant, l'accueil
// affichait d'office la première classe de la liste (la 6ème), et un élève de
// Terminale devait deviner qu'il fallait en changer.

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../core/theme/theme.dart';
import '../../data/data.dart';
import 'choix_classe.dart';

/// Les classes proposées directement pour un cycle : toutes s'il y en a peu
/// (le collège), sinon la première année de l'enseignement général (les
/// Secondes). Les autres sont dans la fenêtre « Choisis ta classe ».
List<Classe> classesDirectes(GroupeCycle groupe) {
  final toutes = [
    for (final f in groupe.filieres)
      for (final s in f.series)
        for (final annee in s.annees) ...annee,
  ];
  if (toutes.length <= 4) return toutes;
  final principales = [
    for (final s in groupe.filieres.first.series)
      for (final annee in s.annees) ...annee,
  ];
  final premiereAnnee = principales.map((c) => c.ordre).reduce((a, b) => a < b ? a : b);
  return [
    for (final c in principales)
      if (c.ordre == premiereAnnee) c,
  ];
}

class PremierChoixClasse extends StatelessWidget {
  const PremierChoixClasse({
    super.key,
    required this.classes,
    required this.onChoisir,
    required this.onEnseignant,
    required this.onParent,
  });

  final List<Classe> classes;
  final ValueChanged<int> onChoisir;
  final VoidCallback onEnseignant;
  final VoidCallback onParent;

  @override
  Widget build(BuildContext context) {
    final groupes = [for (final g in regrouperClasses(classes)) (g, classesDirectes(g))];
    final nbDirectes = groupes.fold(0, (n, g) => n + g.$2.length);
    return SingleChildScrollView(
      padding: const EdgeInsets.fromLTRB(20, 20, 20, 32),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          const Text(
            'SamaClasse',
            style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: Couleurs.encre),
          ),
          const SizedBox(height: 24),
          Semantics(
            header: true,
            child: const Text(
              // Espace insécable : le « ? » ne passe jamais seul à la ligne.
              'Tu es en quelle classe\u00A0?',
              style: TextStyle(fontSize: 27, height: 1.2, fontWeight: FontWeight.w700, color: Couleurs.texte),
            ),
          ),
          const SizedBox(height: 8),
          const Text(
            'Tu pourras changer quand tu veux, en haut de l’accueil.',
            style: TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
          ),
          for (final (groupe, directes) in groupes) ...[
            const SizedBox(height: 24),
            Semantics(
              header: true,
              child: Text(groupe.titre, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
            ),
            const SizedBox(height: 10),
            _deuxParDeux(context, directes),
          ],
          if (nbDirectes < classes.length) ...[
            const SizedBox(height: 10),
            FilledButton.tonal(
              onPressed: () async {
                final choix = await afficherChoixClasse(context, classes: classes);
                if (choix != null) onChoisir(choix);
              },
              style: FilledButton.styleFrom(
                backgroundColor: Couleurs.segment,
                foregroundColor: Couleurs.encre,
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
              ),
              child: const Text('Première, Terminale et autres séries', textAlign: TextAlign.center),
            ),
          ],
          const SizedBox(height: 24),
          const Divider(),
          const SizedBox(height: 14),
          const Text('Vous n’êtes pas élève\u00A0?', style: Styles.sectionTitre),
          _LienProfil(icone: Icons.menu_book_rounded, libelle: 'Je suis enseignant', onTap: onEnseignant),
          _LienProfil(icone: Icons.person_outline_rounded, libelle: 'Je suis un parent', onTap: onParent),
        ],
      ),
    );
  }

  Widget _deuxParDeux(BuildContext context, List<Classe> liste) {
    return LayoutBuilder(
      builder: (context, contraintes) {
        // Une seule colonne quand le texte est très agrandi.
        final colonnes = MediaQuery.textScalerOf(context).scale(150) * 2 > contraintes.maxWidth ? 1 : 2;
        final largeur = (contraintes.maxWidth - 12 * (colonnes - 1)) / colonnes;
        return Wrap(
          spacing: 12,
          runSpacing: 12,
          children: [
            for (final c in liste)
              SizedBox(
                width: largeur,
                child: OutlinedButton(
                  onPressed: () => onChoisir(c.id),
                  style: OutlinedButton.styleFrom(
                    minimumSize: const Size(64, 60),
                    backgroundColor: Couleurs.papier,
                    side: const BorderSide(color: Couleurs.bordureForte, width: 1.5),
                  ),
                  child: Text(
                    c.libelle,
                    textAlign: TextAlign.center,
                    style: const TextStyle(fontSize: 19, fontWeight: FontWeight.w700),
                  ),
                ),
              ),
          ],
        );
      },
    );
  }
}

/// Ligne « Je suis enseignant », « Je suis un parent ».
class _LienProfil extends StatelessWidget {
  const _LienProfil({required this.icone, required this.libelle, required this.onTap});

  final IconData icone;
  final String libelle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return TextButton(
      onPressed: onTap,
      style: TextButton.styleFrom(minimumSize: const Size(64, 52), padding: EdgeInsets.zero),
      child: Row(
        children: [
          Icon(icone),
          const SizedBox(width: 12),
          Expanded(child: Text(libelle)),
          const Icon(Icons.chevron_right_rounded),
        ],
      ),
    );
  }
}
