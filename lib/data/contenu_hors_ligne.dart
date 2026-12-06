// Contenu disponible hors connexion (décisions D16 et D41).
//
// Principe : une copie du contenu publié est gardée sur l'appareil. Les
// écrans lisent cette copie (affichage immédiat, même sans réseau) et une
// synchronisation la met à jour en arrière-plan :
//
//   lancement ──► lecture de la copie locale ──► synchronisation en arrière-plan
//                       │                              │
//                       ▼                              ▼
//              écrans affichés tout de suite   contenu différent ? version + 1
//                                              → les écrans ouverts se rechargent
//
// Depuis D41, la copie ne contient pas tout le cursus : la liste de toutes
// les classes, plus le contenu des classes **ouvertes** sur ce téléphone
// (celle de l'élève, celles de ses frères et sœurs pour un parent…). Une
// classe est téléchargée la première fois qu'un écran en a besoin, puis
// gardée et remise à jour à chaque synchronisation :
//
//   matieres(5) ──► classe 5 dans la copie ? ── oui ──► lecture immédiate
//                                   │
//                                   non ──► téléchargement de la classe 5
//                                           (ajoutée à la copie, gardée)
//
// Sans copie (premier lancement), les écrans attendent la première
// synchronisation ; si elle échoue, ils affichent « Impossible de charger »
// et « Réessayer » relance une synchronisation. Même chose pour une classe
// jamais ouverte, demandée sans réseau.
//
// Pas encore de nettoyage : une classe ouverte une fois reste gardée. Une
// classe pèse quelques dizaines de Ko ; à revoir si les élèves en
// parcourent beaucoup.
//
// État partagé par `ValueNotifier` (piste prévue par D9), sans bibliothèque.

import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';

import 'copie_locale.dart';
import 'instantane.dart';
import 'models.dart';
import 'samaclasse_repository.dart';
import 'telechargement_supabase.dart';

class ContenuHorsLigne implements SamaClasseRepository {
  ContenuHorsLigne({
    required SourceContenu source,
    required StockageCopie stockage,
    DateTime Function()? horloge,
    Future<int?> Function()? classePreferee,
  })  : _source = source,
        _stockage = stockage,
        _horloge = horloge ?? DateTime.now,
        _classePreferee = classePreferee;

  final SourceContenu _source;
  final StockageCopie _stockage;

  /// Remplaçable dans les tests, pour des dates connues.
  final DateTime Function() _horloge;

  /// La classe consultée (celle choisie à l'accueil) : pour une leçon d'un
  /// programme partagé (D42), c'est son libellé qui s'affiche, et c'est elle
  /// qu'on télécharge si un lien mène à une leçon de plusieurs classes.
  final Future<int?> Function()? _classePreferee;

  Future<int?> _preferee() async {
    try {
      return await _classePreferee?.call();
    } catch (_) {
      return null; // préférence illisible : on prend la première classe
    }
  }

  final _etat = ValueNotifier(const EtatContenu());

  /// Copie affichée (null tant qu'aucune n'est disponible).
  CopieContenu? _copie;

  /// Empreinte du contenu affiché, pour savoir si une mise à jour change quelque chose.
  String? _empreinte;

  /// Lecture initiale de la copie locale, faite une seule fois.
  Future<void>? _demarrage;

  /// Synchronisation en cours : les appels simultanés la partagent.
  Future<void>? _synchroEnCours;

  /// Téléchargements de classes en cours, par classe : deux écrans qui
  /// demandent la même classe en même temps partagent le même téléchargement.
  final _classesEnCours = <int, Future<void>>{};

  @override
  ValueListenable<EtatContenu> get etat => _etat;

  /// Lit la copie locale puis, s'il y en a une, lance une synchronisation en
  /// arrière-plan. Appelé au démarrage de l'application (et sinon par la
  /// première lecture d'un écran). Peut être appelé plusieurs fois.
  Future<void> demarrer() => _demarrage ??= _lireCopieLocale();

  Future<void> _lireCopieLocale() async {
    final copie = await _stockage.lire();
    if (copie != null) {
      _remplacer(copie);
      // La copie suffit pour afficher ; la mise à jour se fait à côté.
      // `ignore()` : sans réseau, l'échec est normal et déjà noté dans `etat`.
      _synchroniser().ignore();
    }
  }

  /// Met à jour la liste des classes et toutes les classes gardées.
  /// Lève l'erreur réseau en cas d'échec (après avoir noté « hors connexion »).
  Future<void> _synchroniser() => _synchroEnCours ??= _telecharger().whenComplete(() => _synchroEnCours = null);

  Future<void> _telecharger() async {
    try {
      // Les classes gardées au moment du départ ; une classe ouverte pendant
      // la synchronisation a son propre téléchargement.
      final gardees = [...?_copie?.contenu.classesTelechargees];
      // Future.wait plutôt que `(…).wait` : en cas d'échec, on récupère
      // l'erreur d'origine (réseau, RLS…) et non une ParallelWaitError.
      // Liste des classes en tête, puis une entrée par classe gardée.
      final resultats = await Future.wait<Object>([
        _source.telechargerClasses(),
        for (final id in gardees) _source.telechargerClasse(id),
      ]);
      final classes = resultats.first as List<Map<String, dynamic>>;
      final contenus = resultats.skip(1).cast<Instantane>().toList();

      // Assemblage sur la copie **actuelle** (et non celle du départ) : une
      // classe ajoutée entre-temps est conservée. Aucune attente entre la
      // lecture de `_copie` et son remplacement : pas de mélange possible.
      var contenu = (_copie?.contenu ?? Instantane.vide()).avecClasses(classes);
      for (var i = 0; i < gardees.length; i++) {
        contenu = contenu.avecClasse(gardees[i], contenus[i]);
      }
      final avait = _copie != null;
      final change = _remplacer(CopieContenu(contenu: contenu, telechargeeLe: _horloge()));
      await _stockage.ecrire(_copie!);
      _etat.value = _etat.value.copyWith(
        horsConnexion: false,
        copieDu: _copie!.telechargeeLe,
        // On ne prévient les écrans que si ce qu'ils affichent a changé :
        // au premier téléchargement, ils attendaient déjà ce contenu.
        version: avait && change ? _etat.value.version + 1 : null,
      );
    } catch (_) {
      // Avec une copie, on reste utilisable : seul le bandeau change.
      if (_copie != null) _etat.value = _etat.value.copyWith(horsConnexion: true);
      rethrow;
    }
  }

  /// S'assure que le contenu de la classe [classeId] est dans la copie, en
  /// le téléchargeant si besoin. Lève l'erreur réseau si la classe manque et
  /// que le téléchargement échoue : l'écran affiche alors « Réessayer ».
  Future<void> _assurerClasse(int classeId) async {
    await _contenu();
    if (_copie!.contenu.contient(classeId)) return;
    // Corps en bloc pour le nettoyage : `remove` renvoie le Future retiré, et
    // `whenComplete` attendrait ce Future, c'est-à-dire lui-même (blocage).
    await (_classesEnCours[classeId] ??= _telechargerClasse(classeId).whenComplete(() {
      _classesEnCours.remove(classeId);
    }));
  }

  Future<void> _telechargerClasse(int classeId) async {
    final partiel = await _source.telechargerClasse(classeId);
    // Ajout à la copie actuelle, sans attente entre lecture et remplacement.
    // Pas de « version + 1 » : les écrans qui attendaient cette classe la
    // reçoivent directement, et rien de ce qui était affiché n'a changé.
    // La date de la copie reste celle de la dernière synchronisation.
    final copie = _copie!;
    _remplacer(CopieContenu(
      contenu: copie.contenu.avecClasse(classeId, partiel),
      telechargeeLe: copie.telechargeeLe,
    ));
    await _stockage.ecrire(_copie!);
  }

  /// Remplace la copie affichée. Renvoie vrai si le contenu a changé.
  bool _remplacer(CopieContenu copie) {
    final empreinte = jsonEncode(copie.contenu.toJson());
    final change = empreinte != _empreinte;
    _copie = copie;
    _empreinte = empreinte;
    if (_etat.value.copieDu == null) {
      _etat.value = _etat.value.copyWith(copieDu: copie.telechargeeLe);
    }
    return change;
  }

  /// Le contenu à afficher : la copie si elle existe, sinon la première
  /// synchronisation (dont l'erreur remonte à l'écran).
  Future<Instantane> _contenu() async {
    await demarrer();
    if (_copie == null) await _synchroniser();
    return _copie!.contenu;
  }

  @override
  Future<void> actualiser() async {
    await demarrer();
    try {
      await _synchroniser();
    } catch (_) {
      // Déjà noté dans `etat` ; la copie reste affichée.
    }
  }

  @override
  Future<List<Classe>> classes() async => (await _contenu()).classes();

  @override
  Future<List<MatiereDeClasse>> matieres(int classeId) async {
    await _assurerClasse(classeId);
    return _copie!.contenu.matieres(classeId);
  }

  @override
  Future<List<Chapitre>> chapitres({required int classeId, required int matiereId}) async {
    await _assurerClasse(classeId);
    return _copie!.contenu.chapitres(classeId: classeId, matiereId: matiereId);
  }

  /// Une leçon de la copie ; sinon (lien reçu vers une autre classe, leçon
  /// publiée depuis la dernière synchronisation), on demande au serveur sa
  /// classe, on la télécharge, puis on relit la copie.
  @override
  Future<Lecon?> lecon(int id) async {
    final preferee = await _preferee();
    final dansLaCopie = (await _contenu()).lecon(id, classePreferee: preferee);
    if (dansLaCopie != null) return dansLaCopie;
    final classes = await _source.classesDeLecon(id);
    if (classes.isEmpty) return null; // n'existe pas ou pas publiée
    // Une classe déjà gardée si possible, sinon la classe consultée, sinon
    // la première (programme partagé entre plusieurs séries, D42).
    final gardees = _copie!.contenu.classesTelechargees;
    final classeId = classes.where(gardees.contains).firstOrNull ??
        (classes.contains(preferee) ? preferee! : classes.first);
    // Télécharge la classe si besoin (ou attend un téléchargement déjà
    // lancé par un autre écran), puis relit la copie.
    await _assurerClasse(classeId);
    final apres = _copie!.contenu.lecon(id, classePreferee: preferee);
    if (apres != null) return apres;
    // Classe déjà gardée, mais copie plus ancienne que la publication.
    await _synchroniser();
    return _copie!.contenu.lecon(id, classePreferee: preferee);
  }

  @override
  Future<List<Lecon>> lecons({Iterable<int> classes = const []}) async {
    await _contenu();
    // Les uns après les autres : en pratique une ou deux classes (celles des
    // enfants), le plus souvent déjà gardées.
    for (final id in classes) {
      await _assurerClasse(id);
    }
    return _copie!.contenu.lecons(classePreferee: await _preferee());
  }
}
