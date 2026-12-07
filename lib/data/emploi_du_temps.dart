// Emploi du temps des enfants (D44, plan docs/PLAN_EMPLOI_DU_TEMPS.md).
//
// Le parent saisit la grille de chaque enfant ; le parent et le téléphone
// lié de l'enfant (D32) la consultent. Table `creneaux` : une ligne par cours
// (jour, heures, matière ou libellé libre, note courte). Jamais de photo, de
// nom d'école ni de nom de professeur : la donnée dit où se trouve un enfant
// à chaque heure, on en garde le moins possible.
//
// Ce fichier contient :
// * les modèles `Heure` et `Creneau` ;
// * la logique pure (cours du jour, prochain cours, horaires de la grille,
//   copie d'un jour, chevauchements, libellés), testée sans réseau ;
// * le service `EmploisDuTemps`, qui lit par le compte et garde la dernière
//   version sur l'appareil pour la consultation hors connexion.

import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'compte.dart';

// ---------------------------------------------------------------------------
// Modèles
// ---------------------------------------------------------------------------

/// Heure locale d'un cours, à la minute près, sans fuseau horaire : celle
/// écrite sur l'emploi du temps de l'école.
///
/// Pas de `TimeOfDay` de Flutter : il vit dans `material.dart`, et la
/// couche de données reste indépendante des widgets.
@immutable
class Heure implements Comparable<Heure> {
  const Heure(this.heures, this.minutes)
      : assert(heures >= 0 && heures < 24),
        assert(minutes >= 0 && minutes < 60);

  /// Depuis le texte de la base (`08:00:00`) ou d'un JSON (`08:00`).
  factory Heure.parse(String texte) {
    final morceaux = texte.split(':');
    if (morceaux.length < 2) throw FormatException('Heure illisible : $texte');
    return Heure(int.parse(morceaux[0]), int.parse(morceaux[1]));
  }

  /// L'heure d'un instant, sans les secondes.
  factory Heure.de(DateTime instant) => Heure(instant.hour, instant.minute);

  final int heures;
  final int minutes;

  /// Minutes écoulées depuis minuit : sert aux comparaisons.
  int get enMinutes => heures * 60 + minutes;

  /// Format envoyé à la base : `08:05`.
  String get pourBase => '${heures.toString().padLeft(2, '0')}:${minutes.toString().padLeft(2, '0')}';

  /// Format affiché : « 8h05 », comme sur les emplois du temps des écoles.
  String get libelle => '${heures}h${minutes.toString().padLeft(2, '0')}';

  /// Format lu par le lecteur d'écran : « 8 heures 5 », « 10 heures ».
  /// « 8h05 » serait lu lettre à lettre par certains lecteurs.
  String get libelleLecteur => minutes == 0 ? '$heures heures' : '$heures heures $minutes';

  @override
  int compareTo(Heure autre) => enMinutes.compareTo(autre.enMinutes);

  bool operator <(Heure autre) => enMinutes < autre.enMinutes;
  bool operator <=(Heure autre) => enMinutes <= autre.enMinutes;
  bool operator >(Heure autre) => enMinutes > autre.enMinutes;

  @override
  bool operator ==(Object other) => other is Heure && other.enMinutes == enMinutes;

  @override
  int get hashCode => enMinutes.hashCode;

  @override
  String toString() => libelle;
}

/// Un cours de l'emploi du temps : ligne de la table `creneaux`.
@immutable
class Creneau {
  const Creneau({
    required this.jour,
    required this.debut,
    required this.fin,
    this.matiereId,
    this.libelle,
    this.note,
  })  : assert(jour >= 1 && jour <= 7),
        assert(matiereId != null || libelle != null, 'Une case vide ne s’enregistre pas.');

  /// 1 = lundi … 7 = dimanche, comme `DateTime.weekday`.
  final int jour;
  final Heure debut;
  final Heure fin;

  /// Matière de l'application (lien vers ses leçons), ou `null` pour un
  /// cours « Autre » décrit par [libelle] (EPS, arabe).
  final int? matiereId;
  final String? libelle;

  /// « Salle 07 », « Tous les 15 jours ».
  final String? note;

  /// Le même cours à un autre jour (« Copier ce jour sur… »).
  Creneau versJour(int autreJour) =>
      Creneau(jour: autreJour, debut: debut, fin: fin, matiereId: matiereId, libelle: libelle, note: note);

  /// Lit une ligne de la base (`08:00:00`) ou de la copie locale (`08:00`).
  factory Creneau.fromJson(Map<String, dynamic> json) => Creneau(
        jour: (json['jour'] as num).toInt(),
        debut: Heure.parse(json['debut'] as String),
        fin: Heure.parse(json['fin'] as String),
        matiereId: (json['matiere_id'] as num?)?.toInt(),
        libelle: json['libelle'] as String?,
        note: json['note'] as String?,
      );

  /// Même forme que les éléments attendus par `enregistrer_emploi_du_temps`
  /// et que la copie locale.
  Map<String, Object?> toJson() => {
        'jour': jour,
        'debut': debut.pourBase,
        'fin': fin.pourBase,
        'matiere_id': matiereId,
        'libelle': libelle,
        'note': note,
      };

  @override
  bool operator ==(Object other) =>
      other is Creneau &&
      other.jour == jour &&
      other.debut == debut &&
      other.fin == fin &&
      other.matiereId == matiereId &&
      other.libelle == libelle &&
      other.note == note;

  @override
  int get hashCode => Object.hash(jour, debut, fin, matiereId, libelle, note);

  @override
  String toString() => 'Creneau($jour, $debut-$fin, ${matiereId ?? libelle})';
}

// ---------------------------------------------------------------------------
// Logique pure
// ---------------------------------------------------------------------------

/// Ordre d'affichage : par jour, puis par heure de début.
int _parJourPuisHeure(Creneau a, Creneau b) {
  final jour = a.jour.compareTo(b.jour);
  return jour != 0 ? jour : a.debut.compareTo(b.debut);
}

/// Les créneaux triés par jour puis par heure.
List<Creneau> trierCreneaux(Iterable<Creneau> creneaux) => creneaux.toList()..sort(_parJourPuisHeure);

/// Les cours de [jour], du premier au dernier.
List<Creneau> coursDuJour(Iterable<Creneau> creneaux, int jour) =>
    trierCreneaux(creneaux.where((c) => c.jour == jour));

/// Les jours qui ont au moins un cours, dans l'ordre de la semaine.
List<int> joursDeClasse(Iterable<Creneau> creneaux) => (creneaux.map((c) => c.jour).toSet().toList()..sort());

/// Le cours en cours ou le prochain cours de la journée de [maintenant] ;
/// `null` si la journée de cours est finie (ou s'il n'y a pas cours).
///
/// Un cours compte « en cours » jusqu'à sa dernière minute : à 8h30, le
/// cours de 8h00 à 8h55 est celui que la carte « Aujourd'hui » met en avant.
Creneau? prochainCours(Iterable<Creneau> creneaux, DateTime maintenant) {
  final heure = Heure.de(maintenant);
  for (final c in coursDuJour(creneaux, maintenant.weekday)) {
    if (heure < c.fin) return c;
  }
  return null;
}

/// Le jour à montrer sur la carte « Aujourd'hui » : aujourd'hui s'il reste
/// un cours, sinon le prochain jour qui a des cours (demain, lundi…), en
/// faisant le tour de la semaine. `null` si l'emploi du temps est vide.
int? prochainJourDeClasse(Iterable<Creneau> creneaux, DateTime maintenant) {
  final jours = joursDeClasse(creneaux);
  if (jours.isEmpty) return null;
  if (prochainCours(creneaux, maintenant) != null) return maintenant.weekday;
  for (var decalage = 1; decalage <= 7; decalage++) {
    final jour = (maintenant.weekday - 1 + decalage) % 7 + 1;
    if (jours.contains(jour)) return jour;
  }
  return null; // inatteignable : jours n'est pas vide
}

/// Un horaire de la grille de saisie (une ligne) : début et fin.
typedef Horaire = ({Heure debut, Heure fin});

/// Les horaires de l'école, déduits des créneaux : chaque couple (début,
/// fin) présent, sans doublon, du plus tôt au plus tard. C'est la liste des
/// lignes de la grille de saisie (pas de table à part, D44).
List<Horaire> horairesDe(Iterable<Creneau> creneaux) {
  final vus = <Horaire>{};
  for (final c in creneaux) {
    vus.add((debut: c.debut, fin: c.fin));
  }
  return vus.toList()
    ..sort((a, b) {
      final debut = a.debut.compareTo(b.debut);
      return debut != 0 ? debut : a.fin.compareTo(b.fin);
    });
}

/// Remplace les cours du jour [vers] par une copie de ceux du jour [de]
/// (« Copier ce jour sur… »). Les autres jours ne changent pas.
List<Creneau> copierJour(Iterable<Creneau> creneaux, {required int de, required int vers}) {
  if (de == vers) return trierCreneaux(creneaux);
  return trierCreneaux([
    for (final c in creneaux)
      if (c.jour != vers) c,
    for (final c in creneaux)
      if (c.jour == de) c.versJour(vers),
  ]);
}

/// Les paires de cours du même jour qui se recouvrent (le second commence
/// avant la fin du premier). Vide si la grille est cohérente. La saisie les
/// signale avant l'envoi : la base refuserait seulement deux cours qui
/// commencent à la même heure.
List<(Creneau, Creneau)> chevauchements(Iterable<Creneau> creneaux) {
  final tries = trierCreneaux(creneaux);
  final paires = <(Creneau, Creneau)>[];
  for (var i = 0; i < tries.length; i++) {
    for (var j = i + 1; j < tries.length && tries[j].jour == tries[i].jour; j++) {
      if (tries[j].debut < tries[i].fin) paires.add((tries[i], tries[j]));
    }
  }
  return paires;
}

/// Nom d'un jour : « Lundi » … « Dimanche ».
String libelleJour(int jour) => const [
      'Lundi',
      'Mardi',
      'Mercredi',
      'Jeudi',
      'Vendredi',
      'Samedi',
      'Dimanche',
    ][jour - 1];

/// Nom court d'un jour, pour les onglets : « Lun » … « Dim ».
String libelleJourCourt(int jour) => const ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'][jour - 1];

/// Le jour vu depuis [maintenant] : « Aujourd'hui », « Demain », ou son nom.
String libelleJourRelatif(int jour, DateTime maintenant) {
  if (jour == maintenant.weekday) return 'Aujourd’hui';
  if (jour == maintenant.weekday % 7 + 1) return 'Demain';
  return libelleJour(jour);
}

// ---------------------------------------------------------------------------
// Copie locale (consultation hors connexion)
// ---------------------------------------------------------------------------

/// Où la dernière version de chaque emploi du temps est gardée. Interface
/// pour la remplacer par un faux dans les tests.
abstract class StockageEmplois {
  Future<String?> lire(int enfantId);
  Future<void> ecrire(int enfantId, String texte);
}

class StockageEmploisLocal implements StockageEmplois {
  StockageEmploisLocal([SharedPreferencesAsync? stockage]) : _stockage = stockage ?? SharedPreferencesAsync();

  final SharedPreferencesAsync _stockage;

  // Une clé par enfant ; « v1 » permet de changer de format plus tard en
  // ignorant simplement les anciennes copies.
  static String _cle(int enfantId) => 'emploi_du_temps_v1_$enfantId';

  @override
  Future<String?> lire(int enfantId) => _stockage.getString(_cle(enfantId));

  @override
  Future<void> ecrire(int enfantId, String texte) => _stockage.setString(_cle(enfantId), texte);
}

/// Un emploi du temps lu : ses créneaux, et s'il vient de la copie locale
/// faute de réseau (l'écran le signale alors discrètement).
@immutable
class EmploiLu {
  const EmploiLu(this.creneaux, {this.horsLigne = false});

  final List<Creneau> creneaux;
  final bool horsLigne;

  bool get estVide => creneaux.isEmpty;
}

/// Deux cours se recouvrent : l'enregistrement est refusé avant l'envoi.
class ChevauchementCreneaux implements Exception {
  const ChevauchementCreneaux(this.paires);

  final List<(Creneau, Creneau)> paires;

  @override
  String toString() => 'ChevauchementCreneaux(${paires.length})';
}

String encoderCreneaux(List<Creneau> creneaux) => jsonEncode([for (final c in creneaux) c.toJson()]);

/// Lève une erreur si le texte n'est pas une liste de créneaux valide.
List<Creneau> decoderCreneaux(String texte) => [
      for (final ligne in jsonDecode(texte) as List) Creneau.fromJson(Map<String, dynamic>.from(ligne as Map)),
    ];

// ---------------------------------------------------------------------------
// Service
// ---------------------------------------------------------------------------

/// Lit et enregistre les emplois du temps, en gardant une copie sur
/// l'appareil.
///
/// Lecture : d'abord le réseau (par le compte, donc les règles RLS) ; en cas
/// d'échec, la dernière copie locale ; sans copie, l'erreur remonte à l'écran
/// (« Réessayer »). Enregistrement : réseau obligatoire, comme les profils.
class EmploisDuTemps {
  EmploisDuTemps({required this.compte, required this.stockage});

  final Compte compte;
  final StockageEmplois stockage;

  Future<EmploiLu> charger(int enfantId) async {
    try {
      final creneaux = trierCreneaux(await compte.emploiDuTemps(enfantId));
      await _garder(enfantId, creneaux);
      return EmploiLu(creneaux);
    } catch (erreur) {
      final copie = await copieLocale(enfantId);
      if (copie != null) return EmploiLu(copie, horsLigne: true);
      rethrow;
    }
  }

  /// La dernière copie gardée, sans réseau ; `null` s'il n'y en a pas (ou si
  /// elle est illisible). Sert à la carte « Aujourd'hui », qui s'affiche sans
  /// attendre.
  Future<List<Creneau>?> copieLocale(int enfantId) async {
    try {
      final texte = await stockage.lire(enfantId);
      return texte == null ? null : trierCreneaux(decoderCreneaux(texte));
    } catch (_) {
      return null;
    }
  }

  /// Remplace tout l'emploi du temps de l'enfant. Refuse avant l'envoi deux
  /// cours qui se recouvrent ([ChevauchementCreneaux]).
  Future<void> enregistrer(int enfantId, List<Creneau> creneaux) async {
    final paires = chevauchements(creneaux);
    if (paires.isNotEmpty) throw ChevauchementCreneaux(paires);
    final tries = trierCreneaux(creneaux);
    await compte.enregistrerEmploiDuTemps(enfantId, tries);
    await _garder(enfantId, tries);
  }

  Future<void> _garder(int enfantId, List<Creneau> creneaux) async {
    try {
      await stockage.ecrire(enfantId, encoderCreneaux(creneaux));
    } catch (_) {
      // Sans gravité : la copie sera refaite à la prochaine lecture réussie.
    }
  }
}
