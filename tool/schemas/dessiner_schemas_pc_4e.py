"""Dessine les 18 schémas des leçons de sciences physiques de 4ème (176 à 185).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_pc_4e.py

Produit dans contenu/schemas_pc_4e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix de dessin :
  - même palette que les schémas de 3ème (contenu/schemas_3e_4e/) : traits
    bleu nuit, gris, bleu, orange, vert, rouge ; police Segoe UI ;
  - tout est dessiné à 3 fois la taille puis réduit, pour lisser les traits
    (Pillow ne fait pas d'anticrénelage sur les lignes) ;
  - les coordonnées sont écrites en pixels de l'image finale (1110 px de
    large) : la classe Dessin les multiplie par le facteur de suréchantillonnage ;
  - chaque PNG est réduit à une palette de 128 couleurs pour rester léger.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --- Réglages généraux --------------------------------------------------------

S = 3  # facteur de suréchantillonnage
LARGEUR = 1110
DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_pc_4e'

POLICE = 'C:/Windows/Fonts/segoeui.ttf'
POLICE_GRAS = 'C:/Windows/Fonts/segoeuib.ttf'

# Palette commune (reprise des schémas de 3ème).
NAVY = (27, 35, 64)
GRIS = (138, 143, 168)
GRIS_CLAIR = (218, 223, 235)
GRIS_FONCE = (78, 84, 104)
BLEU = (43, 79, 216)
BLEU_CLAIR = (199, 214, 245)
ORANGE = (224, 123, 36)
VERT = (46, 139, 58)
ROUGE = (214, 40, 57)
JAUNE = (245, 236, 159)
SOLEIL = (250, 200, 50)
BLANC = (255, 255, 255)
CARTON = (226, 196, 146)
MERCURE = (178, 182, 194)
GAZ = (255, 248, 222)


class Dessin:
    """Toile suréchantillonnée, avec des primitives en coordonnées finales."""

    def __init__(self, hauteur):
        self.hauteur = hauteur
        self.img = Image.new('RGB', (LARGEUR * S, hauteur * S), BLANC)
        self.d = ImageDraw.Draw(self.img)
        self._polices = {}

    # Conversion d'un point (x, y) final en point de la toile agrandie.
    @staticmethod
    def p(pt):
        return (pt[0] * S, pt[1] * S)

    def police(self, taille, gras=False):
        cle = (taille, gras)
        if cle not in self._polices:
            self._polices[cle] = ImageFont.truetype(POLICE_GRAS if gras else POLICE, taille * S)
        return self._polices[cle]

    # --- Traits ---------------------------------------------------------------

    def ligne(self, a, b, c=NAVY, e=3, tirets=None):
        """Segment ; `tirets` = longueur d'un tiret (et de l'espace) en px."""
        if not tirets:
            self.d.line([self.p(a), self.p(b)], fill=c, width=round(e * S))
            return
        lg = math.dist(a, b)
        if lg == 0:
            return
        ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
        t = 0.0
        while t < lg:
            t2 = min(t + tirets, lg)
            self.d.line([self.p((a[0] + ux * t, a[1] + uy * t)),
                         self.p((a[0] + ux * t2, a[1] + uy * t2))],
                        fill=c, width=round(e * S))
            t += 2 * tirets

    def polyligne(self, pts, c=NAVY, e=3):
        self.d.line([self.p(q) for q in pts], fill=c, width=round(e * S), joint='curve')

    def pointe(self, a, b, c=NAVY, taille=14):
        """Triangle plein dont la pointe est en b, orienté de a vers b."""
        lg = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
        base = (b[0] - ux * taille, b[1] - uy * taille)
        nx, ny = -uy, ux
        l = taille * 0.45
        self.poly([b, (base[0] + nx * l, base[1] + ny * l), (base[0] - nx * l, base[1] - ny * l)], c)

    def fleche(self, a, b, c=NAVY, e=3, taille=14, tirets=None):
        """Flèche de a vers b (la tige s'arrête sous la pointe)."""
        lg = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
        fin = (b[0] - ux * taille * 0.8, b[1] - uy * taille * 0.8)
        self.ligne(a, fin, c, e, tirets)
        self.pointe(a, b, c, taille)

    def fleche_milieu(self, a, b, c=ROUGE, taille=16, e=3, tracer=True):
        """Segment a-b avec une pointe en son milieu (sens d'un rayon, d'un courant)."""
        if tracer:
            self.ligne(a, b, c, e)
        lg = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / lg, (b[1] - a[1]) / lg
        m = ((a[0] + b[0]) / 2 + ux * taille / 2, (a[1] + b[1]) / 2 + uy * taille / 2)
        self.pointe((m[0] - ux, m[1] - uy), m, c, taille)

    # --- Formes ---------------------------------------------------------------

    def poly(self, pts, fond=None, trait=None, e=3):
        self.d.polygon([self.p(q) for q in pts], fill=fond)
        if trait:
            self.polyligne(list(pts) + [pts[0]], trait, e)

    def rect(self, x1, y1, x2, y2, fond=None, trait=NAVY, e=3, rayon=0):
        boite = [x1 * S, y1 * S, x2 * S, y2 * S]
        if rayon:
            self.d.rounded_rectangle(boite, radius=rayon * S, fill=fond,
                                     outline=trait, width=round(e * S) if trait else 0)
        else:
            self.d.rectangle(boite, fill=fond, outline=trait, width=round(e * S) if trait else 0)

    def cercle(self, cx, cy, r, fond=None, trait=NAVY, e=3):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                       fill=fond, outline=trait, width=round(e * S) if trait else 0)

    def secteur(self, cx, cy, r, debut, fin, fond):
        """Portion de disque ; angles en degrés, sens horaire depuis l'axe des x (y vers le bas)."""
        self.d.pieslice([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                        debut, fin, fill=fond)

    def arc(self, cx, cy, r, debut, fin, c=NAVY, e=2):
        self.d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                   debut, fin, fill=c, width=round(e * S))

    def point(self, x, y, r=5, c=NAVY):
        self.cercle(x, y, r, fond=c, trait=None)

    def hachures(self, a, b, cote=1, c=NAVY, pas=16, lg=14):
        """Hachures obliques le long du segment a-b, du côté `cote` (+1 ou -1) de sa normale."""
        d = math.dist(a, b)
        ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        nx, ny = -uy * cote, ux * cote
        t = pas / 2
        while t < d:
            x, y = a[0] + ux * t, a[1] + uy * t
            self.ligne((x, y), (x + nx * lg - ux * lg * 0.6, y + ny * lg - uy * lg * 0.6), c, 2)
            t += pas

    # --- Texte ----------------------------------------------------------------

    def texte(self, x, y, s, c=NAVY, taille=20, gras=False, ancre='la', interligne=1.35):
        """Texte, éventuellement sur plusieurs lignes (« \n »), ancré comme Pillow."""
        lignes = s.split('\n')
        h = taille * interligne
        # Pour une ancre verticale centrée ou basse, on décale le bloc entier.
        if ancre[1] == 'm':
            y -= h * (len(lignes) - 1) / 2
        elif ancre[1] in 'bd':
            y -= h * (len(lignes) - 1)
        for i, l in enumerate(lignes):
            self.d.text((x * S, (y + i * h) * S), l, font=self.police(taille, gras), fill=c, anchor=ancre)

    def legende(self, depuis, vers, s, c=NAVY, taille=20, ancre='lm', trait=GRIS):
        """Étiquette reliée à un point par un trait fin (comme les schémas de 3ème)."""
        self.ligne(depuis, vers, trait, 2)
        dx = 8 if ancre[0] == 'l' else (-8 if ancre[0] == 'r' else 0)
        self.texte(vers[0] + dx, vers[1], s, c, taille, ancre=ancre)

    # --- Enregistrement ---------------------------------------------------------

    def enregistrer(self, nom):
        img = self.img.resize((LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Petits éléments réutilisés ----------------------------------------------

def oeil(dz, x, y, vers_gauche=False, taille=1.0):
    """Œil stylisé : amande et iris, regardant à gauche ou à droite."""
    w, h = 34 * taille, 15 * taille
    pts = []
    for k in range(0, 181, 10):
        a = math.radians(k)
        pts.append((x + w * math.cos(a), y - h * math.sin(a)))
    for k in range(180, 361, 10):
        a = math.radians(k)
        pts.append((x + w * math.cos(a), y - h * math.sin(a)))
    dz.poly(pts, BLANC, NAVY, 2.5)
    decal = -12 * taille if vers_gauche else 12 * taille
    dz.cercle(x + decal, y, 10 * taille, fond=NAVY, trait=None)


def lampe(dz, cx, cy, r=24, vertical=False):
    """Symbole normalisé de la lampe : cercle barré d'une croix."""
    dz.cercle(cx, cy, r, BLANC, NAVY, 3)
    k = r * math.cos(math.radians(45))
    dz.ligne((cx - k, cy - k), (cx + k, cy + k), NAVY, 3)
    dz.ligne((cx - k, cy + k), (cx + k, cy - k), NAVY, 3)


def appareil(dz, cx, cy, lettre, r=24):
    """Cercle portant une lettre : moteur (M), ampèremètre (A), voltmètre (V)."""
    dz.cercle(cx, cy, r, BLANC, NAVY, 3)
    dz.texte(cx, cy + 1, lettre, NAVY, 22, gras=True, ancre='mm')


def pile(dz, cx, cy, vertical=False, signes=True):
    """Pile : grand trait fin (+) et petit trait épais (−), écartés de 16 px.

    Horizontal (fil horizontal) : + à gauche, − à droite.
    Vertical (fil vertical) : + en haut, − en bas.
    """
    if vertical:
        dz.ligne((cx - 30, cy - 8), (cx + 30, cy - 8), NAVY, 3)
        dz.ligne((cx - 15, cy + 8), (cx + 15, cy + 8), NAVY, 8)
        if signes:
            dz.texte(cx - 40, cy - 22, '+', ROUGE, 22, gras=True, ancre='mm')
            dz.texte(cx - 40, cy + 22, '−', ROUGE, 22, gras=True, ancre='mm')
    else:
        dz.ligne((cx - 8, cy - 30), (cx - 8, cy + 30), NAVY, 3)
        dz.ligne((cx + 8, cy - 15), (cx + 8, cy + 15), NAVY, 8)
        if signes:
            dz.texte(cx - 24, cy - 38, '+', ROUGE, 22, gras=True, ancre='mm')
            dz.texte(cx + 24, cy - 38, '−', ROUGE, 22, gras=True, ancre='mm')


def interrupteur(dz, cx, cy, ferme=True, vertical=False):
    """Interrupteur : deux bornes et un levier, ouvert ou fermé."""
    if vertical:
        a, b = (cx, cy - 32), (cx, cy + 32)
        lev = b if ferme else (cx + 30, cy + 26)
    else:
        a, b = (cx - 32, cy), (cx + 32, cy)
        lev = b if ferme else (cx + 26, cy - 30)
    dz.ligne(a, lev, NAVY, 3)
    dz.point(*a, 5)
    dz.point(*b, 5)


def fil(dz, a, b, trous):
    """Fil droit de a à b, interrompu là où se trouvent des dipôles.

    `trous` : liste de (position le long du fil en px depuis a, demi-longueur).
    """
    d = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    t = 0.0
    for pos, demi in sorted(trous):
        if pos - demi > t:
            dz.ligne((a[0] + ux * t, a[1] + uy * t), (a[0] + ux * (pos - demi), a[1] + uy * (pos - demi)), NAVY, 3)
        t = pos + demi
    if t < d:
        dz.ligne((a[0] + ux * t, a[1] + uy * t), b, NAVY, 3)


# --- Les schémas -------------------------------------------------------------

def eprouvette(dz, x, ml, caillou=False):
    """Éprouvette graduée de 0 à 100 mL, posée sur un pied, remplie jusqu'à `ml`."""
    haut, bas = 100, 480
    def y_de(v):
        return 470 - 3.2 * v
    niveau = y_de(ml)
    dz.rect(x + 3, niveau, x + 77, bas - 2, fond=BLEU_CLAIR, trait=None)
    dz.ligne((x + 3, niveau), (x + 77, niveau), BLEU, 3)
    if caillou:
        dz.poly([(x + 18, 452), (x + 30, 430), (x + 52, 426), (x + 66, 440), (x + 62, 466), (x + 40, 474), (x + 22, 468)],
                (150, 140, 128), NAVY, 2.5)
    # Graduations tous les 5 mL, numéros tous les 20 mL.
    for v in range(0, 101, 5):
        y = y_de(v)
        lg = 18 if v % 10 == 0 else 10
        dz.ligne((x + 3, y), (x + 3 + lg, y), NAVY, 1.5)
        if v % 20 == 0 and v:
            dz.texte(x - 8, y, str(v), GRIS_FONCE, 15, ancre='rm')
    dz.polyligne([(x - 8, haut - 6), (x, haut), (x, bas), (x + 80, bas), (x + 80, haut), (x + 88, haut - 6)], NAVY, 3)
    dz.rect(x - 22, bas, x + 102, bas + 14, fond=GRIS_CLAIR, trait=NAVY, e=2.5, rayon=3)
    dz.texte(x + 40, haut - 30, 'mL', GRIS_FONCE, 15, ancre='mm')
    return niveau


def s_deplacement_eau():
    dz = Dessin(600)
    n1 = eprouvette(dz, 200, 50)
    n2 = eprouvette(dz, 640, 70, caillou=True)
    dz.ligne((280, n1), (380, n1), ROUGE, 2, tirets=6)
    dz.texte(388, n1, 'V₁ = 50 mL', ROUGE, 22, gras=True, ancre='lm')
    dz.ligne((720, n2), (820, n2), ROUGE, 2, tirets=6)
    dz.texte(828, n2, 'V₂ = 70 mL', ROUGE, 22, gras=True, ancre='lm')
    dz.fleche((400, 190), (560, 190), GRIS_FONCE, 3)
    dz.texte(480, 160, 'on plonge le caillou', GRIS_FONCE, 18, ancre='mm')
    dz.texte(240, 530, 'avant', NAVY, 20, ancre='mm')
    dz.texte(680, 530, 'après', NAVY, 20, ancre='mm')
    dz.texte(555, 572, 'Volume du caillou : V = V₂ − V₁ = 70 − 50 = 20 mL = 20 cm³', VERT, 22, ancre='mm')
    return dz


def s_liquides_superposes():
    dz = Dessin(560)
    x1, x2 = 400, 620
    dz.rect(x1, 400, x2, 478, fond=MERCURE, trait=None)
    dz.rect(x1, 292, x2, 400, fond=BLEU_CLAIR, trait=None)
    dz.rect(x1, 205, x2, 292, fond=JAUNE, trait=None)
    for y in (292, 400):
        dz.ligne((x1, y), (x2, y), GRIS_FONCE, 1.5)
    dz.polyligne([(x1 - 12, 110), (x1, 122), (x1, 480), (x2, 480), (x2, 122), (x2 + 12, 110)], NAVY, 3.5)
    dz.legende((590, 248), (680, 248), 'huile : d ≈ 0,9 (la moins dense)')
    dz.legende((590, 346), (680, 346), 'eau : d = 1')
    dz.legende((590, 440), (680, 440), 'mercure : d = 13,6 (le plus dense)')
    dz.fleche((340, 215), (340, 470), GRIS_FONCE, 3)
    dz.texte(325, 342, 'densité\ncroissante', GRIS_FONCE, 18, ancre='rm')
    dz.texte(555, 525, 'Les liquides non miscibles se superposent : le plus dense est au fond.', VERT, 21, ancre='mm')
    return dz


def s_poids_boule():
    dz = Dessin(480)
    dz.ligne((140, 420), (620, 420), NAVY, 3)
    dz.hachures((140, 420), (620, 420), cote=1)
    cx, cy, r = 370, 280, 140
    dz.cercle(cx, cy, r, BLEU_CLAIR, NAVY, 3)
    dz.fleche((cx, cy), (cx, cy + 125), ROUGE, 4, 18)
    dz.point(cx, cy, 6, NAVY)
    dz.texte(cx - 14, cy - 12, 'G', NAVY, 22, gras=True, ancre='rm')
    dz.texte(cx + 14, cy + 108, 'P', ROUGE, 24, gras=True, ancre='lm')
    dz.texte(680, 130, 'Le poids P de la boule :', NAVY, 22, gras=True)
    lignes = ['• point d’application : G', '• direction : la verticale', '• sens : vers le bas', '• intensité : P = 5 N']
    for i, l in enumerate(lignes):
        dz.texte(680, 175 + i * 36, l, NAVY, 20)
    dz.texte(680, 340, 'Échelle : 1 cm pour 2 N,\ndonc une flèche de 2,5 cm.', GRIS_FONCE, 19)
    return dz


def s_suspensions():
    dz = Dessin(500)
    plaque = [(-95, -55), (35, -100), (115, -25), (80, 80), (-50, 75), (-115, 10)]
    # Centre de gravité de la plaque (formule du centroïde d'un polygone).
    aire = cx = cy = 0.0
    for i in range(len(plaque)):
        x0, y0 = plaque[i]
        x1, y1 = plaque[(i + 1) % len(plaque)]
        k = x0 * y1 - x1 * y0
        aire += k
        cx += (x0 + x1) * k
        cy += (y0 + y1) * k
    aire /= 2
    G = (cx / (6 * aire), cy / (6 * aire))
    trous = {'A': (-80, -48), 'B': (98, -22)}

    def pendue(px, py, nom):
        """Plaque suspendue par le trou `nom` placé en (px, py) : G vient sous le trou."""
        a = trous[nom]
        v = (G[0] - a[0], G[1] - a[1])
        phi = math.pi / 2 - math.atan2(v[1], v[0])
        c, s = math.cos(phi), math.sin(phi)
        def tr(q):
            x, y = q[0] - a[0], q[1] - a[1]
            return (px + c * x - s * y, py + s * x + c * y)
        dz.ligne((px - 40, py - 30), (px + 40, py - 30), NAVY, 3)
        dz.hachures((px - 40, py - 30), (px + 40, py - 30), cote=-1, lg=10, pas=12)
        dz.ligne((px, py - 30), (px, py), NAVY, 2)
        dz.poly([tr(q) for q in plaque], CARTON, NAVY, 3)
        bas = max(tr(q)[1] for q in plaque) + 25
        dz.ligne((px, py), (px, bas), ROUGE, 2.5, tirets=8)
        dz.poly([(px - 7, bas), (px + 7, bas), (px, bas + 16)], ROUGE)
        dz.point(px, py, 6)
        dz.texte(px + 12, py + 4, nom, NAVY, 22, gras=True, ancre='lt')
        dz.texte(px + 14, bas - 4, 'fil à plomb', ROUGE, 16, ancre='lm')

    pendue(185, 110, 'A')
    pendue(555, 110, 'B')
    # Troisième plaque, à plat, avec les deux droites tracées.
    ox, oy = 925, 250
    def pl(q):
        return (ox + q[0], oy + q[1])
    dz.poly([pl(q) for q in plaque], CARTON, NAVY, 3)
    for nom in ('A', 'B'):
        a = trous[nom]
        v = (G[0] - a[0], G[1] - a[1])
        n = math.hypot(*v)
        fin = (G[0] + v[0] / n * 70, G[1] + v[1] / n * 70)
        dz.ligne(pl(a), pl(fin), ROUGE, 2.5, tirets=8)
        dz.point(*pl(a), 6)
        dz.texte(pl(a)[0] + (10 if nom == 'A' else -10), pl(a)[1] - 18, nom, NAVY, 22, gras=True,
                 ancre='lm' if nom == 'A' else 'rm')
    dz.point(*pl(G), 7, ROUGE)
    dz.texte(pl(G)[0], pl(G)[1] + 14, 'G', ROUGE, 24, gras=True, ancre='ma')
    dz.texte(185, 420, '1. On suspend la plaque par A\net on trace la verticale.', NAVY, 19, ancre='ma')
    dz.texte(555, 420, '2. On recommence\navec le trou B.', NAVY, 19, ancre='ma')
    dz.texte(925, 420, '3. Les deux verticales\nse coupent en G.', VERT, 19, ancre='ma')
    return dz


def s_symboles():
    dz = Dessin(480)
    def fils(cx, cy, demi):
        dz.ligne((cx - 95, cy), (cx - demi, cy), NAVY, 3)
        dz.ligne((cx + demi, cy), (cx + 95, cy), NAVY, 3)
    rang1, rang2 = 150, 340
    xs = [150, 420, 690, 960]
    # Rang 1 : pile, lampe, interrupteurs.
    fils(xs[0], rang1, 8)
    pile(dz, xs[0], rang1)
    dz.texte(xs[0], rang1 + 62, 'pile (générateur)', NAVY, 19, ancre='mm')
    fils(xs[1], rang1, 24)
    lampe(dz, xs[1], rang1)
    dz.texte(xs[1], rang1 + 62, 'lampe', NAVY, 19, ancre='mm')
    fils(xs[2], rang1, 32)
    interrupteur(dz, xs[2], rang1, ferme=False)
    dz.texte(xs[2], rang1 + 62, 'interrupteur ouvert', NAVY, 19, ancre='mm')
    fils(xs[3], rang1, 32)
    interrupteur(dz, xs[3], rang1, ferme=True)
    dz.texte(xs[3], rang1 + 62, 'interrupteur fermé', NAVY, 19, ancre='mm')
    # Rang 2 : moteur, ampèremètre, voltmètre.
    for x, lettre, nom in ((285, 'M', 'moteur'), (555, 'A', 'ampèremètre'), (825, 'V', 'voltmètre')):
        fils(x, rang2, 24)
        appareil(dz, x, rang2, lettre)
        dz.texte(x, rang2 + 62, nom, NAVY, 19, ancre='mm')
    return dz


def s_serie_derivation():
    dz = Dessin(580)
    # --- Circuit en série ---
    g, d, h, b = 90, 480, 130, 430
    fil(dz, (g, h), (g, b), [(150, 8)])
    pile(dz, g, 280, vertical=True)
    fil(dz, (g, h), (d, h), [(100, 32), (270, 24)])
    interrupteur(dz, g + 100, h)
    lampe(dz, g + 270, h)
    fil(dz, (d, h), (d, b), [(150, 24)])
    lampe(dz, d, 280)
    fil(dz, (g, b), (d, b), [(195, 24)])
    appareil(dz, g + 195, b, 'A')
    dz.texte(g + 100, h - 42, 'K', NAVY, 20, gras=True, ancre='mm')
    dz.texte(g + 270, h - 42, 'L₁', NAVY, 20, gras=True, ancre='mm')
    dz.texte(d + 40, 280, 'L₂', NAVY, 20, gras=True, ancre='lm')
    dz.fleche_milieu((g + 150, h), (g + 220, h), tracer=False)
    dz.fleche_milieu((d, 170), (d, 230), tracer=False)
    dz.fleche_milieu((d - 40, b), (d - 120, b), tracer=False)
    dz.fleche_milieu((g + 150, b), (g + 70, b), tracer=False)
    dz.texte((g + d) / 2, 500, 'Circuit en série : une seule boucle', NAVY, 21, gras=True, ancre='mm')
    # --- Circuit en dérivation ---
    g, d, m = 630, 1020, 830
    fil(dz, (g, h), (g, b), [(150, 8)])
    pile(dz, g, 280, vertical=True)
    fil(dz, (g, h), (d, h), [(85, 32)])
    interrupteur(dz, g + 85, h)
    fil(dz, (m, h), (m, b), [(150, 24)])
    lampe(dz, m, 280)
    fil(dz, (d, h), (d, b), [(150, 24)])
    lampe(dz, d, 280)
    fil(dz, (g, b), (d, b), [])
    for y in (h, b):
        dz.point(m, y, 7)
    dz.texte(m + 12, h + 22, 'nœud', GRIS_FONCE, 17, ancre='lm')
    dz.texte(m + 12, b - 22, 'nœud', GRIS_FONCE, 17, ancre='lm')
    dz.texte(g + 85, h - 42, 'K', NAVY, 20, gras=True, ancre='mm')
    dz.texte(m - 36, 280, 'L₁', NAVY, 20, gras=True, ancre='rm')
    dz.texte(d - 36, 280, 'L₂', NAVY, 20, gras=True, ancre='rm')
    dz.fleche_milieu((g + 140, h), (g + 190, h), tracer=False)
    dz.texte(g + 168, h - 22, 'I', ROUGE, 20, gras=True, ancre='mm')
    dz.fleche_milieu((m, 165), (m, 225), tracer=False)
    dz.texte(m + 14, 195, 'I₁', ROUGE, 20, gras=True, ancre='lm')
    dz.fleche_milieu((d, 165), (d, 225), tracer=False)
    dz.texte(d + 14, 195, 'I₂', ROUGE, 20, gras=True, ancre='lm')
    dz.fleche_milieu((m - 40, b), (m - 120, b), tracer=False)
    dz.texte((g + d) / 2, 500, 'Circuit en dérivation : deux boucles', NAVY, 21, gras=True, ancre='mm')
    # Légende commune.
    dz.pointe((300, 550), (318, 550), ROUGE, 16)
    dz.texte(330, 550, 'sens conventionnel du courant : de la borne + vers la borne −, hors du générateur', GRIS_FONCE, 18, ancre='lm')
    return dz


def s_soleil_lune_oeil():
    dz = Dessin(520)
    sx, sy, sr = 140, 250, 80
    for k in range(12):
        a = math.radians(k * 30)
        dz.ligne((sx + math.cos(a) * (sr + 10), sy + math.sin(a) * (sr + 10)),
                 (sx + math.cos(a) * (sr + 30), sy + math.sin(a) * (sr + 30)), SOLEIL, 4)
    dz.cercle(sx, sy, sr, SOLEIL, ORANGE, 3)
    lx, ly, lr = 590, 140, 45
    vers_soleil = math.degrees(math.atan2(sy - ly, sx - lx))
    dz.cercle(lx, ly, lr, GRIS_FONCE, None)
    dz.secteur(lx, ly, lr, vers_soleil - 90, vers_soleil + 90, (240, 238, 220))
    dz.cercle(lx, ly, lr, None, NAVY, 2.5)
    tx, ty, tr = 920, 375, 65
    dz.cercle(tx, ty, tr, (140, 185, 235), NAVY, 3)
    ox, oy = 880, 300
    oeil(dz, ox, oy, vers_gauche=True, taille=0.9)
    # Rayons : Soleil vers Lune, puis Lune vers l'œil.
    for dy in (-18, 18):
        dz.fleche((sx + sr + 40, sy - 30 + dy), (lx - lr - 8, ly + 10 + dy), ORANGE, 3, 16)
    dz.fleche((lx + 30, ly + 34), (ox - 40, oy - 8), ORANGE, 3, 16)
    dz.texte(sx, sy + sr + 50, 'Soleil :\nsource primaire', NAVY, 20, ancre='ma')
    dz.texte(lx, ly - lr - 14, 'Lune : source secondaire', NAVY, 20, ancre='md')
    dz.texte(tx + tr + 12, ty + 20, 'Terre', NAVY, 20, ancre='lm')
    dz.texte(ox + 10, oy - 36, 'œil de\nl’observateur', NAVY, 18, ancre='md')
    dz.texte(555, 495, 'La Lune renvoie vers nous une partie de la lumière qu’elle reçoit du Soleil.', VERT, 20, ancre='mm')
    return dz


def s_ombre():
    dz = Dessin(540)
    S_ = (110, 270)
    C = (430, 270)
    r = 75
    ex = 880  # face éclairée de l'écran
    d = math.dist(S_, C)
    beta = math.acos(r / d)
    t1 = (C[0] + r * math.cos(math.pi - beta), C[1] + r * math.sin(math.pi - beta))
    t2 = (C[0] + r * math.cos(math.pi + beta), C[1] + r * math.sin(math.pi + beta))
    def jusqua_ecran(t):
        k = (ex - S_[0]) / (t[0] - S_[0])
        return (ex, S_[1] + (t[1] - S_[1]) * k)
    p1, p2 = jusqua_ecran(t1), jusqua_ecran(t2)
    dz.poly([t2, p2, p1, t1], GRIS_CLAIR)
    # Écran et ombre portée.
    dz.rect(ex, 50, ex + 22, 490, fond=(246, 246, 246), trait=NAVY, e=2.5)
    dz.rect(ex, min(p1[1], p2[1]), ex + 10, max(p1[1], p2[1]), fond=GRIS_FONCE, trait=None)
    # Rayons extrêmes et quelques rayons qui passent à côté.
    for t in (t1, t2):
        dz.ligne(S_, jusqua_ecran(t), ORANGE, 2.5)
    for ang in (-15, 15):
        a = math.radians(ang)
        fin = (ex, S_[1] + math.tan(a) * (ex - S_[0]))
        dz.fleche_milieu(S_, fin, ORANGE, 14, 2)
    # Boule : partie éclairée, puis ombre propre (côté opposé à la source).
    dz.cercle(*C, r, (252, 240, 190), None)
    pts = []
    a1, a2 = math.degrees(math.pi + beta), math.degrees(math.pi - beta) + 360
    k = a1
    while k <= a2:
        pts.append((C[0] + r * math.cos(math.radians(k)), C[1] + r * math.sin(math.radians(k))))
        k += 3
    dz.poly(pts, GRIS_FONCE)
    dz.cercle(*C, r, None, NAVY, 3)
    dz.point(*S_, 9, SOLEIL)
    dz.cercle(*S_, 9, None, ORANGE, 2)
    dz.texte(S_[0], S_[1] + 30, 'source\nponctuelle', NAVY, 18, ancre='ma')
    dz.legende((C[0] + 45, C[1] + 35), (560, 430), 'ombre propre', NAVY, 19, 'lm')
    dz.texte(690, 270, 'cône d’ombre', NAVY, 20, ancre='mm')
    dz.legende((ex + 4, 340), (950, 400), 'ombre\nportée', NAVY, 19, 'lm')
    dz.texte(ex + 11, 30, 'écran', NAVY, 19, ancre='mm')
    dz.texte(C[0] - 40, C[1] + r + 55, 'boule opaque', NAVY, 19, ancre='mm')
    return dz


def s_eclipse_lune():
    dz = Dessin(500)
    sx, sy, sr = 140, 240, 110
    tx, ty, tr = 560, 240, 55
    apex = 980
    dz.poly([(tx, ty - tr), (apex, ty), (tx, ty + tr)], GRIS_FONCE)
    for signe in (-1, 1):
        dz.ligne((sx, sy + signe * sr), (tx, ty + signe * tr), ORANGE, 2.5)
        dz.ligne((sx + 20, sy + signe * (sr - 2)), (tx + 300, ty + signe * (tr + 60)), ORANGE, 2)
    dz.cercle(sx, sy, sr, SOLEIL, ORANGE, 3)
    dz.secteur(tx, ty, tr, 90, 270, (140, 185, 235))
    dz.secteur(tx, ty, tr, -90, 90, (60, 80, 120))
    dz.cercle(tx, ty, tr, None, NAVY, 3)
    dz.cercle(800, ty, 19, (150, 80, 70), NAVY, 2.5)
    dz.texte(sx, sy + sr + 30, 'Soleil', NAVY, 21, ancre='mm')
    dz.texte(tx, ty + tr + 30, 'Terre', NAVY, 21, ancre='mm')
    dz.legende((800, ty + 20), (800, 380), 'Lune, dans l’ombre\nde la Terre', NAVY, 19, 'ma')
    dz.legende((900, ty - 6), (900, 120), 'cône d’ombre de la Terre', NAVY, 19, 'md')
    dz.texte(555, 470, 'Dessin sans échelle : les tailles et les distances ne sont pas respectées.', GRIS_FONCE, 17, ancre='mm')
    return dz


def bougie(dz, x, y_bas, hauteur, largeur, renversee=False):
    """Bougie dont le pied est en y_bas ; renversée, la flamme est en bas."""
    sens = 1 if renversee else -1
    corps = hauteur * 0.74
    y_haut = y_bas + sens * corps          # bord du corps côté mèche
    pointe = y_bas + sens * hauteur        # pointe de la flamme
    flamme = hauteur - corps
    # Flamme en goutte : un disque près de la mèche, prolongé en pointe.
    rf = largeur * 0.36
    cf = y_haut + sens * (flamme * 0.32 + 4)
    dz.ligne((x, y_haut), (x, y_haut + sens * 8), NAVY, 2)
    dz.poly([(x, pointe), (x + rf, cf), (x - rf, cf)], ORANGE)
    dz.cercle(x, cf, rf, ORANGE, None)
    dz.rect(x - largeur / 2, min(y_bas, y_haut), x + largeur / 2, max(y_bas, y_haut), fond=BLANC, trait=NAVY, e=2.5)


def s_chambre_noire():
    dz = Dessin(520)
    B, A, O = (135, 232), (135, 382), (400, 300)
    bougie(dz, 135, 382, 150, 32)
    x_ecran = 800
    def vers_ecran(p):
        k = (x_ecran - p[0]) / (O[0] - p[0])
        return (x_ecran, p[1] + (O[1] - p[1]) * k)
    b_img, a_img = vers_ecran(B), vers_ecran(A)
    dz.rect(400, 140, x_ecran, 460, fond=(236, 237, 242), trait=None)
    dz.ligne((400, 140), (x_ecran, 140), NAVY, 4)
    dz.ligne((400, 460), (x_ecran, 460), NAVY, 4)
    dz.ligne((400, 140), (400, O[1] - 8), NAVY, 4)
    dz.ligne((400, O[1] + 8), (400, 460), NAVY, 4)
    dz.ligne((x_ecran, 140), (x_ecran, 460), (205, 170, 90), 7)
    hauteur_img = b_img[1] - a_img[1]
    bougie(dz, x_ecran - 26, a_img[1], hauteur_img, 32 * hauteur_img / 150, renversee=True)
    dz.fleche_milieu(B, b_img, ORANGE, 14, 2.5)
    dz.fleche_milieu(A, a_img, VERT, 14, 2.5)
    oeil(dz, 905, 300, vers_gauche=True)
    dz.texte(135, 420, 'objet lumineux', NAVY, 19, ancre='mm')
    dz.legende((400, O[1]), (330, 470), 'petit trou', NAVY, 19, 'rm')
    dz.texte(600, 118, 'chambre noire (boîte opaque)', NAVY, 19, ancre='mm')
    dz.texte(x_ecran + 20, 120, 'papier huilé', NAVY, 19, ancre='lm')
    dz.legende((x_ecran - 40, 230), (700, 495), 'image renversée', ROUGE, 19, 'mm')
    return dz


def s_reflexion():
    dz = Dessin(470)
    I = (555, 360)
    i = math.radians(40)
    dz.ligne((200, 360), (910, 360), NAVY, 5)
    dz.hachures((200, 360), (910, 360), cote=1)
    dz.ligne((I[0], 110), I, GRIS_FONCE, 2.5, tirets=9)
    a = (I[0] - 270 * math.sin(i), I[1] - 270 * math.cos(i))
    b = (I[0] + 270 * math.sin(i), I[1] - 270 * math.cos(i))
    dz.fleche_milieu(a, I, ORANGE, 18, 3.5)
    dz.fleche_milieu(I, b, ORANGE, 18, 3.5)
    dz.arc(*I, 80, 230, 270, ROUGE, 3)
    dz.arc(*I, 95, 270, 310, BLEU, 3)
    dz.texte(I[0] - 34, I[1] - 112, 'i', ROUGE, 24, gras=True, ancre='mm')
    dz.texte(I[0] + 38, I[1] - 126, 'r', BLEU, 24, gras=True, ancre='mm')
    dz.texte(I[0], 92, 'normale', GRIS_FONCE, 19, ancre='mm')
    dz.texte(a[0] - 10, a[1] - 14, 'rayon incident', ORANGE, 19, ancre='rm')
    dz.texte(b[0] + 10, b[1] - 14, 'rayon réfléchi', ORANGE, 19, ancre='lm')
    dz.texte(I[0] + 30, I[1] - 24, 'I', NAVY, 22, gras=True, ancre='lm')
    dz.texte(230, 340, 'miroir plan', NAVY, 19, ancre='lm')
    dz.texte(555, 435, 'Les angles se mesurent par rapport à la normale : i = r.', VERT, 21, ancre='mm')
    return dz


def s_image_miroir():
    dz = Dessin(540)
    xm = 560
    dz.ligne((xm, 110), (xm, 470), NAVY, 5)
    dz.hachures((xm, 110), (xm, 470), cote=-1, lg=12)
    A, B = (380, 440), (380, 280)
    A2, B2 = (740, 440), (740, 280)
    E = (170, 330)
    def sur_miroir(p):
        k = (xm - E[0]) / (p[0] - E[0])
        return (xm, E[1] + (p[1] - E[1]) * k)
    i1, i2 = sur_miroir(B2), sur_miroir(A2)
    for depart, point, img, coul in ((B, i1, B2, ORANGE), (A, i2, A2, VERT)):
        dz.fleche_milieu(depart, point, coul, 14, 2.5)
        dz.fleche((point[0], point[1]), (E[0] + 30, E[1] + (point[1] - E[1]) * 0.08), coul, 2.5, 14)
        dz.ligne(point, img, coul, 2, tirets=7)
    dz.fleche(A, B, NAVY, 4, 18)
    dz.fleche(A2, B2, ROUGE, 3, 18, tirets=8)
    oeil(dz, E[0], E[1])
    dz.texte(A[0] - 12, A[1], 'A', NAVY, 22, gras=True, ancre='rm')
    dz.texte(B[0] - 12, B[1], 'B', NAVY, 22, gras=True, ancre='rm')
    dz.texte(A2[0] + 12, A2[1], 'A′', ROUGE, 22, gras=True, ancre='lm')
    dz.texte(B2[0] + 12, B2[1], 'B′', ROUGE, 22, gras=True, ancre='lm')
    dz.texte(E[0], E[1] + 34, 'œil', NAVY, 19, ancre='mm')
    dz.texte(xm, 90, 'miroir plan', NAVY, 19, ancre='mm')
    dz.texte(800, 200, 'image A′B′ :\nvirtuelle, droite,\nmême taille', ROUGE, 19)
    for x1, x2 in ((380, xm), (xm, 740)):
        # Cotes : même distance d de part et d'autre du miroir.
        dz.ligne((x1, 500), (x2, 500), GRIS_FONCE, 2)
        dz.ligne((x1, 492), (x1, 508), GRIS_FONCE, 2)
        dz.ligne((x2, 492), (x2, 508), GRIS_FONCE, 2)
        dz.texte((x1 + x2) / 2, 518, 'd', GRIS_FONCE, 20, ancre='mm')
    return dz


def s_refraction():
    dz = Dessin(520)
    I = (555, 270)
    dz.rect(150, 270, 960, 470, fond=BLEU_CLAIR, trait=None)
    dz.ligne((150, 270), (960, 270), NAVY, 3)
    dz.ligne((I[0], 80), (I[0], 460), GRIS_FONCE, 2.5, tirets=9)
    i = math.radians(50)
    r = math.asin(math.sin(i) / 1.33)
    a = (I[0] - 240 * math.sin(i), I[1] - 240 * math.cos(i))
    b = (I[0] + 220 * math.sin(r), I[1] + 220 * math.cos(r))
    dz.fleche_milieu(a, I, ORANGE, 18, 3.5)
    dz.fleche_milieu(I, b, ORANGE, 18, 3.5)
    dz.arc(*I, 80, 270 - 50, 270, ROUGE, 3)
    dz.arc(*I, 90, 90 - math.degrees(r), 90, BLEU, 3)
    dz.texte(I[0] - 42, I[1] - 108, 'i', ROUGE, 24, gras=True, ancre='mm')
    dz.texte(I[0] + 30, I[1] + 118, 'r', BLEU, 24, gras=True, ancre='mm')
    dz.texte(180, 240, 'air', NAVY, 22, gras=True, ancre='lm')
    dz.texte(180, 300, 'eau', NAVY, 22, gras=True, ancre='lm')
    dz.texte(I[0], 62, 'normale', GRIS_FONCE, 19, ancre='mm')
    dz.texte(a[0] - 10, a[1], 'rayon incident', ORANGE, 19, ancre='rm')
    dz.texte(b[0] + 12, b[1] - 10, 'rayon réfracté', ORANGE, 19, ancre='lm')
    dz.texte(I[0] + 12, I[1] - 18, 'I', NAVY, 22, gras=True, ancre='lm')
    dz.texte(700, 150, 'i = 50°\nr ≈ 35°', NAVY, 20)
    dz.texte(555, 500, 'De l’air à l’eau, le rayon réfracté se rapproche de la normale : r < i.', VERT, 21, ancre='mm')
    return dz


def tube(dz, a, b, e_ext=16, e_int=9):
    """Tube de verre : trait épais foncé, intérieur clair."""
    dz.ligne(a, b, NAVY, e_ext)
    dz.ligne(a, b, BLANC, e_int)


def s_distillation():
    dz = Dessin(650)
    # Support.
    dz.rect(60, 595, 330, 610, fond=GRIS, trait=None)
    dz.rect(104, 110, 114, 595, fond=GRIS, trait=None)
    dz.rect(114, 262, 228, 272, fond=GRIS, trait=None)
    # Ballon et son col.
    bx, by, br = 245, 420, 72
    dz.rect(229, 232, 261, 360, fond=BLANC, trait=NAVY, e=3)
    dz.cercle(bx, by, br, BLANC, NAVY, 3)
    dz.d.chord([(bx - br) * S, (by - 5) * S, (bx + br) * S, (by + br) * S], 0, 180, fill=BLEU_CLAIR)
    dz.d.chord([(bx - br + 3) * S, (by - br + 3) * S, (bx + br - 3) * S, (by + br - 3) * S], 0, 180, fill=BLEU_CLAIR)
    dz.rect(232, 350, 258, 362, fond=BLANC, trait=None)
    dz.cercle(bx, by, br, None, NAVY, 3)
    dz.ligne((231, 350), (231, 362), NAVY, 3)
    dz.ligne((259, 350), (259, 362), NAVY, 3)
    # Chauffe-ballon.
    dz.rect(160, 455, 330, 560, fond=(232, 120, 96), trait=NAVY, e=3, rayon=10)
    dz.rect(190, 530, 300, 545, fond=(250, 210, 200), trait=None, rayon=4)
    # Bouchon et thermomètre.
    dz.rect(226, 220, 264, 240, fond=GRIS_FONCE, trait=None, rayon=3)
    dz.rect(241, 150, 249, 285, fond=BLANC, trait=NAVY, e=2)
    dz.cercle(245, 290, 7, ROUGE, NAVY, 2)
    dz.rect(243, 200, 247, 285, fond=ROUGE, trait=None)
    # Tube de dégagement et réfrigérant.
    debut, fin = (345, 305), (720, 475)
    lg = math.dist(debut, fin)
    u = ((fin[0] - debut[0]) / lg, (fin[1] - debut[1]) / lg)
    n = (-u[1], u[0])
    tube(dz, (258, 268), (debut[0] - 30 * u[0], debut[1] - 30 * u[1]))
    gaine = [(debut[0] + n[0] * 26, debut[1] + n[1] * 26), (fin[0] + n[0] * 26, fin[1] + n[1] * 26),
             (fin[0] - n[0] * 26, fin[1] - n[1] * 26), (debut[0] - n[0] * 26, debut[1] - n[1] * 26)]
    dz.poly(gaine, BLEU_CLAIR, NAVY, 3)
    sortie_tube = (fin[0] + u[0] * 62, fin[1] + u[1] * 62)
    tube(dz, (debut[0] - 30 * u[0], debut[1] - 30 * u[1]), sortie_tube)
    # Entrée d'eau (en bas) et sortie (en haut) : l'eau circule à contre-courant.
    p_in = (fin[0] - u[0] * 40 + n[0] * 26, fin[1] - u[1] * 40 + n[1] * 26)
    tube(dz, p_in, (p_in[0], p_in[1] + 55), 14, 8)
    dz.fleche((p_in[0] - 26, p_in[1] + 75), (p_in[0] - 26, p_in[1] + 20), BLEU, 3, 14)
    p_out = (debut[0] + u[0] * 40 - n[0] * 26, debut[1] + u[1] * 40 - n[1] * 26)
    tube(dz, p_out, (p_out[0], p_out[1] - 55), 14, 8)
    dz.fleche((p_out[0] + 26, p_out[1] - 15), (p_out[0] + 26, p_out[1] - 70), BLEU, 3, 14)
    # Erlenmeyer et distillat.
    ex = sortie_tube[0] + 10
    erlen = [(ex - 16, 510), (ex + 16, 510), (ex + 16, 540), (ex + 62, 615), (ex - 62, 615), (ex - 16, 540)]
    dz.poly(erlen, BLANC)
    dz.poly([(ex + 50, 595), (ex + 62, 615), (ex - 62, 615), (ex - 50, 595)], BLEU_CLAIR)
    dz.poly(erlen, None, NAVY, 3)
    dz.cercle(sortie_tube[0] + 2, sortie_tube[1] + 22, 4, BLEU, None)
    # Légendes.
    dz.legende((249, 175), (310, 140), 'thermomètre')
    dz.legende((300, 445), (360, 430), 'ballon : eau salée')
    dz.legende((320, 520), (360, 520), 'chauffe-ballon')
    dz.legende((540, 365), (560, 300), 'réfrigérant', ancre='lm')
    dz.texte(p_out[0] + 40, p_out[1] - 62, 'sortie de l’eau', BLEU, 18, ancre='lm')
    dz.texte(p_in[0] - 40, p_in[1] + 66, 'entrée d’eau froide', BLEU, 18, ancre='rm')
    dz.legende((ex + 30, 605), (880, 600), 'distillat : eau pure')
    dz.legende((300, 280), (360, 215), 'vapeur d’eau', ORANGE, 18)
    return dz


def s_electrolyse():
    dz = Dessin(660)
    gx1, gx2, haut, bas, niveau = 330, 780, 300, 520, 330
    dz.rect(gx1, niveau, gx2, bas, fond=BLEU_CLAIR, trait=None)
    def eprouvette_gaz(x, y_gaz):
        """Tube retourné : gaz en haut (jusqu'à y_gaz), eau en dessous."""
        dz.rect(x, 140, x + 64, 470, fond=BLEU_CLAIR, trait=None)
        dz.rect(x, 140, x + 64, y_gaz, fond=GAZ, trait=None)
        dz.secteur(x + 32, 140, 32, 180, 360, GAZ)
        dz.ligne((x + 3, y_gaz), (x + 61, y_gaz), BLEU, 2)
        dz.arc(x + 32, 140, 32, 180, 360, NAVY, 3)
        dz.ligne((x, 140), (x, 470), NAVY, 3)
        dz.ligne((x + 64, 140), (x + 64, 470), NAVY, 3)
    eprouvette_gaz(420, 341)  # dihydrogène : 2 volumes
    eprouvette_gaz(620, 230)  # dioxygène : 1 volume
    dz.ligne((gx1, niveau), (gx2, niveau), BLEU, 2)
    dz.polyligne([(gx1 - 10, haut - 8), (gx1, haut), (gx1, bas), (gx2, bas), (gx2, haut), (gx2 + 10, haut - 8)], NAVY, 3.5)
    for x in (452, 652):
        dz.rect(x - 6, 430, x + 6, bas + 2, fond=GRIS_FONCE, trait=None)
        dz.ligne((x, bas), (x, 595), NAVY, 3)
    dz.ligne((452, 595), (547, 595), NAVY, 3)
    dz.ligne((563, 595), (652, 595), NAVY, 3)
    dz.ligne((547, 580), (547, 610), NAVY, 8)
    dz.ligne((563, 565), (563, 625), NAVY, 3)
    dz.texte(530, 568, '−', ROUGE, 22, gras=True, ancre='mm')
    dz.texte(580, 556, '+', ROUGE, 22, gras=True, ancre='mm')
    dz.texte(555, 645, 'générateur', NAVY, 18, ancre='mm')
    dz.legende((430, 220), (300, 190), 'dihydrogène H₂\n2 volumes', NAVY, 19, 'rm')
    dz.legende((675, 175), (820, 160), 'dioxygène O₂\n1 volume', NAVY, 19, 'lm')
    dz.legende((446, 480), (300, 470), 'cathode (−)', NAVY, 19, 'rm')
    dz.legende((658, 480), (820, 470), 'anode (+)', NAVY, 19, 'lm')
    dz.legende((740, 400), (820, 380), 'eau + un peu\nde soude', NAVY, 19, 'lm')
    return dz


def s_atome():
    dz = Dessin(540)
    cx, cy = 380, 260
    a, b = 200, 70
    electrons = [(0, 30), (60, 200), (120, 110), (0, 210), (60, 340), (120, 300)]
    for rot in (0, 60, 120):
        t = math.radians(rot)
        pts = []
        for k in range(0, 361, 4):
            u = math.radians(k)
            x, y = a * math.cos(u), b * math.sin(u)
            pts.append((cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)))
        dz.polyligne(pts, GRIS, 2)
    dz.cercle(cx, cy, 20, ROUGE, NAVY, 2.5)
    dz.texte(cx, cy - 1, '+', BLANC, 26, gras=True, ancre='mm')
    pos_electron = None
    for rot, ang in electrons:
        t, u = math.radians(rot), math.radians(ang)
        x, y = a * math.cos(u), b * math.sin(u)
        px, py = cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)
        dz.cercle(px, py, 13, BLEU, NAVY, 2)
        dz.texte(px, py - 2, '−', BLANC, 22, gras=True, ancre='mm')
        if (rot, ang) == (0, 30):
            pos_electron = (px, py)
    dz.legende((cx + 22, cy), (660, 200), 'noyau : chargé positivement (+)')
    dz.legende((pos_electron[0] + 14, pos_electron[1]), (660, 300), 'électron : chargé négativement (−)')
    dz.texte(668, 380, 'Entre le noyau et les électrons :\nsurtout du vide.', GRIS_FONCE, 19)
    dz.texte(555, 505, 'Dessin sans échelle : le noyau est en réalité environ 100 000 fois plus petit que l’atome.', GRIS_FONCE, 17, ancre='mm')
    return dz


def s_modeles_moleculaires():
    dz = Dessin(480)
    R = {'H': 24, 'C': 38, 'O': 36}
    F = {'H': BLANC, 'C': (45, 45, 50), 'O': ROUGE}
    def molecule(atomes, liaisons):
        for i, j in liaisons:
            dz.ligne(atomes[i][1], atomes[j][1], GRIS, 8)
        for el, (x, y) in atomes:
            dz.cercle(x, y, R[el], F[el], NAVY, 2.5)
    # Eau : angle d'environ 104,5° entre les liaisons O–H.
    ox, oy = 150, 175
    h = [(ox + 82 * math.cos(math.radians(a)), oy + 82 * math.sin(math.radians(a))) for a in (90 - 52.25, 90 + 52.25)]
    molecule([('O', (ox, oy)), ('H', h[0]), ('H', h[1])], [(0, 1), (0, 2)])
    molecule([('O', (365, 200)), ('O', (455, 200))], [(0, 1)])
    molecule([('O', (580, 200)), ('C', (680, 200)), ('O', (780, 200))], [(0, 1), (1, 2)])
    cx, cy = 960, 200
    hs = [(cx, cy - 85), (cx - 80, cy + 38), (cx + 80, cy + 38), (cx + 24, cy + 78)]
    molecule([('C', (cx, cy))] + [('H', p) for p in hs], [(0, 1), (0, 2), (0, 3), (0, 4)])
    for x, formule, nom in ((150, 'H₂O', 'eau'), (410, 'O₂', 'dioxygène'), (680, 'CO₂', 'dioxyde de carbone'), (960, 'CH₄', 'méthane')):
        dz.texte(x, 330, formule, NAVY, 26, gras=True, ancre='mm')
        dz.texte(x, 365, nom, GRIS_FONCE, 19, ancre='mm')
    x = 300
    for el, nom in (('H', 'hydrogène'), ('C', 'carbone'), ('O', 'oxygène')):
        dz.cercle(x, 435, 13, F[el], NAVY, 2)
        dz.texte(x + 22, 435, nom, NAVY, 19, ancre='lm')
        x += 190
    return dz


def bocal(dz, cx, contenu=None):
    """Flacon à large ouverture avec son couvercle ; `contenu` = (couleur, hauteur)."""
    x1, x2, haut, bas = cx - 90, cx + 90, 200, 490
    if contenu:
        dz.rect(x1 + 3, bas - contenu[1], x2 - 3, bas - 3, fond=contenu[0], trait=None, rayon=10)
    dz.rect(x1, haut, x2, bas, fond=None, trait=NAVY, e=3, rayon=14)
    dz.rect(x1 - 14, haut - 20, x2 + 14, haut, fond=GRIS_CLAIR, trait=NAVY, e=2.5, rayon=4)


def s_combustion_carbone():
    dz = Dessin(620)
    # Panneau 1 : combustion dans le dioxygène.
    c1 = 330
    bocal(dz, c1)
    dz.legende((c1 + 60, 250), (460, 215), 'flacon de dioxygène', NAVY, 18, 'lm')
    dz.ligne((c1, 120), (c1, 380), GRIS_FONCE, 4)
    dz.d.chord([(c1 - 26) * S, (370) * S, (c1 + 26) * S, (410) * S], 0, 180, fill=GRIS_FONCE)
    for dx, dy, r in ((-10, 378, 10), (8, 376, 11), (0, 368, 9)):
        dz.cercle(c1 + dx, dy, r, (232, 92, 40), (170, 50, 30), 2)
    for k in range(7):
        a = math.radians(200 + k * 23)
        dz.ligne((c1 + 30 * math.cos(a), 368 + 30 * math.sin(a)), (c1 + 52 * math.cos(a), 368 + 52 * math.sin(a)), SOLEIL, 3)
    dz.legende((c1 - 20, 378), (185, 440), 'charbon de bois\nincandescent', NAVY, 18, 'rm')
    dz.texte(c1, 520, '1. Le carbone brûle vivement\ndans le dioxygène.', NAVY, 19, ancre='ma')
    # Flèche de passage.
    dz.fleche((470, 340), (630, 340), GRIS_FONCE, 3)
    dz.texte(550, 362, 'on retire la cuillère,\non verse de l’eau de chaux\net on agite', GRIS_FONCE, 17, ancre='ma')
    # Panneau 2 : test à l'eau de chaux.
    c2 = 800
    bocal(dz, c2, contenu=((228, 228, 222), 80))
    for k in range(18):
        dz.point(c2 - 75 + (k * 37) % 150, 425 + (k * 23) % 55, 2.5, (185, 185, 178))
    dz.legende((c2 + 60, 450), (950, 440), 'eau de chaux\ntroublée', NAVY, 18, 'lm')
    dz.texte(c2, 520, '2. L’eau de chaux se trouble : il s’est\nformé du dioxyde de carbone.', VERT, 19, ancre='ma')
    dz.texte(555, 600, 'C + O₂ → CO₂', NAVY, 24, gras=True, ancre='mm')
    return dz


# --- Liste des schémas et manifeste -------------------------------------------

SCHEMAS = [
    (176, 'lecon176_schema1_deplacement_eau.png', s_deplacement_eau,
     '*[Schéma : mesure du volume d’un caillou par déplacement d’eau, éprouvette graduée avant (V₁) et après (V₂) immersion du caillou]*',
     'Mesure du volume d’un caillou : l’eau de l’éprouvette passe de V₁ = 50 mL à V₂ = 70 mL quand on y plonge le caillou ; V = V₂ − V₁ = 20 mL = 20 cm³'),
    (176, 'lecon176_schema2_liquides_superposes.png', s_liquides_superposes,
     '*[Schéma : bécher contenant trois liquides non miscibles superposés, mercure au fond, eau au milieu, huile en haut]*',
     'Trois liquides non miscibles superposés dans un bécher : huile en haut (d ≈ 0,9), eau au milieu (d = 1), mercure au fond (d = 13,6)'),
    (177, 'lecon177_schema1_poids_boule.png', s_poids_boule,
     '*[Schéma : boule posée sur le sol, son poids représenté par une flèche verticale vers le bas partant du centre de gravité G]*',
     'Boule posée sur le sol : son poids P est représenté par une flèche verticale, vers le bas, partant du centre de gravité G ; 5 N avec l’échelle 1 cm pour 2 N donnent une flèche de 2,5 cm'),
    (177, 'lecon177_schema2_suspensions.png', s_suspensions,
     '*[Schéma : recherche du centre de gravité d’une plaque de carton par deux suspensions successives, les deux verticales se coupent en G]*',
     'Recherche du centre de gravité d’une plaque de carton : on la suspend par A puis par B en traçant chaque fois la verticale du fil à plomb ; les deux verticales se coupent en G'),
    (178, 'lecon178_schema1_symboles.png', s_symboles,
     '*[Schéma : symboles normalisés de la pile, de la lampe, de l’interrupteur ouvert et fermé, du moteur, de l’ampèremètre et du voltmètre]*',
     'Symboles normalisés : pile (grand trait +, petit trait épais −), lampe (cercle barré d’une croix), interrupteur ouvert et fermé, moteur (M), ampèremètre (A) et voltmètre (V)'),
    (178, 'lecon178_schema2_serie_derivation.png', s_serie_derivation,
     '*[Schéma : à gauche, circuit en série (générateur, interrupteur, deux lampes, ampèremètre) ; à droite, circuit en dérivation (générateur, deux lampes sur deux branches) ; le sens du courant est indiqué]*',
     'À gauche, circuit en série en une seule boucle : pile, interrupteur K, lampes L₁ et L₂, ampèremètre ; à droite, circuit en dérivation : les lampes L₁ et L₂ sont sur deux branches reliées par deux nœuds ; le courant va de la borne + vers la borne −'),
    (179, 'lecon179_schema1_soleil_lune_oeil.png', s_soleil_lune_oeil,
     '*[Schéma : la lumière du Soleil éclaire la Lune, qui la renvoie vers l’œil d’un observateur sur la Terre]*',
     'Le Soleil, source primaire, éclaire la Lune ; la Lune, source secondaire, renvoie une partie de cette lumière vers l’œil d’un observateur sur la Terre'),
    (180, 'lecon180_schema1_ombre.png', s_ombre,
     '*[Schéma : ombre propre, ombre portée et cône d’ombre d’une boule éclairée par une source ponctuelle]*',
     'Une source ponctuelle éclaire une boule opaque : la partie non éclairée de la boule est l’ombre propre, la zone sans lumière derrière elle est le cône d’ombre, la zone sombre sur l’écran est l’ombre portée'),
    (180, 'lecon180_schema2_eclipse_lune.png', s_eclipse_lune,
     '*[Schéma : éclipse de Lune, le Soleil, la Terre et son cône d’ombre, la Lune dans le cône d’ombre de la Terre]*',
     'Éclipse de Lune : la Terre est entre le Soleil et la Lune, et la Lune se trouve dans le cône d’ombre de la Terre (dessin sans échelle)'),
    (180, 'lecon180_schema3_chambre_noire.png', s_chambre_noire,
     '*[Schéma : chambre noire, les rayons partis du haut et du bas d’une bougie se croisent au trou et donnent une image renversée sur le papier huilé]*',
     'Chambre noire : les rayons partis du haut et du bas de la bougie passent en ligne droite par le petit trou, s’y croisent et donnent une image renversée sur le papier huilé'),
    (181, 'lecon181_schema1_reflexion.png', s_reflexion,
     '*[Schéma : réflexion sur un miroir plan, rayon incident, normale en pointillés, rayon réfléchi, angles i et r égaux]*',
     'Réflexion sur un miroir plan : le rayon incident arrive en I, la normale est en pointillés, le rayon réfléchi repart avec un angle de réflexion r égal à l’angle d’incidence i'),
    (181, 'lecon181_schema2_image_miroir.png', s_image_miroir,
     '*[Schéma : image A′B′ d’un objet AB, symétrique par rapport au miroir plan, avec les rayons qui arrivent à l’œil]*',
     'Image A′B′ de l’objet AB dans un miroir plan : A′B′ est le symétrique de AB, à la même distance d derrière le miroir ; les rayons réfléchis arrivent à l’œil comme s’ils venaient de A′ et de B′'),
    (181, 'lecon181_schema3_refraction.png', s_refraction,
     '*[Schéma : réfraction d’un rayon passant de l’air dans l’eau, le rayon réfracté se rapproche de la normale]*',
     'Réfraction de l’air dans l’eau : le rayon incident arrive en I avec un angle i = 50°, le rayon réfracté repart dans l’eau avec un angle r ≈ 35° : il se rapproche de la normale'),
    (182, 'lecon182_schema1_distillation.png', s_distillation,
     '*[Schéma : montage de distillation, ballon chauffé, thermomètre, réfrigérant à circulation d’eau, distillat recueilli dans un erlenmeyer]*',
     'Montage de distillation : l’eau salée bout dans le ballon posé sur un chauffe-ballon, un thermomètre mesure la température de la vapeur, la vapeur se liquéfie dans le réfrigérant refroidi par un courant d’eau, le distillat (eau pure) est recueilli dans un erlenmeyer'),
    (182, 'lecon182_schema2_electrolyse.png', s_electrolyse,
     '*[Schéma : électrolyse de l’eau, deux tubes retournés sur les électrodes, volume de dihydrogène à la cathode double de celui du dioxygène à l’anode]*',
     'Électrolyse de l’eau additionnée d’un peu de soude : deux tubes retournés sur les électrodes ; à la cathode (−), le dihydrogène occupe un volume double de celui du dioxygène recueilli à l’anode (+)'),
    (183, 'lecon183_schema1_atome.png', s_atome,
     '*[Schéma : modèle de l’atome, petit noyau central chargé positivement entouré d’électrons chargés négativement]*',
     'Modèle de l’atome : un petit noyau central chargé positivement, entouré d’électrons chargés négativement ; entre eux, surtout du vide (dessin sans échelle)'),
    (183, 'lecon183_schema2_modeles_moleculaires.png', s_modeles_moleculaires,
     '*[Schéma : modèles moléculaires éclatés de H₂O, O₂, CO₂ et CH₄, avec les couleurs conventionnelles des atomes]*',
     'Modèles moléculaires éclatés de l’eau H₂O, du dioxygène O₂, du dioxyde de carbone CO₂ et du méthane CH₄ ; hydrogène en blanc, carbone en noir, oxygène en rouge'),
    (185, 'lecon185_schema1_combustion_carbone.png', s_combustion_carbone,
     '*[Schéma : combustion du carbone dans un flacon de dioxygène, puis test du dioxyde de carbone qui trouble l’eau de chaux]*',
     'Combustion du carbone : le charbon de bois incandescent brûle vivement dans un flacon de dioxygène ; on y verse ensuite de l’eau de chaux, qui se trouble : il s’est formé du dioxyde de carbone (C + O₂ → CO₂)'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in SCHEMAS:
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
