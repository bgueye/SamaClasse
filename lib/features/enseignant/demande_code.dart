// Entrée de l'espace enseignant (D50) : un code donné par SamaClasse, demandé
// une seule fois par appareil.

import 'package:flutter/material.dart';

import '../../core/app_scope.dart';
import '../../core/theme/couleurs.dart';
import '../../core/widgets/composants.dart';
import '../../core/widgets/etats.dart';
import '../../data/data.dart';

class DemandeCodeEnseignant extends StatefulWidget {
  const DemandeCodeEnseignant({super.key, required this.onAccorde});

  final VoidCallback onAccorde;

  @override
  State<DemandeCodeEnseignant> createState() => _DemandeCodeEnseignantState();
}

class _DemandeCodeEnseignantState extends State<DemandeCodeEnseignant> {
  final _champ = TextEditingController();
  bool _enCours = false;
  String? _erreur;

  @override
  void dispose() {
    _champ.dispose();
    super.dispose();
  }

  Future<void> _valider() async {
    if (_enCours) return;
    final code = nettoyerCodeEnseignant(_champ.text);
    if (!codeEnseignantComplet(code)) {
      setState(() => _erreur = 'Le code a 8 lettres et chiffres.');
      return;
    }
    setState(() {
      _enCours = true;
      _erreur = null;
    });
    final scope = AppScope.of(context);
    try {
      final bon = await scope.accesEnseignant.verifier(code);
      if (bon) await scope.preferences.accorderAccesEnseignant();
      if (!mounted) return;
      if (bon) {
        widget.onAccorde();
      } else {
        setState(() => _erreur = 'Ce code n’est pas le bon. Vérifiez-le, puis réessayez.');
      }
    } catch (e) {
      if (mounted) setState(() => _erreur = messageErreurAcces(e));
    } finally {
      if (mounted) setState(() => _enCours = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    // Téléphone d'enfant lié à un parent (D32) : pas même de champ.
    if (AppScope.of(context).compte.estAnonyme) {
      return const Column(
        children: [
          LienRetour(libelle: 'Retour'),
          Expanded(
            child: MessageVide(
              titre: 'Réservé aux enseignants',
              texte: 'Ce téléphone est lié au profil d’un élève.',
            ),
          ),
        ],
      );
    }
    return SingleChildScrollView(
      child: LargeurLecture(
        maxLargeur: 560,
        child: Padding(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 32),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const LienRetour(libelle: 'Retour'),
              const SizedBox(height: 4),
              Semantics(
                header: true,
                child: const Text(
                  'Espace enseignant',
                  style: TextStyle(fontSize: 27, height: 1.2, fontWeight: FontWeight.w700),
                ),
              ),
              const SizedBox(height: 8),
              const Text(
                'Cet espace est réservé aux enseignants. Saisissez le code que SamaClasse vous a donné. '
                'Il n’est demandé qu’une fois sur cet appareil.',
                style: TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
              ),
              const SizedBox(height: 24),
              TextField(
                controller: _champ,
                enabled: !_enCours,
                autocorrect: false,
                enableSuggestions: false,
                textCapitalization: TextCapitalization.characters,
                decoration: InputDecoration(
                  labelText: 'Code enseignant',
                  helperText: '8 lettres et chiffres',
                  errorText: _erreur,
                  errorMaxLines: 4,
                ),
                onSubmitted: (_) => _valider(),
              ),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: _enCours ? null : _valider,
                child: Text(_enCours ? 'Vérification…' : 'Valider le code'),
              ),
              const SizedBox(height: 24),
              const Text(
                'Vous êtes enseignant et vous n’avez pas de code\u00A0? Écrivez à contact@samaclasse.app.',
                style: TextStyle(fontSize: 16, height: 1.4, color: Couleurs.texteDoux),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
