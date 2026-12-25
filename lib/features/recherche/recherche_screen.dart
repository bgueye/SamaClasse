import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/recharge.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../accueil/outils_accueil.dart';
import 'outils_recherche.dart';

/// Recherche d'une leçon dans une classe (D47). Tout se fait dans la copie
/// locale : elle marche sans réseau, et rien de ce qui est tapé n'est envoyé.
class RechercheScreen extends StatefulWidget {
  const RechercheScreen({super.key, this.classeId});

  /// Classe où chercher ; `null` (adresse tapée sans paramètre) : la classe
  /// choisie sur ce téléphone.
  final int? classeId;

  @override
  State<RechercheScreen> createState() => _RechercheScreenState();
}

class _RechercheScreenState extends State<RechercheScreen> with RechargeSiNouveauContenu {
  late AppScope _scope;
  final _champ = TextEditingController();
  Future<(Classe, List<EntreeRecherche>)?>? _chargement;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _scope = AppScope.of(context);
    _chargement ??= _charger();
  }

  @override
  void dispose() {
    _champ.dispose();
    super.dispose();
  }

  Future<(Classe, List<EntreeRecherche>)?> _charger() async {
    final depot = _scope.repository;
    final classes = await depot.classes();
    final id = widget.classeId ?? await _scope.preferences.classeChoisie();
    final classe = classes.where((c) => c.id == id).firstOrNull ?? classes.firstOrNull;
    if (classe == null) return null;
    final matieres = ordonnerMatieres(await depot.matieres(classe.id));
    final entrees = <EntreeRecherche>[];
    for (final m in matieres) {
      if (m.nbLecons == 0) continue;
      for (final c in await depot.chapitres(classeId: classe.id, matiereId: m.matiereId)) {
        for (final l in c.lecons) {
          entrees.add(EntreeRecherche(lecon: l, matiere: m, chapitre: c.titre));
        }
      }
    }
    return (classe, entrees);
  }

  @override
  void recharger() => setState(() { _chargement = _charger(); });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: LargeurLecture(
          child: Column(
            children: [
              Padding(
                padding: const EdgeInsets.fromLTRB(8, 12, 20, 8),
                child: Row(
                  children: [
                    IconButton(
                      onPressed: () => context.canPop() ? context.pop() : context.go('/'),
                      tooltip: 'Retour à l’accueil',
                      icon: const Icon(Icons.chevron_left_rounded, size: 28, color: Couleurs.encre),
                    ),
                    Expanded(
                      child: TextField(
                        controller: _champ,
                        autofocus: true,
                        textInputAction: TextInputAction.search,
                        onChanged: (_) => setState(() {}),
                        decoration: InputDecoration(
                          hintText: 'Chercher une leçon',
                          hintStyle: const TextStyle(color: Couleurs.texteSecondaire),
                          prefixIcon: const Icon(Icons.search_rounded, color: Couleurs.encre),
                          suffixIcon: _champ.text.isEmpty
                              ? null
                              : IconButton(
                                  onPressed: () => setState(_champ.clear),
                                  tooltip: 'Effacer',
                                  icon: const Icon(Icons.close_rounded, color: Couleurs.texteSecondaire),
                                ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              Expanded(
                child: FutureBuilder<(Classe, List<EntreeRecherche>)?>(
                  future: _chargement,
                  builder: (context, instantane) {
                    if (instantane.hasError) {
                      return MessageErreur(erreur: instantane.error!, onReessayer: recharger);
                    }
                    if (instantane.connectionState != ConnectionState.done && !instantane.hasData) {
                      return const Chargement();
                    }
                    final donnees = instantane.data;
                    if (donnees == null || donnees.$2.isEmpty) {
                      return const MessageVide(
                        titre: 'Pas encore de leçon',
                        texte: 'Les leçons de cette classe ne sont pas encore prêtes.',
                      );
                    }
                    return _resultats(donnees.$1, donnees.$2);
                  },
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _resultats(Classe classe, List<EntreeRecherche> entrees) {
    final demande = _champ.text.trim();
    if (demande.isEmpty) {
      return const SingleChildScrollView(
        padding: EdgeInsets.fromLTRB(20, 12, 20, 32),
        child: Text(
          'Tape un mot du titre ou une matière, par exemple « triangle » ou « histoire ». '
          'La recherche marche aussi sans internet.',
          style: TextStyle(fontSize: 16, height: 1.5, color: Couleurs.texteDoux),
        ),
      );
    }
    final trouvees = chercherLecons(entrees, demande);
    if (trouvees.isEmpty) {
      return MessageVide(
        titre: 'Aucune leçon trouvée en ${classe.libelle}',
        texte: 'Essaie avec un seul mot, ou vérifie l’orthographe. Tu peux aussi changer de classe à l’accueil.',
      );
    }
    return ListView.separated(
      padding: const EdgeInsets.fromLTRB(20, 8, 20, 32),
      itemCount: trouvees.length + 1,
      separatorBuilder: (_, i) => i == 0 ? const SizedBox(height: 4) : const Divider(),
      itemBuilder: (context, i) {
        if (i == 0) {
          return Semantics(
            header: true,
            // Annoncé à chaque frappe par le lecteur d'écran.
            liveRegion: true,
            child: Text(
              '${trouvees.length == 1 ? '1 leçon' : '${trouvees.length} leçons'} en ${classe.libelle}',
              style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700),
            ),
          );
        }
        return _Resultat(entree: trouvees[i - 1]);
      },
    );
  }
}

class _Resultat extends StatelessWidget {
  const _Resultat({required this.entree});

  final EntreeRecherche entree;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: () => context.push('/lecon/${entree.lecon.id}'),
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 14),
        child: Row(
          children: [
            DosCahier(couleur: couleurMatiere(entree.matiere.slug), hauteur: 40),
            const SizedBox(width: 14),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(entree.lecon.titre, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600)),
                  const SizedBox(height: 2),
                  Text(detailResultat(entree), style: const TextStyle(fontSize: 14, color: Couleurs.texteDoux)),
                ],
              ),
            ),
            const Icon(Icons.chevron_right_rounded, color: Couleurs.texteSecondaire),
          ],
        ),
      ),
    );
  }
}
