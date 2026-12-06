import 'package:flutter/painting.dart';

/// Couleur de protège-cahier de chaque matière (clé : `matieres.slug`).
/// Les sept premières viennent des maquettes. Une matière absente de la
/// table reçoit le gris par défaut : toute nouvelle matière en base doit y
/// être ajoutée (vérifié par test/core/matieres_test.dart).
const _couleursMatieres = <String, Color>{
  'histoire': Color(0xFFE07A1F),
  'geographie': Color(0xFF1C8C9E),
  'francais': Color(0xFFD62839),
  'svt': Color(0xFF5BA829),
  'sciences-physiques': Color(0xFF7048C2),
  'education-civique': Color(0xFFC99A00),
  'mathematiques': Color(0xFF2140C9),
  'anglais': Color(0xFFB8336A),
  'espagnol': Color(0xFF8C5A2B),
  'economie': Color(0xFF5D6B7A),
  // Terminale (D40, ajoutée le 06/12/2026) : vert forêt, entre la
  // géographie (bleu-vert) et la SVT (vert vif), plus sombre que les deux.
  'philosophie': Color(0xFF2E7D4F),
};

const _couleurParDefaut = Color(0xFF8A93A8);

Color couleurMatiere(String? slug) => _couleursMatieres[slug] ?? _couleurParDefaut;
