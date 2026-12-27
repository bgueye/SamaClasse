// Préférences gardées sur l'appareil : classe choisie, dernière leçon
// ouverte (pour « Tu en étais là »), leçons déjà ouvertes (pour « 6 lues
// sur 17 », D47), profil enfant utilisé sur ce téléphone (phase 2) et profil
// enseignant avec les chapitres faits en classe (D49). Rien
// n'est envoyé au serveur.

import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../../data/enseignant.dart';

class DerniereLecon {
  const DerniereLecon({
    required this.id,
    required this.titre,
    required this.matiere,
    required this.matiereSlug,
    required this.classe,
  });

  final int id;
  final String titre;
  final String matiere;
  final String? matiereSlug;
  final String classe;

  Map<String, Object?> toJson() => {
        'id': id,
        'titre': titre,
        'matiere': matiere,
        'matiere_slug': matiereSlug,
        'classe': classe,
      };

  factory DerniereLecon.fromJson(Map<String, dynamic> json) => DerniereLecon(
        id: (json['id'] as num).toInt(),
        titre: json['titre'] as String,
        matiere: json['matiere'] as String,
        matiereSlug: json['matiere_slug'] as String?,
        classe: json['classe'] as String,
      );
}

/// Profil enfant de ce téléphone.
///
/// Deux façons d'y arriver :
/// * « Utiliser sur ce téléphone » dans l'espace parents, compte parent
///   connecté sur ce téléphone (téléphone familial) ;
/// * liaison par un code du parent (D32) : le téléphone de l'enfant a une
///   session anonyme rattachée à ce seul profil ([lie] vrai).
///
/// Gardé localement pour l'afficher sans réseau (« Bonjour Awa ! ») et
/// rattacher les lectures et résultats au bon enfant (phase 3).
class EnfantActif {
  const EnfantActif({required this.id, required this.prenom, this.lie = false});

  final int id;
  final String prenom;

  /// Téléphone lié par un code (D32) plutôt que choisi par le parent connecté.
  final bool lie;

  EnfantActif avecPrenom(String prenom) => EnfantActif(id: id, prenom: prenom, lie: lie);

  Map<String, Object?> toJson() => {'id': id, 'prenom': prenom, if (lie) 'lie': true};

  factory EnfantActif.fromJson(Map<String, dynamic> json) => EnfantActif(
        id: (json['id'] as num).toInt(),
        prenom: json['prenom'] as String,
        lie: json['lie'] == true,
      );
}

class Preferences {
  Preferences([SharedPreferencesAsync? stockage]) : _stockage = stockage ?? SharedPreferencesAsync();

  final SharedPreferencesAsync _stockage;

  static const _cleClasse = 'classe_id';
  static const _cleDerniereLecon = 'derniere_lecon';
  static const _cleEnfantActif = 'enfant_actif';
  static const _cleLeconsLues = 'lecons_lues';
  static const _cleEnseignant = 'profil_enseignant';

  /// Les préférences ne doivent jamais bloquer l'application : en cas
  /// d'erreur du stockage, on fait comme s'il était vide.
  Future<int?> classeChoisie() async {
    try {
      return await _stockage.getInt(_cleClasse);
    } catch (_) {
      return null;
    }
  }

  Future<void> choisirClasse(int classeId) async {
    try {
      await _stockage.setInt(_cleClasse, classeId);
    } catch (_) {
      // Sans gravité : la préférence ne sera simplement pas retenue.
    }
  }

  Future<DerniereLecon?> derniereLecon() async {
    try {
      final texte = await _stockage.getString(_cleDerniereLecon);
      if (texte == null) return null;
      return DerniereLecon.fromJson(jsonDecode(texte) as Map<String, dynamic>);
    } catch (_) {
      return null;
    }
  }

  Future<void> memoriserLecon(DerniereLecon lecon) async {
    try {
      await _stockage.setString(_cleDerniereLecon, jsonEncode(lecon.toJson()));
    } catch (_) {
      // Sans gravité : la préférence ne sera simplement pas retenue.
    }
  }

  /// Une liste par profil enfant : sur un téléphone familial, les lectures
  /// d'Awa ne comptent pas pour Moussa.
  Future<String> _cleLues() async {
    final enfant = await enfantActif();
    return enfant == null ? _cleLeconsLues : '${_cleLeconsLues}_${enfant.id}';
  }

  /// Identifiants des leçons déjà ouvertes sur ce téléphone (D47).
  Future<Set<int>> leconsLues() async {
    try {
      final liste = await _stockage.getStringList(await _cleLues());
      return {for (final id in liste ?? const <String>[]) ?int.tryParse(id)};
    } catch (_) {
      return const {};
    }
  }

  Future<void> noterLeconLue(int leconId) async {
    try {
      final lues = await leconsLues();
      if (lues.contains(leconId)) return;
      await _stockage.setStringList(await _cleLues(), [for (final id in lues) '$id', '$leconId']);
    } catch (_) {
      // Sans gravité : la leçon ne sera simplement pas comptée.
    }
  }

  final _enseignant = ValueNotifier<ProfilEnseignant?>(null);
  Future<ProfilEnseignant?>? _lectureEnseignant;

  /// Profil enseignant (D49), `null` sans profil ou avant [chargerEnseignant].
  /// Écoutable : l'accueil, le programme et les réglages restent d'accord.
  ValueListenable<ProfilEnseignant?> get enseignant => _enseignant;

  /// Vrai quand l'application sert à l'enseignant : ses lectures ne comptent
  /// alors ni pour l'accueil élève ni pour le suivi d'un enfant.
  bool get modeEnseignant => enseignant.value?.actif ?? false;

  /// Lit le profil une seule fois ; ensuite, [enseignant] fait foi.
  Future<ProfilEnseignant?> chargerEnseignant() async {
    await (_lectureEnseignant ??= _lireEnseignant());
    return enseignant.value;
  }

  Future<ProfilEnseignant?> _lireEnseignant() async {
    try {
      final texte = await _stockage.getString(_cleEnseignant);
      if (texte != null) _enseignant.value = ProfilEnseignant.fromJson(jsonDecode(texte) as Map<String, dynamic>);
    } catch (_) {
      // Illisible : comme sans profil.
    }
    return _enseignant.value;
  }

  /// Garde [profil] ; `null` l'efface. Renvoie faux si l'appareil a refusé
  /// l'écriture : contrairement aux autres préférences, l'enseignant doit
  /// savoir que son avancement ne sera pas retenu.
  Future<bool> enregistrerEnseignant(ProfilEnseignant? profil) async {
    await chargerEnseignant();
    _enseignant.value = profil;
    try {
      if (profil == null) {
        await _stockage.remove(_cleEnseignant);
      } else {
        await _stockage.setString(_cleEnseignant, jsonEncode(profil.toJson()));
      }
      return true;
    } catch (_) {
      return false;
    }
  }

  /// Classe depuis laquelle l'enseignant vient d'ouvrir une leçon (en mémoire).
  int? classeEnseignee;

  /// La classe consultée : son libellé s'affiche (et s'imprime) pour une
  /// leçon commune à plusieurs séries (D42).
  Future<int?> classeConsultee() async =>
      (modeEnseignant ? classeEnseignee : null) ?? await classeChoisie();

  Future<EnfantActif?> enfantActif() async {
    try {
      final texte = await _stockage.getString(_cleEnfantActif);
      if (texte == null) return null;
      return EnfantActif.fromJson(jsonDecode(texte) as Map<String, dynamic>);
    } catch (_) {
      return null;
    }
  }

  /// Retient [enfant] comme profil de ce téléphone ; `null` l'oublie (à la
  /// déconnexion, ou quand le profil est supprimé), avec ses leçons lues.
  Future<void> choisirEnfant(EnfantActif? enfant) async {
    try {
      if (enfant == null) {
        final cle = await _cleLues();
        if (cle != _cleLeconsLues) await _stockage.remove(cle);
        await _stockage.remove(_cleEnfantActif);
      } else {
        await _stockage.setString(_cleEnfantActif, jsonEncode(enfant.toJson()));
      }
    } catch (_) {
      // Sans gravité : la préférence ne sera simplement pas retenue.
    }
  }
}
