import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/recharge.dart';
import '../../core/services/preferences.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../emploi_du_temps/carte_aujourdhui.dart';
import '../emploi_du_temps/outils_emploi.dart';
import '../installation/installation_screen.dart';
import 'cahiers.dart';
import 'carte_reprise.dart';
import 'choix_classe.dart';
import 'outils_accueil.dart';
import 'premier_choix.dart';

/// Accueil élève (D47) : recherche, reprise de la dernière leçon, prochain
/// cours et matières en pile de cahiers. Tant qu'aucune classe n'a été
/// choisie, la question « Tu es en quelle classe ? » prend toute la place.
class AccueilScreen extends StatefulWidget {
  const AccueilScreen({super.key});

  @override
  State<AccueilScreen> createState() => _AccueilScreenState();
}

class _AccueilScreenState extends State<AccueilScreen> with RechargeSiNouveauContenu {
  late AppScope _scope;
  Future<List<Classe>>? _classes;
  Future<List<MatiereDeClasse>>? _matieres;
  int? _classeId;
  DerniereLecon? _derniere;

  /// Leçons lues sur ce téléphone, par matière de la classe affichée (D47).
  Map<int, int> _lues = const {};

  /// Profil enfant choisi sur ce téléphone (« Bonjour Awa ! »), phase 2.
  EnfantActif? _enfant;

  /// Emploi du temps de cet enfant (D44), pour la carte « Aujourd'hui » ;
  /// `null` ou vide : pas de carte.
  List<Creneau>? _emploi;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _scope = AppScope.of(context);
    if (_classes == null) {
      _classes = _chargerClasses();
      _chargerDerniereLecon();
      _chargerEnfant();
    }
  }

  Future<List<Classe>> _chargerClasses() async {
    final classes = await _scope.repository.classes();
    if (classes.isEmpty) return classes;
    final memorisee = await _scope.preferences.classeChoisie();
    // La classe retenue, sinon celle déjà affichée (stockage en panne), sinon
    // la seule qui existe. Sinon `null` : l'écran pose la question.
    final id = [memorisee, _classeId, if (classes.length == 1) classes.single.id]
        .where((id) => classes.any((c) => c.id == id))
        .firstOrNull;
    if (mounted) {
      setState(() {
        _classeId = id;
        _matieres = id == null ? null : _chargerMatieres(id);
      });
      _chargerLues().ignore();
    }
    return classes;
  }

  /// Lance le chargement des matières d'une classe.
  ///
  /// `ignore()` marque une éventuelle erreur comme prise en charge dès la
  /// création du `Future` : le `FutureBuilder` des matières n'existe qu'au
  /// rendu suivant, et une erreur très rapide (mode avion) serait sinon
  /// signalée comme « non gérée » dans les journaux. Le `FutureBuilder` reçoit
  /// quand même l'erreur et affiche « Réessayer ».
  Future<List<MatiereDeClasse>> _chargerMatieres(int classeId) =>
      _scope.repository.matieres(classeId)..ignore();

  /// Compte les leçons lues de chaque matière. Sans lecture, aucune requête ;
  /// une erreur laisse simplement les cahiers sans compteur.
  Future<void> _chargerLues() async {
    final classeId = _classeId;
    final matieresDemandees = _matieres;
    if (classeId == null || matieresDemandees == null) return;
    final lues = await _scope.preferences.leconsLues();
    final comptes = <int, int>{};
    if (lues.isNotEmpty) {
      try {
        for (final m in await matieresDemandees) {
          if (m.nbLecons == 0) continue;
          final chapitres = await _scope.repository.chapitres(classeId: classeId, matiereId: m.matiereId);
          comptes[m.matiereId] = compterLues(chapitres, lues);
        }
      } catch (_) {
        return;
      }
    }
    // La classe a pu changer pendant le calcul.
    if (mounted && classeId == _classeId) setState(() => _lues = comptes);
  }

  Future<void> _chargerDerniereLecon() async {
    final derniere = await _scope.preferences.derniereLecon();
    if (mounted) setState(() => _derniere = derniere);
  }

  Future<void> _chargerEnfant() async {
    final enfant = await _scope.preferences.enfantActif();
    if (mounted) setState(() => _enfant = enfant);
    await _chargerEmploi();
  }

  /// Carte « Aujourd'hui » (D44) : d'abord la copie du téléphone, affichée
  /// sans attendre, puis la version du serveur si une session le permet
  /// (parent connecté ou téléphone lié). Une erreur réseau garde la copie.
  Future<void> _chargerEmploi() async {
    final enfant = _enfant;
    if (enfant == null) {
      if (mounted && _emploi != null) setState(() => _emploi = null);
      return;
    }
    final service = _scope.emploisDuTemps;
    final copie = await service.copieLocale(enfant.id);
    if (!mounted || _enfant?.id != enfant.id) return;
    setState(() => _emploi = copie);
    final compte = _scope.compte;
    if (!compte.estConnecte && !compte.estAnonyme) return;
    try {
      final lu = await service.charger(enfant.id);
      if (mounted && _enfant?.id == enfant.id) setState(() => _emploi = lu.creneaux);
    } catch (_) {
      // Sans réseau : la copie reste affichée.
    }
  }

  void _ouvrirEmploi() {
    final enfant = _enfant;
    if (enfant == null) return;
    context.push(adresseEmploiDuTemps(enfantId: enfant.id, prenom: enfant.prenom, classeId: _classeId ?? 0));
  }

  /// Retour de l'espace parents : le profil de ce téléphone, et donc la
  /// classe à afficher, ont pu changer.
  Future<void> _ouvrirCompte() async {
    await context.push('/compte');
    if (!mounted) return;
    await _chargerEnfant();
    final memorisee = await _scope.preferences.classeChoisie();
    if (mounted && memorisee != null && memorisee != _classeId) {
      final classes = await _classes;
      if (mounted && (classes?.any((c) => c.id == memorisee) ?? false)) _choisirClasse(memorisee);
    }
    // Un autre enfant a ses propres leçons lues.
    await _chargerLues();
  }

  /// « Mes classes » si le profil enseignant existe déjà (D49), sinon ses
  /// réglages. L'aiguillage de l'accueil fait le reste.
  void _ouvrirEnseignant() {
    final profil = _scope.preferences.enseignant.value;
    if (profil == null) {
      context.push('/enseignant/reglages');
    } else {
      _scope.preferences.enregistrerEnseignant(profil.copyWith(actif: true)).ignore();
    }
  }

  void _choisirClasse(int id) {
    if (id == _classeId) return;
    setState(() {
      _classeId = id;
      _matieres = _chargerMatieres(id);
      _lues = const {};
    });
    _scope.preferences.choisirClasse(id);
    _chargerLues().ignore();
  }

  /// Contenu nouveau arrivé en arrière-plan (RechargeSiNouveauContenu).
  @override
  void recharger() => setState(() { _classes = _chargerClasses(); });

  /// Tirer pour actualiser : demande d'abord une mise à jour au serveur
  /// (sans réseau, la copie locale reste et le bandeau s'affiche).
  Future<void> _actualiser() async {
    // En profite pour envoyer les résultats qui attendaient (D24).
    _scope.suivi.envoyer().ignore();
    _chargerEmploi().ignore();
    await _scope.repository.actualiser();
    if (!mounted) return;
    final classes = _chargerClasses();
    setState(() { _classes = classes; });
    await classes;
    await _matieres;
  }

  Future<void> _ouvrir(String chemin) async {
    await context.push(chemin);
    // Au retour, la dernière leçon lue et les compteurs ont pu changer.
    await _chargerDerniereLecon();
    await _chargerLues();
  }

  void _ouvrirMatiere(MatiereDeClasse m) => _ouvrir('/classe/${m.classeId}/matiere/${m.matiereId}');

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: FutureBuilder<List<Classe>>(
          future: _classes,
          builder: (context, instantane) {
            if (instantane.hasError) {
              return MessageErreur(
                erreur: instantane.error!,
                onReessayer: () => setState(() { _classes = _chargerClasses(); }),
              );
            }
            if (!instantane.hasData) return const Chargement();
            final classes = instantane.data!;
            if (classes.isEmpty) {
              return const MessageVide(
                titre: 'Aucune classe pour l’instant',
                texte: 'Le programme n’a pas encore été ajouté.',
              );
            }
            final classe = classes.where((c) => c.id == _classeId).firstOrNull;
            if (classe == null) {
              return LargeurLecture(
                maxLargeur: 560,
                child: PremierChoixClasse(
                  classes: classes,
                  onChoisir: _choisirClasse,
                  onEnseignant: _ouvrirEnseignant,
                  onParent: _ouvrirCompte,
                ),
              );
            }
            return RefreshIndicator(
              onRefresh: _actualiser,
              child: LayoutBuilder(
                builder: (context, contraintes) => SingleChildScrollView(
                  physics: const AlwaysScrollableScrollPhysics(),
                  child: LargeurLecture(
                    maxLargeur: 1120,
                    child: _contenu(classes, classe, contraintes.maxWidth),
                  ),
                ),
              ),
            );
          },
        ),
      ),
    );
  }

  Widget _contenu(List<Classe> classes, Classe classe, double largeur) {
    const ecart = SizedBox(height: 20);
    final enseignant = _scope.preferences.enseignant.value != null;
    final suite = [
      if (_derniere != null)
        CarteReprise(
          lecon: _derniere!,
          onContinuer: () => _ouvrir('/lecon/${_derniere!.id}'),
          onExercer: () => _ouvrir('/lecon/${_derniere!.id}/exercices'),
        ),
      if (_emploi?.isNotEmpty ?? false) _carteAujourdhui(),
    ];
    final cahiers = Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Semantics(
          header: true,
          child: const Text('Tes cahiers', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
        ),
        const SizedBox(height: 10),
        _grille(),
      ],
    );
    // Écran large : reprise et prochain cours à gauche, cahiers à droite.
    final deuxColonnes = largeur >= 900 && suite.isNotEmpty;
    return Padding(
      // Petits téléphones (360 px) : la marge laisse la place aux cahiers.
      padding: EdgeInsets.symmetric(horizontal: largeur < 380 ? 16 : 20, vertical: 16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          // Enseignant qui regarde l'application comme un élève (D49).
          if (enseignant)
            Align(
              alignment: Alignment.centerLeft,
              child: TextButton.icon(
                onPressed: _ouvrirEnseignant,
                icon: const Icon(Icons.chevron_left_rounded),
                label: const Text('Mes classes'),
                style: TextButton.styleFrom(padding: const EdgeInsets.only(right: 12)),
              ),
            ),
          _entete(classes, classe),
          const SizedBox(height: 16),
          _BarreRecherche(classe: classe, onTap: () => _ouvrir('/recherche?classe=${classe.id}')),
          ecart,
          if (deuxColonnes)
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                SizedBox(
                  width: 360,
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [for (final w in suite) ...[w, ecart]],
                  ),
                ),
                const SizedBox(width: 32),
                Expanded(child: cahiers),
              ],
            )
          else ...[
            for (final w in suite) ...[w, ecart],
            cahiers,
          ],
          const SizedBox(height: 20),
          const LienInstaller(),
          if (!enseignant)
            Center(
              child: TextButton.icon(
                onPressed: _ouvrirEnseignant,
                icon: const Icon(Icons.menu_book_rounded, size: 20),
                label: const Text('Je suis enseignant'),
              ),
            ),
          Center(
            child: TextButton.icon(
              onPressed: () => context.push('/a-propos'),
              icon: const Icon(Icons.info_outline_rounded, size: 20),
              label: const Text('À propos de SamaClasse'),
            ),
          ),
        ],
      ),
    );
  }

  /// Carte « Aujourd'hui », avec les noms des matières de la classe affichée
  /// (attendus avant d'afficher, pour ne pas montrer « Cours » un instant).
  Widget _carteAujourdhui() {
    return FutureBuilder<List<MatiereDeClasse>>(
      future: _matieres,
      builder: (context, instantane) {
        if (!instantane.hasData && !instantane.hasError) return const SizedBox.shrink();
        final matieres = {for (final m in instantane.data ?? const <MatiereDeClasse>[]) m.matiereId: m};
        return CarteAujourdhui(
          creneaux: _emploi!,
          matieres: matieres,
          onEmploi: _ouvrirEmploi,
          onMatiere: _ouvrirMatiere,
        );
      },
    );
  }

  Widget _entete(List<Classe> classes, Classe classe) {
    final titre = Semantics(
      header: true,
      child: _enfant == null
          ? const Text(
              'SamaClasse',
              style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: Couleurs.encre),
            )
          : Text('Bonjour ${_enfant!.prenom} !', style: Styles.cahier(taille: 20)),
    );
    final parents = IconButton(
      onPressed: _ouvrirCompte,
      tooltip: 'Espace parents',
      icon: const Icon(Icons.person_outline_rounded, color: Couleurs.texteDoux),
    );
    final pastille = classes.length > 1
        ? PastilleChoixClasse(classes: classes, classe: classe, onChanged: _choisirClasse)
        : null;
    // Texte agrandi : le titre sur sa propre ligne, sinon « SamaClasse »
    // serait coupé en deux.
    if (MediaQuery.textScalerOf(context).scale(1) > 1.3) {
      return Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          titre,
          const SizedBox(height: 8),
          Row(
            children: [
              if (pastille != null) Flexible(child: pastille),
              parents,
            ],
          ),
        ],
      );
    }
    return Row(
      children: [
        Expanded(child: titre),
        if (pastille != null) ConstrainedBox(constraints: const BoxConstraints(maxWidth: 180), child: pastille),
        parents,
      ],
    );
  }

  Widget _grille() {
    return FutureBuilder<List<MatiereDeClasse>>(
      future: _matieres,
      builder: (context, instantane) {
        if (instantane.hasError) {
          return MessageErreur(
            erreur: instantane.error!,
            onReessayer: () => setState(() { _matieres = _chargerMatieres(_classeId!); }),
          );
        }
        if (!instantane.hasData) {
          return const Padding(padding: EdgeInsets.all(32), child: Chargement());
        }
        final matieres = instantane.data!;
        if (matieres.isEmpty) {
          return const MessageVide(
            titre: 'Pas encore de matière',
            texte: 'Le programme de cette classe n’a pas encore été ajouté.',
          );
        }
        return GrilleCahiers(matieres: ordonnerMatieres(matieres), lues: _lues, onOuvrir: _ouvrirMatiere);
      },
    );
  }
}

/// Ressemble au champ de recherche mais ouvre l'écran de recherche : les
/// résultats ont besoin de toute la hauteur, au-dessus du clavier.
class _BarreRecherche extends StatelessWidget {
  const _BarreRecherche({required this.classe, required this.onTap});

  final Classe classe;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      child: Material(
        color: Couleurs.papier,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
          side: const BorderSide(color: Couleurs.bordureForte, width: 1.5),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 52),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              child: Row(
                children: [
                  const Icon(Icons.search_rounded, color: Couleurs.encre),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      'Chercher une leçon de ${classe.libelle}',
                      style: const TextStyle(fontSize: 16, color: Couleurs.texteSecondaire),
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
