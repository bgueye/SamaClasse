// Programme d'une matière à cocher (D49).
//
// Écran étroit : une classe à la fois, parties repliables. Écran large : un
// tableau avec une colonne par classe du même niveau, pour voir d'un coup
// d'œil laquelle est en retard.

import 'package:flutter/material.dart';

import '../../core/theme/couleurs.dart';
import '../../data/data.dart';
import '../matiere/regroupement.dart';
import 'outils_enseignant.dart';

class ProgrammeEnseignant extends StatefulWidget {
  const ProgrammeEnseignant({
    super.key,
    required this.profil,
    required this.matiere,
    required this.classe,
    this.avecTitre = false,
  });

  final ProfilEnseignant profil;
  final MatiereEnseignee matiere;

  /// Classe affichée d'abord ; celles du même niveau sont proposées avec elle.
  final ClasseEnseignee classe;

  /// Titre « Programme d'histoire » au-dessus (accueil sur écran large).
  final bool avecTitre;

  @override
  State<ProgrammeEnseignant> createState() => _ProgrammeEnseignantState();
}

class _ProgrammeEnseignantState extends State<ProgrammeEnseignant> {
  late int _choisie = widget.classe.id;

  /// Parties ouvertes ou fermées à la main, par classe et position. Sans
  /// choix, seule la partie en cours est ouverte.
  final _ouvertes = <(int, int), bool>{};

  List<ClasseEnseignee> get _memeNiveau =>
      [for (final c in widget.profil.classes) if (c.classeId == widget.classe.classeId) c];

  @override
  Widget build(BuildContext context) {
    final classes = _memeNiveau;
    // La classe a pu être retirée des réglages.
    final classe = classes.where((c) => c.id == _choisie).firstOrNull ?? classes.firstOrNull;
    if (classe == null) return const SizedBox.shrink();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        if (widget.avecTitre) ...[
          Semantics(
            header: true,
            child: Text(
              '${titreProgramme(widget.matiere.nom)}, ${classes.map((c) => c.nom).join(' et ')}',
              style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w700),
            ),
          ),
          const SizedBox(height: 12),
        ],
        ChargeurChapitres(
          classeId: classe.classeId,
          matiereId: widget.matiere.id,
          builder: (context, chapitres) {
            if (chapitres.isEmpty) {
              return const Text(
                'Cette matière n’est pas au programme de cette classe.',
                style: TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
              );
            }
            final parties = regrouperParPartie(chapitres);
            return LayoutBuilder(
              builder: (context, contraintes) {
                final necessaire = 260 + _colonne * classes.length + ActionsChapitre.largeur;
                return contraintes.maxWidth >= necessaire && !texteAgrandi(context)
                    ? _tableau(classes, parties)
                    : _liste(classes, classe, chapitres, parties);
              },
            );
          },
        ),
      ],
    );
  }

  static const _colonne = 122.0;

  String _titrePartie(PartieDeChapitres p, int nombre) =>
      p.titre ?? (nombre == 1 ? 'Tout le programme' : 'Autres chapitres');

  // --- Écran étroit -------------------------------------------------------

  Widget _liste(
    List<ClasseEnseignee> classes,
    ClasseEnseignee classe,
    List<Chapitre> chapitres,
    List<PartieDeChapitres> parties,
  ) {
    final faits = nombreFaits(chapitres, classe.faites);
    final prochain = prochainChapitre(chapitres, classe.faites);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        if (classes.length > 1) ...[
          ChoixEnseignant(
            libelleGroupe: 'Classe affichée',
            options: [for (final c in classes) (c.id, c.nom)],
            valeur: classe.id,
            onChanged: (id) => setState(() => _choisie = id),
          ),
          const SizedBox(height: 12),
        ],
        Text(
          '${classe.nom} : $faits ${faits > 1 ? 'leçons faites' : 'leçon faite'} sur ${chapitres.length}. '
          'Cochez une leçon quand elle est faite en classe.',
          style: const TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
        ),
        for (final (i, p) in parties.indexed) ...[
          const SizedBox(height: 12),
          _partieRepliable(classe, prochain, p, _titrePartie(p, parties.length), i),
        ],
      ],
    );
  }

  Widget _partieRepliable(ClasseEnseignee classe, Chapitre? prochain, PartieDeChapitres partie, String titre, int i) {
    final cle = (classe.id, i);
    final ouverte = _ouvertes[cle] ?? partie.chapitres.any((c) => c.id == prochain?.id);
    final total = partie.chapitres.length;
    final faits = nombreFaits(partie.chapitres, classe.faites);
    final etat = faits == total
        ? 'Terminé'
        : faits == 0
            ? '$total ${total > 1 ? 'leçons' : 'leçon'} à faire'
            : '$faits ${faits > 1 ? 'leçons faites' : 'leçon faite'} sur $total';
    return _Cadre(
      children: [
        Semantics(
          button: true,
          expanded: ouverte,
          child: InkWell(
            onTap: () => setState(() => _ouvertes[cle] = !ouverte),
            child: Padding(
              padding: const EdgeInsets.fromLTRB(14, 12, 12, 12),
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(titre, style: const TextStyle(fontSize: 16, height: 1.25, fontWeight: FontWeight.w700)),
                        const SizedBox(height: 2),
                        Text(etat, style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                      ],
                    ),
                  ),
                  const SizedBox(width: 8),
                  Icon(ouverte ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: Couleurs.encre),
                ],
              ),
            ),
          ),
        ),
        if (ouverte)
          for (final c in partie.chapitres) ...[
            const Divider(color: Couleurs.bordureCarte),
            _ligne(classe, c, estProchain: c.id == prochain?.id, garderOuverte: () => _ouvertes[cle] = true),
          ],
      ],
    );
  }

  Widget _ligne(ClasseEnseignee classe, Chapitre c, {required bool estProchain, required VoidCallback garderOuverte}) {
    final date = classe.faites[c.id];
    final note = [
      if (date != null) 'Faite le ${dateCourte(date)}' else if (estProchain) 'Prochaine leçon' else 'À faire',
      if (!c.aUneLecon) 'pas encore de leçon ici',
    ].join(', ');
    return Row(
      children: [
        SizedBox(
          width: 52,
          height: 60,
          child: _case(classe, c, avant: garderOuverte),
        ),
        Expanded(
          child: InkWell(
            onTap: c.aUneLecon ? () => ouvrirChapitre(context, classeId: classe.classeId, chapitre: c) : null,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(0, 10, 10, 10),
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          titreAffiche(c),
                          style: TextStyle(
                            fontSize: 16,
                            height: 1.3,
                            fontWeight: estProchain ? FontWeight.w700 : FontWeight.w400,
                          ),
                        ),
                        const SizedBox(height: 2),
                        Text(note, style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                      ],
                    ),
                  ),
                  if (c.aUneLecon) const Icon(Icons.chevron_right_rounded, color: Couleurs.texteSecondaire),
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }

  Widget _case(ClasseEnseignee classe, Chapitre c, {VoidCallback? avant}) => Checkbox(
        value: classe.faites.containsKey(c.id),
        semanticLabel: '${titreAffiche(c)}, faite en ${classe.nom}',
        onChanged: (fait) {
          // Cocher la dernière leçon d'une partie ne doit pas la replier
          // sous le doigt.
          avant?.call();
          cocherChapitre(context, classe: classe, chapitre: c, fait: fait ?? false);
        },
      );

  // --- Écran large --------------------------------------------------------

  Widget _tableau(List<ClasseEnseignee> classes, List<PartieDeChapitres> parties) {
    const entete = TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: Couleurs.texteDoux);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        for (final p in parties)
          Padding(
            padding: const EdgeInsets.only(bottom: 24),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Semantics(
                  header: true,
                  child: Text(
                    _titrePartie(p, parties.length),
                    style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700),
                  ),
                ),
                const SizedBox(height: 8),
                _Cadre(
                  children: [
                    ColoredBox(
                      color: Couleurs.fond,
                      child: Padding(
                        padding: const EdgeInsets.symmetric(vertical: 8),
                        child: Row(
                          children: [
                            const SizedBox(width: 14),
                            const Expanded(child: Text('Leçon', style: entete)),
                            for (final c in classes)
                              SizedBox(
                                width: _colonne,
                                child: Padding(
                                  padding: const EdgeInsets.only(left: 12, right: 4),
                                  child: Text(c.nom, style: entete),
                                ),
                              ),
                            const SizedBox(
                              width: ActionsChapitre.largeur,
                              child: Padding(padding: EdgeInsets.only(left: 12), child: Text('Utiliser', style: entete)),
                            ),
                          ],
                        ),
                      ),
                    ),
                    for (final c in p.chapitres) ...[
                      const Divider(color: Couleurs.bordureCarte),
                      _rangee(classes, c),
                    ],
                  ],
                ),
              ],
            ),
          ),
      ],
    );
  }

  Widget _rangee(List<ClasseEnseignee> classes, Chapitre c) {
    final titre = Text(
      titreAffiche(c),
      style: TextStyle(
        fontSize: 16,
        height: 1.3,
        fontWeight: c.aUneLecon ? FontWeight.w600 : FontWeight.w400,
        color: c.aUneLecon ? Couleurs.texte : Couleurs.texteDoux,
      ),
    );
    return Row(
      children: [
        Expanded(
          child: InkWell(
            onTap: c.aUneLecon ? () => ouvrirChapitre(context, classeId: classes.first.classeId, chapitre: c) : null,
            child: ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 56),
              child: Padding(
                padding: const EdgeInsets.fromLTRB(14, 8, 8, 8),
                child: Align(alignment: Alignment.centerLeft, child: titre),
              ),
            ),
          ),
        ),
        for (final classe in classes)
          SizedBox(
            width: _colonne,
            child: Row(
              children: [
                SizedBox.square(dimension: 48, child: _case(classe, c)),
                Expanded(
                  child: Text(
                    classe.faites[c.id] == null ? '' : dateCourte(classe.faites[c.id]!),
                    style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux),
                  ),
                ),
              ],
            ),
          ),
        SizedBox(
          width: ActionsChapitre.largeur,
          child: c.aUneLecon
              ? ActionsChapitre(classeId: classes.first.classeId, chapitre: c)
              : const Padding(
                  padding: EdgeInsets.only(left: 12),
                  child: Text('Pas de leçon ici', style: TextStyle(fontSize: 14, color: Couleurs.texteSecondaire)),
                ),
        ),
      ],
    );
  }
}

/// Bloc blanc à bord arrondi, pour une partie du programme.
class _Cadre extends StatelessWidget {
  const _Cadre({required this.children});

  final List<Widget> children;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Couleurs.papier,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(14),
        side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: children),
    );
  }
}
