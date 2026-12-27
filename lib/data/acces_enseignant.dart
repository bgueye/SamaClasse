// Code d'accès à l'espace enseignant (D50) : écarte les élèves, dont les
// lectures ne compteraient plus dans le suivi de leurs parents.
//
// Le code est vérifié par la base (`verifier_code_enseignant`) : il n'est
// écrit ni dans l'application ni dans le dépôt, qui est public.

import 'package:supabase_flutter/supabase_flutter.dart';

/// Vérification du code. Remplacée par un faux dans les tests.
abstract interface class AccesEnseignant {
  /// Vrai si [code] est le bon. Lève une erreur sans réseau ou après trop
  /// d'essais.
  Future<bool> verifier(String code);
}

class AccesEnseignantSupabase implements AccesEnseignant {
  const AccesEnseignantSupabase(this._client);

  final SupabaseClient _client;

  @override
  Future<bool> verifier(String code) =>
      _client.rpc<bool>('verifier_code_enseignant', params: {'p_code': code});
}

/// Le code sans tiret ni espace, en majuscules (la base fait de même).
String nettoyerCodeEnseignant(String saisie) =>
    saisie.toUpperCase().replaceAll(RegExp('[^A-Z0-9]'), '');

/// Un code a 8 signes : inutile de dépenser un essai pour moins.
bool codeEnseignantComplet(String code) => code.length == 8;

String messageErreurAcces(Object erreur) {
  if (erreur is PostgrestException) {
    return switch (erreur.code) {
      'P0001' => 'Trop d’essais. Réessayez dans une heure.',
      'P0002' => 'L’espace enseignant n’est pas encore ouvert. Réessayez plus tard.',
      '42501' => 'Ce téléphone est celui d’un élève.',
      _ => 'La vérification n’a pas marché. Réessayez dans un instant.',
    };
  }
  return 'Pas de connexion internet. Elle est nécessaire pour vérifier le code.';
}
