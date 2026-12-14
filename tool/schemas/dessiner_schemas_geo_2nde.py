"""Dessine les 12 schémas des leçons de géographie de Seconde L (leçons 291 à 309).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_geo_2nde.py

Produit dans contenu/schemas_geo_2nde/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques de 4ème ; seul le dossier d'enregistrement change ;
  - ce sont des schémas de principe : la plupart ne sont pas à l'échelle
    (fond océanique, couches de l'atmosphère pour la température, coupes
    géologiques) ; on le dit sous la figure quand un élève pourrait mesurer ;
  - le diagramme ombrothermique et le profil du Kilimandjaro, eux, sont
    construits à l'échelle avec les valeurs de la leçon, pour que l'élève
    puisse y relire les nombres du cours ;
  - la couleur n'est jamais le seul repère : chaque zone, couche ou flèche
    porte son nom ;
  - le texte des repères est recopié à l'identique des brouillons ; le script
    vérifie qu'il s'y trouve, car le dépôt refuse un repère introuvable.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, CARTON, GRIS, GRIS_CLAIR, GRIS_FONCE, JAUNE,
                                    NAVY, ORANGE, ROUGE, SOLEIL, VERT)

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / 'contenu' / 'schemas_geo_2nde'
BROUILLONS = RACINE / 'contenu' / 'lecons' / 'seconde_l' / 'geographie'

# Couleurs propres à ces schémas (toujours doublées d'un texte).
VERT_CLAIR = (205, 232, 196)
VERT_FORET = (120, 175, 110)
BRUN = (139, 94, 52)
BRUN_CLAIR = (214, 190, 160)
LANDE = (210, 196, 220)
MAGMA = (240, 150, 90)
ASTHENO = (250, 222, 196)
NUIT = (120, 130, 160)
CALCAIRE = (236, 226, 190)
ARGILE = (196, 170, 140)


class Dessin(base.Dessin):
    """Même toile que pour la 4ème, enregistrée dans le dossier de la géographie de Seconde."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


def nuage(dz, cx, cy, l=1.0, fond=GRIS_CLAIR):
    """Nuage fait de quelques disques superposés."""
    for dx, dy, r in [(-60, 8, 34), (-20, -14, 44), (28, -6, 40), (66, 10, 30), (0, 16, 36)]:
        dz.cercle(cx + dx * l, cy + dy * l, r * l, fond=fond, trait=None)


def ellipse_pts(cx, cy, rx, ry, n=90):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


# --- Leçon 291 : les saisons --------------------------------------------------------

def terre(dz, cx, cy, soleil):
    """Terre éclairée du côté du Soleil, axe des pôles incliné vers la droite (toujours le même)."""
    r = 44
    dz.cercle(cx, cy, r, fond=BLEU_CLAIR, trait=None)
    # Moitié nuit : à l'opposé du Soleil.
    ang = math.degrees(math.atan2(soleil[1] - cy, soleil[0] - cx))
    dz.secteur(cx, cy, r, ang + 90, ang + 270, NUIT)
    dz.cercle(cx, cy, r, fond=None, trait=NAVY, e=2.5)
    # Axe incliné de 23° 27′ : le pôle Nord penche vers la droite.
    a = math.radians(23.45)
    ux, uy = math.sin(a), -math.cos(a)
    dz.ligne((cx - ux * (r + 18), cy - uy * (r + 18)), (cx + ux * (r + 18), cy + uy * (r + 18)), NAVY, 3)
    dz.texte(cx + ux * (r + 30), cy + uy * (r + 30), 'N', NAVY, 17, gras=True, ancre='mm')
    # Équateur, perpendiculaire à l'axe.
    dz.ligne((cx - uy * r, cy + ux * r), (cx + uy * r, cy - ux * r), ROUGE, 2)


def s_saisons():
    dz = Dessin(680)
    sx, sy = 555, 320
    orbite = ellipse_pts(sx, sy, 405, 190)
    dz.polyligne(orbite + [orbite[0]], GRIS, 2)
    # Sens de révolution : juin → septembre → décembre → mars.
    dz.fleche((420, 507), (470, 510), GRIS_FONCE, 3, 16)
    dz.fleche((470, 128), (420, 132), GRIS_FONCE, 3, 16)
    dz.cercle(sx, sy, 58, fond=SOLEIL, trait=None)
    dz.texte(sx, sy, 'Soleil', NAVY, 21, gras=True, ancre='mm')
    positions = [
        ((150, 320), '21 juin : solstice', 'Soleil au zénith sur le\ntropique du Cancer', (150, 395), 'ma'),
        ((960, 320), '21 décembre : solstice', 'Soleil au zénith sur le\ntropique du Capricorne', (960, 395), 'ma'),
        ((555, 130), '21 mars : équinoxe', 'Soleil au zénith\nsur l’équateur', (630, 110), 'la'),
        ((555, 510), '23 septembre : équinoxe', 'Soleil au zénith\nsur l’équateur', (630, 525), 'la'),
    ]
    for (cx, cy), titre, detail, (tx, ty), ancre in positions:
        terre(dz, cx, cy, (sx, sy))
        dz.texte(tx, ty, titre, NAVY, 19, gras=True, ancre=ancre)
        dz.texte(tx, ty + 26, detail, GRIS_FONCE, 17, ancre=ancre)
    # Légende.
    dz.rect(30, 609, 52, 631, fond=NUIT, trait=NAVY, e=2)
    dz.texte(62, 620, 'moitié dans la nuit', NAVY, 17, ancre='lm')
    dz.ligne((260, 620), (300, 620), ROUGE, 3)
    dz.texte(310, 620, 'équateur', NAVY, 17, ancre='lm')
    dz.ligne((430, 620), (470, 620), NAVY, 3)
    dz.texte(480, 620, 'axe des pôles, toujours incliné dans la même direction (23° 27′)', NAVY, 17, ancre='lm')
    dz.texte(555, 660, 'Dates de l’hémisphère Nord. Distances et tailles non proportionnelles.', GRIS, 16, ancre='mm')
    return dz


# --- Leçon 292 : les projections ------------------------------------------------------

def globe(dz, cx, cy, r=78):
    dz.cercle(cx, cy, r, fond=BLEU_CLAIR, trait=NAVY, e=2.5)
    # Parallèles et méridiens en ellipses.
    for f in (0.5, -0.5):
        y = cy + f * r
        w = r * math.sqrt(1 - f * f)
        pts = [(cx + w * math.cos(t / 30 * math.pi), y + w * 0.18 * math.sin(t / 30 * math.pi)) for t in range(0, 31)]
        dz.polyligne(pts, GRIS, 1.5)
    # Un méridien vu de biais.
    pts = [(cx + r * 0.45 * math.cos(t / 30 * math.pi), cy + r * math.sin(t / 30 * math.pi)) for t in range(-15, 16)]
    dz.polyligne(pts, GRIS, 1.5)
    dz.ligne((cx, cy - r), (cx, cy + r), GRIS, 1.5)
    eq = [(cx + r * math.cos(t / 30 * math.pi), cy + r * 0.18 * math.sin(t / 30 * math.pi)) for t in range(0, 31)]
    dz.polyligne(eq, NAVY, 2)


def s_projections():
    dz = Dessin(470)
    cy = 210
    # Cylindrique.
    cx = 185
    globe(dz, cx, cy)
    for x in (cx - 80, cx + 80):
        dz.ligne((x, cy - 120), (x, cy + 120), ORANGE, 3)
    for y in (cy - 120, cy + 120):
        pts = ellipse_pts(cx, y, 80, 16, 60)
        dz.polyligne(pts + [pts[0]], ORANGE, 3)
    eq = [(cx + 79 * math.cos(t / 30 * math.pi), cy + 79 * 0.18 * math.sin(t / 30 * math.pi)) for t in range(0, 31)]
    dz.polyligne(eq, ROUGE, 4)
    # Conique.
    cx = 555
    globe(dz, cx, cy)
    k = 78 * math.cos(math.radians(45))
    sommet = (cx, cy - 165)
    for s in (-1, 1):
        p = (cx + s * k, cy - k)
        dx, dy = p[0] - sommet[0], p[1] - sommet[1]
        dz.ligne(sommet, (sommet[0] + dx * 2.1, sommet[1] + dy * 2.1), ORANGE, 3)
    pts = ellipse_pts(cx, cy - 165 + (cy - k - (cy - 165)) * 2.1, k * 2.1, 18, 60)
    dz.polyligne(pts + [pts[0]], ORANGE, 3)
    tang = [(cx + k * math.cos(t / 30 * math.pi), cy - k + k * 0.18 * math.sin(t / 30 * math.pi)) for t in range(0, 31)]
    dz.polyligne(tang, ROUGE, 4)
    # Azimutale.
    cx = 925
    globe(dz, cx, cy)
    haut = cy - 78
    dz.poly([(cx - 130, haut + 18), (cx + 80, haut + 18), (cx + 130, haut - 18), (cx - 80, haut - 18)],
            fond=None, trait=ORANGE, e=3)
    dz.point(cx, haut, 7, ROUGE)
    # Titres et explications.
    textes = [
        (185, 'Projection cylindrique', 'le cylindre touche\nle globe à l’équateur', 'Mercator'),
        (555, 'Projection conique', 'le cône touche le globe\naux latitudes moyennes', 'Lambert'),
        (925, 'Projection azimutale', 'le plan touche le globe\nen un point (le pôle)', 'régions polaires'),
    ]
    for x, titre, detail, ex in textes:
        dz.texte(x, 360, titre, NAVY, 20, gras=True, ancre='mm')
        dz.texte(x, 402, detail, GRIS_FONCE, 17, ancre='mm')
        dz.texte(x, 445, 'exemple : ' + ex, GRIS_FONCE, 16, ancre='mm')
    dz.ligne((360, 30), (360, 460), GRIS_CLAIR, 2)
    dz.ligne((740, 30), (740, 460), GRIS_CLAIR, 2)
    dz.ligne((30, 20), (70, 20), ORANGE, 3)
    dz.texte(78, 20, 'surface de projection', NAVY, 16, ancre='lm')
    dz.ligne((300, 20), (340, 20), ROUGE, 4)
    dz.texte(348, 20, 'ligne ou point de contact, où la carte déforme le moins', NAVY, 16, ancre='lm')
    return dz


# --- Leçon 294 : le fond océanique ------------------------------------------------------

def s_fond_oceanique():
    dz = Dessin(560)
    mer = 110
    profil = [(0, 70), (80, 70), (100, mer), (110, mer + 15), (250, mer + 40), (300, 150), (360, 330),
              (440, 360), (520, 350), (570, 280), (590, 215), (600, 230), (610, 215), (630, 280), (690, 350),
              (850, 365), (900, 380), (950, 480), (990, 380), (1030, 250), (1060, mer + 5), (1080, 70),
              (1110, 55)]
    # Eau entre la surface et le fond.
    dz.poly([(100, mer)] + profil[3:21] + [(1060, mer)], fond=BLEU_CLAIR)
    # Sous-sol.
    dz.poly(profil + [(1110, 540), (0, 540)], fond=CARTON)
    dz.polyligne(profil, NAVY, 3)
    dz.ligne((100, mer), (1060, mer), BLEU, 3)
    dz.texte(560, mer - 12, 'niveau de la mer', BLEU, 17, ancre='mb')
    dz.texte(40, 55, 'côte', NAVY, 18, gras=True, ancre='mb')
    dz.texte(1090, 40, 'continent', NAVY, 18, gras=True, ancre='rb')
    dz.legende((180, 140), (180, 200), 'plateau continental\n(0 à 200 m)', NAVY, 17, ancre='ma')
    dz.legende((330, 240), (230, 300), 'talus\ncontinental', NAVY, 17, ancre='rm')
    dz.legende((470, 356), (470, 420), 'plaine abyssale\n(4 000 à 6 000 m)', NAVY, 17, ancre='ma')
    dz.legende((600, 222), (720, 180), 'dorsale océanique\n(montagnes sous-marines)', NAVY, 17)
    dz.legende((780, 360), (780, 430), 'plaine abyssale', NAVY, 17, ancre='ma')
    dz.legende((950, 470), (1000, 510), 'fosse océanique\n(plus de 10 000 m pour la plus profonde)', NAVY, 17, ancre='rm')
    dz.texte(555, 545, 'Coupe de principe : profondeurs et distances non proportionnelles.', GRIS, 16, ancre='mm')
    return dz


# --- Leçon 295 : les couches de l'atmosphère ----------------------------------------------

def s_atmosphere():
    dz = Dessin(640)
    bas, haut = 570, 70          # 0 km et 120 km
    def y(km):
        return bas - (bas - haut) * km / 120
    g, d = 100, 620              # bandes des couches
    couches = [
        (0, 12, 'troposphère', 'nuages, pluies, vents', (214, 232, 250)),
        (12, 50, 'stratosphère', 'air calme et sec', (232, 240, 252)),
        (50, 85, 'mésosphère', 'très froide', (236, 232, 248)),
        (85, 120, 'thermosphère', 'air très rare, aurores polaires', (248, 236, 236)),
    ]
    for a, b, nom, detail, fond in couches:
        dz.rect(g, y(b), d, y(a), fond=fond, trait=None)
        if nom != 'troposphère':
            ym = y(40) if nom == 'stratosphère' else (y(a) + y(b)) / 2
            dz.texte(g + 20, ym - 12, nom, NAVY, 21, gras=True, ancre='lm')
            dz.texte(g + 20, ym + 14, detail, GRIS_FONCE, 17, ancre='lm')
    dz.texte(g + 20, (y(0) + y(12)) / 2, 'troposphère', NAVY, 19, gras=True, ancre='lm')
    dz.texte(g + 150, (y(0) + y(12)) / 2, '(8 à 18 km) : nuages, vents', GRIS_FONCE, 16, ancre='lm')
    # Limites.
    for km, nom in [(12, 'tropopause'), (50, 'stratopause'), (85, 'mésopause')]:
        dz.ligne((g, y(km)), (d, y(km)), GRIS, 2, tirets=6)
        dz.texte(d - 8, y(km) - 4, nom, GRIS_FONCE, 15, ancre='rb')
    # Axe des altitudes.
    dz.ligne((g, bas), (g, haut - 10), NAVY, 2.5)
    for km in range(0, 121, 20):
        dz.ligne((g - 8, y(km)), (g, y(km)), NAVY, 2)
        dz.texte(g - 14, y(km), f'{km}', NAVY, 16, ancre='rm')
    dz.texte(g - 14, haut - 34, 'altitude (km)', NAVY, 16, gras=True, ancre='lm')
    # Repères.
    dz.poly([(525, bas), (570, y(8.849)), (615, bas)], fond=GRIS, trait=NAVY, e=2)
    dz.legende((570, y(8.849)), (470, y(16)), 'Everest (8 849 m)', NAVY, 15, ancre='rm')
    nuage(dz, 475, y(5), 0.35, fond=BLANC)
    dz.rect(g, y(30), d, y(20), fond=(250, 226, 190), trait=None)
    dz.texte(380, y(25), 'couche d’ozone (vers 25 km)', ORANGE, 17, gras=True, ancre='mm')
    for x0 in (420, 500):
        dz.ligne((x0, y(80)), (x0 + 40, y(68)), GRIS_FONCE, 2)
        dz.point(x0 + 40, y(68), 3, GRIS_FONCE)
    dz.texte(560, y(66), 'étoiles filantes', GRIS_FONCE, 15, ancre='mt')
    # Courbe de la température, à droite.
    tg, td = 700, 1060
    def x(t):
        return tg + (td - tg) * (t + 100) / 140
    dz.ligne((tg, bas), (td, bas), NAVY, 2.5)
    for t in (-100, -60, -20, 20):
        dz.ligne((x(t), bas), (x(t), bas + 8), NAVY, 2)
        dz.texte(x(t), bas + 12, f'{t}', NAVY, 15, ancre='mt')
    dz.ligne((x(0), bas), (x(0), haut), GRIS_CLAIR, 2, tirets=5)
    dz.texte(x(0), bas + 12, '0', NAVY, 15, ancre='mt')
    dz.texte((tg + td) / 2, bas + 40, 'température (°C)', NAVY, 16, gras=True, ancre='mt')
    for km in (12, 50, 85):
        dz.ligne((tg, y(km)), (td, y(km)), GRIS, 2, tirets=6)
    courbe = [(x(15), y(0)), (x(-56), y(12)), (x(-56), y(20)), (x(0), y(50)), (x(-90), y(85)), (x(-40), y(100)),
              (x(30), y(110))]
    dz.polyligne(courbe, ROUGE, 4)
    dz.fleche((x(30), y(110)), (x(40), y(114)), ROUGE, 4, 16)
    dz.texte(x(40) - 6, y(118), 'plus de 1 000 °C', ROUGE, 15, gras=True, ancre='rb')
    dz.texte(x(15) + 6, y(1) - 6, '+15 °C au sol', ROUGE, 15, ancre='lb')
    dz.texte(x(-56) - 6, y(12) + 6, '−56 °C', ROUGE, 15, ancre='rt')
    dz.texte(x(0) + 6, y(50) + 6, '0 °C', ROUGE, 15, ancre='lt')
    dz.texte(x(-90) + 10, y(85) + 6, '−90 °C', ROUGE, 15, ancre='lt')
    dz.texte(880, 40, 'température de l’air', ROUGE, 18, gras=True, ancre='mm')
    return dz


# --- Leçon 296 : versant au vent, versant sous le vent ---------------------------------------

def s_versants():
    dz = Dessin(520)
    sol = 420
    montagne = [(200, sol), (300, 360), (420, 250), (560, 130), (680, 250), (800, 360), (920, sol)]
    dz.rect(0, sol, 200, 500, fond=BLEU_CLAIR, trait=None)
    dz.ligne((0, sol), (200, sol), BLEU, 3)
    dz.texte(100, 465, 'mer', BLEU, 20, gras=True, ancre='mm')
    dz.poly(montagne + [(1110, sol), (1110, 500), (200, 500)], fond=CARTON)
    dz.poly([(200, sol), (300, 360), (420, 250), (560, 130), (560, 500), (200, 500)], fond=VERT_CLAIR)
    dz.polyligne(montagne + [(1110, sol)], NAVY, 3)
    # Arbres sur le versant arrosé, végétation rare de l'autre côté.
    for x0, y0 in [(280, 372), (340, 330), (400, 280), (460, 225)]:
        dz.rect(x0 - 3, y0 - 6, x0 + 3, y0 + 10, fond=BRUN, trait=None)
        dz.cercle(x0, y0 - 16, 16, fond=VERT, trait=None)
    for x0, y0 in [(720, 286), (840, 388), (980, 414)]:
        dz.ligne((x0, y0), (x0 - 8, y0 - 18), BRUN, 2)
        dz.ligne((x0, y0), (x0 + 8, y0 - 18), BRUN, 2)
        dz.ligne((x0, y0), (x0, y0 - 22), BRUN, 2)
    # Vent humide qui monte.
    dz.fleche((30, 330), (180, 330), BLEU, 4, 18)
    dz.fleche((230, 320), (390, 210), BLEU, 4, 18)
    dz.texte(30, 300, 'vent humide\nvenu de la mer', BLEU, 18, gras=True, ancre='lb')
    nuage(dz, 420, 140, 0.9)
    nuage(dz, 520, 85, 0.7)
    for xx in range(350, 500, 24):
        dz.ligne((xx, 185), (xx - 12, 225), BLEU, 2.5)
    dz.texte(300, 120, 'l’air monte,\nse refroidit :\nnuages et pluies', NAVY, 17, ancre='rm')
    # Air qui redescend, sec et plus chaud.
    dz.fleche((640, 150), (840, 300), ORANGE, 4, 18)
    dz.texte(760, 165, 'l’air redescend :\nil se réchauffe et s’assèche', ORANGE, 17, gras=True, ancre='lm')
    dz.texte(380, 455, 'versant au vent : arrosé, végétation dense', NAVY, 18, gras=True, ancre='mm')
    dz.texte(830, 455, 'versant sous le vent : sec, paysage aride', NAVY, 18, gras=True, ancre='mm')
    dz.texte(555, 500, 'Schéma de principe, sans échelle.', GRIS, 15, ancre='mm')
    return dz


# --- Leçon 308 : diagramme ombrothermique de Dakar ------------------------------------------

def s_ombrothermique():
    dz = Dessin(640)
    T = [21, 21, 21, 22, 23, 26, 27, 28, 28, 28, 26, 23]
    P = [1, 1, 0, 0, 1, 12, 60, 160, 130, 25, 2, 2]
    mois = 'JFMAMJJASOND'
    g, d = 170, 950
    bas, haut = 540, 100           # 0 et 200 mm (0 et 100 °C)
    def y(mm):
        return bas - (bas - haut) * mm / 200
    pas = (d - g) / 12
    # Grille légère.
    for mm in range(0, 201, 40):
        dz.ligne((g, y(mm)), (d, y(mm)), GRIS_CLAIR, 1.5)
    # Barres des précipitations.
    for i, p in enumerate(P):
        x0 = g + i * pas + 12
        if p:
            dz.rect(x0, y(p), x0 + pas - 24, bas, fond=BLEU, trait=None)
    # Mois humides : la barre dépasse la courbe.
    dz.rect(g + 6 * pas + 4, haut - 40, g + 9 * pas - 4, haut - 14, fond=BLEU_CLAIR, trait=None)
    dz.texte(g + 7.5 * pas, haut - 27, 'mois humides (P > 2T)', NAVY, 16, gras=True, ancre='mm')
    # Courbe des températures (1 °C = 2 mm).
    pts = [(g + (i + 0.5) * pas, y(2 * t)) for i, t in enumerate(T)]
    dz.polyligne(pts, ROUGE, 4)
    for q in pts:
        dz.point(q[0], q[1], 6, ROUGE)
    # Axes.
    dz.ligne((g, bas), (d, bas), NAVY, 2.5)
    dz.ligne((g, bas), (g, haut - 4), ROUGE, 2.5)
    dz.ligne((d, bas), (d, haut - 4), BLEU, 2.5)
    for mm in range(0, 201, 40):
        dz.ligne((g - 8, y(mm)), (g, y(mm)), ROUGE, 2)
        dz.texte(g - 12, y(mm), f'{mm // 2}', ROUGE, 16, ancre='rm')
        dz.ligne((d, y(mm)), (d + 8, y(mm)), BLEU, 2)
        dz.texte(d + 12, y(mm), f'{mm}', BLEU, 16, ancre='lm')
    for i, m in enumerate(mois):
        dz.texte(g + (i + 0.5) * pas, bas + 12, m, NAVY, 17, gras=True, ancre='mt')
    dz.texte(g - 12, haut - 60, 'températures\n(°C)', ROUGE, 16, gras=True, ancre='rm')
    dz.texte(d + 12, haut - 60, 'précipitations\n(mm)', BLEU, 16, gras=True, ancre='lm')
    # Légende.
    dz.rect(200, 590, 230, 608, fond=BLEU, trait=None)
    dz.texte(240, 599, 'barres : précipitations du mois', NAVY, 16, ancre='lm')
    dz.ligne((560, 599), (600, 599), ROUGE, 4)
    dz.point(580, 599, 6, ROUGE)
    dz.texte(610, 599, 'courbe : température moyenne', NAVY, 16, ancre='lm')
    dz.texte(555, 628, 'Dakar, valeurs arrondies : 394 mm par an, 3 mois humides ; échelle 1 °C pour 2 mm.',
             GRIS_FONCE, 15, ancre='mm')
    return dz


# --- Leçon 298 : dorsale et subduction --------------------------------------------------------

def s_tectonique():
    dz = Dessin(620)
    mer = 110
    dz.rect(0, mer, 1110, 600, fond=ASTHENO, trait=None)
    # Remontée de magma sous la dorsale.
    dz.poly([(300, 600), (360, 600), (345, 170), (325, 170)], fond=MAGMA)
    # Plaque océanique gauche et droite (lithosphère).
    gauche_haut = [(0, 210), (200, 200), (322, 165)]
    dz.poly(gauche_haut + [(322, 280), (0, 280)], fond=GRIS_CLAIR, trait=NAVY, e=2.5)
    droite_haut = [(348, 165), (470, 200), (700, 215), (770, 255)]
    plongee_haut = [(770, 255), (840, 300), (930, 390), (1020, 500), (1080, 590)]
    plongee_bas = [(1000, 600), (950, 520), (870, 440), (790, 360), (740, 300), (700, 280)]
    dz.poly(droite_haut + plongee_haut[1:] + plongee_bas + [(348, 280)], fond=GRIS_CLAIR, trait=NAVY, e=2.5)
    # Plaque continentale, plus épaisse, avec une chaîne volcanique.
    cont = [(785, 110), (860, 95), (905, 60), (930, 28), (955, 60), (1000, 90), (1110, 95), (1110, 380),
            (1060, 380), (1010, 450), (930, 380), (850, 310), (785, 268), (775, 200)]
    dz.poly(cont, fond=CARTON, trait=NAVY, e=2.5)
    # Eau de l'océan.
    dz.poly([(0, mer), (785, mer), (775, 200), (770, 255), (700, 215), (470, 200), (348, 165), (322, 165),
             (200, 200), (0, 210)], fond=BLEU_CLAIR)
    dz.ligne((0, mer), (785, mer), BLEU, 3)
    dz.polyligne([(0, 210), (200, 200), (322, 165)], NAVY, 2.5)
    dz.polyligne(droite_haut, NAVY, 2.5)
    # Magma qui alimente le volcan.
    dz.poly([(925, 360), (945, 360), (936, 45), (924, 45)], fond=MAGMA)
    dz.cercle(935, 360, 22, fond=MAGMA, trait=None)
    # Mouvements.
    dz.fleche((230, 240), (90, 240), NAVY, 4, 18)
    dz.fleche((440, 240), (600, 250), NAVY, 4, 18)
    dz.fleche((820, 360), (900, 450), NAVY, 4, 18)
    # Noms.
    dz.texte(335, 145, 'dorsale', NAVY, 19, gras=True, ancre='mb')
    dz.legende((335, 400), (420, 420), 'le magma remonte et\nforme de la croûte neuve', NAVY, 17)
    dz.texte(160, 262, 'plaque océanique', NAVY, 17, ancre='mm')
    dz.texte(560, 262, 'plaque océanique', NAVY, 17, ancre='mm')
    dz.legende((770, 255), (640, 330), 'fosse océanique', NAVY, 17, ancre='rm')
    dz.legende((880, 420), (760, 480), 'subduction : la plaque\nocéanique, plus dense,\nplonge', NAVY, 17, ancre='rm')
    dz.texte(1100, 230, 'plaque\ncontinentale', NAVY, 17, gras=True, ancre='rm')
    dz.legende((925, 32), (870, 32), 'chaîne de montagnes volcanique', NAVY, 17, ancre='rm')
    dz.texte(600, 565, 'asthénosphère (manteau déformable)', BRUN, 18, gras=True, ancre='mm')
    dz.texte(400, 90, 'océan', BLEU, 18, gras=True, ancre='mm')
    dz.texte(555, 610, 'Coupe de principe, sans échelle.', GRIS, 15, ancre='mm')
    return dz


# --- Leçon 299 : le cycle des roches ------------------------------------------------------

def s_cycle_roches():
    dz = Dessin(560)
    w, h = 300, 86
    noeuds = {
        'sed': (555, 80, 'Roches sédimentaires', 'grès, calcaire, argile', CALCAIRE),
        'mag': (210, 290, 'Roches magmatiques', 'granite, basalte', (230, 230, 236)),
        'met': (900, 290, 'Roches métamorphiques', 'schiste, gneiss, marbre', LANDE),
        'magma': (555, 480, 'Magma', 'roche fondue, en profondeur', MAGMA),
    }
    for cx, cy, nom, ex, fond in noeuds.values():
        dz.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fond=fond, trait=NAVY, e=2.5, rayon=14)
        dz.texte(cx, cy - 14, nom, NAVY, 20, gras=True, ancre='mm')
        dz.texte(cx, cy + 16, ex, GRIS_FONCE, 17, ancre='mm')
    fl = [
        ((430, 470), (250, 335), 'refroidissement', (300, 420), 'rm'),
        ((250, 245), (420, 125), 'érosion, transport,\nmise en dépôt', (280, 165), 'rm'),
        ((690, 125), (860, 245), 'enfouissement :\nchaleur et pression', (830, 165), 'lm'),
        ((860, 335), (680, 470), 'fusion', (810, 420), 'lm'),
    ]
    for a, b, s, pos, ancre in fl:
        dz.fleche(a, b, ORANGE, 4, 20)
        dz.texte(pos[0], pos[1], s, NAVY, 18, gras=True, ancre=ancre)
    dz.texte(555, 290, 'des millions\nd’années', GRIS, 17, ancre='mm')
    return dz


# --- Leçon 300 : la cuesta ----------------------------------------------------------------

def s_cuesta():
    dz = Dessin(580)
    s = 0.12
    def b0(x):            # toit du calcaire (couche dure)
        return 180 + s * (x - 480)
    def b1(x):            # calcaire / argile
        return b0(x) + 60
    def b2(x):            # argile / calcaire inférieur
        return b1(x) + 230
    W = 1110
    dz.poly([(0, b0(0) - 400), (W, b0(W) - 400), (W, b0(W)), (0, b0(0))], fond=CALCAIRE)
    dz.poly([(0, b0(0)), (W, b0(W)), (W, b1(W)), (0, b1(0))], fond=CALCAIRE)
    dz.poly([(0, b1(0)), (W, b1(W)), (W, b2(W)), (0, b2(0))], fond=ARGILE)
    dz.poly([(0, b2(0)), (W, b2(W)), (W, 580), (0, 580)], fond=CALCAIRE)
    for f in (b1, b2):
        dz.ligne((0, f(0)), (W, f(W)), GRIS_FONCE, 2)
    # Surface du relief.
    surface = [(0, 420), (150, 420), (178, 330), (192, b0(200)), (262, b0(262)), (276, 330), (300, 420),
               (420, 420), (445, 300), (465, b1(465)), (480, b0(480)), (W, b0(W))]
    # Le ciel efface ce qui est au-dessus de la surface.
    dz.poly([(0, 0), (W, 0)] + list(reversed(surface)), fond=BLANC)
    dz.polyligne(surface, NAVY, 3.5)
    # Noms.
    dz.legende((227, b0(227)), (227, 90), 'butte-témoin', NAVY, 18, ancre='mb')
    dz.legende((360, 420), (360, 470), 'dépression\n(creusée dans l’argile)', NAVY, 17, ancre='ma')
    dz.legende((455, 330), (560, 330), 'front de cuesta\n(pente raide)', NAVY, 18)
    dz.legende((480, 180), (480, 110), 'sommet', NAVY, 18, ancre='mb')
    dz.legende((800, b0(800)), (800, 150), 'revers (pente douce)', NAVY, 18, ancre='mb')
    dz.texte(900, b0(900) + 32, 'calcaire (roche dure)', NAVY, 18, gras=True, ancre='mm')
    dz.texte(900, b1(900) + 110, 'argile (roche tendre)', NAVY, 18, gras=True, ancre='mm')
    dz.fleche((1000, 60), (1080, 60 + 80 * s), GRIS_FONCE, 3, 14)
    dz.texte(990, 60, 'pendage des couches', GRIS_FONCE, 16, ancre='rm')
    dz.texte(555, 565, 'Coupe de principe, sans échelle.', GRIS, 15, ancre='mm')
    return dz


# --- Leçon 300 : horst et fossé d'effondrement -----------------------------------------------

def s_failles():
    dz = Dessin(560)
    blocs = [(60, 330, 140), (330, 560, 220), (560, 820, 320), (820, 1050, 220)]
    couleurs = [CALCAIRE, ARGILE, (226, 214, 170)]
    for x1, x2, top in blocs:
        for i, c in enumerate(couleurs):
            dz.rect(x1, top + i * 50, x2, top + (i + 1) * 50, fond=c, trait=None)
        dz.rect(x1, top + 150, x2, 500, fond=GRIS_CLAIR, trait=None)
        dz.ligne((x1, top), (x2, top), NAVY, 3)
        for i in (1, 2, 3):
            dz.ligne((x1, top + i * 50), (x2, top + i * 50), GRIS_FONCE, 1.5)
    # Petit lac dans le fossé.
    dz.rect(600, 300, 780, 320, fond=BLEU_CLAIR, trait=None)
    dz.ligne((600, 300), (780, 300), BLEU, 2)
    # Failles.
    for x in (330, 560, 820):
        dz.ligne((x, 110), (x, 510), ROUGE, 4)
    dz.ligne((60, 500), (1050, 500), NAVY, 2)
    # Mouvements des blocs.
    dz.fleche((195, 330), (195, 250), NAVY, 5, 20)
    dz.fleche((690, 360), (690, 440), NAVY, 5, 20)
    # Noms.
    dz.texte(195, 100, 'horst\n(bloc soulevé)', NAVY, 19, gras=True, ancre='mm')
    dz.texte(690, 255, 'fossé d’effondrement\n(bloc effondré)', NAVY, 19, gras=True, ancre='mm')
    dz.texte(690, 310, 'lac', BLEU, 15, ancre='mm')
    dz.texte(330, 95, 'faille', ROUGE, 17, gras=True, ancre='mb')
    dz.texte(560, 95, 'faille', ROUGE, 17, gras=True, ancre='mb')
    dz.texte(820, 95, 'faille', ROUGE, 17, gras=True, ancre='mb')
    # Rejet entre le horst et le bloc voisin.
    dz.ligne((345, 140), (345, 220), GRIS_FONCE, 2, tirets=4)
    dz.texte(352, 180, 'rejet', GRIS_FONCE, 16, ancre='lm')
    dz.texte(445, 200, 'couches décalées', GRIS_FONCE, 15, ancre='mm')
    dz.texte(555, 540, 'Les mêmes couches sont soulevées ou effondrées de part et d’autre des failles. Sans échelle.',
             GRIS, 15, ancre='mm')
    return dz


# --- Leçon 309 : courbes de niveau et coupe topographique --------------------------------------

def s_coupe():
    dz = Dessin(660)
    # Carte en haut.
    dz.rect(150, 30, 980, 290, fond=(250, 248, 240), trait=NAVY, e=2)
    cx, cy = 420, 160
    for alt, rx, ry in [(60, 175, 105), (80, 125, 76), (100, 80, 50), (120, 40, 26)]:
        pts = ellipse_pts(cx, cy, rx, ry)
        dz.polyligne(pts + [pts[0]], BRUN, 2.5 if alt == 100 else 1.8)
        dz.texte(cx, cy - ry - 2, f'{alt}', BRUN, 14, ancre='mb')
    # Vallée à droite : courbes en V, pointe vers l'amont (le nord).
    for alt, dx in [(40, 120), (20, 50)]:
        dz.polyligne([(780 - dx, 290), (780 - dx * 0.35, 120), (780, 60 + dx * 0.2), (780 + dx * 0.35, 120),
                      (780 + dx, 290)], BRUN, 1.8)
        dz.texte(780 - dx - 4, 250, f'{alt}', BRUN, 14, ancre='rm')
    dz.polyligne([(780, 40), (780, 290)], BLEU, 3)
    dz.texte(792, 50, 'rivière', BLEU, 14, ancre='lm')
    # Trait de coupe.
    dz.ligne((190, cy), (950, cy), ROUGE, 3)
    dz.texte(185, cy, 'A', ROUGE, 20, gras=True, ancre='rm')
    dz.texte(955, cy, 'B', ROUGE, 20, gras=True, ancre='lm')
    dz.texte(160, 280, 'carte : courbes de niveau tous les 20 m', NAVY, 15, gras=True, ancre='lb')
    # Croisements de A vers B (x, altitude).
    pts = [(190, 50), (245, 60), (295, 80), (340, 100), (380, 120), (420, 128), (460, 120), (500, 100),
           (545, 80), (595, 60)]
    # Côté vallée : intersections des courbes 40 et 20 avec y = cy.
    for alt, dx in [(40, 120), (20, 50)]:
        t = (290 - cy) / (290 - 120)
        pts.append((780 - dx + (dx - dx * 0.35) * t, alt))
    pts.append((780, 10))
    for alt, dx in [(20, 50), (40, 120)]:
        t = (290 - cy) / (290 - 120)
        pts.append((780 + dx - (dx - dx * 0.35) * t, alt))
    pts.append((950, 45))
    # Coupe en bas.
    bas, k = 600, 1.5
    def y(alt):
        return bas - alt * k
    for alt in range(0, 141, 20):
        dz.ligne((190, y(alt)), (950, y(alt)), GRIS_CLAIR, 1.2)
        dz.ligne((182, y(alt)), (190, y(alt)), NAVY, 2)
        dz.texte(176, y(alt), f'{alt}', NAVY, 14, ancre='rm')
    dz.texte(130, y(150), 'altitude (m)', NAVY, 15, gras=True, ancre='lm')
    for x0, alt in pts:
        dz.ligne((x0, cy), (x0, y(alt)), GRIS_CLAIR, 1.2, tirets=4)
    prof = [(x0, y(alt)) for x0, alt in pts]
    dz.poly(prof + [(950, bas), (190, bas)], fond=(236, 222, 196))
    dz.polyligne(prof, NAVY, 3.5)
    for q in prof:
        dz.point(q[0], q[1], 4, NAVY)
    dz.ligne((190, bas), (950, bas), NAVY, 2.5)
    dz.ligne((190, bas), (190, y(140)), NAVY, 2.5)
    dz.texte(190, bas + 10, 'A', ROUGE, 18, gras=True, ancre='mt')
    dz.texte(950, bas + 10, 'B', ROUGE, 18, gras=True, ancre='mt')
    dz.texte(570, bas + 12, 'ligne de base (0 m)', NAVY, 15, ancre='mt')
    dz.texte(420, y(128) - 10, 'colline (sommet vers 120 m)', NAVY, 16, gras=True, ancre='mb')
    dz.texte(780, y(10) - 40, 'vallée', NAVY, 16, gras=True, ancre='mb')
    dz.texte(990, 320, 'coupe A-B', NAVY, 16, gras=True, ancre='la')
    return dz


# --- Leçon 306 : étages du Kilimandjaro -----------------------------------------------------

def s_kilimandjaro():
    dz = Dessin(620)
    bas, haut = 560, 60          # 0 et 6 000 m
    def y(m):
        return bas - (bas - haut) * m / 6000
    cx, pied, sommet = 440, 800, 5895
    def w(m):
        return 340 * (sommet - m) / (sommet - pied)
    etages = [
        (pied, 1800, 'savane et cultures', 'jusqu’à 1 800 m', JAUNE),
        (1800, 2800, 'forêt dense de montagne', '1 800 à 2 800 m', VERT_FORET),
        (2800, 4000, 'landes et bruyères', '2 800 à 4 000 m', LANDE),
        (4000, 5000, 'désert alpin de cailloux', '4 000 à 5 000 m', (205, 200, 196)),
        (5000, sommet, 'glaciers et neiges', '5 000 m au sommet', BLANC),
    ]
    for a, b, nom, alt, fond in etages:
        dz.poly([(cx - w(a), y(a)), (cx + w(a), y(a)), (cx + w(b), y(b)), (cx - w(b), y(b))], fond=fond)
        dz.ligne((cx - w(a), y(a)), (cx + w(a), y(a)), GRIS_FONCE, 1.5)
        ym = (y(a) + y(b)) / 2
        dz.legende((cx + w((a + b) / 2) - 10, ym), (cx + 380, ym), f'{nom}\n{alt}', NAVY, 17)
    dz.polyligne([(cx - w(pied), y(pied)), (cx, y(sommet)), (cx + w(pied), y(pied))], NAVY, 3)
    dz.ligne((40, y(pied)), (cx - w(pied), y(pied)), NAVY, 3)
    dz.ligne((cx + w(pied), y(pied)), (cx + 360, y(pied)), NAVY, 3)
    # Axe des altitudes.
    dz.ligne((70, bas), (70, haut - 6), NAVY, 2.5)
    for m in range(0, 6001, 1000):
        dz.ligne((62, y(m)), (70, y(m)), NAVY, 2)
        dz.texte(56, y(m), f'{m:,}'.replace(',', ' '), NAVY, 14, ancre='rm')
    dz.texte(80, haut - 20, 'altitude (m)', NAVY, 15, gras=True, ancre='lm')
    dz.legende((cx, y(sommet)), (cx - 90, y(sommet) - 4), 'sommet ≈ 5 895 m', NAVY, 16, ancre='rm')
    dz.texte(555, 600, 'La température baisse d’environ 0,6 °C tous les 100 m : la végétation change par étages.',
             GRIS_FONCE, 15, ancre='mm')
    return dz


SCHEMAS = [
    (291, '02_mouvements_terre.md', 'lecon291_schema1_saisons.png', s_saisons,
     '*[Schéma : la Terre en quatre positions autour du Soleil, avec l’axe des pôles toujours incliné dans la même direction ; 21 juin (solstice, Soleil au zénith sur le tropique du Cancer), 21 décembre (solstice, Soleil au zénith sur le tropique du Capricorne), 21 mars et 23 septembre (équinoxes, Soleil au zénith sur l’équateur)]*',
     'La Terre en quatre positions autour du Soleil, axe des pôles toujours incliné dans la même direction : solstices du 21 juin (tropique du Cancer) et du 21 décembre (tropique du Capricorne), équinoxes du 21 mars et du 23 septembre (équateur)'),
    (292, '03_tp_planetes_representations.md', 'lecon292_schema1_projections.png', s_projections,
     '*[Schéma : trois petits dessins côte à côte montrant le globe avec un cylindre autour de l’équateur (projection cylindrique), un cône posé sur l’hémisphère Nord (projection conique) et un plan touchant le pôle Nord (projection azimutale)]*',
     'Trois projections : un cylindre qui touche le globe à l’équateur (cylindrique), un cône posé sur l’hémisphère Nord (conique), un plan qui touche le pôle Nord (azimutale)'),
    (294, '05_eaux_marines.md', 'lecon294_schema1_fond_oceanique.png', s_fond_oceanique,
     '*[Schéma : coupe d’un fond océanique, de gauche à droite : la côte, le plateau continental (jusqu’à 200 m), le talus continental, la plaine abyssale (4 000 à 6 000 m), une dorsale au milieu et une fosse océanique au bord opposé]*',
     'Coupe d’un fond océanique : côte, plateau continental jusqu’à 200 m, talus continental, plaine abyssale de 4 000 à 6 000 m, dorsale au milieu et fosse océanique au bord opposé ; sans échelle'),
    (295, '07_atmosphere.md', 'lecon295_schema1_couches_atmosphere.png', s_atmosphere,
     '*[Schéma : coupe verticale de l’atmosphère de 0 à 120 km ; les quatre couches empilées (troposphère, stratosphère, mésosphère, thermosphère) avec leurs limites ; à droite, la courbe de la température qui baisse, monte, baisse puis monte ; repères : nuages et Everest (8 849 m) dans la troposphère, couche d’ozone vers 25 km, étoiles filantes dans la mésosphère]*',
     'Les quatre couches de l’atmosphère de 0 à 120 km (troposphère, stratosphère, mésosphère, thermosphère) et la courbe de la température qui baisse, monte, baisse puis monte ; Everest, couche d’ozone vers 25 km, étoiles filantes'),
    (296, '08_facteurs_climat.md', 'lecon296_schema1_versants.png', s_versants,
     '*[Schéma : coupe d’une montagne avec un vent humide venant de la mer à gauche ; l’air monte sur le versant au vent, forme des nuages et donne des pluies ; il redescend sec et plus chaud sur le versant sous le vent, à droite, où le paysage est aride]*',
     'Coupe d’une montagne : le vent humide venu de la mer monte sur le versant au vent, forme des nuages et donne des pluies ; il redescend sec et plus chaud sur le versant sous le vent, au paysage aride'),
    (308, '10_tp_climats_diagrammes.md', 'lecon308_schema1_diagramme_dakar.png', s_ombrothermique,
     '*[Schéma : diagramme ombrothermique de Dakar construit avec les données du tableau ; barres bleues des précipitations (axe de droite, 0 à 200 mm), courbe rouge des températures (axe de gauche, 0 à 100 °C à la même hauteur, 1 °C pour 2 mm) ; les barres ne dépassent la courbe qu’en juillet, août et septembre]*',
     'Diagramme ombrothermique de Dakar : barres des précipitations (0 à 200 mm à droite) et courbe des températures (0 à 100 °C à gauche, 1 °C pour 2 mm) ; les barres ne dépassent la courbe qu’en juillet, août et septembre'),
    (298, '11_tectonique_isostasie.md', 'lecon298_schema1_dorsale_subduction.png', s_tectonique,
     '*[Schéma : coupe de la lithosphère de gauche à droite ; au milieu de l’océan, une dorsale où les deux plaques s’écartent (flèches opposées) et où le magma remonte ; à droite, la plaque océanique plonge sous une plaque continentale (subduction), avec une fosse océanique et une chaîne de montagnes volcanique sur le continent ; en dessous, l’asthénosphère]*',
     'Coupe de la lithosphère : à la dorsale, les plaques s’écartent et le magma remonte ; à droite, la plaque océanique plonge sous la plaque continentale (subduction), avec une fosse et une chaîne volcanique ; en dessous, l’asthénosphère'),
    (299, '12_roches.md', 'lecon299_schema1_cycle_roches.png', s_cycle_roches,
     '*[Schéma : cycle des roches en boucle ; magma, refroidissement, roches magmatiques ; érosion et dépôt, roches sédimentaires ; enfouissement, chaleur et pression, roches métamorphiques ; fusion, retour au magma ; flèches entre les étapes]*',
     'Cycle des roches : le magma refroidit en roches magmatiques ; l’érosion et le dépôt donnent des roches sédimentaires ; l’enfouissement, la chaleur et la pression des roches métamorphiques ; la fusion ramène au magma'),
    (300, '13_types_structure.md', 'lecon300_schema1_cuesta.png', s_cuesta,
     '*[Schéma : coupe d’une cuesta ; couches inclinées vers la droite, alternant une couche dure (calcaire) au-dessus d’une couche tendre (argile) ; à gauche une dépression, puis le front raide, le sommet et le revers en pente douce vers la droite ; une butte-témoin isolée dans la dépression]*',
     'Coupe d’une cuesta : couches inclinées, calcaire dur sur argile tendre ; dépression creusée dans l’argile, front raide, sommet, revers en pente douce, et une butte-témoin isolée dans la dépression'),
    (300, '13_types_structure.md', 'lecon300_schema2_horst_fosse.png', s_failles,
     '*[Schéma : coupe d’un relief faillé avec trois failles verticales ; un bloc soulevé (horst) à gauche, un bloc effondré (fossé d’effondrement) au centre, des flèches montrant le mouvement des blocs]*',
     'Relief faillé : trois failles verticales, un bloc soulevé (horst) à gauche et un bloc effondré (fossé d’effondrement, avec un lac) au centre ; les mêmes couches sont décalées d’un bloc à l’autre'),
    (309, '16_tp_relief_coupe.md', 'lecon309_schema1_coupe_topographique.png', s_coupe,
     '*[Schéma : en haut, une petite carte avec des courbes de niveau de 20 m en 20 m formant une colline (sommet à 120 m) et une vallée, et un trait de coupe A-B ; en bas, la coupe topographique correspondante, avec la ligne de base, l’axe des altitudes de 0 à 140 m et le profil qui monte vers la colline puis descend vers la vallée]*',
     'En haut, carte avec des courbes de niveau tous les 20 m (colline vers 120 m, vallée et rivière) et un trait de coupe A-B ; en bas, la coupe topographique A-B, avec la ligne de base et les altitudes de 0 à 140 m'),
    (306, '20_montagnes_littoraux.md', 'lecon306_schema1_etages_kilimandjaro.png', s_kilimandjaro,
     '*[Schéma : profil du Kilimandjaro avec ses étages de végétation, du pied au sommet : savane et cultures (jusqu’à 1 800 m environ), forêt dense de montagne (1 800 à 2 800 m), landes et bruyères (2 800 à 4 000 m), désert alpin de cailloux (4 000 à 5 000 m), glaciers et neiges au sommet (environ 5 895 m)]*',
     'Étages de végétation du Kilimandjaro : savane et cultures jusqu’à 1 800 m, forêt dense de 1 800 à 2 800 m, landes et bruyères jusqu’à 4 000 m, désert alpin jusqu’à 5 000 m, glaciers et neiges au sommet (5 895 m)'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, brouillon, fichier, fonction, repere, description in SCHEMAS:
        # Le repère doit figurer tel quel dans le brouillon (et donc dans lecons.corps).
        assert repere in (BROUILLONS / brouillon).read_text(encoding='utf-8'), fichier
        # Mêmes règles que deposer_schemas.py : au plus 300 caractères, ni crochet ni retour à la ligne.
        assert len(description) <= 300 and not any(c in description for c in '[]\n'), fichier
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
