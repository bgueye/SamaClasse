// Recherche d'une leçon dans sa classe (D47) : logique pure, sans réseau,
// testée dans test/features/recherche_test.dart.

import '../../data/data.dart';

/// Une leçon publiée, avec ce qu'il faut pour la trouver et l'afficher.
class EntreeRecherche {
  EntreeRecherche({required this.lecon, required this.matiere, required String chapitre})
      : _motsTitre = motsDe(lecon.titre),
        _motsAutour = [...motsDe(chapitre), ...motsDe(matiere.nom)];

  final LeconResume lecon;
  final MatiereDeClasse matiere;
  final List<String> _motsTitre;

  /// Chapitre et matière : « histoire traite » trouve les leçons d'histoire.
  final List<String> _motsAutour;
}

const _sansAccent = {
  'à': 'a', 'á': 'a', 'â': 'a', 'ä': 'a', 'ã': 'a', 'ç': 'c', 'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e', //
  'í': 'i', 'î': 'i', 'ï': 'i', 'ñ': 'n', 'ó': 'o', 'ô': 'o', 'ö': 'o', 'ù': 'u', 'ú': 'u', 'û': 'u', //
  'ü': 'u', 'ÿ': 'y', 'œ': 'oe', 'æ': 'ae',
};

/// Mots trop courants pour aider : « la traite au Sénégal » cherche
/// « traite » et « senegal ».
const _motsVides = {
  'le', 'la', 'les', 'l', 'de', 'des', 'du', 'd', 'un', 'une', 'et', 'en', 'au', 'aux', 'a', 'sur', 'dans', //
};

/// Les mots de [texte], en minuscules, sans accents ni ponctuation, et sans
/// la marque du pluriel : « Triangles » et « triangle » se trouvent.
List<String> motsDe(String texte) {
  final simple = texte.toLowerCase().split('').map((c) => _sansAccent[c] ?? c).join();
  return [
    for (final mot in simple.split(RegExp('[^a-z0-9]+')))
      if (mot.isNotEmpty) mot.length > 3 && (mot.endsWith('s') || mot.endsWith('x')) ? mot.substring(0, mot.length - 1) : mot,
  ];
}

/// Les leçons qui contiennent tous les mots de [demande] (un début de mot
/// suffit : les résultats arrivent pendant la frappe). D'abord celles dont
/// le titre suffit, puis celles trouvées par leur chapitre ou leur matière ;
/// à égalité, l'ordre du programme.
List<EntreeRecherche> chercherLecons(List<EntreeRecherche> entrees, String demande) {
  final tous = motsDe(demande);
  final utiles = tous.where((m) => !_motsVides.contains(m)).toList();
  final mots = utiles.isEmpty ? tous : utiles;
  if (mots.isEmpty) return const [];
  final parTitre = <EntreeRecherche>[];
  final autour = <EntreeRecherche>[];
  for (final e in entrees) {
    bool dans(List<String> liste, String mot) => liste.any((m) => m.startsWith(mot));
    if (mots.every((m) => dans(e._motsTitre, m))) {
      parTitre.add(e);
    } else if (mots.every((m) => dans(e._motsTitre, m) || dans(e._motsAutour, m))) {
      autour.add(e);
    }
  }
  return [...parTitre, ...autour];
}

/// « Histoire, 5 exercices » ; la matière seule si le nombre est inconnu.
String detailResultat(EntreeRecherche e) => switch (e.lecon.nbExercices) {
      null || 0 => e.matiere.nom,
      1 => '${e.matiere.nom}, 1 exercice',
      final n => '${e.matiere.nom}, $n exercices',
    };
