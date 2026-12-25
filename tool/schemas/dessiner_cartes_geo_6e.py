"""Dessine les 6 cartes de situation de géographie de 6ème (569, 577, 583, 589, 596, 602).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_cartes_geo_6e.py

Produit dans contenu/schemas_geo_6e/ :
  - un PNG par carte, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py.

D'où viennent les tracés :
  - pays, régions administratives, fleuves Sénégal et Gambie : Natural Earth
    (domaine public), extrait dans tool/schemas/donnees/fond_senegal.json ;
  - la Falémé suit la frontière avec le Mali, qu'elle forme sur presque toute
    sa longueur : on reprend donc le tracé de la frontière ;
  - fleuve Casamance, vallée du Ferlo, lac de Guiers : absents de Natural
    Earth, placés à la main à partir de quelques points. Ils sont simplifiés.

Limites des régions naturelles : aucun tracé officiel n'existe. On les compose à
partir des régions administratives et des limites données par les leçons ; la
légende dit « limites approximatives ». Ce que la carte montre doit rester
d'accord avec la partie « Ses limites » de chaque leçon.

La leçon 569 apprend à lire une carte : chaque carte a donc un titre, une flèche
du nord, une légende et une échelle.
"""

import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import BLANC, GRIS, GRIS_FONCE, NAVY, ROUGE, S

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_geo_6e'
FOND = json.loads((Path(__file__).resolve().parent / 'donnees' / 'fond_senegal.json').read_text(encoding='utf-8'))

MER = (214, 230, 246)
VOISIN = (232, 232, 232)
SENEGAL = (251, 245, 224)
ACCENT = (247, 190, 120)       # région étudiée ; le nom y est aussi écrit : la couleur ne suffit jamais seule
EAU = (30, 90, 190)

KM_PAR_DEGRE = 111.2

# Longitude, latitude (degrés décimaux). Comparées à Natural Earth pour les 10 plus grandes.
VILLES = {
    'Dakar': (-17.447, 14.693), 'Rufisque': (-17.273, 14.716), 'Kayar': (-17.121, 14.918),
    'Mboro': (-16.888, 15.141), 'Thiès': (-16.926, 14.791), 'Saly': (-17.010, 14.443),
    'Mbour': (-16.964, 14.422), 'Joal': (-16.833, 14.167), 'Louga': (-16.228, 15.614),
    'Diourbel': (-16.231, 14.655), 'Touba': (-15.883, 14.867), 'Kaolack': (-16.073, 14.152),
    'Fatick': (-16.411, 14.339), 'Kaffrine': (-15.551, 14.106), 'Linguère': (-15.119, 15.393),
    'Dahra': (-15.480, 15.348), 'Ranérou': (-13.960, 15.300), 'Saint-Louis': (-16.490, 16.018),
    'Richard-Toll': (-15.700, 16.462), 'Dagana': (-15.504, 16.517), 'Podor': (-14.959, 16.652),
    'Matam': (-13.255, 15.656), 'Bakel': (-12.457, 14.905), 'Ziguinchor': (-16.272, 12.583),
    'Bignona': (-16.226, 12.810), 'Oussouye': (-16.547, 12.485), 'Sédhiou': (-15.557, 12.708),
    'Kolda': (-14.941, 12.894), 'Vélingara': (-14.117, 13.150), 'Tambacounda': (-13.667, 13.771),
    'Kidira': (-12.214, 14.456), 'Goudiry': (-12.716, 14.183), 'Koumpentoum': (-14.557, 13.979),
    'Kédougou': (-12.174, 12.556), 'Saraya': (-11.756, 12.837), 'Salémata': (-12.823, 12.634),
}

# Tracés simplifiés, placés à la main (absents de Natural Earth).
# Casamance : seulement le cours amont ; l'estuaire est déjà dans le contour du pays.
CASAMANCE = [(-15.385, 12.815), (-15.33, 12.85), (-15.25, 12.84), (-15.15, 12.88), (-15.05, 12.87), (-14.94, 12.90),
             (-14.85, 12.96), (-14.75, 12.97), (-14.66, 13.04), (-14.55, 13.06)]
VALLEE_FERLO = [(-15.92, 15.95), (-15.62, 15.72), (-15.40, 15.53), (-15.12, 15.40), (-14.87, 15.28), (-14.55, 15.10),
                (-14.20, 14.92), (-13.85, 14.72)]
LAC_GUIERS = [(-15.94, 15.96), (-15.90, 15.95), (-15.86, 16.02), (-15.82, 16.10), (-15.80, 16.20), (-15.76, 16.29),
              (-15.75, 16.37), (-15.77, 16.41), (-15.81, 16.40), (-15.84, 16.32), (-15.87, 16.23), (-15.88, 16.13),
              (-15.92, 16.05)]
# Séparations entre régions naturelles, du nord au sud (à la main, d'après les leçons).
OUEST_FERLO = [(-15.62, 16.6), (-15.66, 16.2), (-15.78, 15.85), (-15.74, 15.5), (-15.62, 15.2), (-15.64, 14.95),
               (-15.5, 14.5)]
EST_BASSIN = [(-14.02, 14.8), (-14.10, 14.5), (-14.22, 14.2), (-14.18, 13.8), (-14.25, 13.2)]
SUD_FERLO = [(-14.5, 14.62), (-14.05, 14.60), (-13.6, 14.46), (-13.2, 14.50), (-12.85, 14.64), (-12.3, 14.80)]


def faleme():
    """Frontière Sénégal-Mali, du confluent avec le fleuve Sénégal jusqu'au sud."""
    mali = {tuple(p) for a in FOND['pays']['MLI'] for p in a}
    pts = [p for a in FOND['pays']['SEN'] for p in a if tuple(p) in mali]
    # Le contour du pays peut commencer au milieu de la frontière : les points
    # forment alors deux morceaux, séparés par un grand saut.
    morceaux = [[pts[0]]]
    for a, b in zip(pts, pts[1:]):
        if math.dist(a, b) > 0.5:
            morceaux.append([])
        morceaux[-1].append(b)
    return morceaux


def palette_commune():
    """Même palette pour les six cartes : couleurs exactes, plus trois mélanges par paire.

    Une palette calculée image par image décale les teintes d'une carte à
    l'autre (mer plus mauve, carré rouge devenu brun) ; les mélanges servent à
    lisser les bords.
    """
    cles = [BLANC, MER, VOISIN, SENEGAL, ACCENT, EAU, NAVY, GRIS, GRIS_FONCE, ROUGE]
    coul = list(cles)
    for i, a in enumerate(cles):
        for b in cles[i + 1:]:
            coul += [tuple(round(u + (v - u) * k / 4) for u, v in zip(a, b)) for k in (1, 2, 3)]
    pal = Image.new('P', (1, 1))
    # 145 couleurs ; on complète à 256 avec du blanc.
    pal.putpalette(sum((list(c) for c in coul + [BLANC] * (256 - len(coul))), []))
    return pal


class Carte(base.Dessin):
    """Dessin avec une zone de carte : (ouest, sud, est, nord) en degrés, sur toute la largeur."""

    TITRE = 58

    def __init__(self, fenetre, bas=104):
        self.o, self.s, self.e, self.n = fenetre
        self.kx = base.LARGEUR / (self.e - self.o)
        # Un degré de longitude est plus court qu'un degré de latitude : on corrige.
        self.ky = self.kx / math.cos(math.radians((self.s + self.n) / 2))
        self.hc = round((self.n - self.s) * self.ky)
        super().__init__(self.TITRE + self.hc + bas)

    def xy(self, pt):
        return ((pt[0] - self.o) * self.kx, self.TITRE + (self.n - pt[1]) * self.ky)

    def km(self, d):
        """Longueur en pixels de `d` kilomètres."""
        return d / KM_PAR_DEGRE * self.ky

    # --- Masques : zones calculées pixel par pixel -----------------------------

    def masque(self):
        m = Image.new('L', self.img.size, 0)
        return m, ImageDraw.Draw(m)

    def m_poly(self, anneaux):
        m, d = self.masque()
        for a in anneaux:
            d.polygon([self.p(self.xy(q)) for q in a], fill=255)
        return m

    def m_regions(self, *noms):
        return self.m_poly([a for n in noms for a in FOND['regions'][n]])

    def m_bande(self, lignes, km):
        """Bande de `km` kilomètres de chaque côté de lignes."""
        m, d = self.masque()
        r = self.km(km) * S
        for li in lignes:
            pts = [self.p(self.xy(q)) for q in li]
            d.line(pts, fill=255, width=round(2 * r), joint='curve')
            for x, y in pts:
                d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        return m

    def coller(self, masque, couleur):
        self.img.paste(couleur, (0, 0), masque)

    # --- Fond commun -----------------------------------------------------------

    def fond(self, zone, limites_admin=()):
        """Mer, pays voisins, Sénégal, zone étudiée, puis tous les traits."""
        self.rect(0, self.TITRE, base.LARGEUR, self.TITRE + self.hc, fond=MER, trait=None)
        for code, anneaux in FOND['pays'].items():
            self.coller(self.m_poly(anneaux), SENEGAL if code == 'SEN' else VOISIN)
        # La zone ne déborde jamais du Sénégal.
        self.coller(ImageChops.multiply(zone(self), self.m_poly(FOND['pays']['SEN'])), ACCENT)
        for nom in limites_admin:
            for a in FOND['regions'][nom]:
                self.polyligne([self.xy(q) for q in a], GRIS, 1.6)
        for code, anneaux in FOND['pays'].items():
            for a in anneaux:
                self.polyligne([self.xy(q) for q in a], NAVY if code == 'SEN' else GRIS_FONCE,
                               2.6 if code == 'SEN' else 1.4)

    def riviere(self, pts, e=3, tirets=False):
        pts = [self.xy(q) for q in pts]
        if not tirets:
            self.polyligne(pts, EAU, e)
            return
        for a, b in zip(pts, pts[1:]):
            self.ligne(a, b, EAU, e, tirets=8)

    def fleuves(self, *noms, e=3.5):
        for n in noms:
            for li in FOND['fleuves'][n]:
                self.riviere(li, e)

    # --- Étiquettes --------------------------------------------------------------

    def halo(self, x, y, s, c=NAVY, taille=22, gras=False, ancre='mm'):
        """Texte entouré de blanc, lisible sur les traits et les couleurs."""
        lignes = s.split('\n')
        for i, li in enumerate(lignes):
            yy = y + (i - (len(lignes) - 1) / 2) * taille * 1.2
            self.d.text(self.p((x, yy)), li, font=self.police(taille, gras), fill=c, anchor=ancre,
                        stroke_width=round(3 * S), stroke_fill=BLANC)

    def nom(self, lon, lat, s, c=GRIS_FONCE, taille=22, gras=True):
        self.halo(*self.xy((lon, lat)), s, c, taille, gras)

    def ville(self, nom, cote='d', chef=False):
        """Point et nom d'une ville ; `cote` : d(roite), g(auche), h(aut), b(as), hd, bd."""
        x, y = self.xy(VILLES[nom])
        if chef:
            self.rect(x - 7, y - 7, x + 7, y + 7, fond=ROUGE, trait=BLANC, e=1.5)
        else:
            self.cercle(x, y, 7, fond=NAVY, trait=BLANC, e=1.5)
        dx, dy, a = {'d': (13, 0, 'lm'), 'g': (-13, 0, 'rm'), 'h': (0, -22, 'mm'), 'b': (0, 22, 'mm'),
                     'hd': (6, -20, 'lm'), 'bd': (2, 21, 'lm')}[cote]
        self.halo(x + dx, y + dy, nom, NAVY, 21, True, a)

    # --- Habillage ---------------------------------------------------------------

    def titre(self, s):
        self.rect(0, 0, base.LARGEUR, self.TITRE - 1, fond=BLANC, trait=None)
        self.texte(555, 28, s, NAVY, 27, gras=True, ancre='mm')

    def nord(self, x, y):
        self.fleche((x, y + 62), (x, y + 12), NAVY, 5, 24)
        self.halo(x, y - 4, 'N', NAVY, 24, True)

    def habillage(self, titre, legende, km):
        """Cadre, titre, légende et échelle sous la carte. `legende` : (genre, texte)."""
        self.titre(titre)
        yb = self.TITRE + self.hc
        self.rect(0, yb, base.LARGEUR, self.hauteur, fond=BLANC, trait=None)
        self.rect(1, self.TITRE, base.LARGEUR - 2, yb, trait=NAVY, e=2)
        # Trois colonnes de deux lignes ; l'échelle occupe la dernière case.
        for i, (genre, s) in enumerate(legende):
            x, y = 24 + (i // 2) * 385, yb + 30 + (i % 2) * 42
            if genre == 'zone':
                self.rect(x, y - 11, x + 34, y + 11, fond=ACCENT, trait=NAVY, e=1.5)
            elif genre == 'chef':
                self.rect(x + 10, y - 7, x + 24, y + 7, fond=ROUGE, trait=None)
            elif genre == 'ville':
                self.point(x + 17, y, 7, NAVY)
            elif genre == 'eau':
                self.ligne((x, y), (x + 34, y), EAU, 3.5)
            elif genre == 'sec':
                self.ligne((x, y), (x + 34, y), EAU, 3, tirets=7)
            elif genre == 'admin':
                self.ligne((x, y), (x + 34, y), GRIS, 2)
            self.texte(x + 46, y, s, NAVY, 19, ancre='lm')
        x, y, lg = 800, yb + 72, self.km(km)
        self.ligne((x, y), (x + lg, y), NAVY, 4)
        for t in (0, lg):
            self.ligne((x + t, y - 8), (x + t, y + 8), NAVY, 3)
        self.texte(x + lg + 14, y, f'{km} km', NAVY, 19, gras=True, ancre='lm')

    def encart(self, x, y, l, zone):
        """Petite carte de tout le Sénégal, avec la fenêtre de la grande carte."""
        o, s, e, n = -17.9, 12.05, -11.1, 16.95
        kx = l / (e - o)
        ky = kx / math.cos(math.radians(14.5))
        h = (n - s) * ky

        def q(pt):
            return (x + (pt[0] - o) * kx, y + (n - pt[1]) * ky)
        self.rect(x, y, x + l, y + h, fond=BLANC, trait=None)
        for a in FOND['pays']['SEN']:
            self.poly([q(p) for p in a], SENEGAL, NAVY, 1.6)
        x1, y1 = q((max(self.o, o), min(self.n, n)))
        x2, y2 = q((min(self.e, e), max(self.s, s)))
        self.rect(x1, y1, x2, y2, trait=ROUGE, e=3)
        self.texte(x + l * .45, y + h * .22, 'Sénégal', NAVY, 17, gras=True, ancre='mm')
        self.rect(x, y, x + l, y + h, trait=NAVY, e=2)

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.quantize(palette=palette_commune(), dither=Image.Dither.NONE)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Zones étudiées ------------------------------------------------------------------------

def moins(a, b):
    return ImageChops.subtract(a, b)


def union(*ms):
    r = ms[0]
    for m in ms[1:]:
        r = ImageChops.lighter(r, m)
    return r


def a_l_ouest(z, ligne):
    """Tout ce qui est à l'ouest d'une ligne tracée du nord au sud."""
    return z.m_poly([[(-19, ligne[0][1])] + ligne + [(-19, ligne[-1][1])]])


def au_nord(z, ligne):
    """Tout ce qui est au nord d'une ligne tracée d'ouest en est."""
    return z.m_poly([[(ligne[0][0], 17.5)] + ligne + [(ligne[-1][0], 17.5)]])


def z_vallee(z):
    """Bande le long du fleuve, de l'embouchure à Bakel."""
    lignes = [[p for p in li if p[0] < -12.40 and p[1] > 14.80] for li in FOND['fleuves']['Sénégal']]
    return z.m_bande([li for li in lignes if len(li) > 1], 22)


def z_littoral(z):
    """Région de Dakar, plus une bande côtière de la région de Thiès, de Mboro à Joal."""
    cote = [p for a in FOND['pays']['SEN'] for p in a if 14.13 < p[1] < 15.18 and p[0] < -16.80]
    # Dans l'ordre du contour, ces points se suivent : la côte, du nord au sud.
    return union(z.m_regions('Dakar'), ImageChops.multiply(z.m_bande([cote], 11), z.m_regions('Thiès')))


def z_bassin(z):
    regions = union(z.m_regions('Thiès', 'Diourbel', 'Fatick', 'Kaolack', 'Kaffrine'),
                    ImageChops.multiply(z.m_regions('Louga'), a_l_ouest(z, OUEST_FERLO)),
                    ImageChops.multiply(z.m_regions('Tambacounda'), a_l_ouest(z, EST_BASSIN)))  # Koumpentoum
    return moins(moins(regions, z_vallee(z)), z_littoral(z))


def z_ferlo(z):
    ouest = a_l_ouest(z, OUEST_FERLO)
    regions = union(z.m_regions('Louga', 'Matam', 'Saint-Louis'),
                    ImageChops.multiply(moins(z.m_regions('Tambacounda'), a_l_ouest(z, EST_BASSIN)),
                                        au_nord(z, SUD_FERLO)))
    return moins(moins(regions, z_vallee(z)), ouest)


def z_casamance(z):
    return z.m_regions('Ziguinchor', 'Sédhiou', 'Kolda')


def z_haut_senegal(z):
    return z.m_regions('Tambacounda', 'Kédougou')


PAYS = (-18.0, 12.05, -11.1, 16.95)      # fenêtre : tout le Sénégal


def voisins(z):
    """Noms des pays voisins et de l'océan, sur une carte de tout le Sénégal."""
    z.nom(-13.1, 16.62, 'MAURITANIE')
    z.nom(-11.52, 14.95, 'MALI')
    z.nom(-13.2, 12.22, 'GUINÉE')
    z.nom(-15.05, 12.33, 'GUINÉE-BISSAU', taille=19)
    z.nom(-15.75, 13.46, 'GAMBIE', taille=18)
    z.nom(-17.45, 13.35, 'OCÉAN\nATLANTIQUE', EAU, 21)
    z.nord(52, 92)


# --- Les six cartes -------------------------------------------------------------------------

def c_bassin():
    z = Carte(PAYS)
    z.fond(z_bassin)
    z.fleuves('Sénégal', 'Gambia', e=2.5)
    voisins(z)
    z.nom(-15.45, 14.52, 'BASSIN\nARACHIDIER', NAVY, 26)
    z.nom(-14.3, 15.35, 'Ferlo')
    z.nom(-14.55, 16.42, 'vallée du Sénégal')
    z.nom(-12.9, 13.55, 'Haut-Sénégal')
    z.nom(-15.1, 12.98, 'Casamance')
    z.nom(-17.45, 14.42, 'Dakar et le\nlittoral central', taille=19)
    for v, c in [('Louga', 'd'), ('Thiès', 'h'), ('Diourbel', 'g'), ('Touba', 'h'), ('Kaolack', 'b'),
                 ('Fatick', 'b'), ('Kaffrine', 'd')]:
        z.ville(v, c)
    z.ville('Dakar', 'h', chef=True)
    z.habillage('Le bassin arachidier au Sénégal',
                [('zone', 'bassin arachidier (limites\napproximatives)'), ('ville', 'ville'),
                 ('chef', 'capitale du pays'), ('eau', 'fleuve')], 100)
    return z


def c_dakar():
    z = Carte((-18.0, 13.98, -16.2, 15.32))
    z.fond(z_littoral, ('Dakar', 'Thiès'))
    z.nom(-17.62, 14.28, 'OCÉAN\nATLANTIQUE', EAU, 25)
    z.nom(-16.44, 14.68, 'BASSIN\nARACHIDIER', GRIS_FONCE, 23)
    z.nom(-17.62, 14.90, 'presqu’île\ndu Cap-Vert', NAVY, 21)
    z.fleche(z.xy((-17.55, 14.85)), z.xy((-17.43, 14.76)), NAVY, 2.5, 13)
    z.nom(-17.34, 14.62, 'région de Dakar', GRIS_FONCE, 19)
    z.nom(-16.73, 14.98, 'région de Thiès', GRIS_FONCE, 19)
    for v, c in [('Rufisque', 'd'), ('Kayar', 'g'), ('Mboro', 'g'), ('Thiès', 'd'), ('Saly', 'g'), ('Mbour', 'd'),
                 ('Joal', 'g')]:
        z.ville(v, c)
    z.ville('Dakar', 'g', chef=True)
    z.nord(1060, 92)
    z.encart(16, 74, 230, None)
    z.habillage('Dakar et le littoral central',
                [('zone', 'Dakar et littoral central\n(limites approximatives)'), ('ville', 'ville'),
                 ('chef', 'capitale du pays'), ('admin', 'limite de région')], 20)
    return z


def c_ferlo():
    z = Carte(PAYS)
    z.fond(z_ferlo)
    z.fleuves('Sénégal', e=3)
    z.fleuves('Gambia', e=2.5)
    z.riviere(VALLEE_FERLO, 3.2, tirets=True)
    z.poly([z.xy(q) for q in LAC_GUIERS], EAU)
    voisins(z)
    z.nom(-14.25, 15.75, 'FERLO', NAVY, 32)
    z.nom(-15.75, 14.5, 'Bassin arachidier')
    z.nom(-14.75, 16.51, 'vallée du Sénégal', taille=18)
    z.nom(-12.9, 13.55, 'Haut-Sénégal')
    z.nom(-15.1, 12.98, 'Casamance')
    z.nom(-15.0, 15.02, 'vallée du Ferlo', EAU, 19)
    z.nom(-16.62, 16.35, 'lac de\nGuiers', EAU, 19)
    z.ligne(z.xy((-16.36, 16.32)), z.xy((-15.87, 16.22)), EAU, 1.8)
    z.ville('Linguère', 'hd')
    z.ville('Dahra', 'b')
    z.ville('Ranérou', 'd')
    z.ville('Dakar', 'h', chef=True)
    z.habillage('Le Ferlo au Sénégal',
                [('zone', 'Ferlo (limites\napproximatives)'), ('ville', 'ville'), ('chef', 'capitale du pays'),
                 ('eau', 'fleuve'), ('sec', 'vallée presque toujours à sec')], 100)
    return z


def c_vallee():
    z = Carte(PAYS)
    z.fond(z_vallee)
    z.fleuves('Gambia', e=2.5)
    z.fleuves('Sénégal', e=5)
    voisins(z)
    z.nom(-14.75, 16.12, 'VALLÉE DU SÉNÉGAL', NAVY, 26)
    z.nom(-14.4, 15.3, 'Ferlo')
    z.nom(-15.75, 14.5, 'Bassin arachidier')
    z.nom(-12.9, 13.55, 'Haut-Sénégal')
    z.nom(-15.1, 12.98, 'Casamance')
    for v, c in [('Saint-Louis', 'g'), ('Richard-Toll', 'b'), ('Dagana', 'h'), ('Podor', 'h'), ('Matam', 'g'),
                 ('Bakel', 'g')]:
        z.ville(v, c)
    z.ville('Dakar', 'h', chef=True)
    z.habillage('La vallée du Sénégal, de Saint-Louis à Bakel',
                [('zone', 'vallée du Sénégal\n(limites approximatives)'), ('ville', 'ville'),
                 ('chef', 'capitale du pays'), ('eau', 'fleuve')], 100)
    return z


def c_casamance():
    z = Carte((-17.9, 11.8, -12.6, 14.0))
    z.fond(z_casamance, ('Ziguinchor', 'Sédhiou', 'Kolda'))
    z.fleuves('Gambia', e=2.5)
    z.riviere(CASAMANCE, 4)
    z.nom(-15.6, 13.45, 'GAMBIE')
    z.nom(-15.2, 12.2, 'GUINÉE-BISSAU')
    z.nom(-13.2, 12.2, 'GUINÉE')
    z.nom(-16.0, 13.8, 'SÉNÉGAL', NAVY, 22)
    z.nom(-13.05, 13.2, 'Haut-\nSénégal')
    z.nom(-17.35, 12.75, 'OCÉAN\nATLANTIQUE', EAU, 21)
    z.nom(-15.35, 13.0, 'CASAMANCE', NAVY, 25)
    z.nom(-14.4, 12.93, 'fleuve Casamance', EAU, 18)
    for v, c in [('Ziguinchor', 'bd'), ('Bignona', 'h'), ('Oussouye', 'g'), ('Sédhiou', 'b'), ('Kolda', 'b'),
                 ('Vélingara', 'b')]:
        z.ville(v, c)
    z.nord(1060, 92)
    z.encart(14, 72, 205, None)
    z.habillage('La Casamance, au sud du Sénégal',
                [('zone', 'Casamance'), ('ville', 'ville'), ('eau', 'fleuve'), ('admin', 'limite de région')], 50)
    return z


def c_haut_senegal():
    z = Carte((-15.6, 11.9, -10.9, 15.5))
    z.fond(z_haut_senegal, ('Tambacounda', 'Kédougou'))
    z.fleuves('Sénégal', 'Gambia', e=3.5)
    for morceau in faleme():
        z.riviere(morceau, 3.5)
    z.nom(-11.35, 15.25, 'MAURITANIE')
    z.nom(-11.3, 14.1, 'MALI', taille=26)
    z.nom(-12.75, 12.12, 'GUINÉE', taille=24)
    z.nom(-15.2, 13.52, 'GAMBIE', taille=20)
    z.nom(-13.05, 13.6, 'HAUT-SÉNÉGAL', NAVY, 28)
    z.nom(-14.2, 15.0, 'Ferlo')
    z.nom(-15.12, 14.45, 'Bassin\narachidier')
    z.nom(-14.5, 12.98, 'Casamance')
    z.nom(-13.3, 15.2, 'vallée du\nSénégal', taille=20)
    z.nom(-11.62, 14.85, 'fleuve Sénégal', EAU, 19)
    z.nom(-13.05, 12.98, 'fleuve Gambie', EAU, 19)
    z.nom(-11.72, 13.7, 'Falémé', EAU, 19)
    for v, c in [('Tambacounda', 'h'), ('Bakel', 'g'), ('Kidira', 'd'), ('Goudiry', 'g'), ('Koumpentoum', 'b'),
                 ('Kédougou', 'd'), ('Saraya', 'g'), ('Salémata', 'b')]:
        z.ville(v, c)
    z.nord(40, 92)
    z.encart(14, z.TITRE + z.hc - 170, 205, None)
    z.habillage('Le Haut-Sénégal, au sud-est du Sénégal',
                [('zone', 'Haut-Sénégal'), ('ville', 'ville'), ('eau', 'cours d’eau'),
                 ('admin', 'limite de région')], 50)
    return z


SCHEMAS = [
    (569, 'lecon569_schema1_carte_bassin_arachidier.png', c_bassin,
     '*[Schéma : carte de situation du bassin arachidier au Sénégal, avec ses limites et les villes de Louga, Thiès, '
     'Diourbel, Touba, Kaolack, Fatick et Kaffrine]*',
     'Carte du Sénégal : le bassin arachidier, au centre-ouest, entre la vallée du Sénégal au nord, le Ferlo et le '
     'Haut-Sénégal à l’est, la Gambie au sud, l’océan, Dakar et le littoral central à l’ouest ; villes de Louga, '
     'Thiès, Diourbel, Touba, Kaolack, Fatick, Kaffrine'),
    (577, 'lecon577_schema1_carte_dakar_littoral.png', c_dakar,
     '*[Schéma : carte de situation de Dakar et du littoral central, avec l’océan Atlantique, la presqu’île du '
     'Cap-Vert et les villes de Dakar, Rufisque, Kayar, Mboro, Thiès, Saly et Mbour]*',
     'Carte de l’ouest du Sénégal : la presqu’île du Cap-Vert avec Dakar et Rufisque, puis le littoral central, une '
     'bande côtière qui va de Mboro et Kayar, au nord, à Saly, Mbour et Joal, au sud ; à l’est, Thiès et le bassin '
     'arachidier'),
    (583, 'lecon583_schema1_carte_ferlo.png', c_ferlo,
     '*[Schéma : carte de situation du Ferlo au Sénégal, avec ses limites, la vallée du Ferlo, le lac de Guiers et '
     'les villes de Linguère, Dahra et Ranérou]*',
     'Carte du Sénégal : le Ferlo, au centre-nord et au nord-est, entre la vallée du Sénégal au nord et à l’est, le '
     'bassin arachidier à l’ouest et le Haut-Sénégal au sud-est ; vallée du Ferlo, lac de Guiers, villes de '
     'Linguère, Dahra et Ranérou'),
    (589, 'lecon589_schema1_carte_vallee_senegal.png', c_vallee,
     '*[Schéma : carte de situation de la vallée du Sénégal, avec le fleuve, la Mauritanie, le Mali, le Ferlo, '
     'l’océan Atlantique et les villes de Saint-Louis, Richard-Toll, Dagana, Podor, Matam et Bakel]*',
     'Carte du Sénégal : la vallée du Sénégal suit le fleuve en arc de cercle, de Saint-Louis, près de l’océan, à '
     'Bakel, en passant par Richard-Toll, Dagana, Podor et Matam ; la Mauritanie est au nord, le Mali à l’est, le '
     'Ferlo au sud'),
    (596, 'lecon596_schema1_carte_casamance.png', c_casamance,
     '*[Schéma : carte de situation de la Casamance, avec la Gambie, la Guinée-Bissau, la Guinée, l’océan '
     'Atlantique, le fleuve Casamance et les villes de Ziguinchor, Bignona, Oussouye, Sédhiou, Kolda et Vélingara]*',
     'Carte de la Casamance, au sud du Sénégal, entre la Gambie au nord, la Guinée-Bissau et la Guinée au sud et '
     'l’océan à l’ouest ; fleuve Casamance ; d’ouest en est : Oussouye, Ziguinchor, Bignona, Sédhiou, Kolda et '
     'Vélingara'),
    (602, 'lecon602_schema1_carte_haut_senegal.png', c_haut_senegal,
     '*[Schéma : carte de situation du Haut-Sénégal, avec le Mali, la Mauritanie, la Guinée, la Gambie, les fleuves '
     'Sénégal et Gambie, la Falémé et les villes de Tambacounda, Bakel, Kidira, Goudiry, Koumpentoum, Kédougou, '
     'Saraya et Salémata]*',
     'Carte du Haut-Sénégal, au sud-est du Sénégal, entre la Mauritanie et le Mali à l’est, la Guinée au sud et la '
     'Gambie à l’ouest ; fleuves Sénégal et Gambie, Falémé ; Tambacounda, Bakel, Kidira, Goudiry, Koumpentoum, '
     'Kédougou, Saraya et Salémata'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in SCHEMAS:
        assert len(description) <= 300, (fichier, len(description))
        chemin = fonction().enregistrer(fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} cartes et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
