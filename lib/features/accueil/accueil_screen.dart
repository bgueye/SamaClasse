import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/recharge.dart';
import '../../core/services/preferences.dart';
import '../../core/theme/couleurs.dart';
import '../../core/theme/matieres.dart';
import '../../core/theme/theme.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import '../emploi_du_temps/carte_aujourdhui.dart';
import '../emploi_du_temps/outils_emploi.dart';
import 'choix_classe.dart';

/// Accueil élève : choix de la classe, reprise de la dernière leçon,
/// liste des matières avec leurs compteurs.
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
    final id = classes.any((c) => c.id == memorisee) ? memorisee! : classes.first.id;
    if (mounted) {
      setState(() {
        _classeId = id;
        _matieres = _chargerMatieres(id);
      });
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
  }

  void _choisirClasse(int id) {
    if (id == _classeId) return;
    setState(() {
      _classeId = id;
      _matieres = _chargerMatieres(id);
    });
    _scope.preferences.choisirClasse(id);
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
    // Au retour, la dernière leçon lue a pu changer.
    await _chargerDerniereLecon();
  }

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
            final classe = classes.firstWhere((c) => c.id == _classeId, orElse: () => classes.first);
            return RefreshIndicator(
              onRefresh: _actualiser,
              child: LargeurLecture(
                child: CustomScrollView(
                  physics: const AlwaysScrollableScrollPhysics(),
                  slivers: [
                    SliverToBoxAdapter(child: _entete(classes)),
                    if (_emploi?.isNotEmpty ?? false) SliverToBoxAdapter(child: _carteAujourdhui()),
                    if (_derniere != null) SliverToBoxAdapter(child: _CarteReprise(lecon: _derniere!, onTap: () => _ouvrir('/lecon/${_derniere!.id}'))),
                    SliverPadding(
                      padding: const EdgeInsets.fromLTRB(24, 6, 24, 8),
                      sliver: SliverToBoxAdapter(
                        child: Semantics(
                          header: true,
                          child: Text('Tes matières en ${classe.libelle}', style: Styles.sectionTitre),
                        ),
                      ),
                    ),
                    _listeMatieres(),
                    const SliverToBoxAdapter(child: SizedBox(height: 32)),
                  ],
                ),
              ),
            );
          },
        ),
      ),
    );
  }

  /// Carte « Aujourd'hui », avec les noms et couleurs des matières de la
  /// classe affichée (attendus avant d'afficher, pour ne pas montrer
  /// « Cours » un instant).
  Widget _carteAujourdhui() {
    return FutureBuilder<List<MatiereDeClasse>>(
      future: _matieres,
      builder: (context, instantane) {
        if (!instantane.hasData && !instantane.hasError) return const SizedBox.shrink();
        final matieres = {for (final m in instantane.data ?? const <MatiereDeClasse>[]) m.matiereId: m};
        return CarteAujourdhui(creneaux: _emploi!, matieres: matieres, onTap: _ouvrirEmploi);
      },
    );
  }

  Widget _entete(List<Classe> classes) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(24, 24, 24, 16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Expanded(
                child: Semantics(
                  header: true,
                  child: const Text(
                    'SamaClasse',
                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: Couleurs.encre),
                  ),
                ),
              ),
              // Discrets, mais cibles tactiles de 48 px et noms lus par TalkBack.
              IconButton(
                onPressed: _ouvrirCompte,
                tooltip: 'Espace parents',
                icon: const Icon(Icons.person_outline_rounded, color: Couleurs.texteSecondaire),
              ),
              IconButton(
                onPressed: () => context.push('/a-propos'),
                tooltip: 'À propos',
                icon: const Icon(Icons.info_outline_rounded, color: Couleurs.texteSecondaire),
              ),
            ],
          ),
          if (_enfant != null) ...[
            const SizedBox(height: 4),
            Text('Bonjour ${_enfant!.prenom} !', style: Styles.cahier(taille: 20)),
          ],
          const SizedBox(height: 18),
          // Segments pour 2 ou 3 classes, bouton et fenêtre au-delà (D40).
          if (classes.length > 1) ChoixClasse(classes: classes, classeId: _classeId, onChanged: _choisirClasse),
        ],
      ),
    );
  }

  Widget _listeMatieres() {
    return FutureBuilder<List<MatiereDeClasse>>(
      future: _matieres,
      builder: (context, instantane) {
        if (instantane.hasError) {
          return SliverToBoxAdapter(
            child: MessageErreur(
              erreur: instantane.error!,
              onReessayer: () => setState(() { _matieres = _chargerMatieres(_classeId!); }),
            ),
          );
        }
        if (!instantane.hasData) {
          return const SliverToBoxAdapter(
            child: Padding(padding: EdgeInsets.all(32), child: Chargement()),
          );
        }
        final matieres = instantane.data!;
        if (matieres.isEmpty) {
          return const SliverToBoxAdapter(
            child: MessageVide(
              titre: 'Pas encore de matière',
              texte: 'Le programme de cette classe n’a pas encore été ajouté.',
            ),
          );
        }
        return SliverPadding(
          padding: const EdgeInsets.symmetric(horizontal: 24),
          sliver: SliverList.separated(
            itemCount: matieres.length,
            separatorBuilder: (_, _) => const Divider(),
            itemBuilder: (context, i) {
              final m = matieres[i];
              return _LigneMatiere(
                matiere: m,
                onTap: () => _ouvrir('/classe/${m.classeId}/matiere/${m.matiereId}'),
              );
            },
          ),
        );
      },
    );
  }
}

/// Sous-titre d'une matière : « 1 leçon prête sur 12 chapitres »,
/// « Pas encore de leçon, 1 chapitre au programme ». Accorde au singulier
/// quand il n'y a qu'un seul chapitre (Éducation civique en 4ème).
String detailMatiere(MatiereDeClasse m) {
  final chapitres = m.nbChapitres == 1 ? '1 chapitre' : '${m.nbChapitres} chapitres';
  if (m.nbLecons == 0) {
    return 'Pas encore de leçon, $chapitres au programme';
  }
  final lecons = m.nbLecons == 1 ? '1 leçon prête' : '${m.nbLecons} leçons prêtes';
  return '$lecons sur $chapitres';
}

class _LigneMatiere extends StatelessWidget {
  const _LigneMatiere({required this.matiere, required this.onTap});

  final MatiereDeClasse matiere;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onTap,
      child: ConstrainedBox(
        constraints: const BoxConstraints(minHeight: 60),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 10),
          child: Row(
            children: [
              DosCahier(couleur: couleurMatiere(matiere.slug)),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(matiere.nom, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600)),
                    const SizedBox(height: 2),
                    Text(detailMatiere(matiere), style: Styles.secondaire),
                  ],
                ),
              ),
              const Icon(Icons.chevron_right_rounded, color: Couleurs.texteSecondaire),
            ],
          ),
        ),
      ),
    );
  }
}

class _CarteReprise extends StatelessWidget {
  const _CarteReprise({required this.lecon, required this.onTap});

  final DerniereLecon lecon;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(24, 0, 24, 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Semantics(header: true, child: const Text('Reprendre où tu t’es arrêté', style: Styles.sectionTitre)),
          const SizedBox(height: 10),
          Material(
            color: Couleurs.papier,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(18),
              side: const BorderSide(color: Couleurs.bordureCarte, width: 1.5),
            ),
            clipBehavior: Clip.antiAlias,
            child: InkWell(
              onTap: onTap,
              child: Stack(
                children: [
                  const Positioned(
                    left: 20,
                    top: 0,
                    bottom: 0,
                    child: ExcludeSemantics(child: SizedBox(width: 2, child: ColoredBox(color: Couleurs.marge))),
                  ),
                  Padding(
                    padding: const EdgeInsets.fromLTRB(34, 18, 18, 16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text('${lecon.matiere}, ${lecon.classe}', style: Styles.etiquette.copyWith(fontSize: 13)),
                        const SizedBox(height: 6),
                        Text(lecon.titre, style: Styles.cahier(taille: 19)),
                        const SizedBox(height: 14),
                        const ExcludeSemantics(
                          child: DecoratedBox(
                            decoration: BoxDecoration(
                              color: Couleurs.encre,
                              borderRadius: BorderRadius.all(Radius.circular(12)),
                            ),
                            child: Padding(
                              padding: EdgeInsets.symmetric(horizontal: 18, vertical: 12),
                              child: Text(
                                'Continuer la lecture',
                                style: TextStyle(color: Couleurs.texteSurEncre, fontSize: 15, fontWeight: FontWeight.w600),
                              ),
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
