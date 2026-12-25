"""Dessine les 2 images des activités d'histoire de 6ème (leçons 607 et 608).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_hist_6e_ac.py

Produit dans contenu/schemas_hist_6e_ac/ un PNG par image et le manifeste lu par
deposer_schemas.py. Dossier séparé de contenu/schemas_hist_6e/ : là-bas, les
leçons étaient publiées et passent par des corrections ; ici, elles sont encore
`a_verifier` et se modifient directement.

Choix :
  - pesée du cœur : dessin original et simplifié, d'après la composition des
    papyrus du Livre des morts ; aucune photo ni image de musée recopiée ;
  - carte : elle montre l'Antiquité, donc aucune frontière ni nom d'État actuel.
    Jérusalem et Bethléem sont à 8 km l'une de l'autre : elles se confondraient,
    d'où la carte agrandie.
"""

import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

import dessiner_schemas_pc_4e as base
from dessiner_cartes_geo_6e import EAU, MER, Carte
from dessiner_schemas_pc_4e import BLANC, GRIS_FONCE, NAVY, ORANGE, ROUGE, VERT

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / 'contenu' / 'schemas_hist_6e_ac'
FOND = json.loads((Path(__file__).resolve().parent / 'donnees' / 'fond_proche_orient.json').read_text(encoding='utf-8'))

PAPYRUS = (246, 234, 202)
PEAU = (176, 108, 66)
NOIR = (38, 34, 40)
LIN = (252, 250, 244)
OR = (226, 176, 60)
BLEU_EG = (45, 95, 165)
VERT_OSIRIS = (92, 150, 96)
TERRE = (246, 238, 216)
FOYER_P = (250, 205, 140)
FOYER_A = (195, 222, 160)


def enregistrer(self, nom):
    img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
    chemin = DOSSIER / nom
    img.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(chemin, optimize=True)
    return chemin


def etiquette(self, x, y, s, taille=20, fond=BLANC, c=NAVY):
    """Texte centré dans un cadre."""
    lignes = s.split('\n')
    l = max(self.police(taille, True).getlength(li) for li in lignes) / base.S + 24
    h = len(lignes) * taille * 1.3 + 12
    self.rect(x - l / 2, y - h / 2, x + l / 2, y + h / 2, fond=fond, trait=NAVY, e=2, rayon=8)
    self.texte(x, y, s, c, taille, gras=True, ancre='mm', interligne=1.3)


# --- Leçon 607 : la pesée du cœur --------------------------------------------------------------

class Scene(base.Dessin):
    enregistrer = enregistrer
    etiquette = etiquette

    def repere(self, x, sol, h, sens):
        """Fonction qui place un point (u, v) du personnage ; sens = 1 s'il regarde à droite."""
        return lambda u, v: (x + sens * u * h, sol - v * h)

    def membre(self, q, pts, c, h, e=.045):
        self.polyligne([q(*p) for p in pts], c, h * e)
        for p in pts:
            self.point(*q(*p), h * e / 2, c)

    def corps(self, q, h, peau, robe=False):
        """Corps à l'égyptienne : épaules de face, jambes et tête de profil."""
        for u in (-.06, .07):
            haut = .15 if robe else .35
            self.poly([q(u - .032, haut), q(u + .032, haut), q(u + .025, .02), q(u - .022, .02)], peau, NAVY, 1.8)
            self.poly([q(u - .03, .025), q(u + .03, .03), q(u + .09, .0), q(u - .03, .0)], peau, NAVY, 1.8)
        self.poly([q(-.13, .80), q(.13, .80), q(.075, .52), q(-.075, .52)], LIN if robe else peau, NAVY, 2)
        bas = .10 if robe else .28
        self.poly([q(-.08, .53), q(.08, .53), q(.13, bas), q(-.11, bas)], LIN, NAVY, 2)
        if not robe:
            self.poly([q(-.08, .53), q(.08, .53), q(.082, .49), q(-.083, .49)], OR, NAVY, 1.5)
        self.poly([q(-.035, .86), q(.035, .86), q(.035, .79), q(-.035, .79)], peau)
        self.poly([q(-.11, .80), q(.11, .80), q(.06, .74), q(-.06, .74)], BLEU_EG, NAVY, 1.5)

    def perruque(self, q, c):
        self.poly([q(-.085, .79), q(-.08, .92), q(-.04, .985), q(.02, .985), q(.045, .94), q(-.005, .90),
                   q(-.01, .79)], c, NAVY, 1.8)

    def oeil(self, q, u, v, h, c=BLANC):
        self.point(*q(u, v), h * .013, c)
        self.point(*q(u + .003, v), h * .007, NAVY)

    def mort(self, x, sol, h):
        q = self.repere(x, sol, h, 1)
        self.corps(q, h, PEAU, robe=True)
        x0, y0 = q(.015, .905)
        self.cercle(x0, y0, h * .062, fond=PEAU, trait=NAVY, e=2)
        self.poly([q(.072, .92), q(.092, .895), q(.07, .885)], PEAU)
        self.perruque(q, NOIR)
        self.oeil(q, .045, .915, h)
        # Mains levées : geste de respect.
        self.membre(q, [(.11, .77), (.17, .63), (.27, .79)], PEAU, h)
        self.membre(q, [(-.11, .77), (.03, .60), (.18, .73)], PEAU, h)

    def anubis(self, x, sol, h):
        q = self.repere(x, sol, h, 1)
        self.corps(q, h, PEAU)
        self.poly([q(-.05, .80), q(-.06, .92), q(-.05, 1.07), q(-.015, .985), q(.005, 1.06), q(.03, .96),
                   q(.075, .935), q(.165, .90), q(.165, .875), q(.07, .865), q(.045, .80)], NOIR, NAVY, 1.8)
        self.poly([q(-.09, .79), q(-.075, .93), q(-.045, .96), q(-.02, .90), q(-.02, .79)], BLEU_EG, NAVY, 1.8)
        self.oeil(q, .035, .925, h, OR)
        self.membre(q, [(-.11, .77), (-.15, .62), (-.10, .48)], PEAU, h)
        self.membre(q, [(.11, .77), (.19, .68), (.29, .72)], PEAU, h)

    def thot(self, x, sol, h):
        q = self.repere(x, sol, h, -1)
        self.corps(q, h, PEAU)
        self.cercle(*q(.015, .91), h * .052, fond=NOIR, trait=NAVY, e=2)
        self.polyligne([q(.055, .915), q(.12, .895), q(.17, .85), q(.195, .785)], NOIR, h * .026)
        self.point(*q(.195, .785), h * .013, NOIR)
        self.perruque(q, BLEU_EG)
        self.oeil(q, .035, .92, h, OR)
        # Tablette et roseau pour écrire.
        self.membre(q, [(-.11, .77), (.02, .63), (.17, .64)], PEAU, h)
        self.poly([q(.16, .60), q(.21, .74), q(.235, .73), q(.185, .59)], BLANC, NAVY, 2)
        self.membre(q, [(.11, .77), (.20, .70), (.285, .76)], PEAU, h)
        self.ligne(q(.31, .80), q(.215, .68), NOIR, 4)

    def osiris(self, x, sol, h):
        q = self.repere(x, sol, h, -1)
        # Trône.
        self.poly([q(-.30, .0), q(.10, .0), q(.10, .36), q(-.22, .36), q(-.22, .56), q(-.30, .56)], OR, NAVY, 2.5)
        self.poly([q(-.25, .06), q(.05, .06), q(.05, .30), q(-.25, .30)], BLEU_EG, NAVY, 2)
        self.poly([q(-.06, -.0), q(.30, -.0), q(.30, .035), q(.10, .035)], OR, NAVY, 2)
        # Corps enveloppé de blanc, comme une momie.
        self.poly([q(-.17, .80), q(.05, .80), q(.07, .52), q(.20, .48), q(.22, .10), q(.29, .07), q(.29, .035),
                   q(.13, .035), q(.11, .36), q(-.17, .36), q(-.19, .60)], LIN, NAVY, 2.2)
        self.poly([q(-.15, .80), q(.04, .80), q(0, .74), q(-.11, .74)], BLEU_EG, NAVY, 1.5)
        self.poly([q(-.09, .87), q(-.02, .87), q(-.02, .79), q(-.09, .79)], VERT_OSIRIS)
        self.cercle(*q(-.045, .905), h * .058, fond=VERT_OSIRIS, trait=NAVY, e=2)
        self.poly([q(-.03, .862), q(-.002, .855), q(.012, .78), q(-.012, .775)], NOIR)
        # Couronne blanche et ses deux plumes.
        for s in (-1, 1):
            self.poly([q(-.05 + s * .045, .95), q(-.05 + s * .10, 1.02), q(-.05 + s * .10, 1.13), q(-.05 + s * .05, 1.17),
                       q(-.05 + s * .03, 1.05)], VERT, NAVY, 1.8)
        self.poly([q(-.11, .935), q(.015, .935), q(.005, 1.04), q(-.03, 1.14), q(-.05, 1.19), q(-.07, 1.14),
                   q(-.10, 1.04)], LIN, NAVY, 2)
        self.oeil(q, -.018, .915, h)
        # Crosse et fouet croisés.
        self.membre(q, [(-.12, .70), (.05, .62)], VERT_OSIRIS, h, .04)
        self.polyligne([q(.045, .50), q(.10, .84), q(.13, .87), q(.155, .84), q(.145, .81)], NAVY, 5)
        self.ligne(q(.07, .52), q(-.0, .70), OR, 6)
        self.ligne(q(.03, .62), q(.16, .72), OR, 5)
        for k in (0, .02, .04):
            self.ligne(q(.16, .72), q(.18 + k, .60 + k / 2), NAVY, 2.5)

    def coeur(self, x, y, r):
        for s in (-1, 1):
            self.cercle(x + s * r * .48, y - r * .3, r * .54, fond=ROUGE, trait=None)
        self.poly([(x - r * .99, y - r * .12), (x + r * .99, y - r * .12), (x, y + r)], ROUGE)

    def plume(self, x, y, h):
        """Plume d'autruche debout, à la pointe recourbée."""
        def axe(v):
            return x + h * (.30 * max(0, v - .55) ** 1.5 * 2 - .03 * math.sin(math.pi * v))

        def demi(v):
            return h * .17 * math.sin(math.pi * min(1, v * .93 + .07)) ** .55
        vs = [i / 24 for i in range(3, 25)]
        self.poly([(axe(v) - demi(v), y - h * v) for v in vs] + [(axe(v) + demi(v), y - h * v) for v in reversed(vs)],
                  LIN, NAVY, 2)
        for v in [k / 10 for k in range(3, 10)]:
            for s in (-1, 1):
                self.ligne((axe(v - .07), y - h * (v - .07)), (axe(v) + s * demi(v) * .8, y - h * v), base.GRIS, 1.5)
        self.polyligne([(axe(i / 24), y - h * i / 24) for i in range(24)], NAVY, 2.5)


def s_pesee():
    dz = Scene(650)
    dz.texte(555, 30, 'La pesée du cœur (dessin d’après le Livre des morts)', NAVY, 27, gras=True, ancre='mm')
    dz.rect(12, 62, 1098, 560, fond=PAPYRUS, trait=OR, e=6)
    sol = 530
    dz.rect(15, sol, 1095, 557, fond=(222, 196, 140), trait=None)
    dz.ligne((15, sol), (1095, sol), NAVY, 2.5)
    # Balance : pied, fléau et plateaux de même niveau (le cœur est léger).
    px, haut = 535, 190
    dz.rect(px - 6, haut, px + 6, sol, fond=OR, trait=NAVY, e=2)
    dz.poly([(px - 34, sol), (px + 34, sol), (px + 14, sol - 20), (px - 14, sol - 20)], OR, NAVY, 2)
    dz.rect(px - 130, haut + 12, px + 130, haut + 22, fond=OR, trait=NAVY, e=2, rayon=4)
    dz.cercle(px, haut, 13, fond=ROUGE, trait=NAVY, e=2)
    for s in (-1, 1):
        x = px + s * 120
        for d in (-42, 42):
            dz.ligne((x, haut + 22), (x + d, 372), NAVY, 2.5)
        dz.poly([(x - 50, 372), (x + 50, 372), (x + 30, 390), (x - 30, 390)], OR, NAVY, 2)
    dz.coeur(px - 120, 345, 26)
    dz.plume(px + 120, 371, 88)
    # Personnages.
    dz.mort(105, sol, 330)
    dz.anubis(290, sol, 330)
    dz.thot(790, sol, 330)
    dz.osiris(978, sol, 345)
    # Noms.
    for x, s in [(105, 'le mort'), (290, 'Anubis'), (535, 'la balance'), (790, 'Thot'), (985, 'Osiris')]:
        dz.texte(x, 582, s, NAVY, 22, gras=True, ancre='mm')
    for x, s in [(290, 'surveille la pesée'), (790, 'écrit le résultat'), (985, 'juge le mort')]:
        dz.texte(x, 614, s, NAVY, 19, ancre='mm')
    dz.etiquette(415, 425, 'le cœur', 20)
    dz.etiquette(655, 425, 'la plume', 20)
    return dz


# --- Leçon 608 : foyer des religions monothéistes ------------------------------------------------

# Tronçons absents de Natural Earth (lacs de barrage, delta, embouchure), simplifiés.
COMPLEMENTS = [
    [(31.24, 30.05), (31.12, 30.2), (30.8, 30.6), (30.6, 31.1), (30.37, 31.45)],
    [(31.12, 30.2), (31.25, 30.6), (31.4, 31.0), (31.84, 31.5)],
    [(41.0, 34.42), (40.6, 34.8), (40.15, 35.3), (39.4, 35.85), (38.6, 35.95), (38.1, 36.3), (38.0, 36.9), (38.3, 37.4)],
    [(47.43, 31.0), (47.8, 30.55), (48.2, 30.35), (48.55, 29.97)],
]
# Natural Earth ne garde que le bassin sud de la mer Morte : contour simplifié du lac entier.
MER_MORTE = [(35.56, 31.77), (35.59, 31.6), (35.57, 31.45), (35.55, 31.3), (35.52, 31.1), (35.42, 31.1),
             (35.40, 31.25), (35.39, 31.45), (35.45, 31.65), (35.50, 31.76)]
LIEUX = {'Jérusalem': (35.22, 31.78), 'Bethléem': (35.20, 31.70), 'La Mecque': (39.83, 21.42), 'Médine': (39.61, 24.47)}


class CarteReligions(Carte):
    enregistrer = enregistrer
    etiquette = etiquette

    def terres(self, fermeture=2):
        """Terres d'un seul tenant : ni frontière actuelle, ni fente entre deux pays.

        Les fentes sont repérées sur un masque réduit au tiers (bien plus rapide),
        élargi puis rétréci ; la côte garde son tracé précis. Les contours sont
        tracés avant les terres, qui ne laissent dépasser que le liseré côtier.
        """
        m = self.m_poly(FOND['terres'])
        petit = m.resize((m.width // 3, m.height // 3), Image.BOX).point(lambda v: 255 if v > 127 else 0)
        for _ in range(fermeture):
            petit = petit.filter(ImageFilter.MaxFilter(3))
        for _ in range(fermeture):
            petit = petit.filter(ImageFilter.MinFilter(3))
        self.terre = ImageChops.lighter(m, petit.resize(m.size, Image.NEAREST))
        for a in FOND['terres']:
            self.polyligne([self.xy(p) for p in a + a[:1]], NAVY, 4)
        self.coller(self.terre, TERRE)

    def zone(self, lon, lat, rx, ry, c):
        """Foyer : ellipse coloriée sur la terre seulement."""
        m, d = self.masque()
        x, y = self.xy((lon, lat))
        d.ellipse([(x - rx) * 3, (y - ry) * 3, (x + rx) * 3, (y + ry) * 3], fill=255)
        self.coller(ImageChops.multiply(m, self.terre), c)

    def eaux(self, e=3):
        for lignes in FOND['fleuves'].values():
            for li in lignes:
                self.polyligne([self.xy(p) for p in li], EAU, e)
        for li in COMPLEMENTS:
            self.polyligne([self.xy(p) for p in li], EAU, e)
        for a in [MER_MORTE]:
            self.poly([self.xy(p) for p in a], MER, EAU, 1.5)

    def lieu(self, nom, cote='d', taille=21):
        x, y = self.xy(LIEUX[nom])
        self.cercle(x, y, 8, fond=ROUGE, trait=BLANC, e=2)
        dx, dy, a = {'d': (14, 0, 'lm'), 'g': (-14, 0, 'rm'), 'b': (0, 24, 'mm')}[cote]
        self.halo(x + dx, y + dy, nom, NAVY, taille, True, a)


def s_carte():
    z = CarteReligions((24.0, 20.0, 50.0, 37.4), bas=96)
    z.rect(0, z.TITRE, base.LARGEUR, z.TITRE + z.hc, fond=MER, trait=None)
    z.terres()
    z.zone(35.25, 32.0, 44, 62, FOYER_P)
    z.zone(40.2, 23.0, 105, 125, FOYER_A)
    z.eaux()
    z.halo(*z.xy((28.3, 34.0)), 'mer Méditerranée', EAU, 23, True)
    z.halo(*z.xy((36.0, 25.2)), 'mer\nRouge', EAU, 21, True)
    z.halo(*z.xy((29.2, 28.3)), 'ÉGYPTE', GRIS_FONCE, 25, True)
    z.halo(*z.xy((42.0, 35.75)), 'MÉSOPOTAMIE', GRIS_FONCE, 20, True)
    z.halo(*z.xy((45.6, 26.3)), 'ARABIE', GRIS_FONCE, 25, True)
    z.halo(*z.xy((31.6, 26.1)), 'Nil', EAU, 19, True)
    z.halo(*z.xy((38.6, 35.1)), 'Euphrate', EAU, 19, True)
    z.halo(*z.xy((44.0, 36.3)), 'Tigre', EAU, 19, True)
    x, y = z.xy(LIEUX['Jérusalem'])
    z.cercle(x, y, 8, fond=ROUGE, trait=BLANC, e=2)
    z.halo(x + 14, y, 'Jérusalem', NAVY, 21, True, 'lm')
    z.lieu('Médine')
    z.lieu('La Mecque')
    # Étiquettes des foyers.
    z.ligne(z.xy((35.9, 31.3)), (620, 420), NAVY, 2)
    z.etiquette(735, 420, 'Palestine antique : judaïsme,\npuis christianisme (Ier siècle)', 19, FOYER_P)
    xm, ym = z.xy((42.2, 22.9))
    z.ligne((xm, ym), (880, ym), NAVY, 2)
    z.etiquette(950, ym, 'Arabie : islam\n(VIIe siècle)', 19, FOYER_A)
    # Carte agrandie de la Palestine, posée sur le désert à l'ouest du Nil.
    ex, ey, el, eh = 22, z.TITRE + z.hc - 352, 262, 330
    g = CarteReligions((34.2, 31.05, 36.0, 32.98), bas=0)
    g.rect(0, 0, base.LARGEUR, g.hauteur, fond=MER, trait=None)
    g.terres(8)
    g.zone(35.2, 31.9, 900, 1200, FOYER_P)
    g.eaux(7)
    k = el / base.LARGEUR
    vue = g.img.crop((0, g.TITRE * 3, base.LARGEUR * 3, (g.TITRE + g.hc) * 3)).resize((el * 3, round(g.hc * k) * 3), Image.LANCZOS)
    eh = round(g.hc * k)
    ey = z.TITRE + z.hc - eh - 20
    z.img.paste(vue, (ex * 3, ey * 3))

    def q(lon, lat):
        u, v = g.xy((lon, lat))
        return ex + u * k, ey + (v - g.TITRE) * k
    for nom, dy in [('Jérusalem', -8), ('Bethléem', 10)]:
        a, b = q(*LIEUX[nom])
        z.cercle(a, b, 7, fond=ROUGE, trait=BLANC, e=2)
        z.halo(a - 12, b + dy, nom, NAVY, 19, True, 'rm')
    z.halo(*q(35.34, 31.38), 'mer Morte', EAU, 17, True, 'rm')
    z.halo(*q(35.62, 32.25), 'Jourdain', EAU, 17, True)
    z.rect(ex, ey, ex + el, ey + eh, trait=NAVY, e=3)
    z.etiquette(ex + el / 2, ey - 4, 'La Palestine agrandie', 17)
    x1, y1 = z.xy((34.2, 32.98))
    x2, y2 = z.xy((36.0, 31.05))
    z.rect(x1, y1, x2, y2, trait=NAVY, e=2)
    z.ligne((x1, y2), (ex + el, ey), NAVY, 1.8, tirets=7)
    z.nord(1070, 92)
    # Titre, cadre et légende.
    yb = z.TITRE + z.hc
    z.titre('Le foyer des religions monothéistes')
    z.rect(0, yb, base.LARGEUR, z.hauteur, fond=BLANC, trait=None)
    z.rect(1, z.TITRE, base.LARGEUR - 2, yb, trait=NAVY, e=2)
    z.cercle(40, yb + 30, 8, fond=ROUGE, trait=None)
    z.texte(64, yb + 30, 'ville citée dans la leçon', NAVY, 19, ancre='lm')
    z.ligne((24, yb + 68), (56, yb + 68), EAU, 3.5)
    z.texte(64, yb + 68, 'fleuve', NAVY, 19, ancre='lm')
    z.rect(440, yb + 19, 474, yb + 41, fond=FOYER_P, trait=NAVY, e=1.5)
    z.rect(482, yb + 19, 516, yb + 41, fond=FOYER_A, trait=NAVY, e=1.5)
    z.texte(528, yb + 30, 'foyers (limites approximatives)', NAVY, 19, ancre='lm')
    lg = z.km(500)
    z.ligne((440, yb + 68), (440 + lg, yb + 68), NAVY, 4)
    for t in (0, lg):
        z.ligne((440 + t, yb + 60), (440 + t, yb + 76), NAVY, 3)
    z.texte(440 + lg + 14, yb + 68, '500 km', NAVY, 19, gras=True, ancre='lm')
    return z


SCHEMAS = [
    (607, 'lecon607_schema1_pesee_du_coeur.png', s_pesee,
     '*[Schéma : la pesée du cœur dans l’Égypte ancienne, avec le mort, Anubis à tête de chacal près de la balance, '
     'le cœur sur un plateau et la plume sur l’autre, Thot à tête d’ibis qui écrit et Osiris sur son trône]*',
     'La pesée du cœur, de gauche à droite : le mort, mains levées ; Anubis, à tête de chacal, près de la balance qui '
     'porte le cœur et la plume ; Thot, à tête d’ibis, qui écrit ; Osiris, assis sur son trône'),
    (608, 'lecon608_schema1_foyer_religions.png', s_carte,
     '*[Schéma : carte du foyer des religions monothéistes, avec la mer Méditerranée, la mer Rouge, l’Égypte, la '
     'Mésopotamie, la Palestine antique et l’Arabie, et les villes de Jérusalem, Bethléem, La Mecque et Médine]*',
     'Carte du foyer des religions monothéistes : la Palestine antique, avec Jérusalem et Bethléem, entre la mer '
     'Méditerranée et la Mésopotamie ; l’Arabie, avec Médine et La Mecque, à l’est de la mer Rouge ; l’Égypte est à '
     'l’ouest'),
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


if __name__ == '__main__':
    main()
