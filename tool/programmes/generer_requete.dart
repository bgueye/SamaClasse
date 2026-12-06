// Génère la requête SQL d'ajout d'une classe et de son programme à partir
// d'un brouillon relu par Bocar (`contenu/programmes/<classe>.md`, D40).
//
// Pourquoi un outil plutôt qu'une requête écrite à la main : les titres de
// chapitres sont recopiés exactement depuis le brouillon validé (aucune
// faute de frappe possible entre la relecture et la base), et l'outil
// resservira pour chaque nouvelle classe.
//
// Lancer :
//   dart run tool/programmes/generer_requete.dart contenu/programmes/3eme.md \
//     --code 3e --libelle 3ème --cycle moyen --ordre 10 > requete.sql
//
// Ce que le brouillon doit contenir :
//   - une section par matière : `## <Nom de la matière> : N chapitres, `<statut>` (<Source>)`
//     où <Source> est un mot-clé de `_sourcesConnues` ou `Nomad` (source nouvelle) ;
//   - sous chaque section, un tableau `| N° | Partie | Titre |` ;
//   - pour une matière dont le programme est celui d'une autre classe (D42) :
//     `## <Nom de la matière> : partagé avec « <Libellé de l'autre classe> »`.
//     Le programme existant « <Matière>, <autre> » est renommé (« <Matière>,
//     Seconde L et S ») et relié à la nouvelle classe ; ses chapitres et ses
//     leçons servent alors aux deux classes ;
//   - pour une source nouvelle, une ligne
//     `Nouvelle source : « <libellé> » (<url>), fiabilité « <fiabilité> »`.
//
// La requête produite n'écrit rien d'elle-même : elle est relue, testée dans
// un bloc annulé, puis appliquée avec l'accord de Bocar (CLAUDE.md).

import 'dart:io';

/// Sources déjà en base, désignées par leur mot-clé dans les titres de section.
const _sourcesConnues = {
  'ADEM': 'ADEM-Dakar (MEN/AFD)',
  'Sunudaara': 'Sunudaara',
  'SVT 2016': 'Programme SVT 2nd cycle 2016-2017',
};

/// Libellé d'un programme partagé par deux classes : « Seconde L » et
/// « Seconde S » donnent « Seconde L et S » (mots communs en tête mis en
/// facteur), « 4ème » et « 3ème » donnent « 4ème et 3ème ».
String libelleCommun(String a, String b) {
  final ma = a.split(' '), mb = b.split(' ');
  var n = 0;
  while (n < ma.length - 1 && n < mb.length - 1 && ma[n] == mb[n]) {
    n++;
  }
  final commun = ma.take(n).join(' ');
  final finA = ma.skip(n).join(' '), finB = mb.skip(n).join(' ');
  return commun.isEmpty ? '$finA et $finB' : '$commun $finA et $finB';
}

/// Matières connues en base (nom affiché → slug), pour refuser une faute
/// de frappe dans un titre de section plutôt que créer une matière fantôme.
const _matieres = {
  'Mathématiques': 'mathematiques',
  'Sciences physiques': 'sciences-physiques',
  'SVT': 'svt',
  'Français': 'francais',
  'Histoire': 'histoire',
  'Géographie': 'geographie',
  'Anglais': 'anglais',
  'Espagnol': 'espagnol',
  'Éducation civique': 'education-civique',
  'Économie': 'economie',
};

const _statuts = {'officiel', 'source', 'cahier', 'a_valider', 'a_completer'};

class Chapitre {
  Chapitre(this.numero, this.partie, this.titre);
  final int numero;
  final String partie;
  final String titre;
}

class Section {
  Section(this.matiere, this.nbAnnonce, this.statut, this.source);
  final String matiere;
  final int nbAnnonce;
  final String statut;
  final String source; // libellé de la source en base
  final chapitres = <Chapitre>[];
}

/// Échappe une chaîne pour un littéral SQL entre apostrophes.
String sql(String texte) => "'${texte.replaceAll("'", "''")}'";

void main(List<String> args) {
  if (args.isEmpty) {
    stderr.writeln('Usage : generer_requete.dart <brouillon.md> --code … --libelle … --cycle … --ordre …');
    exit(64);
  }
  final options = <String, String>{};
  for (var i = 1; i + 1 < args.length; i += 2) {
    options[args[i].replaceFirst('--', '')] = args[i + 1];
  }
  for (final cle in ['code', 'libelle', 'cycle', 'ordre']) {
    if (!options.containsKey(cle)) throw ArgumentError('Option --$cle manquante');
  }
  final lignes = File(args[0]).readAsLinesSync();

  // Source nouvelle éventuelle, déclarée dans le brouillon.
  final nouvelleSource = RegExp(r'Nouvelle source : « (.+?) »\s*\(?(https?://\S+?)\)?,\s*fiabilité « (.+?) »');
  String? sourceLibelle, sourceUrl, sourceFiabilite;
  final texte = lignes.join(' ');
  final m = nouvelleSource.firstMatch(texte);
  if (m != null) {
    sourceLibelle = m.group(1);
    sourceUrl = m.group(2);
    sourceFiabilite = m.group(3);
  }
  final sources = {..._sourcesConnues, 'Nomad': ?sourceLibelle};

  // Sections et tableaux.
  final titreSection = RegExp(r'^## (.+?) : (\d+) chapitres, `(\w+)` \((.+?)\)');
  final sectionPartagee = RegExp(r'^## (.+?) : partagé avec « (.+?) »');
  final partages = <(String, String)>[]; // (matière, classe qui a déjà le programme)
  final ligneTableau = RegExp(r'^\| (\d+) \| (.+?) \| (.+?) \|$');
  final sections = <Section>[];
  for (final ligne in lignes) {
    final s = titreSection.firstMatch(ligne);
    if (s != null) {
      final matiere = s.group(1)!;
      if (!_matieres.containsKey(matiere)) throw FormatException('Matière inconnue : $matiere');
      final statut = s.group(3)!;
      if (!_statuts.contains(statut)) throw FormatException('Statut inconnu : $statut');
      final source = sources[s.group(4)!];
      if (source == null) throw FormatException('Source inconnue : ${s.group(4)}');
      sections.add(Section(matiere, int.parse(s.group(2)!), statut, source));
      continue;
    }
    final sp = sectionPartagee.firstMatch(ligne);
    if (sp != null) {
      if (!_matieres.containsKey(sp.group(1)!)) throw FormatException('Matière inconnue : ${sp.group(1)}');
      partages.add((sp.group(1)!, sp.group(2)!));
      sections.add(Section('', 0, '', '')); // ferme la section en cours
      continue;
    }
    if (ligne.startsWith('## ')) {
      // Section sans chapitres (ex. « Éducation civique : rien pour l'instant ») :
      // on ferme la section en cours pour ne pas lui rattacher d'autres lignes.
      sections.add(Section('', 0, '', ''));
      continue;
    }
    final t = ligneTableau.firstMatch(ligne);
    if (t != null && sections.isNotEmpty && sections.last.matiere.isNotEmpty) {
      sections.last.chapitres.add(Chapitre(int.parse(t.group(1)!), t.group(2)!.trim(), t.group(3)!.trim()));
    }
  }
  final utiles = [for (final s in sections) if (s.matiere.isNotEmpty) s];

  // Contrôles : nombre annoncé, numéros 1..N sans trou ni doublon.
  for (final s in utiles) {
    if (s.chapitres.length != s.nbAnnonce) {
      throw FormatException('${s.matiere} : ${s.nbAnnonce} chapitres annoncés, ${s.chapitres.length} trouvés');
    }
    final numeros = [for (final c in s.chapitres) c.numero];
    if (numeros.join(',') != List.generate(numeros.length, (i) => i + 1).join(',')) {
      throw FormatException('${s.matiere} : numéros non consécutifs ($numeros)');
    }
  }

  final libelle = options['libelle']!;
  final b = StringBuffer()
    ..writeln('-- Ajout de la classe « $libelle » et de son programme (D40, D42).')
    ..writeln('-- Généré par tool/programmes/generer_requete.dart depuis ${args[0]}.')
    ..writeln('-- ${utiles.length} matières propres, ${utiles.fold<int>(0, (n, s) => n + s.chapitres.length)} chapitres ; '
        '${partages.length} programmes partagés.')
    ..writeln();
  if (sourceLibelle != null) {
    b
      ..writeln('insert into public.sources (libelle, fiabilite, url)')
      ..writeln('values (${sql(sourceLibelle)}, ${sql(sourceFiabilite!)}, ${sql(sourceUrl!)});')
      ..writeln();
  }
  b
    ..writeln('insert into public.classes (code, libelle, cycle, ordre)')
    ..writeln("values (${sql(options['code']!)}, ${sql(libelle)}, ${sql(options['cycle']!)}, ${int.parse(options['ordre']!)});")
    ..writeln()
    ..writeln(_partages(partages, libelle, options['code']!))
    ..writeln('-- Un programme par matière, propre à cette classe : « <Matière>, $libelle ».')
    ..writeln('insert into public.programmes (matiere_id, libelle)')
    ..writeln("select m.id, m.nom || ', ' || ${sql(libelle)} from public.matieres m")
    ..writeln('where m.slug in (${utiles.map((s) => sql(_matieres[s.matiere]!)).join(', ')});')
    ..writeln()
    ..writeln('insert into public.classes_programmes (classe_id, matiere_id, programme_id)')
    ..writeln('select c.id, p.matiere_id, p.id')
    ..writeln('from public.classes c')
    ..writeln('join public.programmes p on p.libelle in (')
    ..writeln(utiles.map((s) => '  ${sql('${s.matiere}, $libelle')}').join(',\n'))
    ..writeln(')')
    ..writeln("where c.code = ${sql(options['code']!)};")
    ..writeln()
    ..writeln('insert into public.chapitres (programme_id, matiere_id, numero, partie, titre, statut, source_id)')
    ..writeln('select p.id, p.matiere_id, v.numero, v.partie, v.titre, v.statut::public.statut_programme, s.id')
    ..writeln('from (values');
  final valeurs = <String>[];
  for (final s in utiles) {
    for (final c in s.chapitres) {
      valeurs.add('  (${sql('${s.matiere}, $libelle')}, ${c.numero}, ${sql(c.partie)}, ${sql(c.titre)}, '
          '${sql(s.statut)}, ${sql(s.source)})');
    }
  }
  b
    ..writeln(valeurs.join(',\n'))
    ..writeln(') as v(programme, numero, partie, titre, statut, source)')
    ..writeln('join public.programmes p on p.libelle = v.programme')
    ..writeln('join public.sources s on s.libelle = v.source;');
  stdout.write(b);
}

/// Programmes partagés (D42) : renommage du programme existant et lien
/// avec la nouvelle classe. Le renommage vérifie l'ancien libellé exact :
/// une faute de frappe ne renomme rien, et le lien qui suit échoue alors
/// (aucune ligne trouvée), ce que le contrôle après essai fait apparaître.
String _partages(List<(String, String)> partages, String libelle, String code) {
  if (partages.isEmpty) return '';
  final b = StringBuffer()..writeln('-- Programmes partagés avec une autre classe (D42).');
  for (final (matiere, autre) in partages) {
    final ancien = '$matiere, $autre';
    final nouveau = '$matiere, ${libelleCommun(autre, libelle)}';
    b
      ..writeln('update public.programmes set libelle = ${sql(nouveau)} where libelle = ${sql(ancien)};')
      ..writeln('insert into public.classes_programmes (classe_id, matiere_id, programme_id)')
      ..writeln('select c.id, p.matiere_id, p.id from public.classes c')
      ..writeln('join public.programmes p on p.libelle = ${sql(nouveau)}')
      ..writeln('where c.code = ${sql(code)};');
  }
  return b.toString();
}
