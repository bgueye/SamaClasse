// Copie locale du contenu publié, gardée sur l'appareil (décision D16).
//
// Stockage : `shared_preferences`, déjà utilisé pour les préférences ; pas de
// nouvelle dépendance. Une seule entrée JSON, 1,3 à 1,7 million de caractères
// par classe complète au 26/12/2026. Sur le web, c'est le `localStorage` du
// navigateur, limité à environ 5 Mo : on y garde les classes qui tiennent
// (D48). Android et iOS n'ont pas cette limite.
// Comme pour `Preferences`, une erreur de stockage ne bloque jamais
// l'application : sans copie lisible, on fait comme s'il n'y en avait pas.

import 'dart:convert';

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:shared_preferences/shared_preferences.dart';

import 'instantane.dart';

/// Le contenu et la date à laquelle il a été téléchargé.
class CopieContenu {
  const CopieContenu({required this.contenu, required this.telechargeeLe});

  final Instantane contenu;
  final DateTime telechargeeLe;
}

/// Où la copie est gardée. Interface pour la remplacer dans les tests.
abstract interface class StockageCopie {
  /// La copie enregistrée, ou `null` s'il n'y en a pas (ou si elle est illisible).
  Future<CopieContenu?> lire();

  Future<void> ecrire(CopieContenu copie);
}

class CopieLocale implements StockageCopie {
  CopieLocale({
    SharedPreferencesAsync? stockage,
    int? limite = kIsWeb ? limiteWeb : null,
    Future<int?> Function()? classePreferee,
  })  : _stockage = stockage ?? SharedPreferencesAsync(),
        _limite = limite,
        _classePreferee = classePreferee;

  /// Taille maximale de la copie sur le web, en caractères enregistrés.
  /// Chrome accepte environ 5,2 millions de caractères pour tout le site : il
  /// reste ainsi de la place pour la session, le suivi et l'emploi du temps.
  static const limiteWeb = 4000000;

  final SharedPreferencesAsync _stockage;

  /// `null` : pas de limite connue d'avance (Android, iOS).
  final int? _limite;

  /// La classe consultée, gardée en dernier recours quand la place manque.
  final Future<int?> Function()? _classePreferee;

  /// Le numéro de version dans la clé permet de changer de format plus tard :
  /// une ancienne copie est alors simplement ignorée, puis remplacée.
  static const _cle = 'contenu_v1';

  @override
  Future<CopieContenu?> lire() async {
    try {
      final texte = await _stockage.getString(_cle);
      if (texte == null) return null;
      return decoderCopie(texte);
    } catch (_) {
      return null;
    }
  }

  @override
  Future<void> ecrire(CopieContenu copie) async {
    int? preferee;
    try {
      preferee = await _classePreferee?.call();
    } catch (_) {
      // Préférence illisible : seule la date de téléchargement compte.
    }
    // D'abord toutes les classes ; si ça ne tient pas, une de moins à chaque
    // essai. L'échec d'écriture compte aussi : Safari a moins de place que
    // Chrome, et rien ne permet de connaître sa limite à l'avance.
    final ordre = classesParPriorite(copie.contenu.classesTelechargees, preferee);
    var nombre = ordre.length;
    while (true) {
      final reduite = nombre == ordre.length
          ? copie
          : CopieContenu(
              contenu: copie.contenu.seulementClasses(ordre.take(nombre).toSet()),
              telechargeeLe: copie.telechargeeLe,
            );
      final texte = encoderCopie(reduite);
      final limite = _limite;
      // Avec une seule classe, on essaie toujours, même au-delà de la limite.
      final tropLong = limite != null && nombre > 1 && _tailleEnregistree(texte) > limite;
      if (!tropLong) {
        try {
          await _stockage.setString(_cle, texte);
          return;
        } catch (_) {
          // Sans gravité avec une seule classe : la copie sera simplement
          // retéléchargée au prochain lancement.
          if (nombre <= 1) return;
        }
      }
      nombre--;
    }
  }

  /// `shared_preferences` enregistre sur le web le texte encodé en JSON :
  /// chaque guillemet et chaque barre oblique inverse y prend deux places.
  static int _tailleEnregistree(String texte) {
    var taille = texte.length + 2;
    for (var i = 0; i < texte.length; i++) {
      final c = texte.codeUnitAt(i);
      if (c == 0x22 || c == 0x5C) taille++;
    }
    return taille;
  }
}

/// Les classes à garder en priorité quand la place manque : la classe
/// consultée, puis de la dernière téléchargée à la plus ancienne
/// ([telechargees] suit l'ordre de téléchargement).
List<int> classesParPriorite(List<int> telechargees, int? preferee) => [
      if (preferee != null && telechargees.contains(preferee)) preferee,
      for (final id in telechargees.reversed)
        if (id != preferee) id,
    ];

/// Format enregistré : `{"telechargee_le": "…", "contenu": {…}}`.
String encoderCopie(CopieContenu copie) => jsonEncode({
      'telechargee_le': copie.telechargeeLe.toIso8601String(),
      'contenu': copie.contenu.toJson(),
    });

/// Lève une erreur si le texte n'est pas une copie valide.
CopieContenu decoderCopie(String texte) {
  final json = jsonDecode(texte) as Map<String, dynamic>;
  return CopieContenu(
    contenu: Instantane.fromJson(json['contenu'] as Map<String, dynamic>),
    telechargeeLe: DateTime.parse(json['telechargee_le'] as String),
  );
}
