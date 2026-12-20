"""Dessine les 9 schémas des leçons de SVT de 5ème (390 à 399).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_svt_5e.py

Produit dans contenu/schemas_svt_5e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - même toile `Dessin` et même palette que les sciences physiques
    (dessiner_schemas_pc_4e.py) et la SVT de 4ème (on reprend `pts_ellipse`) ;
  - schémas volontairement simplifiés, à la manière des cahiers : vues en
    coupe ou de profil, aplats de couleur, légendes reliées par un trait fin ;
  - les grandeurs dessinées suivent le texte des leçons : 21 jours
    d'incubation, 5 mues du criquet, ordre de dépôt des particules du sol
    (les plus grosses au fond), horizons litière, A, B, C, roche-mère ;
  - les placements « au hasard » (graviers, grains, débris) utilisent un
    générateur à graine fixe : relancer le script redonne les mêmes images.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
import random
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)
from dessiner_schemas_svt_4e import pts_ellipse

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_svt_5e'

# Couleurs propres à ces schémas.
HERBE = (196, 214, 140)        # contenu de la panse et du bonnet
FEUILLET = (190, 160, 120)
CAILLETTE = (235, 170, 170)
CHAIR = (240, 200, 190)
CUTICULE = (186, 200, 120)     # corps du criquet
VERT_FEUILLE = (88, 160, 70)
VERT_CLAIR = (170, 215, 140)
PETALE = (236, 120, 160)
JAUNE_ANTHERE = (240, 200, 50)
BRUN = (140, 95, 55)
BRUN_CLAIR = (200, 160, 110)
SABLE = (232, 210, 160)
LIMON = (196, 160, 110)
ARGILE = (170, 110, 80)
EAU_TROUBLE = (226, 214, 190)
HUMUS = (80, 58, 40)
HORIZON_B = (196, 120, 70)
ROCHE = (150, 150, 158)
ROCHE_ALTEREE = (190, 186, 180)
JAUNE_OEUF = (248, 186, 50)
BLANC_OEUF = (250, 247, 225)
AIR = (225, 238, 250)
QUARTZ = (226, 230, 236)


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la SVT de 5ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin

    def ellipse(self, cx, cy, rx, ry, fond=None, trait=NAVY, e=3, angle=0):
        self.poly(pts_ellipse(cx, cy, rx, ry, angle), fond, trait, e)

    def tube(self, pts, couleur, e=26, bord=NAVY):
        """Conduit (œsophage, intestin) : trait large bordé d'un trait foncé."""
        self.polyligne(pts, bord, e + 5)
        self.polyligne(pts, couleur, e)


def bezier(a, c, b, n=24):
    """Points d'une courbe de Bézier quadratique de a à b, de point de contrôle c."""
    pts = []
    for k in range(n + 1):
        t = k / n
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1]
        pts.append((x, y))
    return pts


def feuille(base_pt, pointe, largeur, courbure=0.0):
    """Contour en amande entre base_pt et pointe (pétale, sépale, foliole).

    `courbure` décale les deux points de contrôle dans le même sens (forme arquée).
    """
    dx, dy = pointe[0] - base_pt[0], pointe[1] - base_pt[1]
    lg = math.hypot(dx, dy)
    nx, ny = -dy / lg, dx / lg
    mx, my = (base_pt[0] + pointe[0]) / 2, (base_pt[1] + pointe[1]) / 2
    c1 = (mx + nx * (largeur + courbure), my + ny * (largeur + courbure))
    c2 = (mx - nx * (largeur - courbure), my - ny * (largeur - courbure))
    return bezier(base_pt, c1, pointe) + bezier(pointe, c2, base_pt)[1:]


# --- Leçon 390 : tube digestif de la vache -------------------------------------

def s_vache():
    dz = Dessin(660)
    # Bouche (tête schématisée) et œsophage.
    dz.ellipse(110, 130, 80, 48, CHAIR, NAVY, 3)
    dz.texte(110, 130, 'bouche', NAVY, 18, ancre='mm')
    J = (380, 215)                           # arrivée de l'œsophage sur l'estomac
    # Un seul conduit, de la bouche jusqu'au feuillet, pour éviter un raccord visible.
    dz.tube([(180, 150), (280, 180), J, (560, 215)], CHAIR, 24)
    # Les quatre poches de l'estomac.
    dz.ellipse(500, 380, 175, 125, HERBE, NAVY, 3)           # panse
    dz.cercle(300, 360, 62, (176, 200, 120), NAVY, 3)        # bonnet
    dz.cercle(640, 205, 66, FEUILLET, NAVY, 3)               # feuillet
    for k in range(-3, 4):                                    # lames du feuillet
        dz.ligne((610 + k * 2, 205 + k * 14), (675 + k * 2, 205 + k * 14), (150, 120, 85), 2)
    dz.ellipse(790, 310, 105, 46, CAILLETTE, NAVY, 3, angle=35)   # caillette
    # Intestin : long conduit replié.
    intestin = [(870, 360), (900, 420), (1060, 430), (1060, 470), (880, 480), (880, 520),
                (1060, 530), (1060, 570), (880, 580), (860, 620)]
    dz.tube(intestin, (245, 205, 185), 18)
    # Trajet de l'herbe.
    dz.fleche((240, 165), (330, 192), BLEU, 4, 18)
    dz.fleche((420, 250), (470, 320), BLEU, 4, 18)
    dz.fleche((420, 400), (360, 380), BLEU, 4, 18)
    dz.fleche((270, 300), (150, 185), ORANGE, 4, 18, tirets=10)
    dz.texte(140, 255, 'remontée vers\nla bouche :\nrumination', ORANGE, 18, ancre='mm')
    dz.fleche((470, 200), (568, 200), VERT, 4, 18)
    dz.fleche((690, 255), (730, 280), VERT, 4, 18)
    dz.fleche((860, 345), (890, 395), VERT, 4, 18)
    # Légendes.
    dz.legende((260, 178), (300, 85), 'œsophage', NAVY, 18, 'lm')
    dz.legende((560, 470), (560, 560), 'panse (rumen)', NAVY, 18, 'mt')
    dz.legende((290, 410), (250, 500), 'bonnet', NAVY, 18, 'rm')
    dz.legende((660, 145), (720, 90), 'feuillet', NAVY, 18, 'lm')
    dz.legende((820, 290), (900, 250), 'caillette (vrai estomac)', NAVY, 18, 'lm')
    dz.legende((1000, 470), (1000, 380), 'intestin', NAVY, 18, 'mb')
    # Clé des flèches.
    dz.fleche((40, 600), (90, 600), BLEU, 4, 16)
    dz.texte(100, 600, '1re descente', NAVY, 17, ancre='lm')
    dz.fleche((240, 600), (290, 600), ORANGE, 4, 16, tirets=8)
    dz.texte(300, 600, 'remontée', NAVY, 17, ancre='lm')
    dz.fleche((420, 600), (470, 600), VERT, 4, 16)
    dz.texte(480, 600, '2e descente, après la rumination', NAVY, 17, ancre='lm')
    return dz


# --- Leçon 395 : appareil respiratoire du criquet ------------------------------

def s_criquet_respiration():
    dz = Dessin(560)
    # Pattes (derrière le corps).
    dz.polyligne([(300, 300), (270, 390), (240, 430)], GRIS_FONCE, 5)
    dz.polyligne([(340, 300), (350, 400), (330, 440)], GRIS_FONCE, 5)
    dz.polyligne([(400, 300), (600, 345), (520, 450)], GRIS_FONCE, 7)   # grande patte sauteuse
    # Corps : tête, thorax, abdomen annelé.
    dz.ellipse(690, 265, 320, 66, CUTICULE, NAVY, 3)
    for k in range(1, 10):
        x = 420 + k * 54
        hy = 66 * math.sqrt(max(0.0, 1 - ((x - 690) / 320) ** 2))
        dz.ligne((x, 265 - hy + 4), (x, 265 + hy - 4), (140, 150, 90), 2)
    dz.ellipse(320, 255, 95, 72, CUTICULE, NAVY, 3)
    dz.ellipse(170, 245, 72, 62, CUTICULE, NAVY, 3)
    dz.cercle(150, 225, 14, GRIS_FONCE, None)                     # œil
    dz.polyligne([(190, 195), (230, 120), (300, 70)], GRIS_FONCE, 3)   # antenne
    # Organe irrigué : un muscle du thorax.
    dz.ellipse(320, 222, 50, 20, (235, 160, 150), (180, 100, 95), 2)
    # Trachée principale, branches vers chaque stigmate et trachéoles.
    stigmates = [290, 350] + [450 + 60 * k for k in range(9)]
    dz.polyligne([(250, 250), (1000, 250)], BLEU, 6)
    for x in stigmates:
        yb = 300 if x < 420 else 265 + 66 * math.sqrt(max(0.0, 1 - ((x - 690) / 320) ** 2)) - 10
        dz.ligne((x, 250), (x, yb), BLEU, 4)
        dz.cercle(x, yb, 6, BLANC, NAVY, 2)
    for x in [300, 340] + [480 + 120 * k for k in range(4)]:
        for sens in (-1, 1):
            a = (x, 250)
            b = (x + 18, 250 + sens * 30)
            dz.ligne(a, b, BLEU, 2)
            dz.ligne(b, (b[0] - 8, b[1] + sens * 14), BLEU, 1.5)
            dz.ligne(b, (b[0] + 14, b[1] + sens * 12), BLEU, 1.5)
    # Air qui entre et ressort par un stigmate.
    x0 = 870
    yb0 = 265 + 66 * math.sqrt(1 - ((x0 - 690) / 320) ** 2) - 10
    dz.fleche((x0 - 14, yb0 + 80), (x0 - 14, yb0 + 14), BLEU, 3, 14)
    dz.fleche((x0 + 14, yb0 + 14), (x0 + 14, yb0 + 80), GRIS_FONCE, 3, 14)
    dz.texte(x0, yb0 + 100, 'air', NAVY, 18, ancre='mt')
    # Légendes.
    dz.texte(170, 330, 'tête', GRIS_FONCE, 18, ancre='mm')
    dz.texte(320, 345, 'thorax', GRIS_FONCE, 18, ancre='mt')
    dz.texte(960, 175, 'abdomen', GRIS_FONCE, 18, ancre='mm')
    dz.legende((750, 250), (820, 120), 'trachée principale', NAVY, 18, 'lm')
    dz.legende((617, 222), (650, 150), 'trachéoles', NAVY, 18, 'rm')
    dz.legende((330, 210), (400, 120), 'organe (muscle)', NAVY, 18, 'lm')
    st = stigmates[5]
    yst = 265 + 66 * math.sqrt(1 - ((st - 690) / 320) ** 2) - 10
    dz.legende((st, yst + 6), (700, 440), 'stigmate (orifice\nrespiratoire)', NAVY, 18, 'rm')
    dz.texte(555, 525, 'Criquet vu de profil : l’air entre par les stigmates et arrive aux organes par les trachées',
             GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Leçon 396 : œuf de poule et croissance du criquet --------------------------

def s_oeuf():
    dz = Dessin(560)
    cx, cy, rx, ry = 400, 280, 300, 200
    dz.ellipse(cx, cy, rx, ry, (245, 232, 210), NAVY, 4)              # coquille
    interieur = pts_ellipse(cx, cy, rx - 14, ry - 14)
    dz.poly(interieur, BLANC_OEUF, (150, 130, 110), 2)                  # membrane et blanc
    # Chambre à air au gros bout (à gauche) : partie de l'intérieur où x < 150.
    xc = 150
    chambre = [p for p in interieur if p[0] <= xc]
    chambre.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    haut = (xc, cy - (ry - 14) * math.sqrt(1 - ((xc - cx) / (rx - 14)) ** 2))
    bas = (xc, cy + (ry - 14) * math.sqrt(1 - ((xc - cx) / (rx - 14)) ** 2))
    gauche = [p for p in interieur if p[0] < xc]
    gauche.sort(key=lambda p: -p[1])
    dz.poly([bas] + gauche + [haut], AIR, None)
    dz.ligne(haut, bas, (150, 130, 110), 2)
    # Jaune et germe.
    dz.cercle(cx + 30, cy + 10, 100, JAUNE_OEUF, (200, 140, 30), 3)
    dz.cercle(cx + 30, cy - 78, 15, BLANC, (200, 140, 30), 2)
    # Légendes.
    dz.legende((cx + 230, cy - 130), (800, 80), 'coquille', NAVY, 19, 'lm')
    dz.legende((cx + 30, cy - 78), (800, 170), 'germe (embryon)', NAVY, 19, 'lm')
    dz.legende((cx + 285, cy + 10), (800, 260), 'membrane coquillière', NAVY, 19, 'lm')
    dz.legende((cx + 110, cy + 60), (800, 350), 'jaune (réserves)', NAVY, 19, 'lm')
    dz.legende((cx + 200, cy + 110), (800, 440), 'blanc (albumen,\nréserves et eau)', NAVY, 19, 'lm')
    dz.legende((125, cy), (60, 520), 'chambre à air', NAVY, 19, 'lm')
    return dz


def s_croissance_criquet():
    dz = Dessin(580)
    x0, y0, x1, y1 = 140, 490, 1030, 60
    jours_max, taille_max = 40, 50

    def X(j):
        return x0 + (x1 - x0) * j / jours_max

    def Y(t):
        return y0 - (y0 - y1) * t / taille_max

    for t in range(10, 51, 10):
        dz.ligne((x0, Y(t)), (x1, Y(t)), GRIS_CLAIR, 1)
        dz.texte(x0 - 12, Y(t), str(t), GRIS_FONCE, 16, ancre='rm')
    for j in range(5, 41, 5):
        dz.ligne((X(j), y0), (X(j), y0 + 8), GRIS_FONCE, 2)
        dz.texte(X(j), y0 + 14, str(j), GRIS_FONCE, 16, ancre='mt')
    dz.texte(x0 - 12, y0 + 14, '0', GRIS_FONCE, 16, ancre='rt')
    dz.fleche((x0, y0), (x1 + 30, y0), NAVY, 3, 14)
    dz.fleche((x0, y0), (x0, y1 - 30), NAVY, 3, 14)
    dz.texte(x1 + 20, y0 + 40, 'temps (jours)', NAVY, 17, ancre='rm')
    dz.texte(x0 + 10, y1 - 30, 'taille (mm)', NAVY, 17, ancre='lm')
    # Paliers et mues : (début du palier, taille).
    paliers = [(0, 7), (5, 11), (10, 16), (16, 23), (22, 32), (29, 46)]
    # Chaque palier va du début de sa période à la mue suivante (montée presque verticale).
    pts = []
    for i, (j, t) in enumerate(paliers):
        fin = paliers[i + 1][0] - 0.4 if i + 1 < len(paliers) else 40
        pts.append((X(j), Y(t)))
        pts.append((X(fin), Y(t)))
    dz.polyligne(pts, ROUGE, 4)
    noms = ['1re mue', '2e mue', '3e mue', '4e mue', '5e mue']
    for i, nom in enumerate(noms):
        j, t = paliers[i + 1]
        tprec = paliers[i][1]
        dz.texte(X(j) - 8, Y((t + tprec) / 2), nom, ROUGE, 15, ancre='rm')
    dz.legende((X(1), Y(7)), (X(2), Y(22)), 'éclosion :\nlarve sans ailes', NAVY, 16, 'mb')
    dz.legende((X(13), Y(16)), (X(13), Y(33)), 'palier : cuticule rigide,\nla taille ne change pas', NAVY, 16, 'mb')
    dz.legende((X(35), Y(46)), (X(35), Y(36)), 'adulte (imago) :\nne mue plus,\nne grandit plus', NAVY, 16, 'mt')
    dz.texte(555, 560, 'Croissance discontinue du criquet : la taille augmente brusquement à chaque mue',
             GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Leçon 397 : coupe d'une fleur ---------------------------------------------

def s_fleur():
    dz = Dessin(640)
    cx = 555
    # Pédoncule et réceptacle.
    dz.poly([(cx - 12, 600), (cx + 12, 600), (cx + 14, 470), (cx - 14, 470)], VERT_FEUILLE, NAVY, 2)
    dz.poly(bezier((cx - 80, 440), (cx, 500), (cx + 80, 440)) + [(cx + 70, 425), (cx - 70, 425)],
            VERT_CLAIR, NAVY, 2)
    # Sépales (vers l'extérieur et le bas) et pétales (grands, vers le haut).
    for s in (-1, 1):
        dz.poly(feuille((cx + s * 70, 440), (cx + s * 210, 470), 26, courbure=-s * 10), VERT_FEUILLE, NAVY, 2)
        dz.poly(feuille((cx + s * 62, 425), (cx + s * 330, 170), 70, courbure=s * 30), PETALE, NAVY, 2)
    # Étamines : filet et anthère.
    anthers = []
    for s in (-1, 1):
        for k, (dx, h) in enumerate(((95, 230), (150, 270))):
            pied = (cx + s * (45 + 10 * k), 425)
            tete = (cx + s * dx, h)
            dz.polyligne(bezier(pied, (cx + s * (40 + 30 * k), 330), tete), (120, 140, 60), 4)
            dz.ellipse(tete[0], tete[1] - 18, 13, 24, JAUNE_ANTHERE, (170, 130, 20), 2, angle=s * 15)
            anthers.append((tete[0], tete[1] - 18))
    rnd = random.Random(5)
    for _ in range(14):
        ax, ay = anthers[2]
        dz.cercle(ax + rnd.uniform(-50, 10), ay + rnd.uniform(-100, -55), 3.5, JAUNE_ANTHERE, (170, 130, 20), 1)
    # Pistil : ovaire avec ovules, style, stigmate.
    dz.ellipse(cx, 375, 48, 52, (200, 230, 170), NAVY, 3)
    for oy in (345, 375, 405):
        dz.ellipse(cx, oy, 12, 9, BLANC, (110, 140, 80), 2)
    dz.poly([(cx - 8, 325), (cx + 8, 325), (cx + 6, 190), (cx - 6, 190)], (200, 230, 170), NAVY, 2)
    dz.ellipse(cx, 180, 26, 14, (170, 210, 110), NAVY, 2)
    # Légendes : à gauche les pièces stériles et mâles, à droite le pistil.
    gx, dx = 60, 1050
    dz.legende((cx - 300, 210), (gx + 130, 90), 'pétale (corolle)', NAVY, 18, 'rm')
    dz.legende((anthers[1][0], anthers[1][1]), (gx + 130, 170), 'anthère', NAVY, 18, 'rm')
    dz.legende((cx - 125, 340), (gx + 130, 260), 'filet', NAVY, 18, 'rm')
    dz.texte(gx + 30, 215, 'étamine', VERT, 18, gras=True, ancre='lm')
    dz.legende((cx - 180, 465), (gx + 130, 470), 'sépale (calice)', NAVY, 18, 'rm')
    dz.legende((cx - 40, 445), (gx + 130, 540), 'réceptacle', NAVY, 18, 'rm')
    dz.legende((cx, 590), (gx + 280, 600), 'pédoncule', NAVY, 18, 'rm')
    dz.legende((cx + 22, 180), (dx - 130, 90), 'stigmate', NAVY, 18, 'lm')
    dz.legende((cx + 6, 260), (dx - 130, 170), 'style', NAVY, 18, 'lm')
    dz.legende((cx + 45, 360), (dx - 130, 300), 'ovaire', NAVY, 18, 'lm')
    dz.legende((cx + 10, 405), (dx - 130, 380), 'ovule', NAVY, 18, 'lm')
    dz.texte(dx - 120, 235, 'pistil', VERT, 18, gras=True, ancre='lm')
    dz.legende((anthers[2][0] - 15, anthers[2][1] - 90), (720, 40), 'grains de pollen', NAVY, 18, 'lm')
    return dz


# --- Leçon 398 : cycle de la fougère -------------------------------------------

def icone_fougere(dz, x, y, h=90, jeune=False):
    """Fronde stylisée : axe arqué et folioles par paires."""
    axe = bezier((x, y + h / 2), (x - h * 0.1, y), (x + h * 0.25, y - h / 2))
    dz.polyligne(axe, (60, 110, 50), 3)
    for k in range(2, len(axe) - 2, 3):
        px, py = axe[k]
        taille = h * 0.28 * (1 - k / len(axe) * 0.6)
        for s in (-1, 1):
            dz.poly(feuille((px, py), (px + s * taille, py - taille * 0.3), taille * 0.25), VERT_FEUILLE)


def icone_prothalle(dz, x, y, r=30, fond=VERT_CLAIR):
    """Prothalle en forme de cœur (pointe vers le bas)."""
    pts = bezier((x, y + r), (x - 2.2 * r, y - 0.2 * r), (x - 0.5 * r, y - r)) + \
        bezier((x - 0.5 * r, y - r), (x, y - 1.1 * r), (x, y - 0.55 * r))[1:] + \
        bezier((x, y - 0.55 * r), (x, y - 1.1 * r), (x + 0.5 * r, y - r))[1:] + \
        bezier((x + 0.5 * r, y - r), (x + 2.2 * r, y - 0.2 * r), (x, y + r))[1:]
    dz.poly(pts, fond, (60, 110, 50), 2)


def s_fougere():
    dz = Dessin(720)
    cx, cy, rx, ry = 555, 365, 390, 255
    etapes = ['plante feuillée', 'sporanges\nsous les feuilles', 'spores', 'prothalle',
              'gamètes mâles\net femelles', 'cellule œuf', 'jeune fougère\nsur le prothalle']
    n = len(etapes)
    pos = [(cx + rx * math.cos(math.radians(-90 + 360 * k / n)),
            cy + ry * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
    # Flèches entre étapes (sur l'ellipse, en évitant les icônes).
    entre = ['libération,\nvent', '', 'germination\n(sol humide)', '', 'fécondation\ndans l’eau', 'développement', 'croissance']
    for k in range(n):
        # Marge de 19° autour de chaque étape : la flèche ne passe ni sur l'icône ni sur le nom.
        a0 = -90 + 360 * k / n + 19
        a1 = -90 + 360 * (k + 1) / n - 19
        arc = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
               for a in [a0 + (a1 - a0) * t / 20 for t in range(21)]]
        couleur = BLEU if k == 4 else GRIS_FONCE
        dz.polyligne(arc[:-1], couleur, 3)
        dz.pointe(arc[-3], arc[-1], couleur, 16)
        if entre[k]:
            am = math.radians((a0 + a1) / 2)
            ex, ey = cx + (rx - 95) * math.cos(am), cy + (ry - 60) * math.sin(am)
            dz.texte(ex, ey, entre[k], BLEU if k == 4 else GRIS_FONCE, 16, ancre='mm')
    # Icônes.
    x, y = pos[0]
    icone_fougere(dz, x, y - 15, 100)
    x, y = pos[1]
    dz.poly(feuille((x - 55, y - 10), (x + 55, y - 10), 26), VERT_FEUILLE, (60, 110, 50), 2)
    for k in range(-3, 4):
        dz.cercle(x + k * 13, y - 4, 5, BRUN, None)
    x, y = pos[2]
    rnd = random.Random(11)
    for _ in range(12):
        dz.cercle(x + rnd.uniform(-35, 35), y - 10 + rnd.uniform(-18, 18), 4, BRUN, None)
    x, y = pos[3]
    icone_prothalle(dz, x, y - 8, 30)
    x, y = pos[4]
    dz.cercle(x + 25, y - 10, 15, (245, 190, 200), (170, 90, 110), 2)       # gamète femelle
    for k in range(3):                                                        # gamètes mâles ciliés
        gx, gy = x - 35 + k * 14, y - 22 + k * 12
        dz.cercle(gx, gy, 4, (90, 110, 200), None)
        dz.polyligne([(gx - 4, gy), (gx - 14, gy - 5), (gx - 22, gy + 1)], (90, 110, 200), 1.5)
    x, y = pos[5]
    dz.ellipse(x, y - 10, 46, 26, BLEU_CLAIR, None)                           # goutte d'eau
    dz.cercle(x, y - 10, 15, (245, 210, 200), (170, 90, 110), 2)
    dz.cercle(x, y - 10, 5, (170, 90, 110), None)
    x, y = pos[6]
    icone_prothalle(dz, x - 5, y + 5, 24)
    icone_fougere(dz, x - 2, y - 30, 50, jeune=True)
    # Noms des étapes sous les icônes.
    # Noms sous les icônes, sauf pour les deux étapes du haut sur les côtés : à côté de
    # l'icône, vers l'extérieur, pour laisser la place aux flèches qui en partent.
    for k, (x, y) in enumerate(pos):
        if k == 1:
            dz.texte(x + 70, y - 8, etapes[k], NAVY, 18, gras=True, ancre='lm')
        elif k == 6:
            dz.texte(x - 50, y - 8, etapes[k], NAVY, 18, gras=True, ancre='rm')
        else:
            dz.texte(x, y + 50 if k else y + 55, etapes[k], NAVY, 18, gras=True, ancre='mt')
    # Au centre : les deux plantes du cycle.
    dz.texte(cx, cy - 40, 'Cycle de développement\nde la fougère', NAVY, 20, gras=True, ancre='mm')
    dz.texte(cx, cy + 40, 'la plante feuillée produit les spores ;\nle prothalle produit les gamètes',
             GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Leçon 392 : bocal de sédimentation ----------------------------------------

def s_bocal():
    dz = Dessin(620)
    x1, x2, haut, fond = 400, 700, 110, 560
    couches = [  # (bas, haut, couleur, nom)
        (560, 505, None, 'graviers'),
        (505, 430, SABLE, 'sable'),
        (430, 385, LIMON, 'limon'),
        (385, 350, ARGILE, 'argile'),
        (350, 175, EAU_TROUBLE, 'eau trouble'),
    ]
    dz.rect(x1, 505, x2, 560, (225, 222, 215), None)
    rnd = random.Random(2)
    for _ in range(60):                                       # graviers
        gx, gy = rnd.uniform(x1 + 14, x2 - 14), rnd.uniform(515, 550)
        dz.ellipse(gx, gy, rnd.uniform(9, 15), rnd.uniform(7, 11), (150, 148, 140), (110, 108, 100), 1.5,
                   angle=rnd.uniform(0, 180))
    for bas, ht, couleur, _ in couches[1:]:
        dz.rect(x1, ht, x2, bas, couleur, None)
    for _ in range(260):                                      # grains de sable
        dz.point(rnd.uniform(x1 + 6, x2 - 6), rnd.uniform(436, 500), 2.2, (190, 160, 100))
    for _ in range(120):                                      # limon, plus fin
        dz.point(rnd.uniform(x1 + 6, x2 - 6), rnd.uniform(389, 427), 1.3, (150, 115, 75))
    for _ in range(9):                                        # débris végétaux qui flottent
        dx = rnd.uniform(x1 + 25, x2 - 40)
        dz.ligne((dx, 172 + rnd.uniform(-4, 4)), (dx + rnd.uniform(25, 40), 170 + rnd.uniform(-6, 6)),
                 rnd.choice([BRUN, (90, 130, 60)]), 4)
    # Parois du bocal.
    dz.ligne((x1, haut), (x1, fond), NAVY, 4)
    dz.ligne((x2, haut), (x2, fond), NAVY, 4)
    dz.ligne((x1, fond), (x2, fond), NAVY, 4)
    dz.ligne((x1 - 12, haut), (x1, haut), NAVY, 4)
    dz.ligne((x2, haut), (x2 + 12, haut), NAVY, 4)
    # Légendes à droite, avec la taille des particules.
    xd = 780
    dz.legende((x2 - 60, 171), (xd, 160), 'débris végétaux qui flottent', NAVY, 18, 'lm')
    dz.legende((x2 - 20, 260), (xd, 260), 'eau trouble', NAVY, 18, 'lm')
    dz.legende((x2 - 20, 367), (xd, 345), 'argile (particules très fines)', NAVY, 18, 'lm')
    dz.legende((x2 - 20, 407), (xd, 405), 'limon', NAVY, 18, 'lm')
    dz.legende((x2 - 20, 467), (xd, 467), 'sable', NAVY, 18, 'lm')
    dz.legende((x2 - 20, 532), (xd, 532), 'graviers (les plus gros)', NAVY, 18, 'lm')
    # Flèche : ordre de dépôt.
    dz.fleche((320, 360), (320, 545), GRIS_FONCE, 3, 16)
    dz.texte(300, 450, 'les plus grosses\nparticules se\ndéposent en\npremier, au fond', GRIS_FONCE, 17, ancre='rm')
    dz.texte(550, 60, 'Sol agité dans l’eau, puis laissé au repos', NAVY, 19, gras=True, ancre='mm')
    return dz


# --- Leçon 399 : profil pédologique --------------------------------------------

def s_profil_sol():
    dz = Dessin(660)
    x1, x2 = 360, 720
    couches = [  # (haut, bas, couleur)
        (120, 160, (170, 120, 60)),    # litière
        (160, 290, HUMUS),             # horizon A
        (290, 420, HORIZON_B),         # horizon B
        (420, 530, ROCHE_ALTEREE),     # horizon C
        (530, 610, ROCHE),             # roche-mère
    ]
    for ht, bas, couleur in couches:
        dz.rect(x1, ht, x2, bas, couleur, None)
    rnd = random.Random(4)
    for _ in range(40):                                        # feuilles mortes de la litière
        fx, fy = rnd.uniform(x1 + 15, x2 - 15), rnd.uniform(126, 154)
        a = rnd.uniform(0, math.pi)
        dz.poly(feuille((fx, fy), (fx + 20 * math.cos(a), fy + 8 * math.sin(a)), 5),
                rnd.choice([(200, 150, 70), (150, 100, 45), (215, 175, 90)]))
    for rx in (420, 520, 640):                                 # racines
        pts = [(rx, 120)]
        for k in range(1, 6):
            pts.append((rx + rnd.uniform(-14, 14), 120 + k * 40))
        dz.polyligne(pts, (225, 205, 170), 3)
    for _ in range(40):                                        # fragments de roche de l'horizon C
        px, py = rnd.uniform(x1 + 20, x2 - 20), rnd.uniform(432, 520)
        r = rnd.uniform(8, 18)
        pts = [(px + r * math.cos(t) * rnd.uniform(0.7, 1.1), py + r * math.sin(t) * rnd.uniform(0.6, 1.0))
               for t in [k * math.pi / 3 for k in range(6)]]
        dz.poly(pts, ROCHE, (110, 110, 118), 1.5)
    for fx in (430, 560, 660):                                  # fissures de la roche-mère
        dz.polyligne([(fx, 530), (fx + 10, 560), (fx - 6, 590), (fx + 4, 610)], (100, 100, 108), 2)
    # Végétation en surface.
    for gx in range(x1 + 10, x2, 22):
        dz.ligne((gx, 120), (gx - 6, 98), VERT_FEUILLE, 3)
        dz.ligne((gx, 120), (gx + 6, 100), VERT_FEUILLE, 3)
    dz.ligne((560, 120), (560, 60), BRUN, 8)
    dz.cercle(560, 50, 34, VERT_FEUILLE, None)
    dz.rect(x1, 120, x2, 610, None, NAVY, 3)
    # Pluie et entraînement vers le bas.
    for gx in (760, 790, 820):
        for gy in (40, 80):
            dz.ligne((gx, gy), (gx - 5, gy + 16), BLEU, 3)
    dz.fleche((690, 175), (690, 395), BLEU, 4, 18, tirets=10)
    dz.fleche((660, 185), (660, 395), BLEU, 4, 18, tirets=10)
    dz.texte(750, 300, 'l’eau de pluie entraîne\nl’argile, le fer et les sels\nminéraux de A vers B', BLEU, 17,
             ancre='lm')
    # Noms des horizons à gauche, descriptions courtes.
    xg = 340
    dz.texte(xg, 140, 'litière (feuilles mortes)', NAVY, 18, ancre='rm')
    dz.texte(xg, 225, 'horizon A : humifère,\nsombre, riche en humus', NAVY, 18, ancre='rm')
    dz.texte(xg, 355, 'horizon B : coloré,\nenrichi par ce qui\ndescend de A', NAVY, 18, ancre='rm')
    dz.texte(xg, 475, 'horizon C : roche-mère\naltérée, en morceaux', NAVY, 18, ancre='rm')
    dz.texte(xg, 570, 'roche-mère', NAVY, 18, ancre='rm')
    return dz


# --- Leçon 393 : types de grains de sable ---------------------------------------

def s_grains_sable():
    dz = Dessin(580)
    centres = [200, 555, 910]
    cy, R = 220, 140
    rnd = random.Random(9)
    for cx in centres:
        dz.cercle(cx, cy, R, (250, 248, 240), NAVY, 4)
        dz.cercle(cx, cy, R + 10, None, GRIS, 3)
    # Grain non usé : anguleux, arêtes vives, faces nettes.
    cx = centres[0]
    pts = [(cx - 70, cy - 20), (cx - 25, cy - 75), (cx + 40, cy - 60), (cx + 80, cy - 5),
           (cx + 45, cy + 65), (cx - 30, cy + 70), (cx - 80, cy + 25)]
    dz.poly(pts, QUARTZ, NAVY, 3)
    for a, b in (((cx - 25, cy - 75), (cx + 5, cy)), ((cx + 5, cy), (cx + 80, cy - 5)),
                 ((cx + 5, cy), (cx - 30, cy + 70)), ((cx + 5, cy), (cx - 70, cy - 20))):
        dz.ligne(a, b, GRIS, 2)
    # Grain émoussé luisant : arrondi, lisse, avec un reflet brillant.
    cx = centres[1]
    dz.ellipse(cx, cy, 82, 66, QUARTZ, NAVY, 3, angle=-15)
    dz.ellipse(cx - 28, cy - 28, 22, 11, BLANC, None, angle=-30)
    dz.ellipse(cx - 10, cy - 40, 7, 4, BLANC, None, angle=-30)
    # Grain rond mat : bien rond, surface dépolie (piquetée), sans reflet.
    cx = centres[2]
    dz.cercle(cx, cy, 75, (214, 208, 196), NAVY, 3)
    for _ in range(260):
        a, d = rnd.uniform(0, 2 * math.pi), 70 * math.sqrt(rnd.random())
        dz.point(cx + d * math.cos(a), cy + d * math.sin(a), 1.4, (165, 158, 145))
    textes = [('non usé (NU)', 'anguleux, arêtes vives', 'peu ou pas transporté'),
              ('émoussé luisant (EL)', 'arrondi et brillant', 'longtemps roulé par l’eau'),
              ('rond mat (RM)', 'bien rond et dépoli', 'longtemps transporté par le vent')]
    for cx, (nom, aspect, agent) in zip(centres, textes):
        dz.texte(cx, cy + R + 30, nom, NAVY, 20, gras=True, ancre='mt')
        dz.texte(cx, cy + R + 62, aspect, GRIS_FONCE, 18, ancre='mt')
        dz.texte(cx, cy + R + 92, agent, BLEU, 18, ancre='mt')
    dz.texte(555, 560, 'Grains de sable de quartz vus à la loupe', GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Liste des schémas et manifeste -------------------------------------------

SCHEMAS = [
    (390, 'lecon390_schema1_tube_digestif_vache.png', s_vache,
     '*[Schéma : tube digestif de la vache avec l’œsophage, la panse, le bonnet, le feuillet, la caillette et l’intestin, et une flèche montrant la remontée de l’herbe vers la bouche pendant la rumination]*',
     'Tube digestif de la vache : bouche, œsophage, panse, bonnet, feuillet, caillette et intestin ; flèches bleues pour la première descente de l’herbe, flèche orange pour sa remontée vers la bouche (rumination), flèches vertes pour la deuxième descente'),
    (395, 'lecon395_schema1_respiration_criquet.png', s_criquet_respiration,
     '*[Schéma : appareil respiratoire du criquet, avec les stigmates sur le côté de l’abdomen et du thorax, et les trachées ramifiées en trachéoles jusqu’aux organes]*',
     'Criquet vu de profil : une rangée de stigmates sur le côté du thorax et de l’abdomen, reliés à une trachée principale ; des trachéoles ramifiées partent vers les organes, comme un muscle du thorax ; des flèches montrent l’air qui entre et ressort par un stigmate'),
    (396, 'lecon396_schema1_oeuf_poule.png', s_oeuf,
     '*[Schéma : coupe d’un œuf de poule avec la coquille, la membrane coquillière, la chambre à air, le blanc, le jaune et le germe]*',
     'Coupe d’un œuf de poule : la coquille, la membrane coquillière juste dessous, la chambre à air au gros bout, le blanc (albumen), le jaune et, posé sur le jaune, le germe qui deviendra l’embryon'),
    (396, 'lecon396_schema2_croissance_criquet.png', s_croissance_criquet,
     '*[Schéma : courbe de croissance en escalier du criquet, taille en fonction du temps, avec une montée brusque à chacune des 5 mues]*',
     'Courbe de la taille du criquet en millimètres en fonction du temps en jours : des paliers où la taille ne change pas, séparés par cinq montées brusques, une à chaque mue ; après la 5e mue, l’adulte ne grandit plus'),
    (397, 'lecon397_schema1_coupe_fleur.png', s_fleur,
     '*[Schéma : coupe d’une fleur avec le pédoncule, le réceptacle, les sépales, les pétales, les étamines (filet et anthère) et le pistil (stigmate, style, ovaire contenant les ovules)]*',
     'Coupe d’une fleur : pédoncule, réceptacle, sépales et pétales ; les étamines, formées d’un filet et d’une anthère qui libère des grains de pollen ; au centre le pistil, avec le stigmate, le style et l’ovaire qui contient trois ovules'),
    (398, 'lecon398_schema1_cycle_fougere.png', s_fougere,
     '*[Schéma : cycle de développement de la fougère, en boucle : plante feuillée, sporanges, spores, germination, prothalle, gamètes mâles et femelles, fécondation dans l’eau, cellule œuf, jeune fougère, plante feuillée]*',
     'Cycle de la fougère en boucle : la plante feuillée porte des sporanges sous ses feuilles, qui libèrent des spores ; la spore germe sur un sol humide en prothalle, qui produit des gamètes ; la fécondation dans l’eau donne une cellule œuf, puis une jeune fougère'),
    (392, 'lecon392_schema1_bocal_sedimentation.png', s_bocal,
     '*[Schéma : bocal de sédimentation d’un sol, avec de bas en haut les graviers, le sable, le limon, l’argile, l’eau trouble et les débris végétaux flottant en surface]*',
     'Bocal où un sol a été agité dans l’eau puis laissé au repos : de bas en haut, les graviers, le sable, le limon, l’argile, l’eau trouble et les débris végétaux qui flottent ; les plus grosses particules se sont déposées en premier'),
    (399, 'lecon399_schema1_profil_sol.png', s_profil_sol,
     '*[Schéma : profil pédologique d’un sol évolué, avec de haut en bas la litière, l’horizon A humifère, l’horizon B, l’horizon C de roche altérée et la roche-mère, et des flèches montrant l’eau de pluie qui entraîne des particules vers le bas]*',
     'Profil d’un sol évolué sous des herbes et un arbre : de haut en bas la litière, l’horizon A sombre et humifère traversé de racines, l’horizon B coloré, l’horizon C de roche en morceaux et la roche-mère ; des flèches montrent l’eau de pluie qui entraîne des particules de A vers B'),
    (393, 'lecon393_schema1_grains_sable.png', s_grains_sable,
     '*[Schéma : trois grains de sable vus à la loupe, un grain non usé anguleux, un grain émoussé luisant arrondi et brillant, un grain rond mat dépoli, avec l’agent de transport sous chacun]*',
     'Trois grains de quartz vus à la loupe : un grain non usé, anguleux, peu transporté ; un grain émoussé luisant, arrondi et brillant, roulé par l’eau ; un grain rond mat, dépoli, transporté par le vent'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in SCHEMAS:
        assert len(description) <= 300, f'description trop longue : {fichier}'
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
