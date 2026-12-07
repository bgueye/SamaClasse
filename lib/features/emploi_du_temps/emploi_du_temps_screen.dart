// « Emploi du temps d'Awa » (D44) : consultation, à l'adresse
// `/emploi-du-temps/:enfantId?prenom=Awa&classe=2`.
//
// Ouvert par le parent (espace parents) et sur le téléphone de l'enfant
// (carte « Aujourd'hui » de l'accueil). Lecture seule : la saisie est un
// autre écran, réservé au parent.
//
// Téléphone : un onglet par jour de classe, ouvert sur aujourd'hui (ou le
// prochain jour de classe), puis une carte par cours. Web large : la grille
// complète, jours en colonnes, comme sur le papier de l'école.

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
import 'outils_emploi.dart';

/// Au-delà de cette largeur, la grille complète remplace les onglets.
const largeurGrilleEmploi = 840.0;

class EmploiDuTempsScreen extends StatefulWidget {
  const EmploiDuTempsScreen({super.key, required this.enfantId, required this.prenom, required this.classeId});

  final int enfantId;
  final String prenom;

  /// Classe de l'enfant : noms des matières et lien vers leurs leçons.
  final int? classeId;

  @override
  State<EmploiDuTempsScreen> createState() => _EmploiDuTempsScreenState();
}

/// Ce que l'écran affiche, chargé d'un coup.
typedef _DonneesEmploi = ({EmploiLu emploi, Map<int, MatiereDeClasse> matieres});

class _EmploiDuTempsScreenState extends State<EmploiDuTempsScreen> {
  late AppScope _scope;
  Future<_DonneesEmploi>? _chargement;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _scope = AppScope.of(context);
    _chargement ??= _charger();
  }

  Future<_DonneesEmploi> _charger() async {
    final emploi = await _scope.emploisDuTemps.charger(widget.enfantId);
    // Les noms des matières viennent du contenu (copie hors connexion). Une
    // classe inconnue n'empêche pas d'afficher l'emploi du temps.
    var matieres = const <MatiereDeClasse>[];
    if (widget.classeId != null) {
      try {
        matieres = await _scope.repository.matieres(widget.classeId!);
      } catch (_) {}
    }
    return (emploi: emploi, matieres: {for (final m in matieres) m.matiereId: m});
  }

  /// Parent : ouvre la saisie, puis relit l'emploi du temps au retour.
  Future<void> _modifier() async {
    await context.push(
      adresseSaisieEmploi(enfantId: widget.enfantId, prenom: widget.prenom, classeId: widget.classeId ?? 0),
    );
    if (!mounted) return;
    setState(() {
      _chargement = _charger();
    });
  }

  Future<void> _actualiser() async {
    final chargement = _charger();
    setState(() {
      _chargement = chargement;
    });
    await chargement;
  }

  /// En-tête de l'écran : retour, titre, « Modifier » (parent). Il défile
  /// avec les cours : à 200 %, un en-tête fixe ne laisserait presque plus de
  /// place à la liste.
  List<Widget> _entete() => [
    const Padding(
      padding: EdgeInsets.fromLTRB(12, 8, 12, 0),
      child: LienRetour(libelle: 'Retour'),
    ),
    Padding(
      padding: const EdgeInsets.fromLTRB(24, 8, 24, 12),
      child: Semantics(
        header: true,
        child: Text('Emploi du temps ${dePrenom(widget.prenom)}', style: Styles.cahier(taille: 24)),
      ),
    ),
    // « Modifier » : parent connecté seulement (D44). Sous le titre
    // plutôt qu'à côté : à 200 %, le titre garde toute la largeur.
    ListenableBuilder(
      listenable: _scope.compte,
      builder: (context, _) => _scope.compte.estConnecte
          ? Padding(
              padding: const EdgeInsets.fromLTRB(12, 0, 24, 8),
              child: Align(
                alignment: Alignment.centerLeft,
                child: TextButton.icon(
                  onPressed: _modifier,
                  icon: const Icon(Icons.edit_outlined),
                  label: const Text('Modifier l’emploi du temps'),
                ),
              ),
            )
          : const SizedBox.shrink(),
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: LayoutBuilder(
          builder: (context, contraintes) {
            final large = contraintes.maxWidth >= largeurGrilleEmploi;
            return LargeurLecture(
              maxLargeur: large ? 1100 : 720,
              child: FutureBuilder<_DonneesEmploi>(
                future: _chargement,
                builder: (context, instantane) {
                  // Chargement, erreur, vide : l'en-tête au-dessus du message.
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
                  if (!instantane.hasData) return avecEntete(const Chargement());
                  final donnees = instantane.data!;
                  if (donnees.emploi.estVide) {
                    return avecEntete(_Vide(prenom: widget.prenom, onAjouter: _modifier));
                  }
                  return RefreshIndicator(
                    onRefresh: _actualiser,
                    child: large
                        ? _GrilleSemaine(entete: _entete(), donnees: donnees, onOuvrir: _ouvrirMatiere)
                        : _ParJour(entete: _entete(), donnees: donnees, onOuvrir: _ouvrirMatiere),
                  );
                },
              ),
            );
          },
        ),
      ),
    );
  }

  /// Un cours d'une matière de la classe ouvre ses leçons ; un cours « Autre »
  /// (EPS) ou une matière absente de la classe n'est pas cliquable.
  VoidCallback? _ouvrirMatiere(Creneau creneau, Map<int, MatiereDeClasse> matieres) {
    final classeId = widget.classeId;
    if (classeId == null || creneau.matiereId == null || !matieres.containsKey(creneau.matiereId)) return null;
    return () => context.push('/classe/$classeId/matiere/${creneau.matiereId}');
  }
}

typedef _Ouvrir = VoidCallback? Function(Creneau creneau, Map<int, MatiereDeClasse> matieres);

/// Pas encore d'emploi du temps. Le parent le saisit depuis l'espace
/// parents (vouvoiement) ; l'enfant le demande (tutoiement).
class _Vide extends StatelessWidget {
  const _Vide({required this.prenom, required this.onAjouter});

  final String prenom;
  final VoidCallback onAjouter;

  @override
  Widget build(BuildContext context) {
    final parent = AppScope.of(context).compte.estConnecte;
    return MessageVide(
      titre: 'Pas encore d’emploi du temps',
      texte: parent
          ? 'L’emploi du temps ${dePrenom(prenom)} n’a pas encore été ajouté.'
          : 'Demande à ton parent de l’ajouter depuis son espace parents.',
      action: parent
          ? FilledButton.icon(
              onPressed: onAjouter,
              icon: const Icon(Icons.add_rounded),
              label: const Text('Ajouter l’emploi du temps'),
            )
          : null,
    );
  }
}

/// Mention discrète quand l'emploi du temps vient de la copie du téléphone.
class _MentionHorsLigne extends StatelessWidget {
  const _MentionHorsLigne();

  @override
  Widget build(BuildContext context) {
    return const Padding(
      padding: EdgeInsets.fromLTRB(24, 0, 24, 10),
      child: Text('Version gardée sur ce téléphone (pas de connexion).', style: Styles.secondaire),
    );
  }
}

// ---------------------------------------------------------------------------
// Téléphone : un jour à la fois
// ---------------------------------------------------------------------------

class _ParJour extends StatefulWidget {
  const _ParJour({required this.entete, required this.donnees, required this.onOuvrir});

  /// En-tête de l'écran, en tête de la liste (il défile avec elle).
  final List<Widget> entete;
  final _DonneesEmploi donnees;
  final _Ouvrir onOuvrir;

  @override
  State<_ParJour> createState() => _ParJourState();
}

class _ParJourState extends State<_ParJour> {
  /// Jour affiché : au départ, aujourd'hui s'il reste un cours, sinon le
  /// prochain jour de classe (le samedi soir, on prépare lundi).
  late int _jour =
      prochainJourDeClasse(widget.donnees.emploi.creneaux, horlogeEmploi()) ??
      joursDeClasse(widget.donnees.emploi.creneaux).first;

  @override
  Widget build(BuildContext context) {
    final creneaux = widget.donnees.emploi.creneaux;
    final jours = joursDeClasse(creneaux);
    // Actualisation : le jour choisi a pu disparaître.
    if (!jours.contains(_jour)) _jour = jours.first;
    final maintenant = horlogeEmploi();
    return ListView(
      physics: const AlwaysScrollableScrollPhysics(),
      padding: const EdgeInsets.only(bottom: 32),
      children: [
        ...widget.entete,
        if (widget.donnees.emploi.horsLigne) const _MentionHorsLigne(),
        // Onglets des jours : défilent si besoin (samedi, texte à 200 %).
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.symmetric(horizontal: 24),
          child: Row(
            children: [
              for (final j in jours)
                Padding(
                  padding: const EdgeInsets.only(right: 8),
                  child: _OngletJour(
                    libelle: libelleJourCourt(j),
                    libelleLecteur: j == maintenant.weekday ? '${libelleJour(j)}, aujourd’hui' : libelleJour(j),
                    aujourdhui: j == maintenant.weekday,
                    choisi: j == _jour,
                    onTap: () => setState(() => _jour = j),
                  ),
                ),
            ],
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(24, 18, 24, 8),
          child: Semantics(
            header: true,
            child: Text(libelleJourRelatif(_jour, maintenant), style: Styles.sectionTitre),
          ),
        ),
        for (final c in coursDuJour(creneaux, _jour))
          Padding(
            padding: const EdgeInsets.fromLTRB(24, 0, 24, 10),
            child: _CarteCours(
              creneau: c,
              matieres: widget.donnees.matieres,
              enCours: c.jour == maintenant.weekday && c.debut <= Heure.de(maintenant) && Heure.de(maintenant) < c.fin,
              onTap: widget.onOuvrir(c, widget.donnees.matieres),
            ),
          ),
      ],
    );
  }
}

/// Un jour dans les onglets. Le jour choisi a une coche et un trait plus
/// épais, pas seulement une couleur (DESIGN.md).
class _OngletJour extends StatelessWidget {
  const _OngletJour({
    required this.libelle,
    required this.libelleLecteur,
    required this.aujourdhui,
    required this.choisi,
    required this.onTap,
  });

  final String libelle;
  final String libelleLecteur;
  final bool aujourdhui;
  final bool choisi;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      selected: choisi,
      inMutuallyExclusiveGroup: true,
      label: libelleLecteur,
      excludeSemantics: true,
      child: Material(
        color: choisi ? Couleurs.selection : Couleurs.papier,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: BorderSide(color: choisi ? Couleurs.encre : Couleurs.bordureForte, width: choisi ? 2 : 1.5),
        ),
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 48, minWidth: 56),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  if (choisi) ...[
                    const Icon(Icons.check_rounded, size: 18, color: Couleurs.encre),
                    const SizedBox(width: 4),
                  ],
                  Text(
                    libelle,
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: choisi || aujourdhui ? FontWeight.w700 : FontWeight.w500,
                      color: choisi ? Couleurs.encre : Couleurs.texte,
                      // Aujourd'hui : souligné, en plus de la graisse.
                      decoration: aujourdhui ? TextDecoration.underline : null,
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

/// Un cours : heures, matière (couleur de la matière), note. Cliquable s'il
/// mène aux leçons de la matière.
class _CarteCours extends StatelessWidget {
  const _CarteCours({required this.creneau, required this.matieres, required this.enCours, required this.onTap});

  final Creneau creneau;
  final Map<int, MatiereDeClasse> matieres;
  final bool enCours;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    final matiere = creneau.matiereId == null ? null : matieres[creneau.matiereId];
    final nom = nomCours(creneau, matieres);
    final lecteur = [
      libelleLecteurCours(creneau, nom, avecJour: false),
      if (enCours) 'en ce moment',
      if (onTap != null) 'ouvrir les leçons',
    ].join(', ');
    return Semantics(
      button: onTap != null,
      label: lecteur,
      excludeSemantics: true,
      child: Material(
        color: Couleurs.papier,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
          side: BorderSide(color: enCours ? Couleurs.encre : Couleurs.bordureCarte, width: enCours ? 2 : 1.5),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 64),
            child: Padding(
              padding: const EdgeInsets.fromLTRB(12, 10, 8, 10),
              child: Row(
                children: [
                  DosCahier(couleur: couleurMatiere(matiere?.slug)),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(plageHoraire(creneau), style: Styles.secondaire.copyWith(fontSize: 14)),
                        const SizedBox(height: 2),
                        Text(
                          nom,
                          style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w600, color: Couleurs.texte),
                        ),
                        if (creneau.note != null && creneau.note!.isNotEmpty) ...[
                          const SizedBox(height: 2),
                          Text(creneau.note!, style: Styles.secondaire),
                        ],
                        // « En ce moment » écrit, pas seulement la bordure.
                        if (enCours) ...[
                          const SizedBox(height: 4),
                          const Text(
                            'En ce moment',
                            style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: Couleurs.encre),
                          ),
                        ],
                      ],
                    ),
                  ),
                  if (onTap != null) const Icon(Icons.chevron_right_rounded, color: Couleurs.texteSecondaire),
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
// Web large : la semaine en grille
// ---------------------------------------------------------------------------

class _GrilleSemaine extends StatelessWidget {
  const _GrilleSemaine({required this.entete, required this.donnees, required this.onOuvrir});

  final List<Widget> entete;
  final _DonneesEmploi donnees;
  final _Ouvrir onOuvrir;

  @override
  Widget build(BuildContext context) {
    final creneaux = donnees.emploi.creneaux;
    final jours = joursDeClasse(creneaux);
    final horaires = horairesDe(creneaux);
    final aujourdhui = horlogeEmploi().weekday;
    Creneau? caseDe(int jour, Horaire h) {
      for (final c in creneaux) {
        if (c.jour == jour && c.debut == h.debut && c.fin == h.fin) return c;
      }
      return null;
    }

    return ListView(
      physics: const AlwaysScrollableScrollPhysics(),
      padding: const EdgeInsets.only(bottom: 32),
      children: [
        ...entete,
        if (donnees.emploi.horsLigne) const _MentionHorsLigne(),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 24),
          child: Table(
            border: TableBorder.all(color: Couleurs.bordureCarte, width: 1),
            columnWidths: const {0: IntrinsicColumnWidth()},
            defaultVerticalAlignment: TableCellVerticalAlignment.middle,
            children: [
              TableRow(
                decoration: const BoxDecoration(color: Couleurs.segment),
                children: [
                  const _CaseEntete(texte: 'Horaires'),
                  for (final j in jours) _CaseEntete(texte: libelleJour(j), souligne: j == aujourdhui),
                ],
              ),
              for (final h in horaires)
                TableRow(
                  children: [
                    _CaseEntete(texte: '${h.debut.libelle} – ${h.fin.libelle}'),
                    for (final j in jours)
                      _CaseGrille(creneau: caseDe(j, h), matieres: donnees.matieres, onOuvrir: onOuvrir),
                  ],
                ),
            ],
          ),
        ),
      ],
    );
  }
}

class _CaseEntete extends StatelessWidget {
  const _CaseEntete({required this.texte, this.souligne = false});

  final String texte;
  final bool souligne;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      child: Text(
        texte,
        textAlign: TextAlign.center,
        style: TextStyle(
          fontSize: 14,
          fontWeight: FontWeight.w700,
          color: Couleurs.texte,
          decoration: souligne ? TextDecoration.underline : null,
        ),
      ),
    );
  }
}

class _CaseGrille extends StatelessWidget {
  const _CaseGrille({required this.creneau, required this.matieres, required this.onOuvrir});

  final Creneau? creneau;
  final Map<int, MatiereDeClasse> matieres;
  final _Ouvrir onOuvrir;

  @override
  Widget build(BuildContext context) {
    final c = creneau;
    if (c == null) return const SizedBox(height: 56);
    final matiere = c.matiereId == null ? null : matieres[c.matiereId];
    final nom = nomCours(c, matieres);
    final onTap = onOuvrir(c, matieres);
    return Semantics(
      button: onTap != null,
      label: libelleLecteurCours(c, nom),
      excludeSemantics: true,
      child: InkWell(
        onTap: onTap,
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 56),
          child: Padding(
            padding: const EdgeInsets.all(8),
            child: Row(
              children: [
                SizedBox(width: 4, height: 36, child: ColoredBox(color: couleurMatiere(matiere?.slug))),
                const SizedBox(width: 8),
                Expanded(
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(nom, style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600)),
                      if (c.note != null && c.note!.isNotEmpty) Text(c.note!, style: Styles.secondaire),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
