// « Mes classes » (D49) : la prochaine leçon à faire dans chaque classe.
// Sur un écran large, le programme à cocher s'affiche à côté.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/theme/couleurs.dart';
import '../../core/widgets/composants.dart';
import '../../data/data.dart';
import '../accueil/carte_reprise.dart';
import '../installation/installation_screen.dart';
import 'outils_enseignant.dart';
import 'programme_enseignant.dart';

class AccueilEnseignant extends StatefulWidget {
  const AccueilEnseignant({super.key, required this.profil});

  final ProfilEnseignant profil;

  @override
  State<AccueilEnseignant> createState() => _AccueilEnseignantState();
}

class _AccueilEnseignantState extends State<AccueilEnseignant> {
  int? _matiereId;

  /// Classe dont le programme est affiché à côté (écran large).
  int? _classeId;

  @override
  Widget build(BuildContext context) {
    final profil = widget.profil;
    // Les choix ont pu disparaître des réglages : on retombe sur le premier.
    final matiere = profil.matieres.where((m) => m.id == _matiereId).firstOrNull ?? profil.matieres.first;
    final affichee = profil.classes.where((c) => c.id == _classeId).firstOrNull ?? profil.classes.first;
    return Scaffold(
      body: SafeArea(
        child: RefreshIndicator(
          onRefresh: () => AppScope.of(context).repository.actualiser(),
          child: LayoutBuilder(
            builder: (context, contraintes) {
              final large = contraintes.maxWidth >= 900 && !texteAgrandi(context);
              final cartes = [
                for (final c in profil.classes)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 16),
                    child: CarteClasse(
                      key: ValueKey((c.id, c.classeId, matiere.id)),
                      classe: c,
                      matiere: matiere,
                      projeter: large,
                      onProgramme: large
                          ? () => setState(() => _classeId = c.id)
                          : () => context.push('/enseignant/programme?matiere=${matiere.id}&classe=${c.id}'),
                    ),
                  ),
              ];
              return SingleChildScrollView(
                physics: const AlwaysScrollableScrollPhysics(),
                child: LargeurLecture(
                  maxLargeur: large ? 1200 : 640,
                  child: Padding(
                    padding: EdgeInsets.symmetric(horizontal: contraintes.maxWidth < 380 ? 16 : 20, vertical: 16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        _entete(context),
                        if (profil.matieres.length > 1) ...[
                          const SizedBox(height: 12),
                          Align(
                            alignment: Alignment.centerLeft,
                            child: ConstrainedBox(
                              constraints: const BoxConstraints(maxWidth: 640),
                              child: ChoixEnseignant(
                                libelleGroupe: 'Matière affichée',
                                options: [for (final m in profil.matieres) (m.id, m.nom)],
                                valeur: matiere.id,
                                onChanged: (id) => setState(() => _matiereId = id),
                              ),
                            ),
                          ),
                        ],
                        const SizedBox(height: 16),
                        if (large)
                          Row(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              SizedBox(
                                width: 320,
                                child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: cartes),
                              ),
                              const SizedBox(width: 32),
                              Expanded(
                                child: ProgrammeEnseignant(
                                  key: ValueKey((affichee.id, matiere.id)),
                                  profil: profil,
                                  matiere: matiere,
                                  classe: affichee,
                                  avecTitre: true,
                                ),
                              ),
                            ],
                          )
                        else
                          ...cartes,
                        ..._liens(context),
                      ],
                    ),
                  ),
                ),
              );
            },
          ),
        ),
      ),
    );
  }

  Widget _entete(BuildContext context) {
    // Wrap : avec un texte agrandi, « Modifier » passe sous le titre.
    return Wrap(
      alignment: WrapAlignment.spaceBetween,
      crossAxisAlignment: WrapCrossAlignment.center,
      children: [
        Semantics(
          header: true,
          child: const Text(
            'Mes classes',
            style: TextStyle(fontSize: 24, fontWeight: FontWeight.w700, color: Couleurs.encre),
          ),
        ),
        TextButton(
          onPressed: () => context.push('/enseignant/reglages'),
          child: const Text('Modifier'),
        ),
      ],
    );
  }

  List<Widget> _liens(BuildContext context) => [
        Center(
          child: TextButton(
            onPressed: () => AppScope.of(context)
                .preferences
                .enregistrerEnseignant(widget.profil.copyWith(actif: false))
                .ignore(),
            child: const Text('Voir l’application comme un élève', textAlign: TextAlign.center),
          ),
        ),
        const LienInstaller(),
        Center(
          child: TextButton.icon(
            onPressed: () => context.push('/a-propos'),
            icon: const Icon(Icons.info_outline_rounded, size: 20),
            label: const Text('À propos de SamaClasse'),
          ),
        ),
      ];
}

/// Une classe : son avancement, sa prochaine leçon et deux gestes.
class CarteClasse extends StatelessWidget {
  const CarteClasse({
    super.key,
    required this.classe,
    required this.matiere,
    required this.projeter,
    required this.onProgramme,
  });

  final ClasseEnseignee classe;
  final MatiereEnseignee matiere;

  /// Écran large : le bouton principal projette ; la leçon s'ouvre depuis le
  /// programme affiché à côté.
  final bool projeter;
  final VoidCallback onProgramme;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Couleurs.papier,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(18),
        side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
      ),
      clipBehavior: Clip.antiAlias,
      child: ChargeurChapitres(
        key: ValueKey((classe.classeId, matiere.id)),
        classeId: classe.classeId,
        matiereId: matiere.id,
        builder: _contenu,
      ),
    );
  }

  Widget _contenu(BuildContext context, List<Chapitre> chapitres) {
    final prochain = prochainChapitre(chapitres, classe.faites);
    final faits = nombreFaits(chapitres, classe.faites);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 6, 6, 6),
          child: Wrap(
            alignment: WrapAlignment.spaceBetween,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              Semantics(
                header: true,
                child: Padding(
                  padding: const EdgeInsets.symmetric(vertical: 6),
                  child: Text(classe.nom, style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w700)),
                ),
              ),
              if (chapitres.isNotEmpty)
                TextButton(
                  onPressed: onProgramme,
                  child: Text(
                    '$faits ${faits > 1 ? 'faites' : 'faite'} sur ${chapitres.length}',
                    semanticsLabel:
                        '${classe.nom} : $faits sur ${chapitres.length}. Voir le programme',
                  ),
                ),
            ],
          ),
        ),
        const Divider(color: Couleurs.bordureCarte),
        if (chapitres.isEmpty)
          _message('Cette matière n’est pas au programme de cette classe.')
        else if (prochain == null)
          _message('Programme terminé. Bravo à la classe\u00A0!')
        else ...[
          ExtraitCahier(etiquette: 'Prochaine leçon', titre: titreAffiche(prochain)),
          const Divider(color: Couleurs.bordureCarte),
          Padding(padding: const EdgeInsets.all(14), child: _boutons(context, prochain)),
        ],
      ],
    );
  }

  Widget _message(String texte) => Padding(
        padding: const EdgeInsets.all(16),
        child: Text(texte, style: const TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux)),
      );

  Widget _boutons(BuildContext context, Chapitre prochain) {
    final principal = prochain.aUneLecon
        ? FilledButton(
            onPressed: () =>
                ouvrirChapitre(context, classeId: classe.classeId, chapitre: prochain, projeter: projeter),
            child: Text(projeter ? 'Projeter' : 'Ouvrir'),
          )
        : const Text(
            'Pas encore de leçon ici',
            style: TextStyle(fontSize: 14, color: Couleurs.texteSecondaire),
          );
    final faite = OutlinedButton(
      style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(horizontal: 10)),
      onPressed: () => cocherChapitre(context, classe: classe, chapitre: prochain, fait: true, annulable: true),
      child: const Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.check_rounded, size: 20),
          SizedBox(width: 6),
          Flexible(child: Text('Leçon faite', textAlign: TextAlign.center)),
        ],
      ),
    );
    if (texteAgrandi(context)) {
      return Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [principal, const SizedBox(height: 10), faite],
      );
    }
    return Row(
      children: [Expanded(child: principal), const SizedBox(width: 10), Expanded(child: faite)],
    );
  }
}
