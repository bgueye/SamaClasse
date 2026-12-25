"""Extrait de Natural Earth le fond de carte du Sénégal utilisé par nos cartes.

Usage (depuis la racine du dépôt) :
    python -I tool/schemas/extraire_fond_senegal.py <dossier des .geojson>

Le dossier contient ces fichiers, à l'échelle 1:10 millions, téléchargés depuis
https://github.com/nvkelso/natural-earth-vector (dossier geojson) :
  - ne_10m_admin_0_countries, ne_10m_admin_1_states_provinces ;
  - ne_10m_rivers_lake_centerlines.
Natural Earth est dans le domaine public : aucune mention n'est exigée.

Pourquoi un extrait : les fichiers d'origine pèsent plus de 60 Mo. On ne garde
que la fenêtre autour du Sénégal, arrondie à 3 décimales (environ 100 m).
"""

import json
import sys
from pathlib import Path

SORTIE = Path(__file__).resolve().parent / 'donnees' / 'fond_senegal.json'
OUEST, SUD, EST, NORD = -19.0, 11.0, -10.0, 18.0


def anneaux(g):
    """Contours extérieurs d'une géométrie (les trous sont ignorés : il n'y en a pas ici)."""
    if g['type'] == 'Polygon':
        return [g['coordinates'][0]]
    return [p[0] for p in g['coordinates']]


def couper(pts):
    """Découpe un polygone à la fenêtre (algorithme de Sutherland-Hodgman)."""
    for axe, borne, garder_plus in [(0, OUEST, True), (0, EST, False), (1, SUD, True), (1, NORD, False)]:
        def dedans(p):
            return p[axe] >= borne if garder_plus else p[axe] <= borne
        res = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            if dedans(a):
                res.append(a)
            if dedans(a) != dedans(b):
                t = (borne - a[axe]) / (b[axe] - a[axe])
                res.append([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
        pts = res
        if not pts:
            break
    return pts


def arrondir(pts):
    res = []
    for p in pts:
        q = [round(p[0], 3), round(p[1], 3)]
        if not res or res[-1] != q:
            res.append(q)
    return res


def main():
    dossier = Path(sys.argv[1])

    def lire(nom):
        return json.loads((dossier / f'{nom}.geojson').read_text(encoding='utf-8'))['features']

    fond = {'source': 'Natural Earth 1:10m (domaine public)', 'pays': {}, 'regions': {}, 'fleuves': {}}
    for f in lire('ne_10m_admin_0_countries'):
        code = f['properties']['ADM0_A3']
        if code in ('SEN', 'GMB', 'MRT', 'MLI', 'GIN', 'GNB'):
            morceaux = [arrondir(couper([list(p[:2]) for p in a])) for a in anneaux(f['geometry'])]
            fond['pays'][code] = [m for m in morceaux if len(m) > 3]
    for f in lire('ne_10m_admin_1_states_provinces'):
        if f['properties']['adm0_a3'] == 'SEN':
            fond['regions'][f['properties']['name']] = [arrondir(a) for a in anneaux(f['geometry'])]
    for f in lire('ne_10m_rivers_lake_centerlines'):
        g, nom = f['geometry'], f['properties'].get('name')
        if g and nom in ('Sénégal', 'Gambia'):
            lignes = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
            for li in lignes:
                pts = [p for p in li if OUEST < p[0] < EST and SUD < p[1] < NORD]
                if len(pts) > 1:
                    fond['fleuves'].setdefault(nom, []).append(arrondir(pts))
    SORTIE.parent.mkdir(exist_ok=True)
    SORTIE.write_text(json.dumps(fond, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    print(SORTIE, SORTIE.stat().st_size // 1024, 'Ko')


if __name__ == '__main__':
    main()
