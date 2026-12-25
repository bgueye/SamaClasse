"""Extrait de Natural Earth le fond de la carte du foyer des religions monothéistes.

Usage (depuis la racine du dépôt) :
    python -I tool/schemas/extraire_fond_proche_orient.py <dossier des .geojson>

Le dossier contient les mêmes fichiers que pour extraire_fond_senegal.py (échelle
1:10 millions, domaine public). La carte
montre l'Antiquité : les pays ne servent qu'à dessiner les terres, et les noms
des États actuels ne sont pas gardés.
"""

import json
import math
import sys
from pathlib import Path

SORTIE = Path(__file__).resolve().parent / 'donnees' / 'fond_proche_orient.json'
OUEST, SUD, EST, NORD = 23.0, 18.5, 52.0, 38.5
FLEUVES = {'Nile': 'Nil', 'Tigris': 'Tigre', 'Euphrates': 'Euphrate', 'Jordan': 'Jourdain'}


def alleger(pts, pas):
    """Retire les points trop proches du précédent (détails invisibles sur la carte)."""
    res = [pts[0]]
    for p in pts[1:]:
        if math.dist(p[:2], res[-1][:2]) >= pas:
            res.append(p)
    return [[round(p[0], 3), round(p[1], 3)] for p in res]


def touche(pts):
    return (min(p[0] for p in pts) < EST and max(p[0] for p in pts) > OUEST
            and min(p[1] for p in pts) < NORD and max(p[1] for p in pts) > SUD)


def main():
    dossier = Path(sys.argv[1])

    def lire(nom):
        return json.loads((dossier / f'{nom}.geojson').read_text(encoding='utf-8'))['features']

    def anneaux(g):
        return [g['coordinates'][0]] if g['type'] == 'Polygon' else [p[0] for p in g['coordinates']]

    fond = {'source': 'Natural Earth 1:10m (domaine public)', 'terres': [], 'fleuves': {}}
    for f in lire('ne_10m_admin_0_countries'):
        for a in anneaux(f['geometry']):
            if touche(a):
                # Loin de la fenêtre, un point tous les 0,5 degré suffit.
                pts = [p for i, p in enumerate(a) if (OUEST < p[0] < EST and SUD < p[1] < NORD) or i % 20 == 0]
                pts = alleger(pts, 0.02)
                if len(pts) > 3:
                    fond['terres'].append(pts)
    for f in lire('ne_10m_rivers_lake_centerlines'):
        g, nom = f['geometry'], f['properties'].get('name_en') or f['properties'].get('name')
        if g and nom in FLEUVES:
            for li in [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']:
                if touche(li):
                    fond['fleuves'].setdefault(FLEUVES[nom], []).append(alleger(li, 0.02))
    SORTIE.write_text(json.dumps(fond, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    print(SORTIE, SORTIE.stat().st_size // 1024, 'Ko', {k: len(v) for k, v in fond['fleuves'].items()})


if __name__ == '__main__':
    main()
