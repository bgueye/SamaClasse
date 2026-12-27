// Profil enseignant sans compte (D49) : les matières et les classes d'un
// enseignant, et les chapitres faits dans chacune.
//
// Tout reste sur l'appareil : rien n'est envoyé, rien n'est ajouté à la base.
// Ce fichier ne contient que des données et des fonctions pures ; la lecture
// et l'écriture sont dans `Preferences`.

import 'package:flutter/foundation.dart';

import 'models.dart';

/// Une matière enseignée. Le nom et le slug sont gardés avec l'identifiant :
/// l'accueil s'affiche sans attendre le contenu des classes.
@immutable
class MatiereEnseignee {
  const MatiereEnseignee({required this.id, required this.slug, required this.nom});

  final int id;
  final String slug;
  final String nom;

  Map<String, Object?> toJson() => {'id': id, 'slug': slug, 'nom': nom};

  factory MatiereEnseignee.fromJson(Map<String, dynamic> json) => MatiereEnseignee(
        id: (json['id'] as num).toInt(),
        slug: json['slug'] as String,
        nom: json['nom'] as String,
      );
}

/// Une classe réelle de l'enseignant (« 6ème A »). Deux classes du même
/// niveau suivent le même programme ([classeId]) mais n'avancent pas au même
/// rythme : chacune a ses propres [faites].
@immutable
class ClasseEnseignee {
  const ClasseEnseignee({required this.id, required this.classeId, required this.nom, this.faites = const {}});

  /// Identifiant propre à l'appareil, sans rapport avec la base.
  final int id;

  /// La classe du programme (table `classes`).
  final int classeId;
  final String nom;

  /// Chapitres faits en classe et leur date. Par chapitre et non par leçon :
  /// l'enseignant peut cocher un chapitre qui n'a pas encore de leçon ici, et
  /// une leçon republiée ne fait rien perdre.
  final Map<int, DateTime> faites;

  ClasseEnseignee copyWith({String? nom, Map<int, DateTime>? faites}) =>
      ClasseEnseignee(id: id, classeId: classeId, nom: nom ?? this.nom, faites: faites ?? this.faites);

  Map<String, Object?> toJson() => {
        'id': id,
        'classe_id': classeId,
        'nom': nom,
        'faites': {for (final MapEntry(:key, :value) in faites.entries) '$key': value.toIso8601String()},
      };

  factory ClasseEnseignee.fromJson(Map<String, dynamic> json) => ClasseEnseignee(
        id: (json['id'] as num).toInt(),
        classeId: (json['classe_id'] as num).toInt(),
        nom: json['nom'] as String,
        faites: {
          for (final MapEntry(:key, :value) in ((json['faites'] as Map?) ?? const {}).entries)
            int.parse(key as String): DateTime.parse(value as String),
        },
      );
}

@immutable
class ProfilEnseignant {
  const ProfilEnseignant({required this.matieres, required this.classes, this.actif = true});

  final List<MatiereEnseignee> matieres;
  final List<ClasseEnseignee> classes;

  /// Vrai : l'application s'ouvre sur « Mes classes ». Faux : l'enseignant
  /// regarde l'application comme un élève ; son avancement est gardé.
  final bool actif;

  ProfilEnseignant copyWith({List<ClasseEnseignee>? classes, bool? actif}) =>
      ProfilEnseignant(matieres: matieres, classes: classes ?? this.classes, actif: actif ?? this.actif);

  /// Note le chapitre fait le [date] dans la classe [id] ; `null` le décoche.
  ProfilEnseignant noter({required int id, required int chapitreId, required DateTime? date}) => copyWith(
        classes: [
          for (final c in classes)
            if (c.id != id)
              c
            else
              c.copyWith(faites: {
                for (final e in c.faites.entries)
                  if (e.key != chapitreId) e.key: e.value,
                chapitreId: ?date,
              }),
        ],
      );

  Map<String, Object?> toJson() => {
        'actif': actif,
        'matieres': [for (final m in matieres) m.toJson()],
        'classes': [for (final c in classes) c.toJson()],
      };

  factory ProfilEnseignant.fromJson(Map<String, dynamic> json) => ProfilEnseignant(
        actif: json['actif'] != false,
        matieres: [
          for (final m in json['matieres'] as List) MatiereEnseignee.fromJson(m as Map<String, dynamic>),
        ],
        classes: [
          for (final c in json['classes'] as List) ClasseEnseignee.fromJson(c as Map<String, dynamic>),
        ],
      );
}

/// Le premier chapitre pas encore fait, dans l'ordre du programme ; `null`
/// quand tout est fait. Un chapitre sauté reste donc proposé.
Chapitre? prochainChapitre(Iterable<Chapitre> chapitres, Map<int, DateTime> faites) =>
    chapitres.where((c) => !faites.containsKey(c.id)).firstOrNull;

int nombreFaits(Iterable<Chapitre> chapitres, Map<int, DateTime> faites) =>
    chapitres.where((c) => faites.containsKey(c.id)).length;

/// Le titre que l'enseignant retrouvera dans la leçon ; celui du programme
/// quand le chapitre a plusieurs leçons ou aucune.
String titreAffiche(Chapitre c) => c.lecons.length == 1 ? c.lecons.single.titre : c.titre;

/// Nom proposé pour une nouvelle classe : « 6ème », puis « 6ème B », « 6ème C ».
String nomPropose(String libelle, Iterable<String> dejaPris) {
  if (!dejaPris.contains(libelle)) return libelle;
  for (var i = 1; i < 26; i++) {
    final nom = '$libelle ${String.fromCharCode(65 + i)}';
    if (!dejaPris.contains(nom)) return nom;
  }
  return libelle;
}

const _mois = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];

/// « 10 déc. », « 1er mars ».
String dateCourte(DateTime d) => '${d.day == 1 ? '1er' : d.day} ${_mois[d.month - 1]}';

/// « Programme d’histoire », « Programme de SVT », « Programme de français ».
String titreProgramme(String matiere) {
  // Un sigle garde ses majuscules.
  final nom = matiere == matiere.toUpperCase() ? matiere : matiere.toLowerCase();
  final elision = nom != matiere.toUpperCase() && RegExp('^[aeiouyhéèêàâîô]').hasMatch(nom);
  return 'Programme ${elision ? 'd’' : 'de '}$nom';
}
