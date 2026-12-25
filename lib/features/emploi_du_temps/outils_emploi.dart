// Outils d'affichage de l'emploi du temps (D44), purs et testés
// (test/features/emploi_du_temps_test.dart).

import '../../data/data.dart';

/// Heure « maintenant » de l'emploi du temps et de la carte « Aujourd'hui ».
///
/// Les tests la remplacent pour fixer le jour et l'heure (le résultat
/// dépendrait sinon du jour où l'on lance les tests), puis la remettent
/// avec `horlogeEmploi = DateTime.now` dans un `tearDown`. L'application
/// ne la modifie jamais.
DateTime Function() horlogeEmploi = DateTime.now;

/// Adresse de l'emploi du temps d'un enfant. Le prénom et la classe sont
/// dans l'adresse (paramètres d'URL) : l'écran s'affiche sans relire le
/// profil, même hors connexion, et l'adresse reste valable sur le web.
String adresseEmploiDuTemps({required int enfantId, required String prenom, required int classeId}) =>
    Uri(path: '/emploi-du-temps/$enfantId', queryParameters: {'prenom': prenom, 'classe': '$classeId'}).toString();

/// Adresse de la saisie de l'emploi du temps (parent).
String adresseSaisieEmploi({required int enfantId, required String prenom, required int classeId}) =>
    Uri(path: '/emploi-du-temps/$enfantId/modifier', queryParameters: {'prenom': prenom, 'classe': '$classeId'})
        .toString();

/// Nom affiché d'un cours : la matière de l'application, le libellé libre
/// (« EPS »), ou « Cours » pour une matière inconnue de la classe (profil
/// changé de classe depuis la saisie).
String nomCours(Creneau creneau, Map<int, MatiereDeClasse> matieres) {
  final matiere = creneau.matiereId == null ? null : matieres[creneau.matiereId];
  return matiere?.nom ?? creneau.libelle ?? 'Cours';
}

/// « 8h00 – 8h55 »
String plageHoraire(Creneau creneau) => '${creneau.debut.libelle} – ${creneau.fin.libelle}';

/// Phrase lue par le lecteur d'écran pour un cours :
/// « Lundi, de 8 heures à 8 heures 55, Français, Salle 07 ».
String libelleLecteurCours(Creneau creneau, String nom, {bool avecJour = true}) {
  final morceaux = [
    if (avecJour) libelleJour(creneau.jour),
    'de ${creneau.debut.libelleLecteur} à ${creneau.fin.libelleLecteur}',
    nom,
    if (creneau.note != null && creneau.note!.isNotEmpty) creneau.note!,
  ];
  return morceaux.join(', ');
}

/// Le cours que la carte « Aujourd'hui » met en avant pour [jour] (déjà
/// choisi par `prochainJourDeClasse`), et la phrase qui l'accompagne :
/// * aujourd'hui, pendant un cours : « En ce moment » ;
/// * aujourd'hui, avant un cours : « Ton prochain cours » ;
/// * un autre jour : « Ton premier cours ».
/// Suivent les cours d'après, s'il y en a : « Ensuite : SVT, Anglais ».
({Creneau cours, String phrase}) annonceCours(
  List<Creneau> creneaux,
  int jour,
  DateTime maintenant,
  Map<int, MatiereDeClasse> matieres,
) {
  final duJour = coursDuJour(creneaux, jour);
  final prochain = jour == maintenant.weekday ? prochainCours(creneaux, maintenant) : null;
  final cours = prochain ?? duJour.first;
  final moment = prochain == null
      ? 'Ton premier cours'
      : Heure.de(maintenant) < prochain.debut
          ? 'Ton prochain cours'
          : 'En ce moment';
  final suite = [for (final c in duJour.skip(duJour.indexOf(cours) + 1)) nomCours(c, matieres)];
  return (cours: cours, phrase: suite.isEmpty ? moment : '$moment. Ensuite : ${suite.join(', ')}');
}
