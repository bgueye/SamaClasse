"""Dessine les 5 schémas de géographie de 6ème (580, 587, 590, 594, 597) et écrit
le manifeste des 11 images de la matière.

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_geo_6e.py

Les 6 cartes de situation sont dessinées par dessiner_cartes_geo_6e.py. Le
manifeste réunit les deux listes : un seul dépôt, donc un seul code reçu par
e-mail, suffit pour les 11 images.

Choix :
  - agglomération de Dakar : la côte de Natural Earth est trop grossière à cette
    échelle ; elle est redessinée à la main à partir de points connus (caps,
    baies, villes). Les limites entre les quatre zones sont indicatives ;
  - les coupes (walo et diéri, Basse Casamance) ne sont pas à l'échelle : les
    pentes sont exagérées pour être visibles, et le schéma le dit ;
  - chaque zone colorée porte son nom : la couleur ne suffit jamais seule.
"""

import json
import math

import dessiner_cartes_geo_6e as cartes
from dessiner_cartes_geo_6e import DOSSIER, EAU, MER, SENEGAL, Carte
import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import BLANC, GRIS_FONCE, NAVY, ORANGE, ROUGE
from PIL import Image, ImageChops

# Teintes des dessins.
VERT_FONCE = (52, 120, 60)
VERT_HERBE = (150, 190, 95)
VERT_RIZ = (190, 218, 120)
TERRE = (205, 165, 115)
SABLE = (236, 214, 165)
ARGILE = (165, 125, 95)
BOIS = (120, 82, 50)
PAILLE = (226, 190, 105)
EAU_DOUCE = (150, 200, 240)
EAU_SALEE = (80, 130, 175)
CRUE = (190, 220, 245)
PIERRE = (176, 172, 164)


class Dessin(base.Dessin):
    """Même toile que les autres schémas, enregistrée avec les cartes de géographie."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        chemin = DOSSIER / nom
        img.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(chemin, optimize=True)
        return chemin

    def titre(self, s):
        self.texte(555, 30, s, NAVY, 27, gras=True, ancre='mm')

    def note(self, s):
        self.texte(555, self.hauteur - 20, s, GRIS_FONCE, 17, ancre='mm')

    def etiquette(self, x, y, s, taille=20, fond=BLANC, c=NAVY):
        """Texte centré dans un cadre, lisible sur n'importe quel fond."""
        lignes = s.split('\n')
        l = max(self.police(taille, True).getlength(li) for li in lignes) / base.S + 24
        h = len(lignes) * taille * 1.3 + 12
        self.rect(x - l / 2, y - h / 2, x + l / 2, y + h / 2, fond=fond, trait=NAVY, e=2, rayon=8)
        for i, li in enumerate(lignes):
            self.texte(x, y + (i - (len(lignes) - 1) / 2) * taille * 1.3, li, c, taille, gras=True, ancre='mm')

    # --- Petits dessins : (x, sol) est le point posé par terre ---------------------

    def arbre(self, x, sol, h, c=VERT_FONCE):
        self.rect(x - h * .045, sol - h * .5, x + h * .045, sol, fond=BOIS, trait=None)
        for dx, dy, r in [(-.17, .58, .19), (.17, .58, .19), (0, .74, .23)]:
            self.cercle(x + dx * h, sol - dy * h, r * h, fond=c, trait=None)

    def epineux(self, x, sol, h):
        """Acacia : tronc fin et couronne plate."""
        for dx in (-.28, 0, .28):
            self.ligne((x, sol - h * .35), (x + dx * h, sol - h * .78), BOIS, 3)
        self.ligne((x, sol), (x, sol - h * .5), BOIS, 4.5)
        self.d.ellipse([(x - h * .5) * 3, (sol - h) * 3, (x + h * .5) * 3, (sol - h * .68) * 3], fill=(120, 150, 80))

    def palmier(self, x, sol, h):
        self.ligne((x, sol), (x, sol - h * .8), BOIS, 6)
        for a in range(0, 360, 45):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            self.polyligne([(x, sol - h * .8), (x + u * h * .17, sol - h * .86 + v * h * .1),
                            (x + u * h * .3, sol - h * .76 + v * h * .14)], VERT_FONCE, 5)

    def paletuvier(self, x, sol, h):
        """Racines en arceaux qui sortent de l'eau, feuillage au-dessus."""
        for dx in (-.34, -.2, .2, .34):
            self.polyligne([(x, sol - h * .5), (x + dx * h * .6, sol - h * .4), (x + dx * h, sol + 2)], BOIS, 3.5)
        self.ligne((x, sol), (x, sol - h * .55), BOIS, 4.5)
        for dx, dy, r in [(-.22, .62, .2), (.22, .62, .2), (0, .76, .22)]:
            self.cercle(x + dx * h, sol - dy * h, r * h, fond=(70, 140, 80), trait=None)

    def case(self, x, sol, l):
        self.rect(x - l / 2, sol - l * .5, x + l / 2, sol, fond=(214, 160, 110), trait=NAVY, e=2)
        self.rect(x - l * .11, sol - l * .36, x + l * .11, sol, fond=(90, 60, 40), trait=None)
        self.poly([(x - l * .68, sol - l * .46), (x, sol - l * 1.05), (x + l * .68, sol - l * .46)], PAILLE, NAVY, 2)

    def zebu(self, x, sol, l, gauche=False, c=(214, 190, 160)):
        """Zébu de profil, avec sa bosse ; regarde à droite, sauf si `gauche`."""
        s = -1 if gauche else 1

        def q(u, v):
            return (x + s * u * l, sol - v * l)
        for u in (-.36, -.26, .22, .32):
            self.ligne(q(u, .32), q(u, 0), c, l * .07)
            self.ligne(q(u, .05), q(u, 0), NAVY, l * .07)
        self.poly([q(-.42, .58), q(-.2, .62), q(.08, .62), q(.17, .78), q(.29, .75), q(.36, .62), q(.52, .70),
                   q(.60, .66), q(.68, .50), q(.61, .45), q(.47, .52), q(.38, .34), q(.2, .28), q(-.3, .28),
                   q(-.43, .36)], c, NAVY, 2)
        self.polyligne([q(.53, .69), q(.50, .82), q(.56, .92)], NAVY, 3)
        self.polyligne([q(.58, .67), q(.61, .80), q(.68, .88)], NAVY, 3)
        self.polyligne([q(-.42, .57), q(-.49, .42), q(-.47, .25)], NAVY, 2.5)
        self.point(*q(.585, .61), l * .02, NAVY)

    def nuage(self, x, y, l, pluie=True):
        for dx, dy, r in [(-.28, 0, .2), (0, -.08, .27), (.28, 0, .2)]:
            self.cercle(x + dx * l, y + dy * l, r * l, fond=(170, 178, 198), trait=None)
        if pluie:
            for k in range(6):
                xx = x - l * .38 + k * l * .15
                self.ligne((xx, y + l * .26), (xx - l * .06, y + l * .5), EAU, 3)

    def soleil(self, x, y, r):
        for a in range(0, 360, 30):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            self.ligne((x + u * r * 1.2, y + v * r * 1.2), (x + u * r * 1.6, y + v * r * 1.6), ORANGE, 3.5)
        self.cercle(x, y, r, fond=base.SOLEIL, trait=ORANGE, e=2.5)

    def herbe(self, x1, x2, sol, pas=16, c=VERT_FONCE, h=9):
        x = x1
        while x < x2:
            for dx in (-4, 0, 4):
                self.ligne((x, sol), (x + dx, sol - h), c, 2)
            x += pas


# --- Leçon 580 : l'agglomération de Dakar -----------------------------------------------------

ZONES = {'plateau': (244, 150, 130), 'autour': (250, 205, 140), 'banlieue': (205, 222, 150),
         'peripherie': (208, 200, 232)}


class PlanDakar(Carte):
    """Carte avec les étiquettes encadrées et ses propres teintes."""

    etiquette = Dessin.etiquette

    def reduire(self, img):
        return img.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def s_agglomeration():
    z = PlanDakar((-17.56, 14.612, -17.08, 14.865), bas=112)
    # Côte : du nord-est vers l'ouest, puis le sud et l'est.
    cote = [(-17.02, 14.95), (-17.15, 14.885), (-17.23, 14.846), (-17.33, 14.803), (-17.39, 14.786), (-17.43, 14.773),
            (-17.47, 14.764), (-17.500, 14.757), (-17.518, 14.755), (-17.533, 14.746), (-17.524, 14.736),
            (-17.508, 14.722), (-17.492, 14.706), (-17.476, 14.692), (-17.462, 14.676), (-17.450, 14.664),
            (-17.437, 14.652), (-17.427, 14.660), (-17.424, 14.672), (-17.420, 14.684), (-17.432, 14.694),
            (-17.432, 14.708), (-17.424, 14.722), (-17.408, 14.734), (-17.375, 14.742), (-17.325, 14.732),
            (-17.273, 14.711), (-17.23, 14.693), (-17.20, 14.677), (-17.17, 14.645), (-17.15, 14.60), (-17.02, 14.55)]
    z.rect(0, z.TITRE, base.LARGEUR, z.TITRE + z.hc, fond=MER, trait=None)
    terre = z.m_poly([cote])

    def zone(anneau, c):
        z.coller(ImageChops.multiply(terre, z.m_poly([anneau])), c)
    zone([(-17.6, 14.5), (-17.0, 14.5), (-17.0, 15), (-17.6, 15)], ZONES['peripherie'])
    zone([(-17.6, 14.5), (-17.30, 14.5), (-17.30, 14.74), (-17.285, 14.79), (-17.29, 15), (-17.6, 15)],
         ZONES['banlieue'])
    zone([(-17.6, 14.5), (-17.41, 14.5), (-17.415, 14.75), (-17.425, 15), (-17.6, 15)], ZONES['autour'])
    zone([(-17.6, 14.5), (-17.40, 14.5), (-17.40, 14.681), (-17.44, 14.681), (-17.6, 14.672)], ZONES['plateau'])
    z.polyligne([z.xy(q) for q in cote], NAVY, 2.6)

    def lieu(nom, lon, lat, cote_='d'):
        x, y = z.xy((lon, lat))
        z.cercle(x, y, 5.5, fond=NAVY, trait=BLANC, e=1.2)
        dx, dy, a = {'d': (10, 0, 'lm'), 'g': (-10, 0, 'rm'), 'h': (0, -18, 'mm'), 'b': (0, 18, 'mm')}[cote_]
        z.halo(x + dx, y + dy, nom, NAVY, 18, False, a)
    for a in [('Ngor', -17.513, 14.750, 'h'), ('Yoff', -17.468, 14.757, 'h'), ('Ouakam', -17.488, 14.724, 'g'),
              ('Grand Yoff', -17.450, 14.737, 'h'), ('Fann', -17.467, 14.690, 'g'), ('Médina', -17.450, 14.686, 'h'),
              ('Guédiawaye', -17.395, 14.779, 'h'), ('Pikine', -17.393, 14.757, 'h'), ('Thiaroye', -17.365, 14.750, 'b'),
              ('Keur Massar', -17.312, 14.783, 'h'), ('Mbao', -17.325, 14.741, 'd'), ('Rufisque', -17.273, 14.718, 'h'),
              ('Bargny', -17.228, 14.700, 'h'), ('Diamniadio', -17.182, 14.728, 'd'),
              ('Sébikotane', -17.135, 14.749, 'h')]:
        lieu(*a)
    # Noms des zones, reliés quand la place manque sur la terre.
    x, y = z.xy((-17.437, 14.668))
    z.ligne((x, y), (190, y + 16), NAVY, 2)
    z.etiquette(120, y + 16, '1. Centre-ville :\nle Plateau', 19, ZONES['plateau'])
    x, y = z.xy((-17.505, 14.738))
    z.ligne((x, y), (125, 190), NAVY, 2)
    z.etiquette(135, 165, '2. Quartiers autour\ndu centre', 19, ZONES['autour'])
    x, y = z.xy((-17.365, 14.785))
    z.ligne((x, y), (470, 190), NAVY, 2)
    z.etiquette(470, 165, '3. Banlieue', 19, ZONES['banlieue'])
    z.etiquette(*z.xy((-17.165, 14.805)), '4. Périphérie', 19, ZONES['peripherie'])
    # Déplacements quotidiens, dans la baie.
    a, b = z.xy((-17.215, 14.655)), z.xy((-17.405, 14.655))
    z.fleche((a[0], a[1] - 14), (b[0], b[1] - 14), ROUGE, 5, 22)
    z.fleche((b[0], b[1] + 32), (a[0], a[1] + 32), GRIS_FONCE, 5, 22)
    m = (a[0] + b[0]) / 2
    z.halo(m, a[1] - 34, 'le matin : vers le travail', ROUGE, 19, True)
    z.halo(m, a[1] + 54, 'le soir : retour à la maison', GRIS_FONCE, 19, True)
    z.halo(690, 100, 'OCÉAN\nATLANTIQUE', EAU, 20, True)
    z.nord(1065, 92)
    # Habillage : titre, cadre, légende.
    z.titre('L’agglomération de Dakar (plan simplifié)')
    yb = z.TITRE + z.hc
    z.rect(0, yb, base.LARGEUR, z.hauteur, fond=BLANC, trait=None)
    z.rect(1, z.TITRE, base.LARGEUR - 2, yb, trait=NAVY, e=2)
    z.fleche((24, yb + 34), (78, yb + 34), ROUGE, 5, 20)
    z.fleche((78, yb + 78), (24, yb + 78), GRIS_FONCE, 5, 20)
    z.texte(92, yb + 34, 'déplacements quotidiens entre la banlieue', NAVY, 19, ancre='lm')
    z.texte(92, yb + 78, 'ou la périphérie et le centre-ville', NAVY, 19, ancre='lm')
    z.point(545, yb + 34, 5.5, NAVY)
    z.texte(562, yb + 34, 'quartier ou ville', NAVY, 19, ancre='lm')
    z.texte(536, yb + 78, 'Limites entre les zones : indicatives', GRIS_FONCE, 18, ancre='lm')
    lg = z.km(5)
    z.ligne((880, yb + 56), (880 + lg, yb + 56), NAVY, 4)
    for t in (0, lg):
        z.ligne((880 + t, yb + 48), (880 + t, yb + 64), NAVY, 3)
    z.texte(880 + lg + 12, yb + 56, '5 km', NAVY, 19, gras=True, ancre='lm')
    return z


# --- Leçon 587 : la transhumance ----------------------------------------------------------------

def s_transhumance():
    dz = Dessin(830)
    dz.titre('La transhumance au Ferlo : une année avec les troupeaux')
    L, H = 470, 320
    cases = [(30, 70), (610, 70), (610, 460), (30, 460)]
    ciel = [(222, 232, 240), (253, 243, 214), (253, 232, 205), (222, 232, 240)]
    sols = [VERT_HERBE, (214, 200, 130), SABLE, (190, 200, 125)]
    titres = ['1. Saison des pluies', '2. Début de la saison sèche', '3. Fin de la saison sèche', '4. Premières pluies']
    textes = ['Près du village : herbe et mares pleines', 'Les mares sèchent : on va au forage',
              'L’herbe manque : une partie des troupeaux part', 'Les troupeaux reviennent au Ferlo']
    for (x, y), c, s, t, u in zip(cases, ciel, sols, titres, textes):
        dz.rect(x, y, x + L, y + H, fond=BLANC, trait=None, rayon=14)
        dz.rect(x, y + 44, x + L, y + H - 44, fond=c, trait=None)
        dz.rect(x, y + 200, x + L, y + H - 44, fond=s, trait=None)
        dz.texte(x + L / 2, y + 23, t, NAVY, 22, gras=True, ancre='mm')
        dz.texte(x + L / 2, y + H - 22, u, NAVY, 19, ancre='mm')
        dz.rect(x, y, x + L, y + H, trait=NAVY, e=3, rayon=14)
    # 1. Village, mare, troupeau.
    x, y = cases[0]
    dz.nuage(x + 390, y + 82, 90)
    dz.case(x + 60, y + 208, 66)
    dz.case(x + 140, y + 214, 58)
    dz.zebu(x + 250, y + 222, 92)
    dz.d.ellipse([(x + 320) * 3, (y + 224) * 3, (x + 455) * 3, (y + 262) * 3], fill=EAU_DOUCE, outline=EAU, width=6)
    dz.texte(x + 387, y + 243, 'mare', NAVY, 18, gras=True, ancre='mm')
    dz.herbe(x + 20, x + 310, y + 262)
    # 2. Forage : château d'eau et abreuvoir.
    x, y = cases[1]
    dz.soleil(x + 420, y + 88, 22)
    for u in (64, 116):
        dz.ligne((x + u, y + 212), (x + 75 + (u - 64) * .6, y + 118), PIERRE, 7)
    dz.rect(x + 56, y + 74, x + 124, y + 122, fond=PIERRE, trait=NAVY, e=2.5, rayon=8)
    dz.polyligne([(x + 90, y + 122), (x + 90, y + 232), (x + 140, y + 232)], EAU, 5)
    dz.rect(x + 138, y + 226, x + 250, y + 246, fond=EAU_DOUCE, trait=NAVY, e=2.5)
    dz.texte(x + 136, y + 98, 'forage', NAVY, 18, gras=True, ancre='lm')
    dz.zebu(x + 300, y + 236, 88, gauche=True)
    dz.zebu(x + 405, y + 222, 88, gauche=True, c=(190, 150, 120))
    # 3. Départ vers trois destinations.
    x, y = cases[2]
    dz.soleil(x + 52, y + 88, 20)
    dz.zebu(x + 66, y + 232, 84)
    dz.zebu(x + 150, y + 218, 84, c=(190, 150, 120))
    for yy, nom in [(84, 'vallée du fleuve'), (145, 'bassin arachidier'), (206, 'Tambacounda')]:
        dz.fleche((x + 212, y + 165), (x + 278, y + yy), ROUGE, 4, 16)
        dz.etiquette(x + 372, y + yy, nom, 18)
    # 4. Retour.
    x, y = cases[3]
    dz.nuage(x + 80, y + 84, 90)
    dz.case(x + 60, y + 224, 62)
    dz.zebu(x + 290, y + 232, 92, gauche=True)
    dz.zebu(x + 400, y + 218, 92, gauche=True, c=(190, 150, 120))
    dz.fleche((x + 225, y + 190), (x + 125, y + 190), ROUGE, 4, 18)
    dz.herbe(x + 110, x + 460, y + 266, pas=34)
    # Cycle : 1 → 2 → 3 → 4 → 1.
    for a, b in [((508, 230), (602, 230)), ((845, 396), (845, 452)), ((602, 620), (508, 620)), ((265, 452), (265, 396))]:
        dz.fleche(a, b, NAVY, 9, 30)
    dz.note('Les flèches bleu foncé montrent la suite des saisons ; les flèches rouges, le chemin des troupeaux.')
    return dz


# --- Leçon 590 : walo et diéri --------------------------------------------------------------------

def s_walo_dieri():
    dz = Dessin(600)
    dz.titre('Coupe de la vallée du Sénégal pendant la crue')
    bas = 490
    dz.rect(0, 60, 1110, bas, fond=(238, 245, 252), trait=None)
    sol = [(0, 318), (45, 330), (75, 420), (150, 440), (215, 418), (245, 356), (300, 352), (420, 362), (520, 352),
           (585, 330), (650, 262), (760, 250), (830, 236), (900, 214), (1110, 196)]
    eau = 336
    # Eau de crue (claire) puis lit ordinaire (plus foncé).
    dz.poly([(48, eau), (575, eau), (575, 440), (48, 440)], CRUE)
    dz.poly([(62, 382), (232, 382), (215, 440), (75, 440)], EAU_DOUCE)
    dz.poly(sol + [(1110, bas), (0, bas)], TERRE)
    # Couche de surface : argile dans le walo, sable dans le diéri.
    walo = [p for p in sol if 245 <= p[0] <= 585]
    dz.poly(walo + [(p[0], p[1] + 24) for p in reversed(walo)], ARGILE)
    dieri = [p for p in sol if p[0] >= 760]
    dz.poly(dieri + [(p[0], p[1] + 30) for p in reversed(dieri)], SABLE)
    dz.polyligne(sol, NAVY, 3)
    dz.ligne((48, eau), (576, eau), EAU, 3, tirets=9)
    dz.ligne((66, 382), (234, 382), EAU, 2.5)
    # Végétation, village.
    dz.arbre(262, 354, 88)
    dz.arbre(22, 324, 80)
    for x, y in [(330, 354), (380, 358), (430, 361), (480, 356), (530, 350)]:
        dz.herbe(x - 14, x + 16, y, pas=12, h=26)
    for x, y, l in [(668, 260, 44), (722, 254, 48)]:
        dz.case(x, y, l)
    for x, y, h in [(860, 228, 72), (950, 208, 80), (1050, 201, 74)]:
        dz.epineux(x, y, h)
    # Noms.
    dz.texte(146, 410, 'lit du fleuve', NAVY, 19, gras=True, ancre='mm')
    dz.texte(415, 302, 'niveau de la crue', EAU, 19, gras=True, ancre='mm')
    dz.etiquette(415, 428, 'walo', 24, (222, 205, 190))
    dz.etiquette(695, 330, 'village', 21)
    dz.etiquette(950, 330, 'diéri', 24, SABLE)
    # Zones sous la coupe.
    for a, b, s in [(6, 240, 'le fleuve'), (246, 584, 'terres basses, inondées\nsol argileux, fertile'),
                    (590, 756, 'terre plus haute,\nà l’abri de l’eau'),
                    (762, 1104, 'terres hautes, jamais atteintes par\nla crue ordinaire ; sol sableux')]:
        dz.ligne((a, bas + 10), (b, bas + 10), NAVY, 3)
        for t in (a, b):
            dz.ligne((t, bas + 3), (t, bas + 17), NAVY, 3)
        dz.texte((a + b) / 2, bas + 46, s, NAVY, 18, ancre='mm')
    dz.note('Dessin simplifié : les pentes sont exagérées pour être visibles.')
    return dz


# --- Leçon 594 : le barrage de Diama ----------------------------------------------------------------

def s_diama():
    dz = Dessin(640)
    dz.titre('Le barrage de Diama, vu d’en haut')
    h, b = 64, 590
    dz.rect(0, h, 1110, b, fond=SENEGAL, trait=None)
    # Océan, puis fleuve ; le barrage sépare l'eau salée de l'eau douce.
    dz.poly([(0, h), (150, h), (165, 150), (150, 225), (560, 215), (560, 365), (160, 370), (175, 450), (150, 530),
             (160, b), (0, b)], EAU_SALEE)
    dz.poly([(560, 215), (800, 222), (1110, 205), (1110, 350), (800, 368), (560, 365)], EAU_DOUCE)
    # Canal et champs irrigués, sur la rive sud.
    dz.poly([(780, 355), (815, 355), (815, 470), (780, 470)], EAU_DOUCE)
    dz.poly([(640, 462), (1010, 462), (1010, 482), (640, 482)], EAU_DOUCE)
    for k in range(5):
        x = 640 + k * 76
        dz.rect(x, 488, x + 66, 566, fond=VERT_RIZ, trait=VERT_FONCE, e=2)
        for j in range(3):
            dz.herbe(x + 12, x + 62, 514 + j * 22, pas=15, h=11)
    # Barrage : mur avec ses ouvertures.
    dz.rect(545, 196, 577, 386, fond=PIERRE, trait=NAVY, e=3)
    for y in range(222, 372, 28):
        dz.rect(551, y, 571, y + 14, fond=GRIS_FONCE, trait=None)
    dz.legende((561, 196), (561, 140), '', ancre='mm')
    dz.etiquette(561, 118, 'barrage de Diama', 22)
    # Eau : noms et sens.
    dz.texte(75, 270, 'OCÉAN\nATLANTIQUE', BLANC, 20, gras=True, ancre='mm')
    dz.etiquette(330, 262, 'eau salée', 22)
    dz.fleche((200, 325), (532, 325), ROUGE, 5, 22)
    dz.etiquette(355, 395, 'l’eau de mer est arrêtée', 18, c=ROUGE)
    dz.ligne((355, 377), (355, 330), ROUGE, 2)
    dz.etiquette(840, 262, 'eau douce', 22)
    dz.fleche((1080, 325), (850, 325), EAU, 5, 22)
    dz.texte(965, 303, 'sens du fleuve', NAVY, 18, gras=True, ancre='mm')
    dz.fleche((797, 372), (797, 452), EAU, 4, 18)
    dz.texte(830, 420, 'canal', NAVY, 20, gras=True, ancre='lm')
    dz.etiquette(500, 527, 'champs irrigués', 20, VERT_RIZ)
    dz.ligne((592, 527), (638, 527), NAVY, 2)
    dz.texte(330, 100, 'Mauritanie', GRIS_FONCE, 20, gras=True, ancre='mm')
    dz.texte(330, 460, 'Sénégal', GRIS_FONCE, 20, gras=True, ancre='mm')
    dz.texte(330, 178, 'AVAL, côté de l’embouchure', NAVY, 20, gras=True, ancre='mm')
    dz.texte(850, 178, 'AMONT, côté de la source', NAVY, 20, gras=True, ancre='mm')
    dz.rect(1, h, 1108, b, trait=NAVY, e=2)
    dz.note('Dessin simplifié, sans échelle.')
    return dz


# --- Leçon 597 : paysage de Basse Casamance -----------------------------------------------------------

def s_basse_casamance():
    dz = Dessin(600)
    dz.titre('Coupe d’un paysage de Basse Casamance')
    bas = 490
    dz.rect(0, 60, 1110, bas, fond=(238, 245, 252), trait=None)
    sol = [(0, 440), (150, 436), (200, 400), (250, 378), (360, 366), (380, 340), (395, 340), (405, 356), (640, 350),
           (660, 334), (720, 290), (800, 268), (900, 258), (960, 236), (1110, 222)]
    dz.poly([(0, 356), (372, 356), (372, 440), (0, 440)], (120, 170, 205))
    dz.poly(sol + [(1110, bas), (0, bas)], TERRE)
    # Bas-fond : terre lourde, eau de pluie retenue entre les diguettes.
    dz.poly([(405, 356), (640, 350), (640, 376), (405, 382)], ARGILE)
    for k in range(3):
        x = 408 + k * 78
        dz.rect(x, 342, x + 70, 354, fond=EAU_DOUCE, trait=None)
        dz.herbe(x + 8, x + 70, 350, pas=13, c=(110, 165, 50), h=24)
        dz.poly([(x + 68, 356), (x + 72, 334), (x + 80, 334), (x + 84, 356)], ARGILE, NAVY, 2)
    dz.polyligne(sol, NAVY, 3)
    dz.ligne((0, 356), (372, 356), EAU, 2.5)
    # Pirogue sur le bolong.
    dz.poly([(30, 336), (52, 350), (120, 350), (142, 336), (118, 341), (54, 341)], BOIS, NAVY, 2)
    for x, y, h in [(226, 376, 120), (288, 372, 132), (346, 366, 112)]:
        dz.paletuvier(x, y, h)
    dz.palmier(690, 316, 130)
    for x, y, l in [(765, 280, 52), (832, 268, 58), (892, 262, 48)]:
        dz.case(x, y, l)
    for x, y, h in [(955, 240, 130), (1010, 234, 165), (1070, 228, 140)]:
        dz.arbre(x, y, h)
    dz.texte(80, 398, 'bolong\n(eau salée)', NAVY, 19, gras=True, ancre='mm')
    dz.etiquette(290, 200, 'mangrove\n(palétuviers)', 20)
    dz.etiquette(522, 270, 'rizières', 21, VERT_RIZ)
    dz.etiquette(525, 420, 'bas-fond', 20)
    dz.etiquette(822, 180, 'village', 21)
    dz.etiquette(1022, 320, 'plateau', 20)
    dz.ligne((880, 105), (935, 145), NAVY, 2)
    dz.etiquette(845, 105, 'forêt', 21)
    for a, b, s in [(6, 366, 'l’eau monte et descend\navec la marée'),
                    (374, 652, 'terres basses : l’eau de pluie\nreste entre les diguettes'),
                    (660, 1104, 'terres plus hautes : maisons, palmiers à huile\net grands arbres')]:
        dz.ligne((a, bas + 10), (b, bas + 10), NAVY, 3)
        for t in (a, b):
            dz.ligne((t, bas + 3), (t, bas + 17), NAVY, 3)
        dz.texte((a + b) / 2, bas + 46, s, NAVY, 18, ancre='mm')
    dz.note('Dessin simplifié : les pentes sont exagérées pour être visibles.')
    return dz


SCHEMAS = [
    (580, 'lecon580_schema1_agglomeration_dakar.png', s_agglomeration,
     '*[Schéma : plan simplifié de l’agglomération de Dakar, du centre-ville du Plateau aux quartiers voisins, à la '
     'banlieue et à la périphérie jusqu’à Diamniadio, avec une flèche pour les déplacements quotidiens]*',
     'Plan simplifié de Dakar, d’ouest en est : le Plateau, centre-ville ; les quartiers autour, comme Médina et '
     'Ouakam ; la banlieue, comme Pikine ; la périphérie, de Rufisque à Diamniadio. Le matin, on va vers le centre ; '
     'le soir, on rentre'),
    (587, 'lecon587_schema1_transhumance.png', s_transhumance,
     '*[Schéma : la transhumance au Ferlo, avec le village et les mares pendant les pluies, le forage au début de la '
     'saison sèche, le départ vers le bassin arachidier, la vallée du fleuve ou Tambacounda, puis le retour aux '
     'premières pluies]*',
     'La transhumance en quatre étapes : pendant les pluies, près du village et des mares ; au début de la saison '
     'sèche, au forage ; à la fin, départ vers le bassin arachidier, la vallée du fleuve ou Tambacounda ; aux '
     'premières pluies, retour au Ferlo'),
    (590, 'lecon590_schema1_coupe_walo_dieri.png', s_walo_dieri,
     '*[Schéma : coupe de la vallée du Sénégal, avec le lit du fleuve, le walo inondé par la crue, le village sur une '
     'terre plus haute et le diéri]*',
     'Coupe de la vallée du Sénégal pendant la crue : le lit du fleuve ; le walo, terres basses et argileuses '
     'inondées ; le village, sur une terre plus haute ; le diéri, terres hautes et sableuses, jamais atteintes par '
     'la crue ordinaire'),
    (594, 'lecon594_schema1_barrage_diama.png', s_diama,
     '*[Schéma : le barrage de Diama, avec l’océan et l’eau salée du côté aval, le barrage au milieu, l’eau douce du '
     'côté amont et un canal qui part vers les champs]*',
     'Le barrage de Diama vu d’en haut : en aval, du côté de l’océan, l’eau salée est arrêtée par le barrage ; en '
     'amont, le fleuve garde son eau douce ; un canal la conduit vers les champs irrigués'),
    (597, 'lecon597_schema1_coupe_basse_casamance.png', s_basse_casamance,
     '*[Schéma : coupe d’un paysage de Basse Casamance, avec le bolong, la mangrove et ses palétuviers, les rizières '
     'dans le bas-fond, le village et la forêt sur le plateau]*',
     'Coupe d’un paysage de Basse Casamance : le bolong, bras d’eau salée ; la mangrove et ses palétuviers aux '
     'racines visibles ; les rizières dans le bas-fond, entre les diguettes ; plus haut, le village, puis la forêt '
     'sur le plateau'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in sorted(cartes.SCHEMAS + SCHEMAS, key=lambda s: s[0]):
        assert len(description) <= 300, (fichier, len(description))
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} images et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
