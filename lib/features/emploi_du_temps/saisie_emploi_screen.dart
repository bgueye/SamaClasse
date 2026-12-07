// « Modifier l'emploi du temps d'Awa » (D44, étape 4), à l'adresse
// `/emploi-du-temps/:enfantId/modifier?prenom=Awa&classe=2`.
//
// Réservé au parent connecté (vouvoiement). Deux étapes, en segments :
// 1. « Horaires et jours » : les lignes de la grille (début – fin) et les
//    jours de classe ;
// 2. « Cours » : un onglet par jour, une ligne par horaire ; toucher une
//    case ouvre une fenêtre (matière de la classe, « Autre… », « Pas cours »,
//    note). « Copier ce jour sur… » et « Vider ce jour » font gagner du temps.
// « Enregistrer » envoie toute la grille d'un coup, après avoir signalé les
// cours qui se recouvrent. Quitter sans enregistrer demande confirmation.
//
// La logique (horaires, cases, copie, modifications) est dans
// grille_saisie.dart ; ici, seulement l'affichage et les fenêtres.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../liaison/outils_liaison.dart' show dePrenom;
import 'grille_saisie.dart';
import 'outils_emploi.dart';

class SaisieEmploiScreen extends StatelessWidget {
  const SaisieEmploiScreen({super.key, required this.enfantId, required this.prenom, required this.classeId});

  final int enfantId;
  final String prenom;
  final int? classeId;

  @override
  Widget build(BuildContext context) {
    final compte = AppScope.of(context).compte;
    return ListenableBuilder(
      listenable: compte,
      builder: (context, _) => compte.estConnecte
          ? _Saisie(key: ValueKey(compte.email), enfantId: enfantId, prenom: prenom, classeId: classeId)
          : const _NonConnecte(),
    );
  }
}

/// Adresse ouverte sans être connecté (lien web, téléphone de l'enfant).
class _NonConnecte extends StatelessWidget {
  const _NonConnecte();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: LargeurLecture(
          child: Column(
            children: [
              const Padding(
                padding: EdgeInsets.fromLTRB(12, 8, 12, 0),
                child: LienRetour(libelle: 'Retour'),
              ),
              Expanded(
                child: MessageVide(
                  titre: 'Réservé aux parents',
                  texte: 'Connectez-vous à l’espace parents pour modifier un emploi du temps.',
                  action: FilledButton(
                    onPressed: () => context.go('/compte'),
                    child: const Text('Aller à l’espace parents'),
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

typedef _DonneesSaisie = ({List<Creneau> creneaux, List<MatiereDeClasse> matieres});

class _Saisie extends StatefulWidget {
  const _Saisie({super.key, required this.enfantId, required this.prenom, required this.classeId});

  final int enfantId;
  final String prenom;
  final int? classeId;

  @override
  State<_Saisie> createState() => _SaisieState();
}

class _SaisieState extends State<_Saisie> {
  late AppScope _scope;
  Future<_DonneesSaisie>? _chargement;

  /// État de la saisie, créé au premier chargement réussi.
  GrilleSaisie? _grille;
  List<MatiereDeClasse> _matieres = const [];

  /// 0 : horaires et jours ; 1 : cours.
  int _etape = 0;

  /// Jour affiché à l'étape « Cours ».
  int _jour = 1;
  bool _envoi = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _scope = AppScope.of(context);
    _chargement ??= _charger();
  }

  Future<_DonneesSaisie> _charger() async {
    final emploi = await _scope.emploisDuTemps.charger(widget.enfantId);
    var matieres = const <MatiereDeClasse>[];
    if (widget.classeId != null) {
      try {
        matieres = await _scope.repository.matieres(widget.classeId!);
      } catch (_) {}
    }
    final grille = GrilleSaisie.depuis(emploi.creneaux);
    if (mounted) {
      setState(() {
        _grille = grille;
        _matieres = matieres;
        // Emploi du temps vide : on commence par les horaires.
        _etape = grille.horaires.isEmpty ? 0 : 1;
        _jour = grille.jours.isEmpty ? 1 : grille.jours.first;
      });
    }
    return (creneaux: emploi.creneaux, matieres: matieres);
  }

  Map<int, MatiereDeClasse> get _matieresParId => {for (final m in _matieres) m.matiereId: m};

  void _message(String texte) {
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text(texte)));
  }

  // --- Quitter ---

  /// « Retour » ou retour du téléphone : confirmation s'il reste des
  /// changements non enregistrés.
  Future<void> _quitter() async {
    final grille = _grille;
    if (grille != null && grille.modifiee) {
      final quitter = await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: const Text('Quitter sans enregistrer ?'),
          content: const Text('Les changements de l’emploi du temps seront perdus.'),
          actions: [
            TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Continuer la saisie')),
            TextButton(
              onPressed: () => Navigator.pop(context, true),
              style: TextButton.styleFrom(foregroundColor: Couleurs.faux),
              child: const Text('Quitter'),
            ),
          ],
        ),
      );
      if (quitter != true || !mounted) return;
    }
    _sortir();
  }

  void _sortir() {
    if (context.canPop()) {
      context.pop();
    } else {
      context.go(
        adresseEmploiDuTemps(enfantId: widget.enfantId, prenom: widget.prenom, classeId: widget.classeId ?? 0),
      );
    }
  }

  // --- Enregistrer ---

  Future<void> _enregistrer() async {
    final grille = _grille!;
    final creneaux = grille.versCreneaux();
    final paires = chevauchements(creneaux);
    if (paires.isNotEmpty) {
      await showDialog<void>(
        context: context,
        builder: (context) => AlertDialog(
          title: const Text('Des cours se recouvrent'),
          content: Text('${messageChevauchements(paires)}\n\nCorrigez les horaires avant d’enregistrer.'),
          actions: [TextButton(onPressed: () => Navigator.pop(context), child: const Text('Corriger'))],
        ),
      );
      return;
    }
    setState(() => _envoi = true);
    try {
      await _scope.emploisDuTemps.enregistrer(widget.enfantId, creneaux);
      if (!mounted) return;
      _message('Emploi du temps enregistré.');
      _sortir();
    } catch (_) {
      if (!mounted) return;
      setState(() => _envoi = false);
      _message('Enregistrement impossible. Vérifiez votre connexion, puis réessayez.');
    }
  }

  // --- Étape 1 ---

  Future<void> _ajouterHoraire() async {
    final grille = _grille!;
    final horaire = await _demanderHoraire(context, horaireSuivant(grille.horaires), titre: 'Nouvel horaire');
    if (horaire == null || !mounted) return;
    final erreur = grille.ajouterHoraire(horaire);
    if (erreur != null) return _message(erreur);
    setState(() {});
  }

  Future<void> _modifierHoraire(Horaire ancien) async {
    final grille = _grille!;
    final horaire = await _demanderHoraire(context, ancien, titre: 'Modifier l’horaire');
    if (horaire == null || !mounted) return;
    final erreur = grille.modifierHoraire(ancien, horaire);
    if (erreur != null) return _message(erreur);
    setState(() {});
  }

  Future<void> _retirerHoraire(Horaire horaire) async {
    final grille = _grille!;
    final cours = grille.coursSurHoraire(horaire);
    if (cours > 0) {
      final confirme = await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: Text('Retirer ${horaire.debut.libelle} – ${horaire.fin.libelle} ?'),
          content: Text(
            cours == 1 ? 'Le cours de cet horaire sera retiré.' : 'Les $cours cours de cet horaire seront retirés.',
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Annuler')),
            TextButton(
              onPressed: () => Navigator.pop(context, true),
              style: TextButton.styleFrom(foregroundColor: Couleurs.faux),
              child: const Text('Retirer'),
            ),
          ],
        ),
      );
      if (confirme != true || !mounted) return;
    }
    setState(() => grille.retirerHoraire(horaire));
  }

  // --- Étape 2 ---

  Future<void> _modifierCase(Horaire horaire) async {
    final grille = _grille!;
    final resultat = await showModalBottomSheet<_ChoixCase>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      backgroundColor: Couleurs.papier,
      builder: (context) => _FenetreCase(
        titre: '${libelleJour(_jour)}, ${horaire.debut.libelle} – ${horaire.fin.libelle}',
        actuel: grille.caseDe(_jour, horaire),
        matieres: _matieres,
      ),
    );
    if (resultat == null || !mounted) return;
    setState(() => grille.definirCase(_jour, horaire, resultat.contenu));
  }

  Future<void> _copierJour() async {
    final grille = _grille!;
    final autres = [
      for (final j in grille.jours)
        if (j != _jour) j,
    ];
    if (autres.isEmpty) return _message('Cochez d’autres jours de classe à l’étape « Horaires et jours ».');
    final choisis = await showDialog<Set<int>>(
      context: context,
      builder: (context) => _FenetreCopie(de: _jour, jours: autres),
    );
    if (choisis == null || choisis.isEmpty || !mounted) return;
    setState(() => grille.copierJour(_jour, choisis));
    _message('${libelleJour(_jour)} copié sur ${choisis.map(libelleJour).join(', ')}.');
  }

  Future<void> _viderJour() async {
    final grille = _grille!;
    if (grille.coursDuJourRemplis(_jour) == 0) return;
    final confirme = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Text('Vider ${libelleJour(_jour).toLowerCase()} ?'),
        content: const Text('Tous les cours de ce jour seront retirés.'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Annuler')),
          TextButton(
            onPressed: () => Navigator.pop(context, true),
            style: TextButton.styleFrom(foregroundColor: Couleurs.faux),
            child: const Text('Vider'),
          ),
        ],
      ),
    );
    if (confirme != true || !mounted) return;
    setState(() => grille.viderJour(_jour));
  }

  // --- Affichage ---

  /// En-tête : retour (avec confirmation) et titre. Il défile avec la
  /// saisie : à 200 %, un en-tête fixe ne laisserait presque plus de place.
  List<Widget> _entete() => [
    Padding(
      padding: const EdgeInsets.fromLTRB(12, 8, 12, 0),
      child: Align(
        alignment: Alignment.centerLeft,
        child: TextButton.icon(
          onPressed: _envoi ? null : _quitter,
          icon: const Icon(Icons.chevron_left_rounded, size: 24),
          label: const Text('Retour'),
          style: TextButton.styleFrom(padding: const EdgeInsets.only(left: 4, right: 12)),
        ),
      ),
    ),
    Padding(
      padding: const EdgeInsets.fromLTRB(24, 8, 24, 12),
      child: Semantics(
        header: true,
        child: Text('Emploi du temps ${dePrenom(widget.prenom)}', style: Styles.cahier(taille: 24)),
      ),
    ),
  ];

  @override
  Widget build(BuildContext context) {
    final grille = _grille;
    return PopScope(
      // Retour du téléphone : on passe par la même confirmation.
      canPop: grille == null || !grille.modifiee || _envoi,
      onPopInvokedWithResult: (aQuitte, _) {
        if (!aQuitte) _quitter();
      },
      child: Scaffold(
        // « Enregistrer » en pied de page : toujours visible, et les messages
        // (« Lundi copié sur Mardi. ») s'affichent au-dessus, sans le cacher.
        bottomNavigationBar: grille == null ? null : _barreEnregistrer(grille),
        body: SafeArea(
          child: LargeurLecture(
            child: FutureBuilder<_DonneesSaisie>(
              future: _chargement,
              builder: (context, instantane) {
                Widget avecEntete(Widget message) => Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    ..._entete(),
                    Expanded(child: message),
                  ],
                );
                if (instantane.hasError) {
                  return avecEntete(
                    MessageErreur(
                      erreur: instantane.error!,
                      onReessayer: () => setState(() {
                        _chargement = _charger();
                      }),
                    ),
                  );
                }
                if (!instantane.hasData || grille == null) return avecEntete(const Chargement());
                return _contenu(grille);
              },
            ),
          ),
        ),
      ),
    );
  }

  /// Toute la saisie dans une seule liste : en-tête, étapes, contenu.
  Widget _contenu(GrilleSaisie grille) {
    final peutCours = grille.horaires.isNotEmpty && grille.jours.isNotEmpty;
    return ListView(
      padding: const EdgeInsets.only(bottom: 12),
      children: [
        ..._entete(),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 24),
          child: ControleSegmente<int>(
            libelleGroupe: 'Étape de la saisie',
            options: const [(0, '1. Horaires et jours'), (1, '2. Cours')],
            valeur: _etape,
            onChanged: (e) {
              if (e == 1 && !peutCours) {
                _message('Ajoutez au moins un horaire et un jour de classe.');
                return;
              }
              setState(() {
                _etape = e;
                if (!grille.jours.contains(_jour)) _jour = grille.jours.first;
              });
            },
          ),
        ),
        ...(_etape == 0 ? _etapeHoraires(grille, peutCours) : _etapeCours(grille)),
      ],
    );
  }

  Widget _barreEnregistrer(GrilleSaisie grille) {
    return SafeArea(
      // heightFactor : 1 : la barre garde la hauteur du bouton (un Align
      // seul prendrait tout l'écran dans le pied de page).
      child: Align(
        alignment: Alignment.topCenter,
        heightFactor: 1,
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 720),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(24, 8, 24, 16),
            child: FilledButton(
              onPressed: _envoi || !grille.modifiee ? null : _enregistrer,
              style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
              child: Text(_envoi ? 'Enregistrement…' : 'Enregistrer'),
            ),
          ),
        ),
      ),
    );
  }

  List<Widget> _etapeHoraires(GrilleSaisie grille, bool peutCours) {
    return [
      Padding(
        padding: const EdgeInsets.fromLTRB(24, 18, 24, 0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Semantics(header: true, child: const Text('Jours de classe', style: Styles.sectionTitre)),
            const SizedBox(height: 8),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                for (final j in joursProposes)
                  FilterChip(
                    label: Text(libelleJourCourt(j), semanticsLabel: libelleJour(j)),
                    selected: grille.jours.contains(j),
                    // La coche de FilterChip signale le choix, pas la couleur seule.
                    showCheckmark: true,
                    materialTapTargetSize: MaterialTapTargetSize.padded,
                    onSelected: (_) => setState(() => grille.basculerJour(j)),
                  ),
              ],
            ),
            const SizedBox(height: 24),
            Semantics(header: true, child: const Text('Horaires des cours', style: Styles.sectionTitre)),
            const SizedBox(height: 4),
            const Text(
              'Les heures de début et de fin de chaque cours, comme sur l’emploi du temps de l’école.',
              style: Styles.secondaire,
            ),
            const SizedBox(height: 8),
            if (grille.horaires.isEmpty)
              const Padding(
                padding: EdgeInsets.symmetric(vertical: 8),
                child: Text('Aucun horaire pour l’instant.', style: TextStyle(fontSize: 15, color: Couleurs.texteDoux)),
              ),
            for (final h in grille.horaires)
              _LigneHoraire(horaire: h, onModifier: () => _modifierHoraire(h), onRetirer: () => _retirerHoraire(h)),
            const SizedBox(height: 8),
            OutlinedButton.icon(
              onPressed: _ajouterHoraire,
              icon: const Icon(Icons.add_rounded),
              label: const Text('Ajouter un horaire'),
              style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(48)),
            ),
            const SizedBox(height: 12),
            TextButton(
              onPressed: peutCours
                  ? () => setState(() {
                      _etape = 1;
                      if (!grille.jours.contains(_jour)) _jour = grille.jours.first;
                    })
                  : null,
              child: const Text('Suivant : les cours'),
            ),
          ],
        ),
      ),
    ];
  }

  List<Widget> _etapeCours(GrilleSaisie grille) {
    final matieres = _matieresParId;
    return [
      const SizedBox(height: 14),
      // Onglets des jours cochés.
      SingleChildScrollView(
        scrollDirection: Axis.horizontal,
        padding: const EdgeInsets.symmetric(horizontal: 24),
        child: Row(
          children: [
            for (final j in grille.jours)
              Padding(
                padding: const EdgeInsets.only(right: 8),
                child: ChoiceChip(
                  label: Text(libelleJourCourt(j), semanticsLabel: libelleJour(j)),
                  selected: j == _jour,
                  showCheckmark: true,
                  materialTapTargetSize: MaterialTapTargetSize.padded,
                  onSelected: (_) => setState(() => _jour = j),
                ),
              ),
          ],
        ),
      ),
      Padding(
        padding: const EdgeInsets.fromLTRB(24, 16, 24, 4),
        child: Semantics(header: true, child: Text(libelleJour(_jour), style: Styles.sectionTitre)),
      ),
      const Padding(
        padding: EdgeInsets.fromLTRB(24, 0, 24, 8),
        child: Text('Touchez un horaire pour choisir le cours.', style: Styles.secondaire),
      ),
      for (final h in grille.horaires)
        Padding(
          padding: const EdgeInsets.fromLTRB(24, 0, 24, 8),
          child: _CaseSaisie(
            horaire: h,
            contenu: grille.caseDe(_jour, h),
            matieres: matieres,
            jour: _jour,
            onTap: () => _modifierCase(h),
          ),
        ),
      Padding(
        padding: const EdgeInsets.symmetric(horizontal: 16),
        child: Wrap(
          children: [
            TextButton.icon(
              onPressed: _copierJour,
              icon: const Icon(Icons.copy_rounded),
              label: const Text('Copier ce jour sur…'),
            ),
            TextButton.icon(
              onPressed: grille.coursDuJourRemplis(_jour) == 0 ? null : _viderJour,
              icon: const Icon(Icons.clear_all_rounded),
              label: const Text('Vider ce jour'),
            ),
          ],
        ),
      ),
    ];
  }
}

/// Une ligne d'horaire : « 8h00 – 8h55 », modifier, retirer.
class _LigneHoraire extends StatelessWidget {
  const _LigneHoraire({required this.horaire, required this.onModifier, required this.onRetirer});

  final Horaire horaire;
  final VoidCallback onModifier;
  final VoidCallback onRetirer;

  @override
  Widget build(BuildContext context) {
    final texte = '${horaire.debut.libelle} – ${horaire.fin.libelle}';
    final lecteur = 'de ${horaire.debut.libelleLecteur} à ${horaire.fin.libelleLecteur}';
    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      padding: const EdgeInsets.only(left: 14),
      decoration: BoxDecoration(
        color: Couleurs.papier,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: Couleurs.bordureCarte, width: 1.5),
      ),
      child: Row(
        children: [
          Expanded(
            child: Text(
              texte,
              semanticsLabel: lecteur,
              style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600),
            ),
          ),
          IconButton(
            onPressed: onModifier,
            tooltip: 'Modifier l’horaire $lecteur',
            icon: const Icon(Icons.edit_outlined, color: Couleurs.encre),
          ),
          IconButton(
            onPressed: onRetirer,
            tooltip: 'Retirer l’horaire $lecteur',
            icon: const Icon(Icons.delete_outline_rounded, color: Couleurs.faux),
          ),
        ],
      ),
    );
  }
}

/// Une case de la grille du jour : l'horaire, puis le cours ou « Pas cours ».
class _CaseSaisie extends StatelessWidget {
  const _CaseSaisie({
    required this.horaire,
    required this.contenu,
    required this.matieres,
    required this.jour,
    required this.onTap,
  });

  final Horaire horaire;
  final ContenuCase? contenu;
  final Map<int, MatiereDeClasse> matieres;
  final int jour;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final c = contenu;
    final matiere = c?.matiereId == null ? null : matieres[c!.matiereId];
    final nom = c == null ? 'Pas cours' : (matiere?.nom ?? c.libelle ?? 'Cours');
    final plage = '${horaire.debut.libelle} – ${horaire.fin.libelle}';
    final lecteur = [
      libelleJour(jour),
      'de ${horaire.debut.libelleLecteur} à ${horaire.fin.libelleLecteur}',
      nom,
      if (c?.note != null) c!.note!,
      'modifier',
    ].join(', ');
    return Semantics(
      button: true,
      label: lecteur,
      excludeSemantics: true,
      child: Material(
        color: c == null ? Couleurs.segment : Couleurs.papier,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: BorderSide(color: c == null ? Couleurs.bordureCarte : Couleurs.bordureForte, width: 1.5),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 60),
            child: Padding(
              padding: const EdgeInsets.fromLTRB(12, 8, 8, 8),
              child: Row(
                children: [
                  SizedBox(
                    width: 4,
                    height: 36,
                    child: ColoredBox(color: c == null ? Colors.transparent : couleurMatiere(matiere?.slug)),
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(plage, style: Styles.secondaire.copyWith(fontSize: 14)),
                        Text(
                          nom,
                          style: TextStyle(
                            fontSize: 16,
                            fontWeight: c == null ? FontWeight.w400 : FontWeight.w600,
                            fontStyle: c == null ? FontStyle.italic : null,
                            color: c == null ? Couleurs.texteDoux : Couleurs.texte,
                          ),
                        ),
                        if (c?.note != null) Text(c!.note!, style: Styles.secondaire),
                      ],
                    ),
                  ),
                  const Icon(Icons.edit_outlined, color: Couleurs.texteSecondaire, size: 20),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

// ---------------------------------------------------------------------------
// Fenêtres
// ---------------------------------------------------------------------------

/// Heures proposées pour un horaire : de 6 h à 21 h (les écoles ouvrent tôt
/// et finissent avant la nuit), minutes de 5 en 5.
const _heuresProposees = [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21];
const _minutesProposees = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55];

/// Demande un horaire (début et fin) dans une petite fenêtre à listes
/// déroulantes : plus simple au doigt qu'un cadran, et suffisant (les
/// emplois du temps des écoles vont de 5 en 5 minutes).
Future<Horaire?> _demanderHoraire(BuildContext context, Horaire initial, {required String titre}) =>
    showDialog<Horaire>(
      context: context,
      builder: (context) => _FenetreHoraire(titre: titre, initial: initial),
    );

class _FenetreHoraire extends StatefulWidget {
  const _FenetreHoraire({required this.titre, required this.initial});

  final String titre;
  final Horaire initial;

  @override
  State<_FenetreHoraire> createState() => _FenetreHoraireState();
}

class _FenetreHoraireState extends State<_FenetreHoraire> {
  late Heure _debut = _arrondir(widget.initial.debut);
  late Heure _fin = _arrondir(widget.initial.fin);

  /// Ramène une heure sur les valeurs proposées (5 minutes, 6 h à 21 h).
  static Heure _arrondir(Heure h) {
    final heures = h.heures.clamp(_heuresProposees.first, _heuresProposees.last);
    return Heure(heures, (h.minutes ~/ 5) * 5);
  }

  @override
  Widget build(BuildContext context) {
    final valide = _debut < _fin;
    return AlertDialog(
      title: Text(widget.titre),
      content: SingleChildScrollView(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _ChoixHeure(libelle: 'Début', valeur: _debut, onChanged: (h) => setState(() => _debut = h)),
            const SizedBox(height: 12),
            _ChoixHeure(libelle: 'Fin', valeur: _fin, onChanged: (h) => setState(() => _fin = h)),
            if (!valide) ...[
              const SizedBox(height: 10),
              const Text(
                'L’heure de fin doit être après l’heure de début.',
                style: TextStyle(fontSize: 14, color: Couleurs.faux, fontWeight: FontWeight.w600),
              ),
            ],
          ],
        ),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.pop(context), child: const Text('Annuler')),
        FilledButton(
          onPressed: valide ? () => Navigator.pop(context, (debut: _debut, fin: _fin)) : null,
          child: const Text('Valider'),
        ),
      ],
    );
  }
}

/// « Début : [8] h [00] » : deux listes déroulantes.
class _ChoixHeure extends StatelessWidget {
  const _ChoixHeure({required this.libelle, required this.valeur, required this.onChanged});

  final String libelle;
  final Heure valeur;
  final ValueChanged<Heure> onChanged;

  @override
  Widget build(BuildContext context) {
    // Étiquette au-dessus des listes : à 200 %, « Début » à côté d'elles
    // serait coupé lettre par lettre.
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        ExcludeSemantics(
          child: Text(libelle, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600)),
        ),
        Wrap(
          crossAxisAlignment: WrapCrossAlignment.center,
          spacing: 12,
          runSpacing: 4,
          children: [
            // Nom lu par le lecteur d'écran : « Heure de début, 8 h ». Pas de
            // `hint` : son texte élargirait le bouton (il prend la largeur du
            // plus long de ses textes).
            Semantics(
              label: 'Heure de ${libelle.toLowerCase()}',
              child: DropdownButton<int>(
                value: valeur.heures,
                items: [for (final h in _heuresProposees) DropdownMenuItem(value: h, child: Text('$h h'))],
                onChanged: (h) => onChanged(Heure(h!, valeur.minutes)),
              ),
            ),
            Semantics(
              label: 'Minutes de ${libelle.toLowerCase()}',
              child: DropdownButton<int>(
                value: valeur.minutes,
                items: [
                  for (final m in _minutesProposees)
                    DropdownMenuItem(value: m, child: Text(m.toString().padLeft(2, '0'))),
                ],
                onChanged: (m) => onChanged(Heure(valeur.heures, m!)),
              ),
            ),
          ],
        ),
      ],
    );
  }
}

/// Résultat de la fenêtre d'une case : son nouveau contenu, `null` pour
/// « Pas cours ». (Fermer la fenêtre sans valider rend `null` à la place de
/// cet objet : rien ne change.)
class _ChoixCase {
  const _ChoixCase(this.contenu);

  final ContenuCase? contenu;
}

/// Valeurs du choix d'une case : une matière (son identifiant), « Autre »
/// ou « Pas cours ».
const _choixAutre = -1;
const _choixPasCours = -2;

class _FenetreCase extends StatefulWidget {
  const _FenetreCase({required this.titre, required this.actuel, required this.matieres});

  final String titre;
  final ContenuCase? actuel;
  final List<MatiereDeClasse> matieres;

  @override
  State<_FenetreCase> createState() => _FenetreCaseState();
}

class _FenetreCaseState extends State<_FenetreCase> {
  late int _choix;
  late final TextEditingController _autre;
  late final TextEditingController _note;

  @override
  void initState() {
    super.initState();
    final a = widget.actuel;
    final matiereConnue = a?.matiereId != null && widget.matieres.any((m) => m.matiereId == a!.matiereId);
    _choix = a == null
        ? (widget.matieres.isEmpty ? _choixAutre : widget.matieres.first.matiereId)
        : matiereConnue
        ? a.matiereId!
        : _choixAutre;
    _autre = TextEditingController(text: matiereConnue ? '' : (a?.libelle ?? ''));
    _note = TextEditingController(text: a?.note ?? '');
  }

  @override
  void dispose() {
    _autre.dispose();
    _note.dispose();
    super.dispose();
  }

  bool get _autreVide => texteNettoye(_autre.text, longueurMaxLibelle) == null;

  void _valider() {
    if (_choix == _choixPasCours) {
      Navigator.pop(context, const _ChoixCase(null));
      return;
    }
    final note = texteNettoye(_note.text, longueurMaxNote);
    final contenu = _choix == _choixAutre
        ? ContenuCase(libelle: texteNettoye(_autre.text, longueurMaxLibelle), note: note)
        : ContenuCase(matiereId: _choix, note: note);
    Navigator.pop(context, _ChoixCase(contenu));
  }

  @override
  Widget build(BuildContext context) {
    final valide = _choix != _choixAutre || !_autreVide;
    return SafeArea(
      child: Padding(
        // Le clavier ne doit pas cacher les champs.
        padding: EdgeInsets.only(bottom: MediaQuery.viewInsetsOf(context).bottom),
        child: ConstrainedBox(
          constraints: BoxConstraints(maxHeight: MediaQuery.sizeOf(context).height * 0.85),
          child: SingleChildScrollView(
            padding: const EdgeInsets.fromLTRB(20, 0, 20, 20),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              mainAxisSize: MainAxisSize.min,
              children: [
                Semantics(
                  header: true,
                  child: Text(widget.titre, style: const TextStyle(fontSize: 20, fontWeight: FontWeight.w700)),
                ),
                const SizedBox(height: 8),
                RadioGroup<int>(
                  groupValue: _choix,
                  onChanged: (v) => setState(() => _choix = v!),
                  child: Column(
                    children: [
                      for (final m in widget.matieres)
                        RadioListTile<int>(
                          value: m.matiereId,
                          title: Text(m.nom),
                          secondary: DosCahier(couleur: couleurMatiere(m.slug)),
                          contentPadding: EdgeInsets.zero,
                        ),
                      const RadioListTile<int>(
                        value: _choixAutre,
                        title: Text('Autre (EPS, arabe…)'),
                        contentPadding: EdgeInsets.zero,
                      ),
                      if (_choix == _choixAutre)
                        Padding(
                          padding: const EdgeInsets.only(left: 16, bottom: 8),
                          child: TextField(
                            controller: _autre,
                            autofocus: widget.actuel == null || widget.matieres.isEmpty,
                            maxLength: longueurMaxLibelle,
                            textCapitalization: TextCapitalization.sentences,
                            decoration: const InputDecoration(labelText: 'Nom du cours'),
                            onChanged: (_) => setState(() {}),
                          ),
                        ),
                      const RadioListTile<int>(
                        value: _choixPasCours,
                        title: Text('Pas cours'),
                        contentPadding: EdgeInsets.zero,
                      ),
                    ],
                  ),
                ),
                if (_choix != _choixPasCours) ...[
                  const SizedBox(height: 8),
                  TextField(
                    controller: _note,
                    maxLength: longueurMaxNote,
                    decoration: const InputDecoration(
                      labelText: 'Salle ou remarque (facultatif)',
                      hintText: 'Salle 07, tous les 15 jours…',
                    ),
                  ),
                ],
                const SizedBox(height: 8),
                FilledButton(
                  onPressed: valide ? _valider : null,
                  style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(48)),
                  child: const Text('Valider'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// « Copier lundi sur… » : les autres jours de classe, à cocher.
class _FenetreCopie extends StatefulWidget {
  const _FenetreCopie({required this.de, required this.jours});

  final int de;
  final List<int> jours;

  @override
  State<_FenetreCopie> createState() => _FenetreCopieState();
}

class _FenetreCopieState extends State<_FenetreCopie> {
  final _choisis = <int>{};

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      title: Text('Copier ${libelleJour(widget.de).toLowerCase()} sur…'),
      content: SingleChildScrollView(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Text('Les cours des jours cochés seront remplacés.', style: Styles.secondaire),
            for (final j in widget.jours)
              CheckboxListTile(
                value: _choisis.contains(j),
                title: Text(libelleJour(j)),
                contentPadding: EdgeInsets.zero,
                onChanged: (v) => setState(() => v! ? _choisis.add(j) : _choisis.remove(j)),
              ),
          ],
        ),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.pop(context), child: const Text('Annuler')),
        FilledButton(
          onPressed: _choisis.isEmpty ? null : () => Navigator.pop(context, Set.of(_choisis)),
          child: const Text('Copier'),
        ),
      ],
    );
  }
}
