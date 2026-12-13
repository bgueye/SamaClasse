"""Dessine les 2 schémas des leçons de géographie de 4ème (229 et 237).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_geo_4e.py

Produit dans contenu/schemas_geo_4e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques (dessiner_schemas_pc_4e.py) ; seul le dossier de sortie change ;
  - pyramides des âges : les deux pyramides partagent la MÊME échelle
    horizontale, sinon la comparaison serait trompeuse ; les valeurs sont des
    ordres de grandeur arrondis (ONU, World Population Prospects, années 2020),
    et le schéma le dit ; hommes et femmes sont nommés au-dessus des barres,
    pas seulement distingués par la couleur ;
  - mousson : carte simplifiée du sud de l'Asie tracée à partir de quelques
    coordonnées réelles (longitude, latitude) projetées à plat ; le sens des
    vents et le temps (pluie ou soleil) sont écrits en toutes lettres sous
    chaque carte, la couleur des flèches n'est qu'un repère de plus.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE)

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_geo_4e'

# Couleurs propres à la géographie.
TERRE = (236, 226, 196)      # continents, beige clair
OCEAN = BLEU_CLAIR
HOMMES = (70, 110, 200)
FEMMES = (226, 132, 60)
NUAGE = (150, 158, 180)


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la géographie."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Pyramides des âges --------------------------------------------------------

# Part de chaque tranche d'âge dans la population totale (en %, hommes et
# femmes réunis), de 0-4 ans à 80 ans et plus. Ordres de grandeur arrondis.
EUROPE = [4.6, 5.0, 5.2, 5.1, 5.2, 5.6, 6.1, 6.5, 6.8, 7.0, 7.2, 7.1, 6.5, 5.7, 5.1, 4.3, 6.0]
AFRIQUE_OUEST = [16.0, 14.2, 12.6, 11.0, 9.4, 8.0, 6.8, 5.6, 4.5, 3.6, 2.8, 2.1, 1.5, 1.0, 0.6, 0.3, 0.2]

# Part des femmes dans chaque tranche : un peu moins de la moitié chez les
# jeunes, nettement plus chez les plus âgés (elles vivent plus longtemps).
PART_FEMMES_EUROPE = [0.487, 0.487, 0.487, 0.487, 0.49, 0.49, 0.495, 0.5, 0.5, 0.5,
                      0.505, 0.51, 0.52, 0.53, 0.55, 0.58, 0.64]
PART_FEMMES_AFRIQUE = [0.495] * 10 + [0.5, 0.51, 0.52, 0.53, 0.54, 0.56, 0.58]

AGES = [f'{5 * i}–{5 * i + 4}' for i in range(16)] + ['80 +']


def pyramide(dz, cx, haut, valeurs, parts_femmes, titre, forme, remarque):
    """Une pyramide centrée en cx ; barres de `haut` vers le bas, jeunes en bas."""
    px_par_pct = 27          # même échelle pour les deux pyramides
    demi_col = 26            # colonne centrale des âges
    h_barre, pas = 22, 24
    n = len(valeurs)
    bas = haut + n * pas     # bas de la barre des 0-4 ans

    dz.texte(cx, 24, titre, NAVY, 26, gras=True, ancre='mt')
    dz.texte(cx, 60, forme, GRIS_FONCE, 18, ancre='mt')
    dz.texte(cx - demi_col - 8, haut - 30, 'Hommes', HOMMES, 18, gras=True, ancre='rm')
    dz.texte(cx + demi_col + 8, haut - 30, 'Femmes', FEMMES, 18, gras=True, ancre='lm')

    # Repères verticaux légers tous les 2 %.
    for k in range(0, 10, 2):
        for signe in (-1, 1):
            x = cx + signe * (demi_col + k * px_par_pct)
            dz.ligne((x, haut - 6), (x, bas + 2), GRIS_CLAIR, 1)

    for i, (v, pf) in enumerate(zip(valeurs, parts_femmes)):
        y2 = bas - i * pas
        y1 = y2 - h_barre
        h = v * (1 - pf) * px_par_pct
        f = v * pf * px_par_pct
        dz.rect(cx - demi_col - h, y1, cx - demi_col, y2, fond=HOMMES, trait=None)
        dz.rect(cx + demi_col, y1, cx + demi_col + f, y2, fond=FEMMES, trait=None)
        dz.texte(cx, (y1 + y2) / 2, AGES[i], NAVY, 12, ancre='mm')

    # Axe gradué en % de la population totale, de chaque côté.
    dz.ligne((cx - demi_col - 8.5 * px_par_pct, bas + 2), (cx - demi_col, bas + 2), GRIS_FONCE, 2)
    dz.ligne((cx + demi_col, bas + 2), (cx + demi_col + 8.5 * px_par_pct, bas + 2), GRIS_FONCE, 2)
    for k in range(0, 10, 2):
        for signe in (-1, 1):
            x = cx + signe * (demi_col + k * px_par_pct)
            dz.ligne((x, bas + 2), (x, bas + 8), GRIS_FONCE, 2)
            dz.texte(x, bas + 12, f'{k}', GRIS_FONCE, 14, ancre='mt')
    dz.texte(cx, bas + 34, '% de la population totale', GRIS_FONCE, 15, ancre='mt')
    dz.texte(cx, bas + 62, remarque, NAVY, 17, ancre='mt')
    dz.texte(cx, haut - 30, 'âge', GRIS_FONCE, 13, ancre='mm')


def s_pyramides():
    dz = Dessin(700)
    haut = 120
    pyramide(dz, 285, haut, EUROPE, PART_FEMMES_EUROPE, 'Europe',
             'base étroite, sommet large : forme de toupie',
             'Peu de jeunes, beaucoup de personnes âgées')
    pyramide(dz, 830, haut, AFRIQUE_OUEST, PART_FEMMES_AFRIQUE, 'Afrique de l’Ouest',
             'base très large, sommet pointu : forme de triangle',
             'Beaucoup d’enfants, peu de personnes âgées')
    dz.ligne((557, 30), (557, 640), GRIS_CLAIR, 2)
    dz.texte(555, 676, 'Pyramides simplifiées, même échelle pour les deux : valeurs arrondies '
             '(ordres de grandeur, ONU, années 2020)', GRIS, 14, ancre='mm')
    return dz


# --- Mousson -------------------------------------------------------------------

# Carte : longitudes 60° E à 100° E, latitudes 0° à 35° N, 12 px par degré.
LON0, LAT1, ECH = 60, 35, 12

# Côte de l'Iran, du Pakistan, de l'Inde, du Bangladesh et de la Birmanie,
# d'ouest en est (longitude, latitude), points simplifiés.
COTE = [
    (60, 25.3), (61.6, 25.2), (66.5, 25.4), (67.3, 24.8), (68.5, 23.5), (70.0, 22.6),
    (69.0, 22.4), (70.5, 20.9), (72.6, 21.3), (72.8, 19.0), (73.3, 17.0), (73.8, 15.5),
    (74.6, 13.0), (75.3, 11.5), (76.3, 9.5), (77.5, 8.1), (78.2, 8.9), (79.2, 10.3),
    (79.8, 11.5), (80.3, 13.5), (80.2, 15.5), (81.5, 16.4), (82.3, 17.0), (84.0, 18.3),
    (85.5, 19.6), (86.9, 20.8), (87.0, 21.6), (88.2, 21.9), (89.0, 21.8), (90.0, 22.0),
    (91.5, 22.5), (92.2, 21.0), (93.5, 19.5), (94.3, 18.0), (94.3, 16.0), (95.3, 15.8),
    (97.5, 16.5), (97.8, 15.0), (98.5, 13.0), (98.7, 10.0), (99.5, 8.0), (100, 6.5),
]
SRI_LANKA = [(79.9, 9.8), (81.0, 8.6), (81.9, 7.5), (81.5, 6.2), (80.6, 5.9), (79.8, 6.8), (79.7, 8.2)]


def carte(dz, x0, y0, ete):
    """Une carte simplifiée du sud de l'Asie ; `ete` choisit les vents et le temps."""
    def p(lon, lat):
        return (x0 + (lon - LON0) * ECH, y0 + (LAT1 - lat) * ECH)

    largeur, hauteur = 40 * ECH, 35 * ECH
    dz.rect(x0, y0, x0 + largeur, y0 + hauteur, fond=OCEAN, trait=None)
    terre = [p(*q) for q in COTE] + [p(100, 35), p(60, 35)]
    dz.poly(terre, fond=TERRE, trait=GRIS_FONCE, e=2)
    dz.poly([p(*q) for q in SRI_LANKA], fond=TERRE, trait=GRIS_FONCE, e=2)
    dz.rect(x0, y0, x0 + largeur, y0 + hauteur, fond=None, trait=GRIS_FONCE, e=2)

    # Himalaya : petits triangles le long de la chaîne.
    for k in range(9):
        lon = 73 + k * 2.6
        lat = 34.2 - k * 0.75
        cx, cy = p(lon, lat)
        dz.poly([(cx - 11, cy + 8), (cx, cy - 9), (cx + 11, cy + 8)], fond=GRIS, trait=GRIS_FONCE, e=1.5)
    dz.texte(*p(70.5, 31.2), 'Himalaya', GRIS_FONCE, 15, gras=True, ancre='mm')

    dz.texte(*p(78.5, 19.5), 'INDE', NAVY, 20, gras=True, ancre='mm')
    dz.texte(*p(65, 20.5), 'Mer\nd’Arabie', BLEU, 15, ancre='mm')
    dz.texte(*p(91.5, 12.5), 'Golfe du\nBengale', BLEU, 15, ancre='mm')
    dz.texte(*p(72, 2.2), 'Océan Indien', BLEU, 17, gras=True, ancre='mm')

    if ete:
        couleur = BLEU
        vents = [((61.5, 9.5), (71.0, 18.5)), ((70.0, 6.0), (76.0, 14.0)), ((83.0, 5.0), (88.5, 20.5))]
        # Nuages de pluie sur l'Inde et le Bangladesh.
        for lon, lat in ((74.5, 24.5), (85.5, 25.5)):
            nuage(dz, *p(lon, lat))
    else:
        couleur = ORANGE
        vents = [((79.0, 30.0), (69.0, 19.5)), ((86.0, 27.5), (77.5, 13.0)), ((95.0, 25.5), (86.0, 11.0))]
        # Soleils placés entre les flèches, pour ne pas les cacher.
        soleil(dz, *p(69.5, 27.0))
        soleil(dz, *p(90.5, 24.0), r=18)

    for a, b in vents:
        dz.fleche(p(*a), p(*b), couleur, 7, 26)


def nuage(dz, cx, cy):
    """Nuage gris avec des gouttes de pluie."""
    for dx, dy, r in ((-22, 4, 18), (0, -6, 24), (24, 4, 18), (0, 10, 18)):
        dz.cercle(cx + dx, cy + dy, r, fond=NUAGE, trait=None)
    for dx in (-24, -8, 8, 24):
        dz.ligne((cx + dx, cy + 30), (cx + dx - 5, cy + 44), BLEU, 3)


def soleil(dz, cx, cy, r=22):
    """Soleil : disque et rayons."""
    import math
    for k in range(12):
        a = k * math.pi / 6
        dz.ligne((cx + (r + 5) * math.cos(a), cy + (r + 5) * math.sin(a)),
                 (cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a)), ORANGE, 3)
    dz.cercle(cx, cy, r, fond=base.SOLEIL, trait=ORANGE, e=2)


def s_mousson():
    dz = Dessin(620)
    x_g, x_d, y0 = 45, 585, 96
    dz.texte(x_g + 240, 22, 'Été (juin à septembre)', NAVY, 24, gras=True, ancre='mt')
    dz.texte(x_g + 240, 58, 'mousson d’été : saison des pluies', BLEU, 18, ancre='mt')
    dz.texte(x_d + 240, 22, 'Hiver (décembre à février)', NAVY, 24, gras=True, ancre='mt')
    dz.texte(x_d + 240, 58, 'mousson d’hiver : saison sèche', ORANGE, 18, ancre='mt')
    carte(dz, x_g, y0, ete=True)
    carte(dz, x_d, y0, ete=False)
    bas = y0 + 35 * ECH + 16
    dz.texte(x_g + 240, bas,
             'La terre se réchauffe plus vite que la mer.\n'
             'Le vent humide vient de l’océan Indien\n'
             'vers le continent : il apporte la pluie.', NAVY, 16, ancre='mt')
    dz.texte(x_d + 240, bas,
             'La terre se refroidit plus vite que la mer.\n'
             'Le vent sec vient du continent\n'
             'vers l’océan : il ne pleut presque pas.', NAVY, 16, ancre='mt')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (229, 'lecon229_schema1_pyramides_ages.png', s_pyramides,
     '*[Schéma : deux pyramides des âges simplifiées côte à côte, l’une pour l’Europe (base étroite, sommet large, forme de toupie) et l’autre pour l’Afrique de l’Ouest (base très large, sommet pointu, forme de triangle)]*',
     'Deux pyramides des âges à la même échelle : en Europe, base étroite et sommet large (forme de toupie), peu de jeunes et beaucoup de personnes âgées ; en Afrique de l’Ouest, base très large et sommet pointu (triangle), beaucoup d’enfants'),
    (237, 'lecon237_schema1_mousson.png', s_mousson,
     '*[Schéma : deux cartes simplifiées du sud de l’Asie côte à côte, avec des flèches ; en été (à gauche), les flèches de la mousson vont de l’océan Indien vers l’Inde et apportent la pluie ; en hiver (à droite), les flèches vont du continent vers l’océan, temps sec]*',
     'Mousson du sud de l’Asie : en été, le vent humide souffle de l’océan Indien vers l’Inde et apporte la pluie ; en hiver, le vent sec souffle du continent vers l’océan, il ne pleut presque pas'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in SCHEMAS:
        assert len(description) <= 300, fichier
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
