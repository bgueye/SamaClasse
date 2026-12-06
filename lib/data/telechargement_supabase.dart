// Téléchargement du contenu publié depuis Supabase, classe par classe (D41).
//
// Avant D41, tout le contenu partait en quatre requêtes (environ 50 Ko pour
// deux classes). Avec tout le cursus (D40), on télécharge :
//   - la liste des classes, toujours (quelques lignes) ;
//   - le contenu d'une classe (matières, chapitres, leçons publiées) quand
//     l'élève l'ouvre, puis à chaque synchronisation tant qu'elle est gardée.
//
// Colonnes nommées une à une plutôt que `*` : les données de rédaction
// (`chapitres.remarque`, `lecons.points_a_verifier`, `lecons.artefact_url`)
// ne sont ni téléchargées ni gardées sur les téléphones des élèves
// (BASE_DE_DONNEES.md, « Données de travail interdites à l'affichage »).
//
// Limite : PostgREST renvoie au plus 1 000 lignes par requête (réglage par
// défaut de Supabase). Par classe, on reste loin en dessous (une centaine de
// chapitres).

import 'package:supabase_flutter/supabase_flutter.dart';

import 'instantane.dart';

/// Source du contenu. Interface pour pouvoir la remplacer dans les tests.
abstract interface class SourceContenu {
  /// Toutes les classes du cursus (lignes brutes), dans l'ordre du cursus,
  /// les séries d'une même année rangées par libellé (D40).
  Future<List<Map<String, dynamic>>> telechargerClasses();

  /// Le contenu publié d'une seule classe, sans la liste des classes
  /// (`classesBrutes` vide, `classesTelechargees` = `[classeId]`).
  Future<Instantane> telechargerClasse(int classeId);

  /// La classe d'une leçon publiée, ou `null` si la leçon n'existe pas ou
  /// n'est pas publiée. Sert à ouvrir un lien vers une leçon d'une classe
  /// pas encore téléchargée (« Envoyer cette leçon »).
  Future<int?> classeDeLecon(int leconId);
}

class TelechargementSupabase implements SourceContenu {
  TelechargementSupabase(this._db);

  final SupabaseClient _db;

  // `indice` : « Voir un indice » avant le corrigé (D39), facultatif.
  static const _colonnesExercice = 'id, ordre, niveau, type, enonce, donnees, reponse, corrige, indice';

  @override
  Future<List<Map<String, dynamic>>> telechargerClasses() =>
      // Second tri par libellé : les séries d'une même année ont le même
      // `ordre` (D40) ; sans lui, leur ordre d'affichage changerait d'une
      // synchronisation à l'autre.
      _db.from('classes').select('id, code, libelle, cycle, ordre').order('ordre').order('libelle');

  @override
  Future<Instantane> telechargerClasse(int classeId) async {
    // Future.wait plutôt que `(…).wait` : en cas d'échec, on récupère l'erreur
    // d'origine (réseau, RLS…) et non une ParallelWaitError qui la cache.
    final resultats = await Future.wait<List<Map<String, dynamic>>>([
      _db
          .from('matieres_par_classe')
          .select('classe_id, matiere_id, slug, nom, nb_chapitres, nb_lecons')
          .eq('classe_id', classeId)
          .order('nom'),
      _db
          .from('chapitres')
          .select('id, classe_id, matiere_id, numero, titre, partie, statut, '
              'lecons(id, numero, titre, statut, exercices(count))')
          .eq('classe_id', classeId)
          // Leçons publiées seulement, même pour un rédacteur connecté (qui
          // peut lire les autres depuis la phase 4).
          .eq('lecons.statut', 'publiee')
          .order('numero')
          .order('numero', referencedTable: 'lecons'),
      // Filtre explicite : les règles RLS laissent un rédacteur connecté
      // lire aussi les leçons non publiées (phase 4).
      // `chapitres!inner` : jointure interne, pour ne garder que les leçons
      // dont le chapitre est dans la classe demandée.
      _db
          .from('lecons')
          .select('id, chapitre_id, numero, titre, date_cours, objectifs, introduction, corps, '
              // script_audio et script_retenir : « Écouter la leçon » et
              // « Écouter l'essentiel », gardés hors connexion avec le reste
              // de la leçon (lignes brutes de l'Instantane).
              'a_retenir, script_audio, script_retenir, statut, exercices($_colonnesExercice), '
              'chapitres!inner(classe_id, titre, partie, classes(libelle), matieres(nom, slug))')
          .eq('statut', 'publiee')
          .eq('chapitres.classe_id', classeId)
          .order('ordre', referencedTable: 'exercices'),
    ]);

    // Second garde-fou côté téléphone (voir Instantane.seulementPublie).
    return Instantane(
      classesBrutes: const [],
      matieresBrutes: resultats[0],
      chapitresBruts: resultats[1],
      leconsBrutes: resultats[2],
      classesTelechargees: [classeId],
    ).seulementPublie();
  }

  @override
  Future<int?> classeDeLecon(int leconId) async {
    final ligne = await _db
        .from('lecons')
        .select('chapitres(classe_id)')
        .eq('id', leconId)
        // Même règle que le contenu : une leçon non publiée n'existe pas
        // pour les élèves, même si un rédacteur est connecté.
        .eq('statut', 'publiee')
        .maybeSingle();
    final classe = (ligne?['chapitres'] as Map?)?['classe_id'];
    return classe == null ? null : (classe as num).toInt();
  }
}
