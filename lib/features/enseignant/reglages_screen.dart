// « Qu'enseignez-vous ? » (D49) : les classes, puis les matières de
// l'enseignant.
//
// Les classes d'abord : les matières proposées sont celles de ces classes.
// Les demander en premier obligerait à télécharger tout le cursus.

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../accueil/choix_classe.dart';
import '../accueil/outils_accueil.dart' show ordonnerMatieres;
import 'demande_code.dart';

/// Le code d'abord (D50), même en ouvrant directement l'adresse.
class ReglagesEnseignantScreen extends StatefulWidget {
  const ReglagesEnseignantScreen({super.key});

  @override
  State<ReglagesEnseignantScreen> createState() => _ReglagesEnseignantScreenState();
}

class _ReglagesEnseignantScreenState extends State<ReglagesEnseignantScreen> {
  Future<bool>? _acces;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _acces ??= AppScope.of(context).preferences.aAccesEnseignant();
  }

  @override
  Widget build(BuildContext context) {
    final scope = AppScope.of(context);
    return FutureBuilder<bool>(
      future: _acces,
      builder: (context, acces) {
        if (acces.connectionState != ConnectionState.done) return const Scaffold(body: Chargement());
        if (acces.data == true && !scope.compte.estAnonyme) return const _Reglages();
        return Scaffold(
          body: SafeArea(
            child: DemandeCodeEnseignant(
              onAccorde: () => setState(() { _acces = scope.preferences.aAccesEnseignant(); }),
            ),
          ),
        );
      },
    );
  }
}

class _Reglages extends StatefulWidget {
  const _Reglages();

  @override
  State<_Reglages> createState() => _ReglagesState();
}

class _ReglagesState extends State<_Reglages> {
  late AppScope _scope;
  Future<List<Classe>>? _classes;

  /// Matières au programme d'au moins une des classes choisies.
  Future<List<MatiereDeClasse>>? _matieres;

  /// Brouillon : rien n'est gardé avant « Enregistrer ».
  List<ClasseEnseignee> _choisies = const [];
  final _cochees = <int>{};
  bool _existant = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _scope = AppScope.of(context);
    _classes ??= _charger()..ignore();
  }

  /// Appelé avec `ignore()` : le FutureBuilder, branché au rendu suivant,
  /// affiche l'erreur ; sans cela, elle serait aussi dite « non gérée ».
  Future<List<Classe>> _charger() async {
    final profil = await _scope.preferences.chargerEnseignant();
    final classes = await _scope.repository.classes();
    if (mounted && profil != null && !_existant) {
      setState(() {
        _existant = true;
        _choisies = profil.classes;
        _cochees.addAll(profil.matieres.map((m) => m.id));
        _matieres = _chargerMatieres();
      });
    }
    return classes;
  }

  Future<List<MatiereDeClasse>> _chargerMatieres() {
    final ids = {for (final c in _choisies) c.classeId};
    Future<List<MatiereDeClasse>> lire() async {
      final listes = await Future.wait([for (final id in ids) _scope.repository.matieres(id)]);
      final uniques = <int, MatiereDeClasse>{};
      for (final m in listes.expand((l) => l)) {
        if (m.nbChapitres > 0) uniques.putIfAbsent(m.matiereId, () => m);
      }
      return ordonnerMatieres(uniques.values.toList());
    }

    // `ignore()` : l'erreur est affichée par le FutureBuilder, créé après.
    return lire()..ignore();
  }

  void _changerClasses(List<ClasseEnseignee> classes) => setState(() {
        _choisies = classes;
        _matieres = classes.isEmpty ? null : _chargerMatieres();
      });

  Future<void> _ajouter(List<Classe> classes) async {
    final id = await afficherChoixClasse(context, classes: classes, titre: 'Choisissez une classe');
    if (id == null || !mounted) return;
    final libelle = classes.firstWhere((c) => c.id == id).libelle;
    final noms = [for (final c in _choisies) c.nom];
    final nom = await _demanderNom(nomPropose(libelle, noms), noms);
    if (nom == null || !mounted) return;
    final prochainId = _choisies.fold(0, (max, c) => c.id > max ? c.id : max) + 1;
    _changerClasses([..._choisies, ClasseEnseignee(id: prochainId, classeId: id, nom: nom)]);
  }

  Future<void> _renommer(ClasseEnseignee classe) async {
    final nom = await _demanderNom(classe.nom, [for (final c in _choisies) if (c.id != classe.id) c.nom]);
    if (nom == null || !mounted) return;
    setState(() => _choisies = [for (final c in _choisies) c.id == classe.id ? c.copyWith(nom: nom) : c]);
  }

  Future<String?> _demanderNom(String depart, List<String> dejaPris) => showDialog<String>(
        context: context,
        builder: (context) => _FenetreNom(depart: depart, dejaPris: dejaPris),
      );

  Future<bool> _confirmer(String titre, String texte, String action) async =>
      await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: Text(titre),
          content: Text(texte),
          actions: [
            TextButton(onPressed: () => Navigator.of(context).pop(false), child: const Text('Annuler')),
            TextButton(onPressed: () => Navigator.of(context).pop(true), child: Text(action)),
          ],
        ),
      ) ??
      false;

  Future<void> _retirer(ClasseEnseignee classe) async {
    // Sans leçon cochée, il n'y a rien à perdre : pas de question.
    if (classe.faites.isNotEmpty &&
        !await _confirmer('Retirer ${classe.nom} ?', 'Les leçons cochées pour cette classe seront perdues.', 'Retirer')) {
      return;
    }
    if (mounted) _changerClasses([for (final c in _choisies) if (c.id != classe.id) c]);
  }

  Future<void> _enregistrer(List<MatiereDeClasse> matieres) async {
    final messager = ScaffoldMessenger.of(context);
    final garde = await _scope.preferences.enregistrerEnseignant(ProfilEnseignant(
      matieres: [
        for (final m in matieres)
          if (_cochees.contains(m.matiereId)) MatiereEnseignee(id: m.matiereId, slug: m.slug, nom: m.nom),
      ],
      classes: _choisies,
    ));
    if (!garde) {
      messager.showSnackBar(const SnackBar(
        content: Text('Cet appareil n’a pas pu enregistrer vos classes. Elles seront perdues à la fermeture.'),
      ));
    }
    _fermer();
  }

  Future<void> _supprimer() async {
    if (!await _confirmer(
      'Supprimer le profil enseignant ?',
      'Vos classes et toutes les leçons cochées seront effacées de cet appareil. Il faudra à nouveau le code pour revenir.',
      'Supprimer',
    )) {
      return;
    }
    await _scope.preferences.enregistrerEnseignant(null);
    _fermer();
  }

  void _fermer() {
    if (!mounted) return;
    // Toujours l'accueil : le profil vient de changer ce qu'il affiche.
    context.go('/');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: FutureBuilder<List<Classe>>(
          future: _classes,
          builder: (context, instantane) {
            const retour = LienRetour(libelle: 'Retour');
            if (instantane.connectionState != ConnectionState.done) return const Chargement();
            if (instantane.hasError) {
              return Column(
                children: [
                  retour,
                  Expanded(
                    child: MessageErreur(
                      erreur: instantane.error!,
                      vouvoiement: true,
                      onReessayer: () => setState(() { _classes = _charger()..ignore(); }),
                    ),
                  ),
                ],
              );
            }
            final classes = instantane.data!;
            if (classes.isEmpty) {
              return const Column(
                children: [
                  retour,
                  Expanded(
                    child: MessageVide(
                      titre: 'Aucune classe pour l’instant',
                      texte: 'Le programme n’a pas encore été ajouté.',
                    ),
                  ),
                ],
              );
            }
            return SingleChildScrollView(
              child: LargeurLecture(
                maxLargeur: 600,
                child: Padding(padding: const EdgeInsets.fromLTRB(20, 8, 20, 32), child: _formulaire(classes, retour)),
              ),
            );
          },
        ),
      ),
    );
  }

  Widget _formulaire(List<Classe> classes, Widget retour) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        retour,
        const SizedBox(height: 4),
        Semantics(
          header: true,
          child: const Text(
            'Qu’enseignez-vous\u00A0?',
            style: TextStyle(fontSize: 27, height: 1.2, fontWeight: FontWeight.w700),
          ),
        ),
        const SizedBox(height: 8),
        const Text(
          'Sans compte. Vos classes et vos leçons cochées restent sur cet appareil : elles ne sont jamais '
          'envoyées, et vous ne les retrouverez pas sur un autre appareil.',
          style: TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
        ),
        const SizedBox(height: 24),
        _titre('Vos classes'),
        for (final c in _choisies) _ligneClasse(c, classes),
        const SizedBox(height: 12),
        OutlinedButton(onPressed: () => _ajouter(classes), child: const Text('Ajouter une classe')),
        if (_choisies.isNotEmpty) ...[
          const SizedBox(height: 24),
          _titre('Vos matières'),
          const SizedBox(height: 10),
          _blocMatieres(),
        ],
        if (_existant) ...[
          const SizedBox(height: 16),
          TextButton(onPressed: _supprimer, child: const Text('Supprimer le profil enseignant')),
        ],
      ],
    );
  }

  Widget _titre(String texte) => Semantics(
        header: true,
        child: Text(texte, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
      );

  Widget _ligneClasse(ClasseEnseignee c, List<Classe> classes) {
    final libelle = classes.where((x) => x.id == c.classeId).firstOrNull?.libelle ?? '';
    return DecoratedBox(
      decoration: const BoxDecoration(border: Border(bottom: BorderSide(color: Couleurs.bordureCarte, width: 1.5))),
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 6),
        child: Row(
          children: [
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(c.nom, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
                  Text('Programme de $libelle', style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                ],
              ),
            ),
            IconButton(
              tooltip: 'Renommer ${c.nom}',
              color: Couleurs.encre,
              icon: const Icon(Icons.edit_outlined),
              onPressed: () => _renommer(c),
            ),
            IconButton(
              tooltip: 'Retirer ${c.nom}',
              color: Couleurs.encre,
              icon: const Icon(Icons.close_rounded),
              onPressed: () => _retirer(c),
            ),
          ],
        ),
      ),
    );
  }

  Widget _blocMatieres() {
    return FutureBuilder<List<MatiereDeClasse>>(
      future: _matieres,
      builder: (context, instantane) {
        if (instantane.connectionState != ConnectionState.done) {
          return const Padding(padding: EdgeInsets.all(24), child: Chargement());
        }
        if (instantane.hasError) {
          return MessageErreur(
            erreur: instantane.error!,
            vouvoiement: true,
            onReessayer: () => setState(() { _matieres = _chargerMatieres(); }),
          );
        }
        final matieres = instantane.data!;
        final pret = matieres.any((m) => _cochees.contains(m.matiereId));
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            for (final m in matieres) ...[_caseMatiere(m), const SizedBox(height: 8)],
            const SizedBox(height: 12),
            if (!pret)
              const Padding(
                padding: EdgeInsets.only(bottom: 8),
                child: Text('Cochez au moins une matière.', style: Styles.sectionTitre),
              ),
            FilledButton(
              onPressed: pret ? () => _enregistrer(matieres) : null,
              child: Text(_existant ? 'Enregistrer' : 'Voir mes classes'),
            ),
          ],
        );
      },
    );
  }

  Widget _caseMatiere(MatiereDeClasse m) {
    final cochee = _cochees.contains(m.matiereId);
    return Material(
      color: cochee ? Couleurs.selection : Couleurs.papier,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
        side: BorderSide(color: cochee ? Couleurs.encre : Couleurs.bordureForte, width: 1.5),
      ),
      clipBehavior: Clip.antiAlias,
      child: CheckboxListTile(
        value: cochee,
        onChanged: (v) => setState(() => v == true ? _cochees.add(m.matiereId) : _cochees.remove(m.matiereId)),
        controlAffinity: ListTileControlAffinity.leading,
        contentPadding: const EdgeInsets.symmetric(horizontal: 6),
        title: Row(
          children: [
            DosCahier(couleur: couleurMatiere(m.slug), hauteur: 26),
            const SizedBox(width: 12),
            Expanded(child: Text(m.nom, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600))),
          ],
        ),
      ),
    );
  }
}

/// Nom d'une classe : libre, court, et différent des autres.
class _FenetreNom extends StatefulWidget {
  const _FenetreNom({required this.depart, required this.dejaPris});

  final String depart;
  final List<String> dejaPris;

  @override
  State<_FenetreNom> createState() => _FenetreNomState();
}

class _FenetreNomState extends State<_FenetreNom> {
  late final _champ = TextEditingController(text: widget.depart);
  String? _erreur;

  @override
  void dispose() {
    _champ.dispose();
    super.dispose();
  }

  void _valider() {
    final nom = _champ.text.trim();
    if (nom.isEmpty) {
      setState(() => _erreur = 'Écrivez un nom.');
    } else if (widget.dejaPris.any((n) => n.toLowerCase() == nom.toLowerCase())) {
      setState(() => _erreur = 'Une de vos classes a déjà ce nom.');
    } else {
      Navigator.of(context).pop(nom);
    }
  }

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      scrollable: true,
      title: const Text('Nom de la classe'),
      content: TextField(
        controller: _champ,
        autofocus: true,
        maxLength: 20,
        textCapitalization: TextCapitalization.sentences,
        decoration: InputDecoration(labelText: 'Par exemple 6ème A', errorText: _erreur),
        onSubmitted: (_) => _valider(),
      ),
      actions: [
        TextButton(onPressed: () => Navigator.of(context).pop(), child: const Text('Annuler')),
        TextButton(onPressed: _valider, child: const Text('Valider')),
      ],
    );
  }
}
