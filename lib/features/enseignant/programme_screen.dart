// Écran « Programme d'histoire » (D49), ouvert depuis « Mes classes ».

import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../core/app_scope.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';
import 'programme_enseignant.dart';

class ProgrammeScreen extends StatefulWidget {
  const ProgrammeScreen({super.key, required this.matiereId, required this.classeId});

  final int? matiereId;

  /// Classe de l'enseignant ([ClasseEnseignee.id]), pas celle de la base.
  final int? classeId;

  @override
  State<ProgrammeScreen> createState() => _ProgrammeScreenState();
}

class _ProgrammeScreenState extends State<ProgrammeScreen> {
  Future<ProfilEnseignant?>? _lecture;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _lecture ??= AppScope.of(context).preferences.chargerEnseignant();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: FutureBuilder(
          future: _lecture,
          builder: (context, lecture) {
            if (lecture.connectionState != ConnectionState.done) return const Chargement();
            return ValueListenableBuilder(
              valueListenable: AppScope.of(context).preferences.enseignant,
              builder: (context, profil, _) => _contenu(profil),
            );
          },
        ),
      ),
    );
  }

  Widget _contenu(ProfilEnseignant? profil) {
    const retour = LienRetour(libelle: 'Mes classes');
    final matiere = profil?.matieres.where((m) => m.id == widget.matiereId).firstOrNull;
    final classe = profil?.classes.where((c) => c.id == widget.classeId).firstOrNull;
    if (profil == null || matiere == null || classe == null) {
      // Adresse ouverte sur un autre appareil : les classes n'y sont pas.
      return Column(
        children: [
          retour,
          Expanded(
            child: MessageVide(
              titre: 'Classe introuvable',
              texte: 'Vos classes sont gardées sur l’appareil où vous les avez ajoutées.',
              action: FilledButton(
                onPressed: () => context.push('/enseignant/reglages'),
                child: const Text('Choisir mes classes'),
              ),
            ),
          ),
        ],
      );
    }
    return SingleChildScrollView(
      child: LargeurLecture(
        maxLargeur: 960,
        child: Padding(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 32),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              retour,
              const SizedBox(height: 4),
              Semantics(
                header: true,
                child: Text(
                  titreProgramme(matiere.nom),
                  style: const TextStyle(fontSize: 26, height: 1.2, fontWeight: FontWeight.w700),
                ),
              ),
              const SizedBox(height: 14),
              ProgrammeEnseignant(profil: profil, matiere: matiere, classe: classe),
            ],
          ),
        ),
      ),
    );
  }
}
