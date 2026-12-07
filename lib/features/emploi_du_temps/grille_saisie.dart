// Grille de saisie de l'emploi du temps (D44, étape 4) : l'état de l'écran
// « Modifier l'emploi du temps », hors des widgets pour être testé seul
// (test/features/saisie_emploi_test.dart).
//
// Le parent travaille en deux temps :
// 1. les horaires de l'école (lignes de la grille) et les jours de classe ;
// 2. le contenu de chaque case (jour × horaire) : une matière, un libellé
//    libre (« EPS »), ou rien (« Pas cours »), avec une note facultative.
// À l'enregistrement, seules les cases remplies des jours cochés deviennent
// des créneaux.

import '../../data/data.dart';

/// Contenu d'une case remplie : une matière de la classe ou un libellé libre,
/// et une note facultative (« Salle 07 »).
class ContenuCase {
  const ContenuCase({this.matiereId, this.libelle, this.note})
      : assert(matiereId != null || libelle != null, 'Une case remplie a une matière ou un libellé.');

  final int? matiereId;
  final String? libelle;
  final String? note;

  @override
  bool operator ==(Object other) =>
      other is ContenuCase && other.matiereId == matiereId && other.libelle == libelle && other.note == note;

  @override
  int get hashCode => Object.hash(matiereId, libelle, note);
}

/// Longueurs maximales, les mêmes que les contraintes de la table.
const longueurMaxLibelle = 30;
const longueurMaxNote = 40;

/// Jours proposés dans la saisie : du lundi au samedi (le samedi est
/// travaillé dans certaines écoles ; le dimanche, jamais vu).
const joursProposes = [1, 2, 3, 4, 5, 6];

/// Pourquoi un horaire est refusé (message affiché tel quel).
String? erreurHoraire(Horaire horaire, List<Horaire> existants, {Horaire? remplace}) {
  if (!(horaire.debut < horaire.fin)) return 'L’heure de fin doit être après l’heure de début.';
  for (final h in existants) {
    if (h == remplace) continue;
    if (h.debut == horaire.debut && h.fin == horaire.fin) return 'Cet horaire existe déjà.';
  }
  return null;
}

/// Horaire proposé par « Ajouter un horaire » : il commence à la fin du
/// dernier (les cours s'enchaînent souvent) et dure 55 minutes, comme sur
/// beaucoup d'emplois du temps ; 8h00 – 8h55 pour le premier.
Horaire horaireSuivant(List<Horaire> horaires) {
  if (horaires.isEmpty) return (debut: const Heure(8, 0), fin: const Heure(8, 55));
  final debut = horaires.last.fin;
  final fin = debut.enMinutes + 55;
  // Pas au-delà de 23h55 : le parent ajustera.
  final finBornee = fin >= 24 * 60 ? const Heure(23, 55) : Heure(fin ~/ 60, fin % 60);
  return (debut: debut, fin: finBornee);
}

/// État de la saisie. Mutable : l'écran appelle une méthode puis `setState`.
class GrilleSaisie {
  GrilleSaisie._(this._horaires, this._jours, this._cases, this._initiaux);

  /// Grille d'un emploi du temps existant (ou vide : du lundi au vendredi,
  /// sans horaire).
  factory GrilleSaisie.depuis(List<Creneau> creneaux) {
    final cases = <(int, Horaire), ContenuCase>{
      for (final c in creneaux)
        (c.jour, (debut: c.debut, fin: c.fin)): ContenuCase(matiereId: c.matiereId, libelle: c.libelle, note: c.note),
    };
    final jours = creneaux.isEmpty ? {1, 2, 3, 4, 5} : joursDeClasse(creneaux).toSet();
    return GrilleSaisie._(horairesDe(creneaux), jours, cases, trierCreneaux(creneaux));
  }

  final List<Horaire> _horaires;
  final Set<int> _jours;
  final Map<(int, Horaire), ContenuCase> _cases;
  final List<Creneau> _initiaux;

  /// Lignes de la grille, du plus tôt au plus tard.
  List<Horaire> get horaires => List.unmodifiable(_horaires);

  /// Jours de classe cochés, dans l'ordre de la semaine.
  List<int> get jours => _jours.toList()..sort();

  ContenuCase? caseDe(int jour, Horaire horaire) => _cases[(jour, horaire)];

  /// Nombre de cours remplis pour [jour].
  int coursDuJourRemplis(int jour) => _horaires.where((h) => _cases.containsKey((jour, h))).length;

  /// Les créneaux à enregistrer : cases remplies des jours cochés, sur des
  /// horaires encore présents.
  List<Creneau> versCreneaux() => trierCreneaux([
        for (final MapEntry(key: (jour, h), value: contenu) in _cases.entries)
          if (_jours.contains(jour) && _horaires.contains(h))
            Creneau(
              jour: jour,
              debut: h.debut,
              fin: h.fin,
              matiereId: contenu.matiereId,
              libelle: contenu.libelle,
              note: contenu.note,
            ),
      ]);

  /// Quelque chose a changé depuis l'ouverture (pour « Quitter sans
  /// enregistrer ? » et le bouton « Enregistrer »).
  bool get modifiee {
    final actuels = versCreneaux();
    if (actuels.length != _initiaux.length) return true;
    for (var i = 0; i < actuels.length; i++) {
      if (actuels[i] != _initiaux[i]) return true;
    }
    return false;
  }

  // --- Étape 1 : horaires et jours ---

  void _trier() => _horaires.sort((a, b) {
        final debut = a.debut.compareTo(b.debut);
        return debut != 0 ? debut : a.fin.compareTo(b.fin);
      });

  /// Ajoute un horaire ; rend le message d'erreur s'il est refusé.
  String? ajouterHoraire(Horaire horaire) {
    final erreur = erreurHoraire(horaire, _horaires);
    if (erreur != null) return erreur;
    _horaires.add(horaire);
    _trier();
    return null;
  }

  /// Change les heures d'un horaire ; ses cases suivent.
  String? modifierHoraire(Horaire ancien, Horaire nouveau) {
    if (ancien == nouveau) return null;
    final erreur = erreurHoraire(nouveau, _horaires, remplace: ancien);
    if (erreur != null) return erreur;
    _horaires[_horaires.indexOf(ancien)] = nouveau;
    _trier();
    for (final jour in joursProposes) {
      final contenu = _cases.remove((jour, ancien));
      if (contenu != null) _cases[(jour, nouveau)] = contenu;
    }
    return null;
  }

  /// Retire un horaire et ses cases.
  void retirerHoraire(Horaire horaire) {
    _horaires.remove(horaire);
    _cases.removeWhere((cle, _) => cle.$2 == horaire);
  }

  /// Nombre de cours remplis sur un horaire (confirmation avant de le retirer).
  int coursSurHoraire(Horaire horaire) => _cases.keys.where((cle) => cle.$2 == horaire).length;

  /// Coche ou décoche un jour. Décocher garde ses cases jusqu'à
  /// l'enregistrement (on peut se raviser), mais elles ne sont pas envoyées.
  void basculerJour(int jour) {
    if (!_jours.remove(jour)) _jours.add(jour);
  }

  // --- Étape 2 : les cours ---

  /// Remplit (ou vide, avec `null`) une case.
  void definirCase(int jour, Horaire horaire, ContenuCase? contenu) {
    if (contenu == null) {
      _cases.remove((jour, horaire));
    } else {
      _cases[(jour, horaire)] = contenu;
    }
  }

  /// « Copier ce jour sur… » : les cases de [de] remplacent celles de
  /// chaque jour de [vers].
  void copierJour(int de, Iterable<int> vers) {
    for (final jour in vers) {
      if (jour == de) continue;
      viderJour(jour);
      for (final h in _horaires) {
        final contenu = _cases[(de, h)];
        if (contenu != null) _cases[(jour, h)] = contenu;
      }
    }
  }

  void viderJour(int jour) => _cases.removeWhere((cle, _) => cle.$1 == jour);
}

/// Message qui décrit les chevauchements avant l'envoi : « Lundi : 8h00 –
/// 9h55 et 9h00 – 10h00 se recouvrent. »
String messageChevauchements(List<(Creneau, Creneau)> paires) => [
      for (final (a, b) in paires)
        '${libelleJour(a.jour)} : ${a.debut.libelle} – ${a.fin.libelle} et '
            '${b.debut.libelle} – ${b.fin.libelle} se recouvrent.',
    ].join('\n');

/// Nettoie une saisie de texte libre : espaces en trop retirés, `null` si
/// vide, coupée à [longueurMax] caractères.
String? texteNettoye(String? saisie, int longueurMax) {
  final t = (saisie ?? '').trim().replaceAll(RegExp(r'\s+'), ' ');
  if (t.isEmpty) return null;
  return t.length > longueurMax ? t.substring(0, longueurMax) : t;
}
