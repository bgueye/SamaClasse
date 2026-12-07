"""Transforme des brouillons de leçons (D45) en requêtes SQL d'insertion.

Pour chaque brouillon `.md` d'un dossier (par exemple
`contenu/lecons/4eme/mathematiques/`), le script produit une requête qui
insère, en une seule instruction :
  1. la leçon, au statut `a_verifier` (jamais `publiee` : c'est Bocar qui
     publie après relecture) ;
  2. ses exercices ;
  3. ses liens vers les sources (`lecon_sources`, nature `programme`).

Les requêtes sont regroupées par lots (`lot_01.sql`, `lot_02.sql`…), chacun
entouré de `begin; … commit;`. Deux leçons par lot est la bonne taille : le
contenu d'un lot doit pouvoir être affiché puis collé dans `execute_sql`
(serveur MCP Supabase), et au-delà d'environ 30 Ko l'affichage est coupé.

L'insertion est rejouable sans danger : chaque leçon n'est insérée que si
son chapitre n'a encore aucune leçon (`where not exists`). Rejouer un lot
déjà passé n'ajoute donc rien, ni leçon ni exercice ni source.

Usage :
  python -I tool/lecons/generer_requetes.py <dossier_brouillons> <dossier_sortie> [par_lot] [sources]

  par_lot  nombre de leçons par fichier (2 par défaut) ;
  sources  libellés de la table `sources`, séparés par « | »
           (par défaut « ADEM-Dakar (MEN/AFD)|Sunudaara »). Les libellés
           absents de la table sont ignorés sans erreur par la requête :
           vérifier ensuite le nombre de liens créés. Une chaîne vide ("")
           insère les leçons sans aucun lien de source (cas d'une leçon
           dont les sources ne sont pas dans la table, comme la leçon 19
           d'histoire de 3ème) : placer alors ce brouillon seul dans un
           dossier et lancer le script dessus.

Exemple :
  python -I tool/lecons/generer_requetes.py contenu/lecons/4eme/mathematiques
      ../sql_m4 2 "ADEM-Dakar (MEN/AFD)|Nomad Education 4e Sénégal"

Le dossier de sortie est créé s'il n'existe pas. Il vaut mieux le choisir
hors du dépôt : les requêtes se régénèrent à volonté depuis les brouillons,
qui restent la référence.

Format attendu d'un brouillon (voir les fichiers de `contenu/lecons/`) :
  - une ligne contenant « `chapitre_id` N » ;
  - les sections « ## Titre », « ## Objectifs » (liste à puces),
    « ## Introduction », « ## Corps », « ## À retenir », « ## Exercices »,
    « ## Sources et fidélité », « ## Points à vérifier » ;
  - trois blocs ```json dans cet ordre : À retenir, Exercices, Points à
    vérifier.

Le script refuse un brouillon (et s'arrête sans rien écrire) si :
  - il contient une apostrophe droite entre deux lettres : l'application
    affiche l'apostrophe typographique (’), règle de docs/DESIGN.md ;
  - les données ou la réponse d'un exercice contiennent du gras (**) :
    l'application affiche ces champs en texte brut, les astérisques
    apparaîtraient tels quels (utiliser des guillemets « »).

Il signale aussi les incohérences d'exercices qui fausseraient la
correction automatique (voir `verifier_exercice`).
"""

import glob
import json
import os
import re
import sys

SOURCES_PAR_DEFAUT = ['ADEM-Dakar (MEN/AFD)', 'Sunudaara']


def chaine_sql(texte):
    """Littéral SQL entre apostrophes droites, apostrophes internes doublées."""
    return "'" + texte.replace("'", "''") + "'"


def tableau_sql(elements):
    """Tableau Postgres de textes, pour les colonnes `text[]`."""
    return 'array[' + ', '.join(chaine_sql(x) for x in elements) + ']::text[]'


def json_sql(valeur):
    """JSON en littéral SQL, ou `null`. Les accents restent lisibles."""
    if valeur is None:
        return 'null'
    return chaine_sql(json.dumps(valeur, ensure_ascii=False))


def section(texte, nom, suivante):
    """Contenu entre « ## nom » et « ## suivante », sans espaces autour."""
    try:
        apres = texte.split(f'\n## {nom}\n', 1)[1]
    except IndexError:
        raise ValueError(f'section « {nom} » introuvable')
    return apres.split(f'\n## {suivante}\n', 1)[0].strip()


def verifier_exercice(exercice):
    """Liste des problèmes d'un exercice qui fausseraient sa correction.

    Les règles suivent docs/EXERCICES.md :
      - qcm : une réponse (indice de choix) par question, dans les bornes ;
      - vrai_faux : un booléen par affirmation ;
      - relier : chaque élément de gauche relié une fois, chaque élément
        de droite utilisé une fois ;
      - tableau de classement (`donnees.categories`) : mêmes catégories
        dans les données et la réponse, et chaque élément à classer cité
        dans l'énoncé (l'élève le retrouve) ;
      - tableau sans catégories (liste ordonnée) : chaque valeur citée dans
        l'énoncé quand il s'agit d'un rangement.
    Une liste vide veut dire « rien à signaler ». Pour un tableau à
    compléter dont les réponses ne sont volontairement pas dans l'énoncé,
    l'avertissement peut être ignoré après relecture.
    """
    problemes = []
    genre, donnees, reponse = exercice['type'], exercice['donnees'], exercice['reponse']
    if genre == 'qcm':
        questions = donnees['questions']
        if len(questions) != len(reponse):
            problemes.append('qcm : autant de réponses que de questions attendu')
        for q, r in zip(questions, reponse):
            if not 0 <= r < len(q['choix']):
                problemes.append(f'qcm : indice {r} hors des choix de « {q["q"]} »')
    elif genre == 'vrai_faux':
        if len(donnees['affirmations']) != len(reponse):
            problemes.append('vrai_faux : autant de réponses que d’affirmations attendu')
    elif genre == 'relier':
        if set(donnees['gauche']) != set(reponse):
            problemes.append('relier : la réponse ne reprend pas exactement la colonne de gauche')
        if set(donnees['droite']) != set(reponse.values()) or len(set(reponse.values())) != len(reponse):
            problemes.append('relier : chaque élément de droite doit servir une fois')
    elif genre == 'tableau' and donnees and 'categories' in donnees:
        if set(donnees['categories']) != set(reponse):
            problemes.append('tableau : catégories différentes entre données et réponse')
        for element in sum(reponse.values(), []):
            if element not in exercice['enonce']:
                problemes.append(f'tableau : « {element} » absent de l’énoncé')
    elif genre == 'tableau' and isinstance(reponse, list):
        for element in reponse:
            if str(element) not in exercice['enonce']:
                problemes.append(f'tableau : « {element} » absent de l’énoncé (à ignorer si voulu)')
    return problemes


def requete_lecon(chemin, sources):
    """Requête d'insertion d'un brouillon. Lève ValueError si refusé."""
    nom = os.path.basename(chemin)
    texte = open(chemin, encoding='utf-8').read()

    if re.search(r"\w'\w", texte):
        raise ValueError(f'apostrophe droite dans {nom}')

    trouve = re.search(r'`chapitre_id` (\d+)', texte)
    if not trouve:
        raise ValueError(f'`chapitre_id` absent de {nom}')
    chapitre = int(trouve.group(1))

    titre = section(texte, 'Titre', 'Objectifs')
    objectifs = [ligne[2:].strip()
                 for ligne in section(texte, 'Objectifs', 'Introduction').splitlines()
                 if ligne.startswith('- ')]
    introduction = section(texte, 'Introduction', 'Corps')
    corps = section(texte, 'Corps', 'À retenir')

    blocs = re.findall(r'```json\n(.*?)\n```', texte, re.S)
    if len(blocs) != 3:
        raise ValueError(f'{nom} : 3 blocs json attendus (À retenir, Exercices, Points à vérifier)')
    a_retenir, exercices, points = [json.loads(b) for b in blocs]

    for numero, exercice in enumerate(exercices, 1):
        champs = json.dumps([exercice['donnees'], exercice['reponse']], ensure_ascii=False)
        if '**' in champs:
            raise ValueError(f'gras dans les données ou la réponse : {nom}, exercice {numero}')
        for probleme in verifier_exercice(exercice):
            print(f'  attention, {nom}, exercice {numero} : {probleme}')

    # Une ligne de VALUES par exercice ; `ordre` suit l'ordre du brouillon.
    lignes = ',\n'.join(
        f"    ({i}, {chaine_sql(e['niveau'])}, {chaine_sql(e['type'])}, "
        f"{chaine_sql(e['enonce'])}, {json_sql(e['donnees'])}, {json_sql(e['reponse'])}, "
        f"{chaine_sql(e['corrige'])}, {chaine_sql(e['indice'])})"
        for i, e in enumerate(exercices, 1))
    # Dernière partie de l'instruction : les liens de source, ou, sans
    # source, une simple lecture de `l` (une instruction à CTE doit finir
    # par une requête ; les CTE d'insertion s'exécutent quand même).
    if sources:
        libelles = ', '.join(chaine_sql(s) for s in sources)
        fin = f"""insert into public.lecon_sources (lecon_id, source_id, nature)
select l.id, s.id, 'programme'::public.nature_source from l, public.sources s
where s.libelle in ({libelles});"""
    else:
        fin = 'select l.id from l;'

    # Une seule instruction à CTE : si la leçon n'est pas insérée (chapitre
    # déjà pourvu), `l` est vide et ni exercice ni source ne suivent.
    return f"""with l as (
  insert into public.lecons (chapitre_id, numero, titre, objectifs, introduction, corps, a_retenir, points_a_verifier, statut)
  select {chapitre}, 1, {chaine_sql(titre)}, {tableau_sql(objectifs)}, {chaine_sql(introduction)}, {chaine_sql(corps)}, {json_sql(a_retenir)}::jsonb, {tableau_sql(points)}, 'a_verifier'
  where not exists (select 1 from public.lecons where chapitre_id = {chapitre})
  returning id
), ex as (
  insert into public.exercices (lecon_id, ordre, niveau, type, enonce, donnees, reponse, corrige, indice)
  select l.id, v.ordre, v.niveau::public.niveau_exercice, v.type::public.type_exercice, v.enonce, v.donnees::jsonb, v.reponse::jsonb, v.corrige, v.indice
  from l, (values
{lignes}
  ) as v(ordre, niveau, type, enonce, donnees, reponse, corrige, indice)
  returning 1
)
{fin}"""


def main(arguments):
    if len(arguments) < 2:
        sys.exit(__doc__)
    dossier, sortie = arguments[0], arguments[1]
    par_lot = int(arguments[2]) if len(arguments) > 2 else 2
    if len(arguments) > 3:
        # "" donne une liste vide : leçons sans lien de source.
        sources = [s.strip() for s in arguments[3].split('|') if s.strip()]
    else:
        sources = SOURCES_PAR_DEFAUT

    brouillons = sorted(glob.glob(os.path.join(dossier, '*.md')))
    if not brouillons:
        sys.exit(f'aucun brouillon .md dans {dossier}')

    # On construit toutes les requêtes avant d'écrire : un brouillon refusé
    # arrête tout, sans laisser de lots incomplets dans le dossier de sortie.
    try:
        requetes = [requete_lecon(chemin, sources) for chemin in brouillons]
    except ValueError as erreur:
        sys.exit(f'refusé : {erreur}')

    os.makedirs(sortie, exist_ok=True)
    for debut in range(0, len(requetes), par_lot):
        chemin = os.path.join(sortie, f'lot_{debut // par_lot + 1:02d}.sql')
        with open(chemin, 'w', encoding='utf-8') as fichier:
            fichier.write('begin;\n' + '\n'.join(requetes[debut:debut + par_lot]) + '\ncommit;\n')

    nombre_lots = (len(requetes) + par_lot - 1) // par_lot
    print(f'{len(requetes)} leçons, {nombre_lots} fichiers dans {sortie}')


if __name__ == '__main__':
    # Sorties en UTF-8 même dans une console Windows (accents des messages,
    # y compris ceux d'erreur, écrits sur stderr par sys.exit).
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
