"""Dessine les 7 schémas des leçons de SVT de 6ème (509 à 517).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_svt_6e.py

Produit dans contenu/schemas_svt_6e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - même toile et même palette que la SVT de 5ème (dessiner_schemas_svt_5e.py),
    dont on reprend `Dessin`, `bezier` et `feuille` ;
  - schémas simplifiés à la manière des cahiers : aplats de couleur, légendes
    reliées par un trait fin, étapes numérotées dans des pastilles ;
  - les grandeurs suivent le texte des leçons : quatre étapes du saut, stades
    œuf, larve, nymphe, adulte de l'anophèle, six étapes du cycle de l'ascaris,
    courbes de 10 à 40 m avec une équidistance de 10 m.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
import dessiner_schemas_svt_5e as svt5
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)
from dessiner_schemas_svt_4e import pts_ellipse
from dessiner_schemas_svt_5e import BRUN, BRUN_CLAIR, CHAIR, VERT_CLAIR, VERT_FEUILLE, bezier, feuille

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_svt_6e'

# Couleurs propres à ces schémas.
VIOLET_IODE = (88, 60, 140)       # amidon coloré par l'eau iodée
JAUNE_BRUN = (214, 170, 70)       # partie sans amidon
CACHE = (190, 194, 204)           # papier aluminium
PEAU_GRENOUILLE = (120, 170, 80)
CYTOPLASME = (236, 244, 226)
CYTOPLASME_ANIMAL = (250, 232, 222)
VACUOLE = (214, 232, 248)
NOYAU = (170, 120, 190)
TEGUMENT = (176, 110, 80)
COTYLEDON = (244, 226, 180)
EAU = (205, 225, 245)
SOL = (200, 170, 120)
POUMON = (240, 170, 175)
FOIE = (160, 80, 70)
INTESTIN = (245, 205, 185)
TERRAIN = (226, 210, 170)


class Dessin(svt5.Dessin):
    """Même toile que la SVT de 5ème, enregistrée dans le dossier de la 6ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin

    def pastille(self, x, y, n, fond=ORANGE, r=16):
        """Numéro d'étape blanc dans un disque de couleur."""
        self.cercle(x, y, r, fond, None)
        self.texte(x, y, str(n), BLANC, 18, gras=True, ancre='mm')


def couper_bande(pts, y1, y2):
    """Partie d'un polygone comprise entre les horizontales y1 < y2 (Sutherland-Hodgman)."""
    def couper(poly, dedans, inter):
        res = []
        for i, a in enumerate(poly):
            b = poly[(i + 1) % len(poly)]
            if dedans(a):
                res.append(a)
                if not dedans(b):
                    res.append(inter(a, b))
            elif dedans(b):
                res.append(inter(a, b))
        return res

    def a_y(y):
        def inter(a, b):
            t = (y - a[1]) / (b[1] - a[1])
            return (a[0] + t * (b[0] - a[0]), y)
        return inter

    pts = couper(pts, lambda p: p[1] >= y1, a_y(y1))
    return couper(pts, lambda p: p[1] <= y2, a_y(y2))


# --- Leçon 509 : expérience du cache ---------------------------------------------

def dessiner_feuille(dz, cx, fond, nervure):
    """Feuille verticale, pétiole en bas ; renvoie son contour."""
    contour = feuille((cx, 470), (cx, 90), 115)
    dz.poly(contour, fond, NAVY, 3)
    dz.ligne((cx, 500), (cx, 110), nervure, 3)
    for k in range(5):
        y = 420 - k * 65
        lg = 0.75 * (60 - k * 9)
        dz.ligne((cx, y), (cx - lg, y - lg * 0.7), nervure, 2)
        dz.ligne((cx, y), (cx + lg, y - lg * 0.7), nervure, 2)
    dz.ligne((cx, 470), (cx, 520), NAVY, 4)        # pétiole
    return contour


def s_cache():
    dz = Dessin(620)
    y1, y2 = 240, 330                              # bande couverte par le cache
    # Avant : feuille verte avec le cache.
    gauche = dessiner_feuille(dz, 250, VERT_FEUILLE, (60, 120, 50))
    dz.rect(120, y1, 380, y2, CACHE, NAVY, 3)
    for x in (140, 360):                            # trombones
        dz.rect(x - 6, y1 - 14, x + 6, y1 + 18, None, GRIS_FONCE, 2, rayon=5)
    dz.texte(250, 40, 'Avant : une journée au soleil', NAVY, 21, gras=True, ancre='mm')
    dz.legende((380, 285), (430, 285), 'cache opaque\n(papier aluminium)', NAVY, 18, 'lm')
    dz.legende((250, 160), (430, 160), 'partie éclairée', NAVY, 18, 'lm')
    # Flèche entre les deux feuilles.
    dz.fleche((580, 285), (680, 285), BLEU, 5, 22)
    dz.texte(630, 330, 'alcool chaud,\npuis eau iodée', BLEU, 17, ancre='mt')
    # Après : la même feuille colorée.
    droite = dessiner_feuille(dz, 820, VIOLET_IODE, (140, 120, 190))
    bande = couper_bande(droite, y1, y2)
    dz.poly(bande, JAUNE_BRUN, None)
    dz.ligne((820, y1), (820, y2), (170, 130, 50), 3)
    dz.polyligne(droite + [droite[0]], NAVY, 3)
    dz.texte(820, 40, 'Après le test à l’eau iodée', NAVY, 21, gras=True, ancre='mm')
    dz.legende((860, 160), (950, 120), 'bleu-violet :\namidon', VIOLET_IODE, 18, 'lm')
    dz.legende((870, 285), (950, 285), 'jaune-brun :\npas d’amidon', (150, 105, 20), 18, 'lm')
    dz.texte(555, 590, 'La feuille ne fabrique de l’amidon qu’à la lumière.', NAVY, 20, ancre='mm')
    return dz


# --- Leçon 511 : saut de la grenouille ---------------------------------------------

def grenouille(dz, x, y, angle, patte_arriere, patte_avant):
    """Grenouille de profil tournée vers la droite.

    (x, y) : centre du corps ; angle en degrés (positif = tête vers le haut) ;
    patte_arriere / patte_avant : points dans le repère du corps (x vers l'avant,
    y vers le bas), tournés ici avec le corps.
    """
    a = math.radians(angle)

    def r(p):
        return (x + p[0] * math.cos(a) + p[1] * math.sin(a), y - p[0] * math.sin(a) + p[1] * math.cos(a))

    dz.polyligne([r(p) for p in patte_arriere], NAVY, 15)
    dz.polyligne([r(p) for p in patte_arriere], (90, 140, 60), 10)
    corps = [r(p) for p in pts_ellipse(0, 0, 62, 28)]
    dz.poly(corps, PEAU_GRENOUILLE, NAVY, 3)
    tete = r((58, -14))
    dz.cercle(tete[0], tete[1], 24, PEAU_GRENOUILLE, NAVY, 3)
    oeil = r((62, -32))
    dz.cercle(oeil[0], oeil[1], 7, BLANC, NAVY, 2)
    dz.point(oeil[0] + 1, oeil[1], 3)
    dz.polyligne([r(p) for p in patte_avant], NAVY, 12)
    dz.polyligne([r(p) for p in patte_avant], (90, 140, 60), 7)


def s_saut():
    dz = Dessin(500)
    sol = 360
    dz.ligne((30, sol), (1080, sol), BRUN, 4)
    for x in range(40, 1080, 30):
        dz.ligne((x, sol + 2), (x - 12, sol + 14), BRUN_CLAIR, 2)
    # Trajectoire du centre du corps.
    traj = bezier((150, sol - 50), (560, -40), (960, sol - 85), 40)
    for i in range(0, len(traj) - 1, 2):
        dz.ligne(traj[i], traj[i + 1], GRIS, 2)
    # 1. Appui : pattes postérieures repliées en Z, pieds au sol.
    grenouille(dz, 150, sol - 46, 8,
               [(-48, 8), (4, 30), (-52, 42), (-10, 46)],
               [(40, 18), (50, 44)])
    # 2. Détente : les pattes se déplient, les pieds poussent encore sur le sol.
    grenouille(dz, 400, sol - 130, 35,
               [(-48, 8), (-88, 34), (-120, 55), (-140, 62)],
               [(40, 18), (66, 30)])
    # 3. Suspension : corps allongé, pattes tendues.
    grenouille(dz, 660, sol - 215, 0,
               [(-48, 8), (-100, 14), (-145, 20), (-175, 22)],
               [(40, 18), (82, 24)])
    # 4. Réception sur les pattes antérieures, tête vers le bas.
    grenouille(dz, 950, sol - 88, -30,
               [(-48, 8), (-88, -12), (-60, -30), (-95, -38)],
               [(40, 18), (45, 72)])
    etapes = [(150, '1. Appui', 'pattes postérieures\nrepliées en Z'),
              (400, '2. Détente', 'les pattes se déplient\ncomme un ressort'),
              (660, '3. Suspension', 'le corps est projeté\nen l’air vers l’avant'),
              (950, '4. Réception', 'sur les pattes antérieures,\nqui amortissent le choc')]
    for x, titre, texte in etapes:
        dz.texte(x, sol + 40, titre, NAVY, 20, gras=True, ancre='mt')
        dz.texte(x, sol + 72, texte, GRIS_FONCE, 17, ancre='mt')
    return dz


# --- Leçon 512 : cellules végétale et animale ---------------------------------------

def s_cellules():
    dz = Dessin(560)
    # Cellule végétale : paroi épaisse, membrane, grande vacuole, noyau sur le côté.
    dz.texte(240, 35, 'Cellule végétale', NAVY, 22, gras=True, ancre='mm')
    dz.rect(70, 80, 410, 440, (200, 225, 160), NAVY, 3, rayon=14)       # paroi
    dz.rect(88, 98, 392, 422, CYTOPLASME, (60, 120, 50), 2, rayon=10)  # membrane et cytoplasme
    dz.rect(150, 140, 320, 390, VACUOLE, BLEU, 2, rayon=40)            # vacuole
    dz.cercle(358, 180, 22, NOYAU, NAVY, 2)
    for cx, cy in [(120, 200), (120, 300), (120, 380), (190, 118), (290, 118), (360, 260), (360, 340), (250, 405)]:
        dz.ellipse(cx, cy, 14, 8, VERT_FEUILLE, (40, 100, 40), 2, angle=30)
    dz.legende((70, 120), (40, 70), 'paroi (cellulose)', NAVY, 17, 'lm')
    dz.legende((235, 265), (235, 480), 'vacuole', NAVY, 17, 'mt')
    dz.legende((372, 262), (430, 270), 'chloroplaste', NAVY, 17, 'lm')
    dz.legende((392, 120), (430, 110), 'membrane', NAVY, 17, 'lm')
    dz.legende((380, 182), (430, 190), 'noyau', NAVY, 17, 'lm')
    dz.legende((345, 395), (430, 360), 'cytoplasme', NAVY, 17, 'lm')
    # Cellule animale : contour arrondi irrégulier, noyau au centre.
    dz.texte(850, 35, 'Cellule animale', NAVY, 22, gras=True, ancre='mm')
    contour = []
    for k in range(90):
        t = 2 * math.pi * k / 90
        rr = 1 + 0.06 * math.sin(3 * t) + 0.04 * math.cos(5 * t)
        contour.append((850 + 170 * rr * math.cos(t), 260 + 140 * rr * math.sin(t)))
    dz.poly(contour, CYTOPLASME_ANIMAL, (180, 90, 80), 3)
    dz.cercle(860, 255, 34, NOYAU, NAVY, 2)
    dz.legende((860, 289), (850, 470), 'noyau', NAVY, 17, 'mt')
    dz.legende((1015, 300), (1040, 450), 'membrane', NAVY, 17, 'mt')
    dz.legende((760, 320), (700, 450), 'cytoplasme', NAVY, 17, 'mt')
    dz.texte(850, 520, 'ni paroi, ni grande vacuole, ni chloroplastes', GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Leçon 513 : graine de haricot ouverte -------------------------------------------

def rein(cx, cy, rx, ry, creux, sens=1):
    """Contour en forme de rein ; le creux est en bas (sens=1) ou en haut (sens=-1)."""
    pts = []
    for k in range(80):
        t = 2 * math.pi * k / 80
        x = cx + rx * math.cos(t)
        y = cy + ry * math.sin(t)
        if math.sin(t) * sens > 0:
            y -= sens * creux * math.exp(-((math.cos(t)) / 0.45) ** 2)
        pts.append((x, y))
    return pts


def s_graine():
    dz = Dessin(560)
    # Petite graine entière, à gauche.
    dz.texte(150, 60, 'Graine entière', NAVY, 20, gras=True, ancre='mm')
    dz.poly(rein(150, 200, 100, 62, 26), TEGUMENT, NAVY, 3)
    dz.ellipse(150, 236, 16, 7, (240, 240, 230), NAVY, 2)               # hile
    dz.legende((150, 238), (150, 320), 'hile', NAVY, 17, 'mt')
    dz.legende((210, 160), (230, 110), 'tégument', NAVY, 17, 'lm')
    # Graine ouverte : deux cotylédons écartés comme un livre, plantule entre eux.
    dz.texte(700, 40, 'Graine ouverte', NAVY, 20, gras=True, ancre='mm')
    for cx in (540, 860):
        dz.poly(rein(cx, 280, 158, 108, 40, sens=-1), TEGUMENT, None)
        dz.poly(rein(cx, 280, 148, 98, 36, sens=-1), COTYLEDON, NAVY, 2)
    # Plantule posée sur le cotylédon de droite, au bord du creux.
    radicule = [(800, 218), (778, 240), (772, 268)]
    dz.polyligne(radicule, NAVY, 14)
    dz.polyligne(radicule, (230, 200, 120), 9)
    dz.polyligne([(800, 218), (842, 206)], NAVY, 13)
    dz.polyligne([(800, 218), (842, 206)], (150, 190, 90), 8)
    dz.poly(feuille((842, 206), (895, 190), 11), VERT_CLAIR, NAVY, 2)
    dz.poly(feuille((842, 206), (890, 226), 11), VERT_CLAIR, NAVY, 2)
    dz.legende((772, 268), (640, 440), 'radicule (future racine)', NAVY, 17, 'mt')
    dz.legende((822, 212), (830, 440), 'tigelle (future tige)', NAVY, 17, 'mt')
    dz.legende((885, 196), (940, 120), 'gemmule\n(futures feuilles)', NAVY, 17, 'lm')
    dz.legende((480, 320), (432, 440), 'cotylédon (réserves)', NAVY, 17, 'rm')
    dz.legende((960, 330), (1010, 440), 'cotylédon', NAVY, 17, 'mt')
    dz.legende((385, 280), (365, 200), 'tégument', NAVY, 17, 'rm')
    dz.texte(700, 520, 'La plantule (radicule, tigelle, gemmule) se trouve entre les deux cotylédons.',
             GRIS_FONCE, 17, ancre='mm')
    return dz


# --- Leçon 514 : cycle de l'anophèle et transmission du paludisme --------------------

def moustique(dz, x, y, taille=1.0, sang=False):
    """Anophèle posé de profil, abdomen relevé, tête à gauche."""
    def P(dx, dy):
        return (x + dx * taille, y + dy * taille)
    for dx in (-8, 4, 14):                                   # pattes
        dz.polyligne([P(dx, 6), P(dx - 14, 26), P(dx - 22, 48)], GRIS_FONCE, 2)
    dz.poly(pts_ellipse(*P(40, -18), 42 * taille, 9 * taille, 30), ROUGE if sang else (150, 130, 110), NAVY, 2)
    dz.poly(pts_ellipse(*P(5, 0), 16 * taille, 12 * taille), (120, 100, 85), NAVY, 2)   # thorax
    dz.cercle(*P(-18, 6), 8 * taille, (100, 85, 75), NAVY, 2)                          # tête
    dz.ligne(P(-24, 10), P(-55, 30), NAVY, 2)                                          # trompe
    dz.poly(pts_ellipse(*P(30, -28), 34 * taille, 8 * taille, 20), (225, 232, 245), GRIS, 2)   # aile


def personne(dz, x, y, couleur, malade=False):
    dz.cercle(x, y, 26, couleur, NAVY, 3)
    dz.rect(x - 32, y + 32, x + 32, y + 130, couleur, NAVY, 3, rayon=16)
    if malade:
        for k in range(3):
            dz.ligne((x + 36 + k * 8, y - 30 + k * 4), (x + 44 + k * 8, y - 40 + k * 4), ROUGE, 3)


def s_anophele():
    dz = Dessin(680)
    surface = 470
    dz.rect(30, surface, 640, 640, EAU, None, 0)
    dz.ligne((30, surface), (640, surface), BLEU, 3)
    dz.texte(40, 655, 'eau stagnante', BLEU, 17, ancre='lm')
    # Œufs à la surface.
    for k in range(6):
        dz.ellipse(90 + k * 16, surface - 2, 7, 4, (60, 55, 50), None, 0)
    dz.texte(130, surface - 30, 'œufs', NAVY, 18, ancre='mm')
    # Larve couchée sous la surface.
    for k in range(7):
        dz.ellipse(260 + k * 14, surface + 18, 9, 7, (110, 100, 80), NAVY, 1)
    dz.cercle(250, surface + 18, 9, (80, 70, 60), NAVY, 1)
    dz.texte(300, surface + 60, 'larve', NAVY, 18, ancre='mm')
    # Nymphe en forme de virgule.
    dz.cercle(480, surface + 22, 18, (90, 85, 70), NAVY, 2)
    dz.polyligne(bezier((490, surface + 36), (500, surface + 80), (470, surface + 95)), NAVY, 7)
    dz.texte(480, surface + 120, 'nymphe', NAVY, 18, ancre='mm')
    # Adulte qui s'envole.
    moustique(dz, 500, 300, 1.1)
    dz.texte(520, 230, 'moustique adulte', NAVY, 18, ancre='mm')
    # Flèches du cycle.
    dz.fleche((170, surface + 10), (235, surface + 18), VERT, 3, 14)
    dz.fleche((360, surface + 18), (455, surface + 22), VERT, 3, 14)
    dz.fleche((480, surface - 4), (490, 360), VERT, 3, 14)
    dz.polyligne(bezier((430, 300), (150, 260), (120, surface - 50)), VERT, 3)
    dz.pointe((122, surface - 70), (120, surface - 48), VERT, 14)
    dz.texte(210, 235, 'la femelle pond\nsur l’eau', VERT, 17, ancre='mm')
    dz.texte(335, 40, 'Cycle de l’anophèle : 1 à 2 semaines', NAVY, 21, gras=True, ancre='mm')
    # Transmission du plasmodium.
    dz.ligne((680, 60), (680, 640), GRIS_CLAIR, 2)
    dz.texte(890, 40, 'Transmission du paludisme', NAVY, 21, gras=True, ancre='mm')
    personne(dz, 760, 470, (240, 210, 190))
    dz.texte(760, 630, 'personne malade\n(plasmodiums\ndans le sang)', NAVY, 16, ancre='mm')
    personne(dz, 1020, 470, (240, 210, 190))
    dz.texte(1020, 630, 'personne saine,\ncontaminée', NAVY, 16, ancre='mm')
    moustique(dz, 900, 210, 1.0, sang=True)
    dz.texte(900, 120, 'anophèle femelle', NAVY, 18, ancre='mm')
    dz.fleche((770, 430), (850, 260), ROUGE, 3, 16)
    dz.texte(735, 330, '1. pique et\naspire des\nplasmodiums', ROUGE, 16, ancre='mm')
    dz.fleche((950, 260), (1010, 430), ROUGE, 3, 16)
    dz.texte(1055, 320, '2. pique et\ninjecte des\nplasmodiums', ROUGE, 16, ancre='mm')
    return dz


# --- Leçon 515 : cycle de l'ascaris ---------------------------------------------------

def s_ascaris():
    dz = Dessin(700)
    # Corps schématisé.
    dz.cercle(330, 95, 55, (240, 215, 195), NAVY, 3)
    dz.rect(220, 160, 440, 540, (248, 232, 220), NAVY, 3, rayon=40)
    dz.arc(330, 112, 18, 30, 150, NAVY, 3)                                # bouche
    dz.ellipse(275, 250, 34, 55, POUMON, NAVY, 2)
    dz.ellipse(385, 250, 34, 55, POUMON, NAVY, 2)
    dz.ellipse(395, 345, 40, 22, FOIE, NAVY, 2)
    dz.polyligne([(342, 130), (342, 200)], GRIS_FONCE, 7)                 # trachée
    dz.polyligne([(342, 200), (300, 215)], GRIS_FONCE, 5)
    dz.polyligne([(342, 200), (370, 215)], GRIS_FONCE, 5)
    dz.tube([(318, 130), (318, 395)], CHAIR, 10)                         # œsophage
    intestin = [(318, 395), (380, 410), (380, 435), (270, 440), (270, 465), (390, 470), (390, 495),
                (300, 500), (330, 535)]
    dz.tube(intestin, INTESTIN, 14)
    for cx, cy in [(300, 452), (350, 482)]:                               # vers adultes
        dz.polyligne(bezier((cx - 25, cy), (cx, cy - 12), (cx + 25, cy)), (230, 150, 150), 5)
    # Légendes des organes.
    dz.legende((275, 225), (170, 205), 'poumon', NAVY, 16, 'rm')
    dz.legende((425, 345), (480, 345), 'foie', NAVY, 16, 'lm')
    dz.legende((342, 160), (480, 160), 'gorge et trachée', NAVY, 16, 'lm')
    dz.legende((390, 480), (480, 480), 'intestin grêle', NAVY, 16, 'lm')
    # Sol et œufs.
    dz.rect(30, 600, 650, 660, SOL, None, 0)
    for k in range(8):
        dz.ellipse(360 + k * 22, 620 + (k % 2) * 14, 7, 5, BLANC, NAVY, 1)
    dz.poly(feuille((110, 600), (90, 545), 16), VERT_CLAIR, NAVY, 2)    # salade
    dz.poly(feuille((110, 600), (135, 548), 16), VERT_CLAIR, NAVY, 2)
    dz.poly(feuille((110, 600), (112, 538), 16), VERT_FEUILLE, NAVY, 2)
    # Étapes.
    dz.fleche((330, 540), (420, 610), ORANGE, 3, 16)
    dz.pastille(400, 565, 1)
    dz.polyligne([(110, 535), (60, 470), (60, 140), (270, 128)], ORANGE, 3)
    dz.pointe((250, 129), (305, 126), ORANGE, 16)
    dz.texte(120, 115, 'par la bouche', ORANGE, 16, ancre='mb')
    dz.pastille(60, 300, 2)
    dz.pastille(250, 420, 3)
    dz.fleche((380, 420), (410, 368), ROUGE, 3, 14, tirets=7)
    dz.fleche((390, 325), (385, 305), ROUGE, 3, 14, tirets=7)
    dz.pastille(450, 400, 4, ROUGE)
    dz.fleche((350, 205), (350, 140), BLEU, 3, 14)
    dz.fleche((300, 140), (300, 200), BLEU, 3, 14)
    dz.pastille(205, 140, 5, BLEU)
    dz.pastille(250, 495, 6)
    # Liste des étapes.
    etapes = [
        (ORANGE, 'Les œufs sont rejetés avec les selles et\nse répandent dans le sol, l’eau, sur les légumes.'),
        (ORANGE, 'Une personne avale ces œufs : légumes mal\nlavés, eau souillée, mains sales, mouches.'),
        (ORANGE, 'Dans l’intestin, les œufs éclosent\net libèrent des larves.'),
        (ROUGE, 'Les larves passent dans le sang,\njusqu’au foie puis aux poumons.'),
        (BLEU, 'Elles remontent la trachée jusqu’à la gorge,\noù elles sont avalées de nouveau.'),
        (ORANGE, 'Dans l’intestin grêle, elles deviennent\ndes vers adultes, qui pondent.'),
    ]
    dz.texte(690, 50, 'Cycle de l’ascaris', NAVY, 22, gras=True, ancre='lm')
    for i, (c, t) in enumerate(etapes):
        y = 120 + i * 88
        dz.pastille(705, y, i + 1, c)
        dz.texte(735, y, t, NAVY, 16, ancre='lm')
    return dz


# --- Leçon 517 : courbes de niveau et profil topographique ----------------------------

NIVEAUX = [(10, 520, 380, 140), (20, 580, 300, 110), (30, 640, 220, 80), (40, 700, 130, 45)]


def s_courbes():
    dz = Dessin(720)
    cy = 190
    # Carte : courbes de niveau, serrées à droite (pente forte), écartées à gauche.
    dz.rect(40, 30, 1070, 350, (248, 244, 232), GRIS, 2)
    for alt, cx, rx, ry in NIVEAUX:
        pts = []
        for k in range(120):
            t = 2 * math.pi * k / 120
            f = 1 + 0.06 * math.sin(3 * t) * math.sin(t)
            pts.append((cx + rx * f * math.cos(t), cy + ry * f * math.sin(t)))
        dz.poly(pts, None, BRUN, 3)
        dz.texte(cx, cy - ry - 2, f'{alt} m', BRUN, 16, ancre='mb')
    dz.texte(722, cy - 18, '▲ 45 m', NAVY, 16, ancre='mm')
    dz.ligne((90, cy), (1000, cy), ROUGE, 3)
    dz.texte(80, cy, 'A', ROUGE, 22, gras=True, ancre='rm')
    dz.texte(1010, cy, 'B', ROUGE, 22, gras=True, ancre='lm')
    dz.texte(260, 330, 'courbes écartées : pente douce', NAVY, 17, ancre='mm')
    dz.texte(905, 330, 'courbes serrées : pente forte', NAVY, 17, ancre='mm')
    dz.texte(60, 50, 'Carte (vue de dessus) — équidistance : 10 m', NAVY, 18, gras=True, ancre='lm')
    # Profil topographique le long de AB.
    def Y(alt):
        return 670 - alt * 5
    points = [(90, 4), (140, 10), (280, 20), (420, 30), (570, 40), (722, 45), (830, 40), (860, 30),
              (880, 20), (900, 10), (1000, 3)]
    for x, alt in points[1:-1]:
        dz.ligne((x, cy), (x, Y(alt)), GRIS, 1, tirets=6)
        dz.point(x, Y(alt), 5, ROUGE)
    dz.poly([(90, Y(0))] + [(x, Y(a)) for x, a in points] + [(1000, Y(0))], TERRAIN, None)
    dz.polyligne([(x, Y(a)) for x, a in points], BRUN, 4)
    for x, alt in points[1:-1]:
        dz.point(x, Y(alt), 5, ROUGE)
    dz.ligne((60, Y(0)), (1020, Y(0)), NAVY, 2)
    dz.ligne((60, Y(0)), (60, Y(52)), NAVY, 2)
    for alt in range(0, 51, 10):
        dz.ligne((54, Y(alt)), (60, Y(alt)), NAVY, 2)
        dz.texte(48, Y(alt), str(alt), NAVY, 15, ancre='rm')
    dz.texte(70, Y(52) - 6, 'altitude (m)', NAVY, 15, ancre='lb')
    dz.texte(90, Y(0) + 22, 'A', ROUGE, 20, gras=True, ancre='mm')
    dz.texte(1000, Y(0) + 22, 'B', ROUGE, 20, gras=True, ancre='mm')
    dz.texte(560, Y(0) + 26, 'Profil topographique le long de AB', NAVY, 18, gras=True, ancre='mm')
    return dz


SCHEMAS = [
    (509, 'lecon509_schema1_feuille_cache.png', s_cache,
     '*[Schéma : une feuille avec un cache sur une partie ; à côté, la même feuille après le test à l’eau iodée, la partie éclairée bleu-violet et la partie cachée jaune-brun]*',
     'À gauche, une feuille verte dont une bande est couverte d’un cache en papier aluminium ; à droite, la même feuille après l’alcool chaud et l’eau iodée : les parties éclairées sont bleu-violet (amidon), la bande cachée est restée jaune-brun'),
    (511, 'lecon511_schema1_saut_grenouille.png', s_saut,
     '*[Schéma : les quatre étapes du saut de la grenouille, de l’appui pattes repliées en Z à la réception sur les pattes antérieures]*',
     'Les quatre étapes du saut de la grenouille le long de sa trajectoire : l’appui, pattes postérieures repliées en Z ; la détente, où elles se déplient ; la suspension, corps allongé en l’air ; la réception sur les pattes antérieures'),
    (512, 'lecon512_schema1_cellules.png', s_cellules,
     '*[Schéma : une cellule végétale et une cellule animale côte à côte, avec membrane, cytoplasme et noyau pour les deux, paroi, vacuole et chloroplastes pour la cellule végétale]*',
     'À gauche, une cellule végétale : paroi de cellulose, membrane, cytoplasme, grande vacuole, noyau repoussé sur le côté et chloroplastes verts ; à droite, une cellule animale arrondie avec seulement une membrane, du cytoplasme et un noyau'),
    (513, 'lecon513_schema1_graine_haricot.png', s_graine,
     '*[Schéma : graine de haricot ouverte, avec le tégument, les deux cotylédons et la plantule (radicule, tigelle, gemmule)]*',
     'Une graine de haricot entière avec son tégument et son hile ; à côté, la graine ouverte : deux cotylédons pleins de réserves et, entre eux, la plantule formée de la radicule, de la tigelle et de la gemmule'),
    (514, 'lecon514_schema1_cycle_anophele.png', s_anophele,
     '*[Schéma : cycle de l’anophèle, avec les œufs, la larve et la nymphe dans l’eau et l’adulte dans l’air, et la transmission du plasmodium d’une personne malade à une personne saine par la piqûre de la femelle]*',
     'À gauche, le cycle de l’anophèle : œufs à la surface de l’eau stagnante, larve et nymphe dans l’eau, moustique adulte dans l’air ; à droite, l’anophèle femelle pique une personne malade et aspire des plasmodiums, puis pique une personne saine et les lui injecte'),
    (515, 'lecon515_schema1_cycle_ascaris.png', s_ascaris,
     '*[Schéma : cycle de l’ascaris, des œufs rejetés avec les selles aux œufs avalés avec des aliments ou des mains sales, puis le trajet des larves de l’intestin aux poumons, la remontée à la gorge et le retour dans l’intestin où elles deviennent adultes]*',
     'Cycle de l’ascaris en six étapes numérotées : œufs rejetés avec les selles dans le sol, œufs avalés avec des légumes ou des mains sales, éclosion dans l’intestin, larves dans le sang jusqu’au foie et aux poumons, remontée à la gorge, vers adultes dans l’intestin grêle'),
    (517, 'lecon517_schema1_courbes_niveau.png', s_courbes,
     '*[Schéma : une colline vue en courbes de niveau (altitudes 10, 20, 30, 40 m, équidistance 10 m), avec en dessous son profil topographique le long d’une ligne AB]*',
     'En haut, une colline vue de dessus avec ses courbes de niveau de 10, 20, 30 et 40 m, écartées à gauche et serrées à droite, coupée par une ligne AB ; en dessous, le profil topographique le long de AB : pente douce à gauche, pente forte à droite'),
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
