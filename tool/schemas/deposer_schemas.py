"""Dépose les schémas d'un manifeste dans l'espace `schemas` et prépare le SQL
qui remplace les repères `*[Schéma : …]*` des leçons par les images.

Pourquoi ce script (13/12/2026) : les leçons rédigées à partir des sources
(D45) contiennent des repères en italique à la place des figures. Les figures
ont été dessinées à part et décrites dans un manifeste JSON
(`contenu/schemas_3e_4e/manifeste_schemas.json`), une entrée par schéma :
`lecon_id`, `fichier`, `repere` (texte exact du repère dans `lecons.corps`),
`description` (texte alternatif).

Pourquoi en deux temps, et sans clé `service_role` :
  - CLAUDE.md interdit toute clé `service_role` dans les scripts et tout
    contournement des règles RLS. Les images sont donc déposées avec la
    session d'un **rédacteur** (connexion par code reçu par e-mail, comme
    dans l'application, D22) : la règle de stockage « redacteur depose un
    schema de lecon » n'accepte que `lecons/<id>/<uuid>.jpg|png|webp`,
    exactement la convention de l'application (D31).
  - Les rédacteurs n'ont aucun droit d'écriture directe sur `lecons` (la
    fonction `ajouter_schema` insère une ligne mais ne *remplace* pas un
    repère). Le remplacement passe donc par la connexion d'administration
    (serveur MCP Supabase, `execute_sql`), comme toute la saisie du contenu :
    la sous-commande `sql` écrit une requête par leçon, à y coller.

Le jeton de session reste en mémoire : il n'est jamais écrit sur le disque.
L'adresse e-mail est passée en argument : elle n'est pas dans le script.

Rejouable sans danger :
  - l'uuid de chaque fichier est gardé dans `etat_depot.json`, à côté du
    manifeste : un nouveau passage réutilise le même chemin, et un fichier
    déjà déposé (réponse 409 « Duplicate ») compte comme déposé ;
  - une entrée dont le repère a déjà disparu de la leçon est ignorée ;
  - chaque requête SQL vérifie, dans sa transaction, que le repère est
    présent exactement une fois et que le fichier est bien dans l'espace,
    sinon elle ne touche pas à cette entrée (repère absent : déjà fait) ou
    annule toute la leçon (repère en double, fichier manquant).

Usage (depuis la racine du dépôt) :
  python -I tool/schemas/deposer_schemas.py code    <email>
  python -I tool/schemas/deposer_schemas.py deposer <email> <code> [manifeste]
  python -I tool/schemas/deposer_schemas.py sql     <dossier_sortie> [manifeste]

  code     envoie le code de connexion à 6 chiffres à l'adresse du rédacteur ;
  deposer  se connecte avec ce code et dépose les images manquantes ;
  sql      écrit `lecon_<id>.sql` (une requête par leçon) dans le dossier de
           sortie, à choisir hors du dépôt.

Aucune dépendance : uniquement la bibliothèque standard de Python.
"""

import json
import os
import sys
import urllib.error
import urllib.request
import uuid

# Racine du dépôt : deux dossiers au-dessus de ce fichier (tool/schemas/).
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANIFESTE_PAR_DEFAUT = os.path.join(RACINE, 'contenu', 'schemas_3e_4e', 'manifeste_schemas.json')
ESPACE = 'schemas'


# --------------------------------------------------------------------------
# Configuration et accès HTTP
# --------------------------------------------------------------------------

def lire_config():
    """Adresse du projet et clé *publishable* (publique), celles de l'application.

    On lit `config/supabase.json` plutôt que de recopier les valeurs : le
    script reste juste si la configuration change.
    """
    with open(os.path.join(RACINE, 'config', 'supabase.json'), encoding='utf-8') as f:
        config = json.load(f)
    return config['SUPABASE_URL'].rstrip('/'), config['SUPABASE_PUBLISHABLE_KEY']


def requete(methode, adresse, cle, jeton=None, corps=None, type_contenu='application/json'):
    """Envoie une requête et rend (code HTTP, texte de la réponse).

    Les erreurs HTTP ne lèvent pas d'exception : l'appelant décide (un 409
    au dépôt veut dire « déjà là », ce n'est pas une erreur).
    """
    entetes = {'apikey': cle, 'Authorization': f'Bearer {jeton or cle}'}
    donnees = None
    if corps is not None:
        entetes['Content-Type'] = type_contenu
        donnees = corps if isinstance(corps, bytes) else json.dumps(corps).encode('utf-8')
    req = urllib.request.Request(adresse, data=donnees, headers=entetes, method=methode)
    try:
        with urllib.request.urlopen(req, timeout=30) as rep:
            return rep.status, rep.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


# --------------------------------------------------------------------------
# Manifeste et état local
# --------------------------------------------------------------------------

def lire_manifeste(chemin):
    with open(chemin, encoding='utf-8') as f:
        entrees = json.load(f)
    # Contrôles des règles de `schemas_lecons` et de l'espace, avant tout
    # envoi : description de 3 à 300 caractères sans crochets ni retour à la
    # ligne (elle va entre `![` et `]`), PNG de moins de 150 Ko.
    dossier = os.path.dirname(chemin)
    for e in entrees:
        d = e['description']
        if not 3 <= len(d) <= 300 or any(c in d for c in '[]\n'):
            sys.exit(f'Description refusée pour {e["fichier"]} : {d!r}')
        if '$q$' in e['repere'] or '$q$' in d:
            sys.exit(f'Texte incompatible avec le SQL généré : {e["fichier"]}')
        p = os.path.join(dossier, e['fichier'])
        with open(p, 'rb') as f:
            if f.read(8) != b'\x89PNG\r\n\x1a\n':
                sys.exit(f'Pas un PNG : {e["fichier"]}')
        if os.path.getsize(p) > 150 * 1024:
            sys.exit(f'Plus de 150 Ko : {e["fichier"]}')
        # La description s'affiche (hors connexion, « Schéma : … ») : elle suit
        # la convention des textes affichés, apostrophe typographique (’).
        # Le manifeste n'est pas modifié ; le repère, lui, reste tel quel
        # puisqu'il doit correspondre exactement au texte en base.
        e['description'] = d.replace("'", '’')
    return entrees


def chemin_etat(manifeste):
    return os.path.join(os.path.dirname(manifeste), 'etat_depot.json')


def lire_etat(manifeste):
    """État local : pour chaque fichier, son uuid et s'il est déposé."""
    p = chemin_etat(manifeste)
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    return {}


def ecrire_etat(manifeste, etat):
    # Écrit après chaque dépôt : une coupure en cours de route ne fait
    # jamais perdre un uuid déjà utilisé (sinon on déposerait un doublon).
    with open(chemin_etat(manifeste), 'w', encoding='utf-8') as f:
        json.dump(etat, f, ensure_ascii=False, indent=2)


def chemin_stockage(entree, etat):
    """`lecons/<id>/<uuid>.png`, l'uuid étant créé une seule fois par fichier."""
    info = etat.setdefault(entree['fichier'], {})
    if 'uuid' not in info:
        info['uuid'] = str(uuid.uuid4())
    return f"lecons/{entree['lecon_id']}/{info['uuid']}.png"


def ligne_markdown(url, entree, chemin):
    """Ligne lue par l'application (motif `^!\\[([^\\]]*)\\]\\([^)]*\\)$`)."""
    return f"![{entree['description']}]({url}/storage/v1/object/public/{ESPACE}/{chemin})"


# --------------------------------------------------------------------------
# Sous-commandes
# --------------------------------------------------------------------------

def envoyer_code(email):
    url, cle = lire_config()
    # `create_user: false` : on ne crée jamais de compte par erreur de frappe.
    code, texte = requete('POST', f'{url}/auth/v1/otp', cle,
                          corps={'email': email, 'create_user': False})
    if code != 200:
        sys.exit(f'Envoi du code refusé ({code}) : {texte}')
    print('Code envoyé : regarde ta boîte aux lettres (valable quelques minutes).')


def se_connecter(url, cle, email, code_recu):
    code, texte = requete('POST', f'{url}/auth/v1/verify', cle,
                          corps={'type': 'email', 'email': email, 'token': code_recu})
    if code != 200:
        sys.exit(f'Connexion refusée ({code}) : {texte}')
    return json.loads(texte)['access_token']


def deposer(email, code_recu, manifeste):
    url, cle = lire_config()
    entrees = lire_manifeste(manifeste)
    etat = lire_etat(manifeste)
    jeton = se_connecter(url, cle, email, code_recu)

    # Un rédacteur lit toutes les leçons ; on vérifie quand même qu'on l'est,
    # pour un message clair plutôt que 41 refus du stockage.
    code, texte = requete('POST', f'{url}/rest/v1/rpc/est_redacteur', cle, jeton, corps={})
    if code != 200 or texte.strip() != 'true':
        sys.exit("Ce compte n'est pas rédacteur : dépôt impossible.")

    corps_lecons = {}
    deposes = deja = ignores = 0
    for e in entrees:
        lid = e['lecon_id']
        if lid not in corps_lecons:
            code, texte = requete('GET', f'{url}/rest/v1/lecons?id=eq.{lid}&select=corps', cle, jeton)
            lignes = json.loads(texte) if code == 200 else []
            corps_lecons[lid] = lignes[0]['corps'] if lignes else None
        corps = corps_lecons[lid]
        n = corps.count(e['repere']) if corps else 0
        if n != 1:
            # 0 : déjà remplacé lors d'un passage précédent (ou leçon
            # introuvable) ; plus de 1 : ambigu. Dans les deux cas, on ne
            # dépose rien pour cette entrée.
            print(f"  ignoré  {e['fichier']} : repère trouvé {n} fois")
            ignores += 1
            continue

        chemin = chemin_stockage(e, etat)
        ecrire_etat(manifeste, etat)
        if etat[e['fichier']].get('depose'):
            deja += 1
            continue
        with open(os.path.join(os.path.dirname(manifeste), e['fichier']), 'rb') as f:
            octets = f.read()
        code, texte = requete('POST', f'{url}/storage/v1/object/{ESPACE}/{chemin}',
                              cle, jeton, corps=octets, type_contenu='image/png')
        if code == 200:
            deposes += 1
        elif code in (400, 409) and ('Duplicate' in texte or '409' in texte):
            deja += 1  # déjà dans l'espace (passage précédent interrompu)
        else:
            sys.exit(f"Dépôt refusé pour {e['fichier']} ({code}) : {texte}")
        etat[e['fichier']]['depose'] = True
        ecrire_etat(manifeste, etat)
        print(f"  déposé  {e['fichier']} -> {chemin}")

    print(f'Fini : {deposes} déposés, {deja} déjà là, {ignores} ignorés.')


def litteral(texte):
    """Chaîne SQL en dollar-quoting (aucune échappée à gérer pour ’ « » etc.)."""
    return f'$q${texte}$q$'


def generer_sql(dossier_sortie, manifeste):
    """Une requête par leçon, chacune est une transaction (`do` = un seul bloc).

    Pour chaque entrée déposée :
      - repère absent : rien (déjà fait), simple note ;
      - repère présent une fois et fichier dans l'espace : remplacement dans
        `corps` (rien d'autre ne change) et ligne dans `schemas_lecons`,
        `ajoute_par` et `correction_id` vides ;
      - sinon : exception, toute la leçon est annulée.
    """
    url, _ = lire_config()
    entrees = lire_manifeste(manifeste)
    etat = lire_etat(manifeste)
    os.makedirs(dossier_sortie, exist_ok=True)

    par_lecon = {}
    for e in entrees:
        if etat.get(e['fichier'], {}).get('depose'):
            par_lecon.setdefault(e['lecon_id'], []).append(e)

    for lid, groupe in sorted(par_lecon.items()):
        blocs = []
        for e in groupe:
            chemin = chemin_stockage(e, etat)
            ligne = ligne_markdown(url, e, chemin)
            blocs.append(f"""
  r := {litteral(e['repere'])};
  select (length(corps) - length(replace(corps, r, ''))) / length(r) into n
    from public.lecons where id = {lid};
  if n = 1 then
    if not exists (select 1 from storage.objects
                    where bucket_id = '{ESPACE}' and name = '{chemin}') then
      raise exception 'fichier absent : {chemin}';
    end if;
    update public.lecons set corps = replace(corps, r, {litteral(ligne)}) where id = {lid};
    insert into public.schemas_lecons
      (lecon_id, champ, chemin, description, ligne, ajoute_par, correction_id)
    values ({lid}, 'corps', '{chemin}', {litteral(e['description'])},
            {litteral(ligne)}, null, null);
    faits := faits + 1;
  elsif n > 1 then
    raise exception 'repère en double dans la leçon {lid} : {e['fichier']}';
  end if;""")
        requete_sql = (f"-- Leçon {lid} : {len(groupe)} schéma(s)\n"
                       "do $$\ndeclare r text; n int; faits int := 0;\nbegin"
                       + ''.join(blocs)
                       + f"\n  raise notice 'leçon {lid} : % schéma(s) ajouté(s)', faits;\nend $$;\n")
        with open(os.path.join(dossier_sortie, f'lecon_{lid}.sql'), 'w', encoding='utf-8') as f:
            f.write(requete_sql)
    print(f'{len(par_lecon)} requêtes écrites dans {dossier_sortie}')


def main(args):
    if len(args) >= 2 and args[0] == 'code':
        envoyer_code(args[1])
    elif len(args) >= 3 and args[0] == 'deposer':
        deposer(args[1], args[2], args[3] if len(args) > 3 else MANIFESTE_PAR_DEFAUT)
    elif len(args) >= 2 and args[0] == 'sql':
        generer_sql(args[1], args[2] if len(args) > 2 else MANIFESTE_PAR_DEFAUT)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    # La console Windows n'est pas toujours en UTF-8 (« é », « ’ »).
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
