// Génère la requête SQL d'ajout d'une ou plusieurs classes et de leur
// programme à partir d'un brouillon relu par Bocar
// (`contenu/programmes/<classe>.md`, D40, D42).
//
// Pourquoi un outil plutôt qu'une requête écrite à la main : les titres de
// chapitres sont recopiés exactement depuis le brouillon validé (aucune
// faute de frappe possible entre la relecture et la base), et l'outil
// resservira pour chaque nouvelle classe.
//
// Lancer, pour une classe :
//   dart run tool/programmes/generer_requete.dart contenu/programmes/3eme.md \
//     --code 3e --libelle 3ème --cycle moyen --ordre 10 > requete.sql
//
// Pour plusieurs séries d'une même année (même `ordre`, D40) :
//   dart run tool/programmes/generer_requete.dart contenu/programmes/premiere.md \
//     --classes "1ere-L1=Première L1,1ere-L2=Première L2,1ere-S1=Première S1,1ere-S2=Première S2" \
//     --cycle secondaire --ordre 12 > requete.sql
//
// Ce que le brouillon doit contenir :
//   - une section par programme :
//     `## <Nom de la matière> : N chapitres, `<statut>` (<Source>)`
//     où <Source> est un mot-clé de `_sourcesConnues` ou `Nomad` (source
//     nouvelle). Avec plusieurs classes, la section se termine par la liste
//     des séries qui suivent ce programme, entre crochets : `[L1, L2]`
//     (dernier mot du libellé de chaque classe). Sans crochets, le
//     programme vaut pour toutes les classes. Un programme suivi par
//     plusieurs classes est partagé (D42) : « Histoire, Première L1, L2, S1
//     et S2 » ;
//   - sous chaque section, un tableau `| N° | Partie | Titre |` ;
//   - pour une matière dont le programme est celui d'une classe déjà en
//     base (une seule classe ajoutée) :
//     `## <Nom de la matière> : partagé avec « <Libellé de l'autre classe> »`.
//     Le programme existant « <Matière>, <autre> » est renommé (« <Matière>,
//     Seconde L et S ») et relié à la nouvelle classe ;
//   - pour une source nouvelle, une ligne
//     `Nouvelle source : « <libellé> » (<url>), fiabilité « <fiabilité> »`
//     (mot-clé `Nomad` dans les sections) ou, pour en déclarer plusieurs,
//     `Nouvelle source [<mot-clé>] : « … » (…), fiabilité « … »` ;
//   - pour une matière pas encore en base, une ligne
//     `Nouvelle matière : « <Nom> » (`<slug>`)` (penser à sa couleur dans
//     lib/core/theme/matieres.dart).
//
// Contrôles : nombre de chapitres annoncé, numéros 1 à N sans trou, matières
// et statuts connus, au plus un programme par matière pour une classe.
//
// La requête produite n'écrit rien d'elle-même : elle est relue, testée dans
// un bloc annulé, puis appliquée avec l'accord de Bocar (CLAUDE.md).

import 'dart:io';

/// Sources déjà en base, désignées par leur mot-clé dans les titres de section.
const _sourcesConnues = {
  'ADEM': 'ADEM-Dakar (MEN/AFD)',
  'Sunudaara': 'Sunudaara',
  'SVT 2016': 'Programme SVT 2nd cycle 2016-2017',
  'Histoire OB': 'Office du Bac – programme Histoire',
  'Géographie OB': 'Office du Bac – programme Géographie',
};

/// Matières connues en base (nom affiché → slug), pour refuser une faute
/// de frappe dans un titre de section plutôt que créer une matière fantôme.
/// Une matière nouvelle, déclarée dans le brouillon, s'y ajoute.
final _matieres = {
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
  'Philosophie': 'philosophie',
};

const _statuts = {'officiel', 'source', 'cahier', 'a_valider', 'a_completer'};

/// Libellé commun à plusieurs classes : les mots communs en tête sont mis en
/// facteur. « Seconde L » + « Seconde S » → « Seconde L et S » ; « Première
/// L1 », « Première L2 », « Première S1 » → « Première L1, L2 et S1 » ;
/// « 4ème » + « 3ème » → « 4ème et 3ème » ; une seule classe → son libellé.
String libelleCommun(List<String> libelles) {
  if (libelles.length == 1) return libelles.single;
  final mots = [for (final l in libelles) l.split(' ')];
  var n = 0;
  bool memeMot(int i) => mots.every((m) => i < m.length - 1 && m[i] == mots.first[i]);
  while (memeMot(n)) {
    n++;
  }
  final commun = mots.first.take(n).join(' ');
  final fins = [for (final m in mots) m.skip(n).join(' ')];
  final liste = '${fins.take(fins.length - 1).join(', ')} et ${fins.last}';
  return commun.isEmpty ? liste : '$commun $liste';
}

class Classe {
  Classe(this.code, this.libelle);
  final String code;
  final String libelle;

  /// Série désignée dans les crochets des sections : dernier mot du libellé.
  String get serie => libelle.split(' ').last;
}

class Chapitre {
  Chapitre(this.numero, this.partie, this.titre);
  final int numero;
  final String partie;
  final String titre;
}

class Section {
  Section(this.matiere, this.nbAnnonce, this.statut, this.source, this.classes);

  /// Marqueur de fin de section (section sans chapitres ou partagée) : on
  /// n'y rattache aucune ligne de tableau.
  Section.vide() : this('', 0, '', '', const []);

  final String matiere;
  final int nbAnnonce;
  final String statut;
  final String source; // libellé de la source en base
  final List<Classe> classes; // classes qui suivent ce programme
  final List<Chapitre> chapitres = <Chapitre>[];

  String get programme => '$matiere, ${libelleCommun([for (final c in classes) c.libelle])}';
}

/// Échappe une chaîne pour un littéral SQL entre apostrophes.
String sql(String texte) => "'${texte.replaceAll("'", "''")}'";

void main(List<String> args) {
  if (args.isEmpty) {
    stderr.writeln('Usage : generer_requete.dart <brouillon.md> (--code … --libelle … | --classes …) --cycle … --ordre …');
    exit(64);
  }
  final options = <String, String>{};
  for (var i = 1; i + 1 < args.length; i += 2) {
    options[args[i].replaceFirst('--', '')] = args[i + 1];
  }
  for (final cle in ['cycle', 'ordre']) {
    if (!options.containsKey(cle)) throw ArgumentError('Option --$cle manquante');
  }
  final classes = options.containsKey('classes')
      ? [
          for (final c in options['classes']!.split(','))
            Classe(c.split('=')[0].trim(), c.split('=')[1].trim()),
        ]
      : [Classe(options['code']!, options['libelle']!)];
  final parSerie = {for (final c in classes) c.serie: c};
  if (parSerie.length != classes.length) throw ArgumentError('Deux classes ont la même série');

  final lignes = File(args[0]).readAsLinesSync();

  // Sources nouvelles déclarées dans le brouillon : (mot-clé, libellé, url,
  // fiabilité). Sans mot-clé entre crochets, le mot-clé est « Nomad ».
  final nouvelleSource =
      RegExp(r'Nouvelle source(?: \[(.+?)\])? : « (.+?) »\s*\(?(https?://\S+?)\)?,\s*fiabilité « (.+?) »');
  final nouvellesSources = [
    for (final m in nouvelleSource.allMatches(lignes.join(' ')))
      (m.group(1) ?? 'Nomad', m.group(2)!, m.group(3)!, m.group(4)!),
  ];
  final sources = {..._sourcesConnues, for (final (cle, libelle, _, _) in nouvellesSources) cle: libelle};

  // Matières nouvelles : (nom, slug), insérées avant les programmes.
  final nouvelleMatiere = RegExp(r'Nouvelle matière : « (.+?) »\**\s*\(`([a-z-]+)`\)');
  final nouvellesMatieres = [
    for (final m in nouvelleMatiere.allMatches(lignes.join(' '))) (m.group(1)!, m.group(2)!),
  ];
  // La table des matières connues ne sert qu'à refuser une faute de frappe :
  // une matière déclarée nouvelle y est acceptée.
  for (final (nom, slug) in nouvellesMatieres) {
    _matieres[nom] = slug;
  }

  // Sections et tableaux.
  final titreSection = RegExp(r'^## (.+?) : (\d+) chapitres, `(\w+)` \((.+?)\)(?: \[(.+?)\])?\s*$');
  final sectionPartagee = RegExp(r'^## (.+?) : partagé avec « (.+?) »');
  final ligneTableau = RegExp(r'^\| (\d+) \| (.+?) \| (.+?) \|$');
  final partages = <(String, String)>[]; // (matière, classe qui a déjà le programme)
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
      final series = s.group(5);
      final pour = series == null
          ? classes
          : [
              for (final serie in series.split(',').map((e) => e.trim()))
                parSerie[serie] ?? (throw FormatException('Série inconnue : $serie ($matiere)')),
            ];
      sections.add(Section(matiere, int.parse(s.group(2)!), statut, source, pour));
      continue;
    }
    final sp = sectionPartagee.firstMatch(ligne);
    if (sp != null) {
      if (!_matieres.containsKey(sp.group(1)!)) throw FormatException('Matière inconnue : ${sp.group(1)}');
      if (classes.length != 1) throw const FormatException('« partagé avec » : une seule classe à la fois');
      partages.add((sp.group(1)!, sp.group(2)!));
      sections.add(Section.vide()); // ferme la section en cours
      continue;
    }
    if (ligne.startsWith('## ')) {
      // Section sans chapitres (ex. « Éducation civique : rien pour l'instant ») :
      // on ferme la section en cours pour ne pas lui rattacher d'autres lignes.
      sections.add(Section.vide());
      continue;
    }
    final t = ligneTableau.firstMatch(ligne);
    if (t != null && sections.isNotEmpty && sections.last.matiere.isNotEmpty) {
      sections.last.chapitres.add(Chapitre(int.parse(t.group(1)!), t.group(2)!.trim(), t.group(3)!.trim()));
    }
  }
  final utiles = [for (final s in sections) if (s.matiere.isNotEmpty) s];

  // Contrôles : nombre annoncé, numéros 1..N sans trou ni doublon, un seul
  // programme par matière pour une classe (clé de classes_programmes).
  final dejaVu = <String>{};
  for (final s in utiles) {
    if (s.chapitres.length != s.nbAnnonce) {
      throw FormatException('${s.programme} : ${s.nbAnnonce} chapitres annoncés, ${s.chapitres.length} trouvés');
    }
    final numeros = [for (final c in s.chapitres) c.numero];
    if (numeros.join(',') != List.generate(numeros.length, (i) => i + 1).join(',')) {
      throw FormatException('${s.programme} : numéros non consécutifs ($numeros)');
    }
    for (final c in s.classes) {
      if (!dejaVu.add('${c.code}/${s.matiere}')) {
        throw FormatException('${c.libelle} : deux programmes de ${s.matiere}');
      }
    }
  }

  final b = StringBuffer()
    ..writeln('-- Ajout de ${classes.map((c) => '« ${c.libelle} »').join(', ')} et de leur programme (D40, D42).')
    ..writeln('-- Généré par tool/programmes/generer_requete.dart depuis ${args[0]}.')
    ..writeln('-- ${utiles.length} programmes nouveaux, '
        '${utiles.fold<int>(0, (n, s) => n + s.chapitres.length)} chapitres ; '
        '${partages.length} programmes partagés avec une classe existante.')
    ..writeln();
  if (nouvellesSources.isNotEmpty) {
    b
      ..writeln('insert into public.sources (libelle, fiabilite, url)')
      ..writeln('values')
      ..writeln([
        for (final (_, libelle, url, fiabilite) in nouvellesSources)
          '  (${sql(libelle)}, ${sql(fiabilite)}, ${sql(url)})',
      ].join(',\n'))
      ..writeln(';')
      ..writeln();
  }
  if (nouvellesMatieres.isNotEmpty) {
    b
      ..writeln('-- Matières nouvelles (leur couleur est dans lib/core/theme/matieres.dart).')
      ..writeln('insert into public.matieres (slug, nom)')
      ..writeln('values')
      ..writeln([for (final (nom, slug) in nouvellesMatieres) '  (${sql(slug)}, ${sql(nom)})'].join(',\n'))
      ..writeln(';')
      ..writeln();
  }
  final ordre = int.parse(options['ordre']!);
  b
    ..writeln('insert into public.classes (code, libelle, cycle, ordre)')
    ..writeln('values')
    ..writeln([
      for (final c in classes) '  (${sql(c.code)}, ${sql(c.libelle)}, ${sql(options['cycle']!)}, $ordre)',
    ].join(',\n'))
    ..writeln(';')
    ..writeln()
    ..write(_partages(partages, classes.first.libelle, classes.first.code))
    ..writeln('-- Programmes nouveaux : « <Matière>, <classes qui le suivent> ».')
    ..writeln('insert into public.programmes (matiere_id, libelle)')
    ..writeln('select m.id, v.libelle from (values')
    ..writeln([for (final s in utiles) '  (${sql(_matieres[s.matiere]!)}, ${sql(s.programme)})'].join(',\n'))
    ..writeln(') as v(slug, libelle)')
    ..writeln('join public.matieres m on m.slug = v.slug;')
    ..writeln()
    ..writeln('insert into public.classes_programmes (classe_id, matiere_id, programme_id)')
    ..writeln('select c.id, p.matiere_id, p.id from (values')
    ..writeln([
      for (final s in utiles)
        for (final c in s.classes) '  (${sql(c.code)}, ${sql(s.programme)})',
    ].join(',\n'))
    ..writeln(') as v(code, programme)')
    ..writeln('join public.classes c on c.code = v.code')
    ..writeln('join public.programmes p on p.libelle = v.programme;')
    ..writeln()
    ..writeln('insert into public.chapitres (programme_id, matiere_id, numero, partie, titre, statut, source_id)')
    ..writeln('select p.id, p.matiere_id, v.numero, v.partie, v.titre, v.statut::public.statut_programme, s.id')
    ..writeln('from (values')
    ..writeln([
      for (final s in utiles)
        for (final c in s.chapitres)
          '  (${sql(s.programme)}, ${c.numero}, ${sql(c.partie)}, ${sql(c.titre)}, ${sql(s.statut)}, ${sql(s.source)})',
    ].join(',\n'))
    ..writeln(') as v(programme, numero, partie, titre, statut, source)')
    ..writeln('join public.programmes p on p.libelle = v.programme')
    ..writeln('join public.sources s on s.libelle = v.source;');
  stdout.write(b);
}

/// Programmes partagés avec une classe déjà en base (D42) : renommage du
/// programme existant et lien avec la nouvelle classe. Le renommage vérifie
/// l'ancien libellé exact : une faute de frappe ne renomme rien, et le lien
/// qui suit n'est alors pas créé, ce que le contrôle après essai fait
/// apparaître.
String _partages(List<(String, String)> partages, String libelle, String code) {
  if (partages.isEmpty) return '';
  final b = StringBuffer()..writeln('-- Programmes partagés avec une classe existante (D42).');
  for (final (matiere, autre) in partages) {
    final ancien = '$matiere, $autre';
    final nouveau = '$matiere, ${libelleCommun([autre, libelle])}';
    b
      ..writeln('update public.programmes set libelle = ${sql(nouveau)} where libelle = ${sql(ancien)};')
      ..writeln('insert into public.classes_programmes (classe_id, matiere_id, programme_id)')
      ..writeln('select c.id, p.matiere_id, p.id from public.classes c')
      ..writeln('join public.programmes p on p.libelle = ${sql(nouveau)}')
      ..writeln('where c.code = ${sql(code)};');
  }
  return '$b\n';
}
