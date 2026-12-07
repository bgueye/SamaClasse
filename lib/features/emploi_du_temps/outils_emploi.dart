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

/// Ce que la carte « Aujourd'hui » annonce en tête, pour [jour] (déjà
/// choisi par `prochainJourDeClasse`) :
/// * aujourd'hui, pendant un cours : « En ce moment : Français » ;
/// * aujourd'hui, avant un cours : « Prochain cours à 12h15 : Anglais » ;
/// * un autre jour : « Premier cours à 8h00 : Français ».
String annonceProchainCours(
  List<Creneau> creneaux,
  int jour,
  DateTime maintenant,
  Map<int, MatiereDeClasse> matieres,
) {
  if (jour == maintenant.weekday) {
    final prochain = prochainCours(creneaux, maintenant);
    if (prochain != null) {
      final nom = nomCours(prochain, matieres);
      return Heure.de(maintenant) < prochain.debut
          ? 'Prochain cours à ${prochain.debut.libelle} : $nom'
          : 'En ce moment : $nom';
    }
  }
  final premier = coursDuJour(creneaux, jour).first;
  return 'Premier cours à ${premier.debut.libelle} : ${nomCours(premier, matieres)}';
}
