// Instantané du contenu publié gardé sur l'appareil : ce que Supabase renvoie
// aux requêtes de synchronisation, gardé tel quel (JSON brut).
//
// Pourquoi du JSON brut plutôt que des modèles : il s'enregistre sans
// conversion sur l'appareil, et les modèles se construisent avec les mêmes
// `fromJson` que si les lignes venaient du réseau. Les règles d'ordre de
// l'ancienne lecture directe sont conservées : le serveur trie (classes par
// ordre puis libellé, matières par nom, chapitres et leçons par numéro,
// exercices par ordre), et le filtrage ci-dessous garde cet ordre.
//
// Depuis D41 (téléchargement classe par classe), l'instantané contient la
// liste de **toutes** les classes, mais le contenu (matières, chapitres,
// leçons) de **certaines** classes seulement : celles listées dans
// `classesTelechargees`. Avec tout le cursus (une quarantaine de classes,
// D40), télécharger tout le programme serait trop lourd pour un téléphone
// d'entrée de gamme en 3G, et dépasserait la limite de 1 000 lignes par
// requête de PostgREST.

import 'models.dart';

class Instantane {
  Instantane({
    required this.classesBrutes,
    required this.matieresBrutes,
    required this.chapitresBruts,
    required this.leconsBrutes,
    List<int>? classesTelechargees,
  }) : classesTelechargees = classesTelechargees ?? _classesPresentes(matieresBrutes, chapitresBruts);

  /// Instantané vide : aucune classe, aucun contenu (avant le premier téléchargement).
  factory Instantane.vide() => Instantane(
        classesBrutes: const [],
        matieresBrutes: const [],
        chapitresBruts: const [],
        leconsBrutes: const [],
        classesTelechargees: const [],
      );

  /// Toutes les classes du cursus, triées par le serveur.
  final List<Map<String, dynamic>> classesBrutes;

  /// Lignes de la vue `matieres_par_classe` des classes téléchargées, triées
  /// par nom à l'intérieur de chaque classe.
  final List<Map<String, dynamic>> matieresBrutes;

  /// Chapitres des classes téléchargées (avec `classe_id` et `matiere_id`),
  /// triés par numéro.
  final List<Map<String, dynamic>> chapitresBruts;

  /// Leçons publiées des classes téléchargées, complètes (exercices, contexte).
  final List<Map<String, dynamic>> leconsBrutes;

  /// Classes dont le contenu est présent dans cet instantané (D41). Une
  /// classe téléchargée mais sans aucun chapitre y figure quand même : on
  /// sait alors qu'elle est vide, au lieu de la redemander sans cesse.
  final List<int> classesTelechargees;

  /// Vrai si le contenu de la classe [classeId] est présent.
  bool contient(int classeId) => classesTelechargees.contains(classeId);

  /// Copie sans aucune leçon non publiée.
  ///
  /// Depuis la phase 4, un rédacteur connecté peut lire les leçons « à
  /// vérifier » (règle RLS). Le téléchargement demande déjà `statut =
  /// 'publiee'` au serveur ; ce filtre est le second garde-fou, côté
  /// téléphone : une leçon non publiée ne doit jamais entrer dans la copie
  /// locale, d'où elle s'afficherait aux élèves comme si elle l'était.
  /// Une ligne sans `statut` est gardée : les anciennes copies ne
  /// contenaient que des leçons publiées.
  Instantane seulementPublie() {
    bool publiee(Object? ligne) {
      final statut = (ligne as Map)['statut'];
      return statut == null || statut == 'publiee';
    }

    return Instantane(
      classesBrutes: classesBrutes,
      matieresBrutes: matieresBrutes,
      chapitresBruts: [
        for (final c in chapitresBruts)
          {
            ...c,
            if (c['lecons'] is List) 'lecons': [for (final l in c['lecons'] as List) if (publiee(l)) l],
          },
      ],
      leconsBrutes: [for (final l in leconsBrutes) if (publiee(l)) l],
      classesTelechargees: classesTelechargees,
    );
  }

  // --- Assemblage classe par classe (D41) ---

  /// Le contenu de la seule classe [classeId] (sans la liste des classes).
  ///
  /// Sert au serveur simulé des tests, et à vérifier qu'une classe peut être
  /// remplacée sans toucher aux autres. Une leçon appartient à la classe de
  /// son chapitre.
  Instantane pourClasse(int classeId) {
    final chapitres = [for (final c in chapitresBruts) if (_entier(c['classe_id']) == classeId) c];
    final idsChapitres = {for (final c in chapitres) _entier(c['id'])};
    return Instantane(
      classesBrutes: const [],
      matieresBrutes: [for (final m in matieresBrutes) if (_entier(m['classe_id']) == classeId) m],
      chapitresBruts: chapitres,
      leconsBrutes: [for (final l in leconsBrutes) if (idsChapitres.contains(_entier(l['chapitre_id']))) l],
      classesTelechargees: [classeId],
    );
  }

  /// Copie dont la liste des classes est remplacée par [classes] ; le
  /// contenu déjà téléchargé est gardé.
  Instantane avecClasses(List<Map<String, dynamic>> classes) => Instantane(
        classesBrutes: classes,
        matieresBrutes: matieresBrutes,
        chapitresBruts: chapitresBruts,
        leconsBrutes: leconsBrutes,
        classesTelechargees: classesTelechargees,
      );

  /// Copie où le contenu de la classe [classeId] est remplacé par celui de
  /// [partiel] (résultat d'un téléchargement de cette seule classe). Les
  /// autres classes ne bougent pas.
  ///
  /// Les lignes de la classe sont retirées puis celles de [partiel] ajoutées
  /// à la fin : chaque lecture filtre par classe, donc l'ordre du serveur à
  /// l'intérieur d'une classe est conservé.
  ///
  /// Limite connue : quand un programme sera partagé entre plusieurs séries
  /// (option B, D40), une même leçon pourra appartenir à plusieurs classes ;
  /// cette fusion devra alors raisonner par programme et non par classe.
  Instantane avecClasse(int classeId, Instantane partiel) {
    final anciensChapitres = {
      for (final c in chapitresBruts) if (_entier(c['classe_id']) == classeId) _entier(c['id']),
    };
    final nouvellesLecons = {for (final l in partiel.leconsBrutes) _entier(l['id'])};
    return Instantane(
      classesBrutes: classesBrutes,
      matieresBrutes: [
        for (final m in matieresBrutes) if (_entier(m['classe_id']) != classeId) m,
        ...partiel.matieresBrutes,
      ],
      chapitresBruts: [
        for (final c in chapitresBruts) if (_entier(c['classe_id']) != classeId) c,
        ...partiel.chapitresBruts,
      ],
      leconsBrutes: [
        for (final l in leconsBrutes)
          // Retire les leçons de l'ancienne version de la classe, et toute
          // leçon que le nouveau téléchargement apporte (pas de doublon si
          // une leçon a changé de chapitre).
          if (!anciensChapitres.contains(_entier(l['chapitre_id'])) && !nouvellesLecons.contains(_entier(l['id']))) l,
        ...partiel.leconsBrutes,
      ],
      classesTelechargees: {...classesTelechargees, classeId}.toList(),
    );
  }

  /// Copie réduite aux classes [ids] : les autres sont retirées, comme si
  /// elles n'avaient jamais été téléchargées. La liste de toutes les classes
  /// reste, et une leçon partagée (D42) reste tant qu'une de ses classes est
  /// gardée. Sert quand la place manque sur l'appareil (D48).
  Instantane seulementClasses(Set<int> ids) {
    final chapitres = [for (final c in chapitresBruts) if (ids.contains(_entier(c['classe_id']))) c];
    final idsChapitres = {for (final c in chapitres) _entier(c['id'])};
    return Instantane(
      classesBrutes: classesBrutes,
      matieresBrutes: [for (final m in matieresBrutes) if (ids.contains(_entier(m['classe_id']))) m],
      chapitresBruts: chapitres,
      leconsBrutes: [for (final l in leconsBrutes) if (idsChapitres.contains(_entier(l['chapitre_id']))) l],
      classesTelechargees: [for (final id in classesTelechargees) if (ids.contains(id)) id],
    );
  }

  // --- Lecture, comme les anciennes requêtes ---

  List<Classe> classes() => classesBrutes.map(Classe.fromJson).toList();

  List<MatiereDeClasse> matieres(int classeId) => matieresBrutes
      .where((m) => _entier(m['classe_id']) == classeId)
      .map(MatiereDeClasse.fromJson)
      .toList();

  List<Chapitre> chapitres({required int classeId, required int matiereId}) => chapitresBruts
      .where((c) => _entier(c['classe_id']) == classeId && _entier(c['matiere_id']) == matiereId)
      .map(Chapitre.fromJson)
      .toList();

  /// Toutes les leçons gardées, chacune avec ses classes (voir [lecon]).
  List<Lecon> lecons({int? classePreferee}) {
    final classes = _classesParChapitre();
    return [for (final l in leconsBrutes) Lecon.fromJson(_avecClasses(l, classes, classePreferee))];
  }

  /// Une leçon gardée, ou `null`.
  ///
  /// Depuis les programmes partagés (D42), un chapitre peut servir à
  /// plusieurs classes : la leçon reçoit la liste de ses classes gardées
  /// (`classes_ids`) et, pour l'affichage, le libellé de [classePreferee]
  /// (la classe consultée) si la leçon en fait partie, sinon celui de sa
  /// première classe.
  Lecon? lecon(int id, {int? classePreferee}) {
    for (final l in leconsBrutes) {
      if (_entier(l['id']) == id) return Lecon.fromJson(_avecClasses(l, _classesParChapitre(), classePreferee));
    }
    return null;
  }

  /// Pour chaque chapitre, les classes gardées où il figure, dans l'ordre
  /// du cursus (ordre de `classesBrutes`).
  Map<int, List<int>> _classesParChapitre() {
    final rang = {for (final (i, c) in classesBrutes.indexed) _entier(c['id']): i};
    final resultat = <int, List<int>>{};
    for (final c in chapitresBruts) {
      final classe = c['classe_id'];
      if (classe == null) continue;
      final liste = resultat.putIfAbsent(_entier(c['id']), () => []);
      if (!liste.contains(_entier(classe))) liste.add(_entier(classe));
    }
    for (final liste in resultat.values) {
      liste.sort((a, b) => (rang[a] ?? 1 << 20).compareTo(rang[b] ?? 1 << 20));
    }
    return resultat;
  }

  /// Copie de la ligne brute [l] avec `classes_ids` et le libellé de la
  /// classe à afficher dans `chapitres.classes`.
  Map<String, dynamic> _avecClasses(Map<String, dynamic> l, Map<int, List<int>> classesParChapitre, int? preferee) {
    final classes = classesParChapitre[_entier(l['chapitre_id'])] ?? const <int>[];
    if (classes.isEmpty) return l; // ancienne ligne : son libellé d'origine reste
    final choisie = preferee != null && classes.contains(preferee) ? preferee : classes.first;
    final libelle = classesBrutes.where((c) => _entier(c['id']) == choisie).firstOrNull?['libelle'];
    final chapitre = l['chapitres'];
    return {
      ...l,
      'classes_ids': classes,
      if (chapitre is Map && libelle != null)
        // Types explicites : la ligne peut venir du JSON relu (Map sans type).
        'chapitres': <String, dynamic>{
          ...Map<String, dynamic>.from(chapitre),
          'classes': <String, dynamic>{'libelle': libelle},
        },
    };
  }

  // --- Enregistrement sur l'appareil ---

  Map<String, Object?> toJson() => {
        'classes': classesBrutes,
        'matieres': matieresBrutes,
        'chapitres': chapitresBruts,
        'lecons': leconsBrutes,
        'classes_telechargees': classesTelechargees,
      };

  /// Relit un instantané enregistré. Lève une erreur si le format ne
  /// correspond pas (copie abîmée, ancienne version) : l'appelant l'ignore.
  ///
  /// Une copie d'avant D41 n'a pas `classes_telechargees` : elle contenait
  /// tout le contenu, donc les classes présentes dans ses matières et ses
  /// chapitres sont considérées comme téléchargées (et resteront à jour).
  factory Instantane.fromJson(Map<String, dynamic> json) => Instantane(
        classesBrutes: _lignes(json['classes']),
        matieresBrutes: _lignes(json['matieres']),
        chapitresBruts: _lignes(json['chapitres']),
        leconsBrutes: _lignes(json['lecons']),
        classesTelechargees: json['classes_telechargees'] == null
            ? null
            : [for (final v in json['classes_telechargees'] as List) _entier(v)],
      );

  static List<Map<String, dynamic>> _lignes(Object? v) =>
      (v as List).map((e) => Map<String, dynamic>.from(e as Map)).toList();

  /// Classes dont on trouve des matières ou des chapitres, dans l'ordre
  /// d'apparition (déduction pour les anciennes copies et les tests).
  static List<int> _classesPresentes(List<Map<String, dynamic>> matieres, List<Map<String, dynamic>> chapitres) =>
      {
        for (final m in matieres) _entier(m['classe_id']),
        for (final c in chapitres) _entier(c['classe_id']),
      }.toList();

  static int _entier(Object? v) => (v as num).toInt();
}
