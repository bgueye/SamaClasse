"""Relève les données publiques utiles aux captures d'écran (4ème).

Lancer : python tool/captures/relever_donnees.py
Lecture seule, avec la clé publishable de l'application (rôle anon) : ce que
voit un élève sans compte. Écrit tool/captures/donnees_4eme.json, à la forme
de test/fixtures/supabase.json, pour que les captures (fiche Google Play)
montrent les vrais nombres de leçons publiées.
"""
import json
import urllib.request
from urllib.parse import quote

conf = json.load(open('config/supabase.json', encoding='utf-8'))
CLASSE = 1


def lire(chemin):
    url = conf['SUPABASE_URL'] + '/rest/v1/' + quote(chemin, safe='/?&=,().*!')
    req = urllib.request.Request(url, headers={'apikey': conf['SUPABASE_PUBLISHABLE_KEY']})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


liens = lire(f'classes_programmes?select=programme_id&classe_id=eq.{CLASSE}')
programmes = ','.join(str(l['programme_id']) for l in liens)
chapitres = {}
for c in lire('chapitres?select=id,matiere_id,numero,titre,partie,statut,lecons(id,numero,titre,exercices(count))'
              f'&programme_id=in.({programmes})&lecons.statut=eq.publiee&order=numero&lecons.order=numero'):
    c['remarque'] = None
    chapitres.setdefault(f"{CLASSE}-{c.pop('matiere_id')}", []).append(c)
donnees = {
    'classes': lire('classes?select=id,code,libelle,cycle,ordre,filiere,serie&order=ordre,libelle'),
    'matieres': {str(CLASSE): lire('matieres_par_classe?select=classe_id,matiere_id,slug,nom,nb_chapitres,nb_lecons'
                                   f'&classe_id=eq.{CLASSE}&order=nom')},
    'chapitres': chapitres,
}
with open('tool/captures/donnees_4eme.json', 'w', encoding='utf-8', newline='\n') as f:
    json.dump(donnees, f, ensure_ascii=False, indent=1)
print([(m['slug'], m['nb_lecons'], m['nb_chapitres']) for m in donnees['matieres'][str(CLASSE)]], len(donnees['classes']))
