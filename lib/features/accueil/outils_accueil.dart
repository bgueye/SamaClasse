// Outils de l'accueil (D47), purs et testés (test/features/accueil_test.dart).

import '../../data/data.dart';

/// Ordre des cahiers à l'accueil : les matières les plus travaillées
/// d'abord, toujours à la même place d'une classe à l'autre. L'élève retrouve
/// son cahier sans relire la liste, ce que l'ordre alphabétique (où tout se
/// décale dès qu'une matière s'ajoute) ne permet pas.
const _ordreMatieres = [
  'mathematiques',
  'francais',
  'philosophie',
  'histoire',
  'geographie',
  'svt',
  'sciences-physiques',
  'anglais',
  'espagnol',
  'economie',
  'education-civique',
];

/// Range [matieres] dans l'ordre de l'accueil. Une matière inconnue de la
/// liste (ajoutée plus tard en base) va à la fin, dans l'ordre reçu.
List<MatiereDeClasse> ordonnerMatieres(List<MatiereDeClasse> matieres) {
  int rang(MatiereDeClasse m) {
    final i = _ordreMatieres.indexOf(m.slug);
    return i < 0 ? _ordreMatieres.length : i;
  }

  // `List.sort` ne garantit pas de garder l'ordre des ex æquo : la position
  // de départ départage.
  final indexees = matieres.indexed.toList()
    ..sort((a, b) {
      final parRang = rang(a.$2).compareTo(rang(b.$2));
      return parRang != 0 ? parRang : a.$1.compareTo(b.$1);
    });
  return [for (final (_, m) in indexees) m];
}

/// Texte de l'étiquette d'un cahier : « 6 lues sur 17 », « 17 leçons » tant
/// que rien n'est lu, « Pas encore de leçon ».
String detailCahier(MatiereDeClasse m, {int lues = 0}) {
  if (m.nbLecons == 0) return 'Pas encore de leçon';
  if (lues == 0) return m.nbLecons == 1 ? '1 leçon' : '${m.nbLecons} leçons';
  return '$lues ${lues == 1 ? 'lue' : 'lues'} sur ${m.nbLecons}';
}

/// Nombre de leçons de [chapitres] présentes dans [lues]. Un ensemble :
/// une leçon n'est comptée qu'une fois.
int compterLues(Iterable<Chapitre> chapitres, Set<int> lues) => {
      for (final c in chapitres)
        for (final l in c.lecons)
          if (lues.contains(l.id)) l.id,
    }.length;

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
