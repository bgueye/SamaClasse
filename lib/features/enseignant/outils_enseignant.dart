// Briques communes aux écrans de l'enseignant (D49) : lecture des chapitres,
// choix à segments ou à puces, et gestes sur un chapitre (cocher, ouvrir,
// projeter, imprimer, envoyer).

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/recharge.dart';
import '../../core/theme/couleurs.dart';
import '../../core/widgets/composants.dart';
import '../../data/data.dart';
import '../lecon/envoi_lecon.dart';

/// Texte assez agrandi pour que deux éléments ne tiennent plus côte à côte.
bool texteAgrandi(BuildContext context) => MediaQuery.textScalerOf(context).scale(1) > 1.3;

/// Lit les chapitres d'une matière dans une classe, puis appelle [builder].
///
/// Chaque carte a son propre chargement : une classe jamais ouverte et hors
/// connexion ne bloque pas les autres. Donner une clé qui dépend de la classe
/// et de la matière.
class ChargeurChapitres extends StatefulWidget {
  const ChargeurChapitres({super.key, required this.classeId, required this.matiereId, required this.builder});

  final int classeId;
  final int matiereId;
  final Widget Function(BuildContext context, List<Chapitre> chapitres) builder;

  @override
  State<ChargeurChapitres> createState() => _ChargeurChapitresState();
}

class _ChargeurChapitresState extends State<ChargeurChapitres> with RechargeSiNouveauContenu {
  Future<List<Chapitre>>? _chargement;

  Future<List<Chapitre>> _charger() => AppScope.of(context)
      .repository
      .chapitres(classeId: widget.classeId, matiereId: widget.matiereId)
    // L'erreur est affichée par le FutureBuilder, branché au rendu suivant.
    ..ignore();

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _chargement ??= _charger();
  }

  @override
  void recharger() => setState(() { _chargement = _charger(); });

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Chapitre>>(
      future: _chargement,
      builder: (context, instantane) {
        if (instantane.hasData) return widget.builder(context, instantane.data!);
        // Pendant un nouvel essai, l'ancienne erreur laisse place à l'attente.
        final erreur = instantane.hasError && instantane.connectionState == ConnectionState.done;
        return Padding(
          padding: const EdgeInsets.all(16),
          child: erreur
              ? Column(
                  children: [
                    const Text(
                      'Impossible de charger le programme. Vérifiez votre connexion internet.',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 15, height: 1.4, color: Couleurs.texteDoux),
                    ),
                    TextButton(onPressed: recharger, child: const Text('Réessayer')),
                  ],
                )
              : Center(
                  child: Semantics(
                    label: 'Chargement…',
                    child: const SizedBox.square(dimension: 28, child: CircularProgressIndicator(strokeWidth: 3)),
                  ),
                ),
        );
      },
    );
  }
}

/// Choix d'une matière ou d'une classe : segments s'ils tiennent, sinon des
/// puces qui passent à la ligne (beaucoup de choix, texte agrandi).
class ChoixEnseignant extends StatelessWidget {
  const ChoixEnseignant({
    super.key,
    required this.libelleGroupe,
    required this.options,
    required this.valeur,
    required this.onChanged,
  });

  final String libelleGroupe;
  final List<(int, String)> options;
  final int valeur;
  final ValueChanged<int> onChanged;

  @override
  Widget build(BuildContext context) {
    if (options.length <= 3 && !texteAgrandi(context)) {
      return ControleSegmente<int>(
        libelleGroupe: libelleGroupe,
        options: options,
        valeur: valeur,
        onChanged: onChanged,
      );
    }
    return Semantics(
      label: libelleGroupe,
      container: true,
      child: Wrap(
        spacing: 8,
        runSpacing: 4,
        children: [
          for (final (id, nom) in options)
            ChoiceChip(
              label: Text(nom),
              selected: id == valeur,
              selectedColor: Couleurs.encre,
              checkmarkColor: Couleurs.texteSurEncre,
              labelStyle: TextStyle(
                color: id == valeur ? Couleurs.texteSurEncre : Couleurs.texte,
                fontWeight: FontWeight.w600,
              ),
              materialTapTargetSize: MaterialTapTargetSize.padded,
              onSelected: (_) => onChanged(id),
            ),
        ],
      ),
    );
  }
}

/// Coche ou décoche [chapitre] pour la classe [classe], et prévient si
/// l'appareil n'a pas pu l'enregistrer.
///
/// Avec [annulable] (bouton « Leçon faite », où la leçon disparaît aussitôt
/// de la carte), un message confirme et permet de revenir en arrière.
Future<void> cocherChapitre(
  BuildContext context, {
  required ClasseEnseignee classe,
  required Chapitre chapitre,
  required bool fait,
  bool annulable = false,
}) async {
  final preferences = AppScope.of(context).preferences;
  final messager = ScaffoldMessenger.of(context);

  Future<bool> noter(DateTime? date) async {
    final profil = preferences.enseignant.value;
    if (profil == null) return true;
    return preferences.enregistrerEnseignant(
      profil.noter(id: classe.id, chapitreId: chapitre.id, date: date),
    );
  }

  final garde = await noter(fait ? DateTime.now() : null);
  if (!garde) {
    messager
      ..hideCurrentSnackBar()
      ..showSnackBar(const SnackBar(
        content: Text('Cet appareil n’a pas pu enregistrer votre avancement. Il sera perdu à la fermeture.'),
      ));
  } else if (annulable) {
    messager
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(
        content: Text('Leçon faite en ${classe.nom}.'),
        // Une action rend sinon le message permanent.
        persist: false,
        action: SnackBarAction(label: 'Annuler', onPressed: () => noter(null)),
      ));
  }
}

/// La leçon de [chapitre], ou celle choisie dans une fenêtre s'il en a
/// plusieurs. `null` : aucune, ou fenêtre fermée.
Future<int?> _choisirLecon(BuildContext context, Chapitre chapitre) async {
  if (chapitre.lecons.length <= 1) return chapitre.lecons.firstOrNull?.id;
  return showModalBottomSheet<int>(
    context: context,
    isScrollControlled: true,
    showDragHandle: true,
    backgroundColor: Couleurs.papier,
    builder: (context) => SafeArea(
      child: SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(8, 0, 8, 16),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Semantics(
              header: true,
              child: const Text('Quelle leçon ?', style: TextStyle(fontSize: 20, fontWeight: FontWeight.w700)),
            ),
            for (final l in chapitre.lecons)
              ListTile(
                title: Text(l.titre),
                trailing: const Icon(Icons.chevron_right_rounded),
                onTap: () => Navigator.of(context).pop(l.id),
              ),
          ],
        ),
      ),
    ),
  );
}

/// Ouvre la leçon de [chapitre], ou sa projection.
Future<void> ouvrirChapitre(
  BuildContext context, {
  required int classeId,
  required Chapitre chapitre,
  bool projeter = false,
}) async {
  // La leçon s'affichera avec le nom de cette classe, même si son programme
  // est commun à plusieurs séries.
  AppScope.of(context).preferences.classeEnseignee = classeId;
  final id = await _choisirLecon(context, chapitre);
  if (id == null || !context.mounted) return;
  context.push(projeter ? '/lecon/$id/projection' : '/lecon/$id');
}

/// Projeter, imprimer, envoyer : les trois gestes sur une ligne du programme.
class ActionsChapitre extends StatelessWidget {
  const ActionsChapitre({super.key, required this.classeId, required this.chapitre});

  final int classeId;
  final Chapitre chapitre;

  static const largeur = 144.0;

  Future<void> _avecLecon(BuildContext context, Future<void> Function(BuildContext, Lecon) action) async {
    final scope = AppScope.of(context);
    final messager = ScaffoldMessenger.of(context);
    scope.preferences.classeEnseignee = classeId;
    final id = await _choisirLecon(context, chapitre);
    if (id == null) return;
    try {
      final lecon = await scope.repository.lecon(id);
      if (lecon != null && context.mounted) await action(context, lecon);
    } catch (_) {
      messager.showSnackBar(const SnackBar(
        content: Text('Impossible de charger la leçon. Vérifiez votre connexion internet.'),
      ));
    }
  }

  @override
  Widget build(BuildContext context) {
    final titre = titreAffiche(chapitre);
    Widget bouton(String geste, IconData icone, VoidCallback action) => IconButton(
          tooltip: '$geste : $titre',
          color: Couleurs.encre,
          icon: Icon(icone),
          onPressed: action,
        );
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        bouton('Projeter', Icons.slideshow_outlined,
            () => ouvrirChapitre(context, classeId: classeId, chapitre: chapitre, projeter: true)),
        bouton('Imprimer la fiche', Icons.print_outlined, () => _avecLecon(context, imprimerFiche)),
        bouton('Envoyer', Icons.share_outlined, () => _avecLecon(context, afficherEnvoi)),
      ],
    );
  }
}
