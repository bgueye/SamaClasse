// Tests de ContenuHorsLigne (décision D16) : copie locale de tout le contenu
// publié, mise à jour en arrière-plan, comportement sans réseau.

import 'dart:async';

import 'package:flutter_test/flutter_test.dart';
import 'package:samaclasse/data/data.dart';

import '../outils/faux_depot.dart';

final _lundi = DateTime(2026, 11, 13, 20);
final _mardi = DateTime(2026, 11, 14, 8);

/// Une copie enregistrée le lundi (format réel, texte JSON).
String _copieDuLundi([Instantane? contenu]) =>
    encoderCopie(CopieContenu(contenu: contenu ?? instantaneReel(), telechargeeLe: _lundi));

/// Le contenu réel avec une leçon publiée en plus (copie de la leçon 1, id 99).
Instantane _avecUneLeconDePlus() {
  final contenu = instantaneReel();
  contenu.leconsBrutes.add({...contenu.leconsBrutes.first, 'id': 99, 'titre': 'Leçon toute neuve'});
  return contenu;
}

/// Le contenu réel avec une leçon publiée en Seconde L (id 77, chapitre 112
/// de la classe 2) : le jeu enregistré n'a de leçon qu'en 4ème.
Instantane _avecUneLeconDeSeconde() {
  final contenu = instantaneReel();
  contenu.leconsBrutes.add({...contenu.leconsBrutes.first, 'id': 77, 'chapitre_id': 112, 'titre': 'Leçon de Seconde L'});
  return contenu;
}

ContenuHorsLigne _contenu(FausseSource source, FauxStockage stockage, {DateTime? maintenant}) =>
    ContenuHorsLigne(source: source, stockage: stockage, horloge: () => maintenant ?? _mardi);

void main() {
  group('seulement les leçons publiées (phase 4)', () {
    // Un rédacteur connecté peut lire les leçons « à vérifier » : elles ne
    // doivent jamais entrer dans la copie locale.
    Instantane avecUneLeconAVerifier() {
      final i = instantaneReel();
      final chapitre = Map<String, dynamic>.from(i.chapitresBruts.first);
      chapitre['lecons'] = [
        ...((chapitre['lecons'] as List?) ?? const []),
        {'id': 500, 'numero': 9, 'titre': 'Leçon à vérifier', 'statut': 'a_verifier', 'exercices': [{'count': 2}]},
      ];
      return Instantane(
        classesBrutes: i.classesBrutes,
        matieresBrutes: i.matieresBrutes,
        chapitresBruts: [chapitre, ...i.chapitresBruts.skip(1)],
        leconsBrutes: [
          ...i.leconsBrutes,
          {...i.leconsBrutes.first, 'id': 500, 'titre': 'Leçon à vérifier', 'statut': 'a_verifier'},
        ],
      );
    }

    test('les leçons non publiées sont écartées partout', () {
      final filtre = avecUneLeconAVerifier().seulementPublie();
      expect(filtre.lecon(500), isNull);
      expect(filtre.lecons().map((l) => l.id), isNot(contains(500)));
      final titres = [
        for (final c in filtre.chapitresBruts)
          for (final l in (c['lecons'] as List? ?? const [])) (l as Map)['titre'],
      ];
      expect(titres, isNot(contains('Leçon à vérifier')));
    });

    test('les leçons publiées et les anciennes copies (sans statut) restent', () {
      final reel = instantaneReel();
      final filtre = reel.seulementPublie();
      expect(filtre.lecons().map((l) => l.id), reel.lecons().map((l) => l.id));
      final sansStatut = Instantane(
        classesBrutes: reel.classesBrutes,
        matieresBrutes: reel.matieresBrutes,
        chapitresBruts: reel.chapitresBruts,
        leconsBrutes: [for (final l in reel.leconsBrutes) {...l}..remove('statut')],
      ).seulementPublie();
      // Lignes brutes : le filtre ne doit pas jeter une ligne sans statut.
      expect(sansStatut.leconsBrutes, hasLength(reel.leconsBrutes.length));
    });
  });

  group('premier lancement, sans copie', () {
    test('télécharge, affiche et enregistre la copie', () async {
      final source = FausseSource();
      final stockage = FauxStockage();
      final contenu = _contenu(source, stockage);

      final classes = await contenu.classes();
      expect(classes.map((c) => c.libelle), ['4ème', 'Seconde L']);
      expect(source.telechargements, 1);
      expect(stockage.ecritures, 1);
      expect(contenu.etat.value.horsConnexion, isFalse);
      expect(contenu.etat.value.copieDu, _mardi);
    });

    test('sans réseau : l’erreur remonte à l’écran, puis « Réessayer » fonctionne', () async {
      final source = FausseSource()..enPanne = true;
      final contenu = _contenu(source, FauxStockage());

      await expectLater(contenu.classes(), throwsA(isA<Exception>()));
      // Pas de copie à afficher : pas de bandeau non plus, c'est l'écran d'erreur.
      expect(contenu.etat.value.horsConnexion, isFalse);

      source.enPanne = false;
      expect(await contenu.classes(), hasLength(2));
    });

    test('plusieurs écrans en même temps : un seul téléchargement', () async {
      final source = FausseSource()..attente = Completer<void>();
      final contenu = _contenu(source, FauxStockage());

      final a = contenu.classes();
      final b = contenu.matieres(1);
      final c = contenu.lecon(1);
      source.attente!.complete();
      await Future.wait([a, b, c]);
      // Une seule liste des classes, et la classe 1 une seule fois, bien que
      // les matières et la leçon l'aient demandée chacune de leur côté.
      expect(source.telechargements, 1);
      expect(source.classesTelechargees, {1: 1});
    });
  });

  group('classe par classe (D41)', () {
    test('la liste des classes seule, puis le contenu de la classe ouverte', () async {
      final source = FausseSource();
      final stockage = FauxStockage();
      final contenu = _contenu(source, stockage);

      expect(await contenu.classes(), hasLength(2));
      expect(source.classesTelechargees, isEmpty);

      expect(await contenu.matieres(1), isNotEmpty);
      expect(await contenu.chapitres(classeId: 1, matiereId: 2), hasLength(12));
      // La Seconde L n'a pas été ouverte : rien de téléchargé pour elle.
      expect(source.classesTelechargees, {1: 1});
      final enregistree = (await stockage.lire())!.contenu;
      expect(enregistree.classesTelechargees, [1]);
      expect(enregistree.matieres(2), isEmpty);
    });

    test('une classe gardée est remise à jour à chaque synchronisation, pas les autres', () async {
      final source = FausseSource();
      final contenu = _contenu(source, FauxStockage());
      await contenu.matieres(1);

      await contenu.actualiser();
      expect(source.telechargements, 2);
      expect(source.classesTelechargees, {1: 2});
    });

    test('classe jamais ouverte, sans réseau : erreur, puis « Réessayer » fonctionne', () async {
      final copie = instantaneReel().pourClasse(1).avecClasses(instantaneReel().classesBrutes);
      final source = FausseSource()..enPanne = true;
      final contenu = _contenu(source, FauxStockage(_copieDuLundi(copie)));

      // La classe gardée s'affiche sans réseau…
      expect(await contenu.matieres(1), isNotEmpty);
      // … l'autre ne peut pas.
      await expectLater(contenu.matieres(2), throwsA(isA<Exception>()));

      source.enPanne = false;
      expect(await contenu.matieres(2), isNotEmpty);
    });

    test('lien vers une leçon d’une classe pas encore ouverte : la classe est téléchargée', () async {
      final serveur = _avecUneLeconDeSeconde();
      // La copie n'a que la 4ème : la leçon 77 (Seconde L) n'y est pas.
      final copie = serveur.pourClasse(1).avecClasses(serveur.classesBrutes);
      final source = FausseSource(serveur)..attente = Completer<void>();
      final contenu = _contenu(source, FauxStockage(_copieDuLundi(copie)));

      final lecon = contenu.lecon(77);
      source.attente!.complete();
      expect((await lecon)?.titre, 'Leçon de Seconde L');
      expect(source.classesTelechargees[2], 1);
      expect((await contenu.matieres(2)), isNotEmpty);
    });

    test('leçon publiée après la dernière synchronisation, classe déjà gardée : synchronisation puis leçon', () async {
      final source = FausseSource(_avecUneLeconDePlus())..attente = Completer<void>();
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));
      await contenu.demarrer(); // la synchronisation d'arrière-plan attend
      final lecon = contenu.lecon(99);
      source.attente!.complete();
      expect((await lecon)?.titre, 'Leçon toute neuve');
    });

    test('leçon inconnue du serveur : null, sans rien télécharger', () async {
      final source = FausseSource();
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));
      expect(await contenu.lecon(12345), isNull);
      expect(source.recherchesDeLecon, 1);
    });

    test('suivi : les classes des enfants sont téléchargées avant de lister les leçons', () async {
      final serveur = _avecUneLeconDeSeconde();
      final copie = serveur.pourClasse(1).avecClasses(serveur.classesBrutes);
      final contenu = _contenu(FausseSource(serveur), FauxStockage(_copieDuLundi(copie)));

      // Copie de 4ème seulement : pas la leçon de Seconde L…
      expect((await contenu.lecons()).map((l) => l.id), isNot(contains(77)));
      // … sauf si un enfant est en Seconde L (classe 2).
      expect((await contenu.lecons(classes: [2])).map((l) => l.id), contains(77));
    });

    test('copie d’avant D41 (sans liste des classes téléchargées) : toutes ses classes restent gardées', () async {
      final ancienne = encoderCopie(CopieContenu(contenu: instantaneReel(), telechargeeLe: _lundi))
          .replaceFirst(RegExp(r',"classes_telechargees":\[[0-9,]*\]'), '');
      expect(ancienne, isNot(contains('classes_telechargees')));
      final source = FausseSource();
      final contenu = _contenu(source, FauxStockage(ancienne));

      await contenu.classes();
      await pumpEventQueue();
      expect(source.classesTelechargees, {1: 1, 2: 1});
    });
  });

  group('programmes partagés (D42)', () {
    /// Le jeu réel où le chapitre 15 (leçon 1) sert aussi à la Seconde L
    /// (classe 2) : même programme, une ligne de chapitre par classe, comme
    /// TelechargementSupabase les range.
    Instantane avecChapitrePartage() {
      final reel = instantaneReel();
      final chapitre = reel.chapitresBruts.firstWhere((c) => c['id'] == 15);
      reel.chapitresBruts.add({...chapitre, 'classe_id': 2});
      return reel;
    }

    test('la leçon connaît ses classes et affiche la classe consultée', () {
      final i = avecChapitrePartage();
      expect(i.lecon(1)?.classesIds, [1, 2]);
      expect(i.lecon(1)?.contexte?.classe, '4ème'); // sans préférence : la première
      expect(i.lecon(1, classePreferee: 2)?.contexte?.classe, 'Seconde L');
      // Une préférence hors de ses classes est ignorée.
      expect(i.lecon(1, classePreferee: 99)?.contexte?.classe, '4ème');
      expect(i.lecons(classePreferee: 2).single.contexte?.classe, 'Seconde L');
    });

    test('ancienne ligne sans chapitre connu : son libellé d’origine reste', () {
      final reel = instantaneReel();
      final sansChapitres = Instantane(
        classesBrutes: reel.classesBrutes,
        matieresBrutes: const [],
        chapitresBruts: const [],
        leconsBrutes: reel.leconsBrutes,
      );
      expect(sansChapitres.lecon(1)?.contexte?.classe, '4ème');
      expect(sansChapitres.lecon(1)?.classesIds, isEmpty);
    });

    test('ContenuHorsLigne : la classe choisie à l’accueil s’affiche', () async {
      final contenu = ContenuHorsLigne(
        source: FausseSource(avecChapitrePartage()),
        stockage: FauxStockage(_copieDuLundi(avecChapitrePartage())),
        horloge: () => _mardi,
        classePreferee: () async => 2,
      );
      expect((await contenu.lecon(1))?.contexte?.classe, 'Seconde L');
    });

    test('lien vers une leçon partagée : la classe consultée est téléchargée', () async {
      final serveur = avecChapitrePartage();
      final source = FausseSource(serveur);
      // Copie sans contenu : seulement la liste des classes.
      final copie = Instantane.vide().avecClasses(serveur.classesBrutes);
      final contenu = ContenuHorsLigne(
        source: source,
        stockage: FauxStockage(_copieDuLundi(copie)),
        horloge: () => _mardi,
        classePreferee: () async => 2,
      );
      expect((await contenu.lecon(1))?.contexte?.classe, 'Seconde L');
      expect(source.classesTelechargees[2], greaterThanOrEqualTo(1));
    });
  });

  group('assemblage d’un instantané (D41)', () {
    test('remplacer une classe ne touche pas aux autres', () {
      final reel = instantaneReel();
      final vide = Instantane(
        classesBrutes: const [],
        matieresBrutes: const [],
        chapitresBruts: const [],
        leconsBrutes: const [],
        classesTelechargees: const [1],
      );
      final sans4e = reel.avecClasse(1, vide);
      expect(sans4e.matieres(1), isEmpty);
      expect(sans4e.matieres(2).length, reel.matieres(2).length);
      expect(sans4e.lecons().length, reel.pourClasse(2).leconsBrutes.length);
      expect(sans4e.contient(1), isTrue);

      final retour = sans4e.avecClasse(1, reel.pourClasse(1));
      expect(retour.lecons().length, reel.lecons().length);
      expect(retour.chapitres(classeId: 1, matiereId: 2), hasLength(12));
    });

    test('pas de doublon quand une leçon revient dans le nouveau téléchargement', () {
      final reel = instantaneReel();
      final deuxFois = reel.avecClasse(1, reel.pourClasse(1)).avecClasse(1, reel.pourClasse(1));
      expect(deuxFois.lecons().length, reel.lecons().length);
      expect(deuxFois.classesTelechargees.toSet(), {1, 2});
    });
  });

  group('avec une copie sur l’appareil', () {
    test('affichage immédiat, sans attendre le serveur', () async {
      // Le serveur ne répond jamais : la copie doit suffire.
      final source = FausseSource()..attente = Completer<void>();
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));

      final lecon = await contenu.lecon(1);
      expect(lecon?.titre, 'Introduction aux sciences physiques');
      expect(contenu.etat.value.copieDu, _lundi);
      // La mise à jour est bien partie en arrière-plan.
      expect(source.telechargements, 1);
    });

    test('sans réseau : la copie reste, le bandeau « hors connexion » s’affiche', () async {
      final source = FausseSource()..enPanne = true;
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));

      expect(await contenu.classes(), hasLength(2));
      await pumpEventQueue(); // laisse finir la synchronisation en arrière-plan
      expect(contenu.etat.value.horsConnexion, isTrue);
      expect(contenu.etat.value.copieDu, _lundi);
    });

    test('contenu nouveau sur le serveur : version + 1 et copie remplacée', () async {
      final source = FausseSource(_avecUneLeconDePlus());
      final stockage = FauxStockage(_copieDuLundi());
      final contenu = _contenu(source, stockage);

      await contenu.classes(); // la copie du lundi s'affiche…
      await pumpEventQueue(); // … puis la synchronisation apporte la leçon 99
      expect(contenu.etat.value.version, 1);
      expect(contenu.etat.value.copieDu, _mardi);
      expect((await contenu.lecon(99))?.titre, 'Leçon toute neuve');
      // Enregistrée : un prochain lancement hors connexion l'aura.
      expect((await stockage.lire())?.contenu.lecon(99), isNotNull);
    });

    test('contenu identique : pas de version nouvelle (pas de rechargement inutile)', () async {
      final contenu = _contenu(FausseSource(), FauxStockage(_copieDuLundi()));
      await contenu.classes();
      await pumpEventQueue();
      expect(contenu.etat.value.version, 0);
      expect(contenu.etat.value.copieDu, _mardi);
      expect(contenu.etat.value.horsConnexion, isFalse);
    });

    test('retour du réseau : « actualiser » efface le bandeau', () async {
      final source = FausseSource()..enPanne = true;
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));
      await contenu.classes();
      await pumpEventQueue();
      expect(contenu.etat.value.horsConnexion, isTrue);

      source.enPanne = false;
      await contenu.actualiser();
      expect(contenu.etat.value.horsConnexion, isFalse);
    });

    test('« actualiser » sans réseau ne lève pas d’erreur', () async {
      final source = FausseSource()..enPanne = true;
      final contenu = _contenu(source, FauxStockage(_copieDuLundi()));
      await contenu.actualiser();
      expect(contenu.etat.value.horsConnexion, isTrue);
    });
  });

  test('copie illisible (format ancien ou abîmé) : ignorée, retéléchargée', () async {
    final source = FausseSource();
    final contenu = _contenu(source, FauxStockage('{"ceci": "n’est pas une copie"'));
    expect(await contenu.classes(), hasLength(2));
    expect(source.telechargements, 1);
  });

  group('lecture de la copie, comme les anciennes requêtes', () {
    final instantane = instantaneReel();

    test('matières d’une classe seulement, triées par nom', () {
      final noms = instantane.matieres(1).map((m) => m.nom).toList();
      expect(noms, contains('Sciences physiques'));
      expect(noms, isNot(contains('Économie'))); // matière de Seconde L
      // L'ordre est celui du serveur (collation française : « Éducation
      // civique » avant « Espagnol »), qu'un tri Dart ne reproduirait pas.
      final ordreServeur = [
        for (final m in ((donneesReelles['matieres'] as Map)['1'] as List)) (m as Map)['nom'],
      ];
      expect(noms, ordreServeur);
    });

    test('chapitres d’une matière, dans l’ordre du programme, avec le nombre d’exercices', () {
      final chapitres = instantane.chapitres(classeId: 1, matiereId: 2);
      expect(chapitres, hasLength(12));
      expect(chapitres.map((c) => c.numero), List.generate(12, (i) => i + 1));
      expect(chapitres.first.lecons.single.nbExercices, 5);
    });

    test('leçon absente ou non publiée : null', () {
      expect(instantane.lecon(1)?.exercices, hasLength(5));
      expect(instantane.lecon(12345), isNull);
    });

    test('aller-retour par le format enregistré', () {
      final relu = decoderCopie(encoderCopie(CopieContenu(contenu: instantane, telechargeeLe: _lundi)));
      expect(relu.telechargeeLe, _lundi);
      expect(relu.contenu.chapitres(classeId: 1, matiereId: 2), hasLength(12));
      expect(relu.contenu.lecon(1)?.titre, instantane.lecon(1)?.titre);
    });
  });
}
