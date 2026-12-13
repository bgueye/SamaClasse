"""Dessine les 4 schémas des leçons de mathématiques de Seconde L (261, 263, 264 et 265).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_maths_2nde.py

Produit dans contenu/schemas_maths_2nde/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques de 4ème (dessiner_schemas_pc_4e.py) ; seul le dossier change ;
  - la classe `Repere` convertit des coordonnées mathématiques en pixels :
    tout ce qui est tracé (droites, courbe, points) est calculé à partir des
    équations de la leçon, rien n'est placé « à l'œil » ;
  - les repères des schémas 1 à 3 sont orthonormés (même unité sur les deux
    axes), comme le demande la leçon pour parler de droites et de pentes ;
  - région solution (leçon 261) : on hachure la partie qui NE convient PAS et
    on laisse la région solution blanche, la convention retenue dans la
    leçon ; une étiquette écrite le redit, la hachure n'est pas le seul repère ;
  - les deux droites (leçon 263) et la courbe (leçon 264) portent leur nom ou
    leur équation écrite à côté : la couleur n'est jamais le seul moyen de
    les distinguer ;
  - histogramme (leçon 265) : rectangles accolés (classes de même amplitude),
    effectif écrit au-dessus de chaque rectangle.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_maths_2nde'


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier des maths."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


class Repere:
    """Repère cartésien dessiné dans un rectangle de la toile.

    (gauche, haut) est le coin du cadre en pixels ; `unite` le nombre de pixels
    par unité (le même sur les deux axes : repère orthonormé).
    """

    def __init__(self, dz, gauche, haut, xmin, xmax, ymin, ymax, unite):
        self.dz = dz
        self.gauche, self.haut = gauche, haut
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.u = unite
        self.droite = gauche + (xmax - xmin) * unite
        self.bas = haut + (ymax - ymin) * unite

    def px(self, x, y):
        """Point mathématique (x ; y) -> pixels (l'axe des y est retourné)."""
        return (self.gauche + (x - self.xmin) * self.u, self.haut + (self.ymax - y) * self.u)

    def quadrillage(self):
        """Quadrillage léger aux unités entières."""
        for x in range(math.ceil(self.xmin), math.floor(self.xmax) + 1):
            self.dz.ligne(self.px(x, self.ymin), self.px(x, self.ymax), GRIS_CLAIR, 1)
        for y in range(math.ceil(self.ymin), math.floor(self.ymax) + 1):
            self.dz.ligne(self.px(self.xmin, y), self.px(self.xmax, y), GRIS_CLAIR, 1)

    def axes(self, pas_x=1, pas_y=1, noms=('x', 'y'), sauf_x=(), sauf_y=(), fond=False):
        """Axes fléchés, graduations et nombres (sauf ceux listés, pour éviter un chevauchement)."""
        dz = self.dz
        dz.fleche(self.px(self.xmin, 0), self.px(self.xmax, 0), NAVY, 2.5, 14)
        dz.fleche(self.px(0, self.ymin), self.px(0, self.ymax), NAVY, 2.5, 14)
        x = math.ceil(self.xmin / pas_x) * pas_x
        while x < self.xmax - 0.3:
            if x != 0:
                px, py = self.px(x, 0)
                dz.ligne((px, py - 5), (px, py + 5), NAVY, 2)
                if x not in sauf_x:
                    if fond:
                        boite(dz, px, py + 18, nombre(x), GRIS_FONCE, 15)
                    else:
                        dz.texte(px, py + 9, nombre(x), GRIS_FONCE, 15, ancre='mt')
            x += pas_x
        y = math.ceil(self.ymin / pas_y) * pas_y
        while y < self.ymax - 0.3:
            if y != 0:
                px, py = self.px(0, y)
                dz.ligne((px - 5, py), (px + 5, py), NAVY, 2)
                if y not in sauf_y:
                    if fond:
                        boite(dz, px - 9, py, nombre(y), GRIS_FONCE, 15, ancre='rm')
                    else:
                        dz.texte(px - 9, py, nombre(y), GRIS_FONCE, 15, ancre='rm')
            y += pas_y
        ox, oy = self.px(0, 0)
        dz.texte(ox - 8, oy + 8, 'O', NAVY, 16, ancre='rt')
        fx, fy = self.px(self.xmax, 0)
        dz.texte(fx - 4, fy - 12, noms[0], NAVY, 18, ancre='rb')
        gx, gy = self.px(0, self.ymax)
        dz.texte(gx + 12, gy + 2, noms[1], NAVY, 18, ancre='lt')

    def segment(self, a, b, c=NAVY, e=3, tirets=None):
        self.dz.ligne(self.px(*a), self.px(*b), c, e, tirets)

    def courbe(self, f, x1, x2, c=NAVY, e=3.5, n=200):
        pts = [self.px(x1 + (x2 - x1) * i / n, f(x1 + (x2 - x1) * i / n)) for i in range(n + 1)]
        self.dz.polyligne(pts, c, e)

    def point(self, x, y, c=NAVY, r=6):
        self.dz.point(*self.px(x, y), r, c)


def nombre(v):
    """Écrit un nombre à la française : virgule décimale, vrai signe moins."""
    s = f'{v:g}'.replace('.', ',')
    return s.replace('-', '−')


def boite(dz, x, y, s, c=NAVY, taille=16, ancre='mm', bord=None):
    """Texte sur fond blanc (pour rester lisible par-dessus des hachures ou un quadrillage)."""
    lignes = s.split('\n')
    lg = max(dz.d.textlength(l, font=dz.police(taille)) for l in lignes) / base.S
    h = taille * 1.35 * len(lignes)
    cx = x + (lg / 2 if ancre[0] == 'l' else (-lg / 2 if ancre[0] == 'r' else 0))
    dz.rect(cx - lg / 2 - 8, y - h / 2 - 4, cx + lg / 2 + 8, y + h / 2 + 4,
            fond=BLANC, trait=bord, e=2, rayon=6)
    dz.texte(cx, y, s, c, taille, ancre='mm')


# --- Leçon 261 : région solution d'un système d'inéquations -------------------------

def s_region_solution():
    dz = Dessin(640)
    rp = Repere(dz, 90, 40, -1.5, 6.2, -1.5, 6.2, 72)

    # 1. Hachures sur tout le cadre (lignes à 45°), puis 2. triangle solution repeint en blanc.
    g, h, d, b = rp.gauche, rp.haut, rp.droite, rp.bas
    k = g + h
    while k < d + b:
        x1, x2 = max(g, k - b), min(d, k - h)
        if x1 < x2:
            dz.ligne((x1, k - x1), (x2, k - x2), GRIS, 1.5)
        k += 14
    dz.poly([rp.px(0, 0), rp.px(4, 0), rp.px(0, 4)], fond=BLANC)

    rp.axes(sauf_x=(4,), sauf_y=(4,), fond=True)
    # Frontières : la droite x + y = 4 (trait plein : inégalité large) et les deux axes.
    rp.segment((-1.2, 5.2), (5.2, -1.2), BLEU, 4)
    dz.poly([rp.px(0, 0), rp.px(4, 0), rp.px(0, 4)], trait=BLEU, e=4)
    boite(dz, *rp.px(4.25, 0.75), 'x + y = 4', BLEU, 18, ancre='lm', bord=BLEU)

    # Sommets du triangle.
    for (x, y), s, dx, dy, a in [((0, 4), '(0 ; 4)', 12, -4, 'lm'), ((4, 0), '(4 ; 0)', 6, 22, 'lm')]:
        rp.point(x, y, NAVY, 6)
        px, py = rp.px(x, y)
        boite(dz, px + dx, py + dy, s, NAVY, 16, ancre=a)

    # Étiquette de la région solution, à l'intérieur du triangle.
    dz.texte(*rp.px(1.25, 1.25), 'région solution\n(laissée blanche)', NAVY, 17, gras=True, ancre='mm')

    # Rappel du système, à droite.
    x0 = 700
    dz.texte(x0, 120, 'Système :', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 156, 'x ≥ 0\ny ≥ 0\nx + y ≤ 4', NAVY, 20, ancre='la')
    # Petit échantillon de hachures pour la légende (lignes à 45° coupées au carré).
    for k in range(x0 + 300 + 6, x0 + 40 + 330, 10):
        xa, xb = max(x0, k - 330), min(x0 + 40, k - 300)
        if xa < xb:
            dz.ligne((xa, k - xa), (xb, k - xb), GRIS, 1.5)
    dz.rect(x0, 300, x0 + 40, 330, fond=None, trait=GRIS, e=2)
    dz.texte(x0 + 54, 315, 'points qui ne vérifient pas\nau moins une inéquation', GRIS_FONCE, 15, ancre='lm')
    dz.rect(x0, 370, x0 + 40, 400, fond=BLANC, trait=BLEU, e=2)
    dz.texte(x0 + 54, 385, 'solutions : le triangle,\nbords compris', GRIS_FONCE, 15, ancre='lm')
    dz.texte(x0, 450, 'Bords en trait plein :\nles inégalités sont larges\n(≤ et ≥).', GRIS_FONCE, 15, ancre='la')
    return dz


# --- Leçon 263 : deux droites sécantes ------------------------------------------------

def _droite_dans_cadre(rp, a, b):
    """Extrémités de la droite y = ax + b coupée par le cadre du repère."""
    xs = [rp.xmin, rp.xmax]
    if a != 0:
        xs += [(rp.ymin - b) / a, (rp.ymax - b) / a]
    pts = sorted({round(x, 9) for x in xs if rp.xmin - 1e-9 <= x <= rp.xmax + 1e-9
                  and rp.ymin - 1e-9 <= a * x + b <= rp.ymax + 1e-9})
    return (pts[0], a * pts[0] + b), (pts[-1], a * pts[-1] + b)


def s_droites_secantes():
    dz = Dessin(660)
    rp = Repere(dz, 80, 30, -2.5, 5.5, -3.5, 7.5, 54)
    rp.quadrillage()
    rp.axes(sauf_y=(1, 4))

    # Les deux droites, chacune coupée au cadre.
    p1, p2 = _droite_dans_cadre(rp, 2, 1)
    rp.segment(p1, p2, BLEU, 4)
    q1, q2 = _droite_dans_cadre(rp, -1, 4)
    rp.segment(q1, q2, ORANGE, 4)

    # Ordonnées à l'origine, sur l'axe des ordonnées.
    for y, c in [(1, BLEU), (4, ORANGE)]:
        rp.point(0, y, c, 7)
        px, py = rp.px(0, y)
        boite(dz, px - 12, py, nombre(y), c, 16, ancre='rm')

    # Point d'intersection I(1 ; 3), avec ses projections en pointillés.
    rp.segment((1, 0), (1, 3), GRIS_FONCE, 2, tirets=7)
    rp.segment((0, 3), (1, 3), GRIS_FONCE, 2, tirets=7)
    rp.point(1, 3, ROUGE, 8)
    boite(dz, *rp.px(1.25, 3.0), 'I(1 ; 3)', ROUGE, 18, ancre='lm', bord=ROUGE)

    # Noms des droites, écrits le long de chacune.
    boite(dz, *rp.px(2.85, 6.1), '(D) : y = 2x + 1', BLEU, 18, ancre='lm', bord=BLEU)
    boite(dz, *rp.px(3.7, -0.4), '(D′) : y = −x + 4', ORANGE, 18, ancre='lm', bord=ORANGE)

    # Calcul rappelé à droite.
    x0 = 560
    dz.texte(x0, 90, 'Point d’intersection :', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 130, '2x + 1 = −x + 4\n3x = 3\nx = 1  et  y = 2 × 1 + 1 = 3', NAVY, 19, ancre='la')
    dz.texte(x0, 270, 'Coefficients directeurs différents\n(2 et −1) : les droites sont sécantes.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 350, 'Ordonnées à l’origine :\n1 pour (D), 4 pour (D′).', GRIS_FONCE, 16, ancre='la')
    return dz


# --- Leçon 264 : courbe de f(x) = x² − 2x − 3 -----------------------------------------

def s_courbe_trinome():
    def f(x):
        return x * x - 2 * x - 3

    dz = Dessin(700)
    rp = Repere(dz, 80, 30, -2.6, 4.8, -4.8, 6.2, 58)
    rp.quadrillage()
    rp.axes(sauf_x=(-1, 3), sauf_y=(-3, -4))

    # Lecture de l'image de 2 : du point d'abscisse 2 jusqu'à la courbe, puis vers l'axe des ordonnées.
    rp.segment((2, 0), (2, -3), VERT, 2.5, tirets=7)
    rp.segment((2, -3), (0, -3), VERT, 2.5, tirets=7)
    px, py = rp.px(0, -3)
    boite(dz, px - 10, py, '−3', VERT, 16, ancre='rm', bord=VERT)
    px, py = rp.px(2, 0)
    boite(dz, px + 4, py - 16, '2', VERT, 16, ancre='mm', bord=VERT)

    # La courbe, puis les points du tableau de valeurs.
    rp.courbe(f, -2, 4, BLEU, 4)
    for x in range(-2, 5):
        rp.point(x, f(x), NAVY, 6)

    # Antécédents de 0 : intersections avec l'axe des abscisses (la droite y = 0).
    for x in (-1, 3):
        rp.point(x, 0, ROUGE, 8)
        px, py = rp.px(x, 0)
        boite(dz, px + (-14 if x < 0 else 14), py + 20, nombre(x), ROUGE, 16,
              ancre='rm' if x < 0 else 'lm', bord=ROUGE)

    # Minimum.
    px, py = rp.px(1, -4)
    dz.legende((px + 6, py + 4), (px + 70, py + 34), 'minimum −4 en x = 1', NAVY, 16, ancre='lm')
    px, py = rp.px(1, -4)
    boite(dz, px - 10, py, '−4', NAVY, 16, ancre='rm')

    # Nom de la courbe.
    boite(dz, *rp.px(0.35, 5.5), 'y = x² − 2x − 3', BLEU, 18, ancre='lm', bord=BLEU)

    # Légende de la lecture, à droite.
    x0 = 560
    dz.texte(x0, 70, 'Lire sur la courbe :', NAVY, 20, gras=True, ancre='la')
    dz.ligne((x0, 130), (x0 + 40, 130), VERT, 2.5, tirets=7)
    dz.texte(x0 + 52, 130, 'image de 2 : f(2) = −3', NAVY, 17, ancre='lm')
    dz.point(x0 + 20, 180, 8, ROUGE)
    dz.texte(x0 + 52, 180, 'antécédents de 0 : −1 et 3\n(la courbe coupe l’axe des x)', NAVY, 17, ancre='lm')
    dz.point(x0 + 20, 240, 6, NAVY)
    dz.texte(x0 + 52, 240, 'points du tableau de valeurs', NAVY, 17, ancre='lm')
    # Tableau de valeurs : deux lignes, colonnes de largeur fixe.
    col, haut, h = 52, 300, 36
    lignes = [('x', [nombre(x) for x in range(-2, 5)]), ('f(x)', [nombre(f(x)) for x in range(-2, 5)])]
    for i, (nom, vals) in enumerate(lignes):
        y = haut + i * h
        dz.rect(x0, y, x0 + col, y + h, fond=GRIS_CLAIR, trait=GRIS, e=1.5)
        dz.texte(x0 + col / 2, y + h / 2, nom, NAVY, 16, gras=True, ancre='mm')
        for j, v in enumerate(vals):
            xc = x0 + col + j * 44
            dz.rect(xc, y, xc + 44, y + h, fond=None, trait=GRIS, e=1.5)
            dz.texte(xc + 22, y + h / 2, v, NAVY, 16, ancre='mm')
    return dz


# --- Leçon 265 : histogramme des tailles -------------------------------------------------

def s_histogramme():
    dz = Dessin(600)
    classes = [(150, 155, 4), (155, 160, 10), (160, 165, 14), (165, 170, 8), (170, 175, 4)]
    g, bas = 150, 500            # coin bas gauche de l'axe en pixels
    ux, uy = 22, 26              # pixels par cm de taille, pixels par élève
    x_depart = 145               # abscisse (en cm) placée au coin de l'axe

    def px(t, n):
        return (g + (t - x_depart) * ux, bas - n * uy)

    # Quadrillage horizontal léger et graduations de l'axe des effectifs.
    for n in range(0, 17, 2):
        dz.ligne(px(x_depart, n), px(177, n), GRIS_CLAIR, 1)
        x, y = px(x_depart, n)
        dz.ligne((x - 5, y), (x, y), NAVY, 2)
        dz.texte(x - 10, y, str(n), GRIS_FONCE, 15, ancre='rm')

    # Rectangles accolés, effectif écrit au-dessus.
    for a, b, n in classes:
        x1, y1 = px(a, n)
        x2, y2 = px(b, 0)
        dz.rect(x1, y1, x2, y2, fond=BLEU_CLAIR, trait=BLEU, e=2.5)
        dz.texte((x1 + x2) / 2, y1 - 8, str(n), NAVY, 18, gras=True, ancre='mb')

    # Axes.
    dz.fleche(px(x_depart, 0), px(181, 0), NAVY, 2.5, 14)
    dz.fleche(px(x_depart, 0), px(x_depart, 17), NAVY, 2.5, 14)
    for t in range(150, 180, 5):
        x, y = px(t, 0)
        dz.ligne((x, y), (x, y + 6), NAVY, 2)
        dz.texte(x, y + 10, str(t), GRIS_FONCE, 15, ancre='mt')
    x, y = px(181, 0)
    dz.texte(x, y + 34, 'Taille (cm)', NAVY, 17, ancre='rt')
    x, y = px(x_depart, 17)
    dz.texte(x + 14, y, 'Effectif', NAVY, 17, ancre='lt')

    # Légende à droite.
    x0 = 860
    dz.texte(x0, 90, 'Tailles de 40 élèves', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 128, 'Classes de même amplitude\n(5 cm) : la hauteur de\nchaque rectangle est\nproportionnelle à l’effectif.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 250, 'Classe modale :\n[160 ; 165[ (14 élèves)', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 330, 'Effectif total :\n4 + 10 + 14 + 8 + 4 = 40', GRIS_FONCE, 16, ancre='la')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (261, 'lecon261_schema1_region_solution.png', s_region_solution,
     '*[Schéma : dans un repère, la droite d’équation x + y = 4 et les axes ; le triangle de sommets (0 ; 0), (4 ; 0) et (0 ; 4) laissé blanc, le reste du plan hachuré]*',
     'Région solution du système x ≥ 0, y ≥ 0, x + y ≤ 4 : le triangle de sommets (0 ; 0), (4 ; 0) et (0 ; 4) est laissé blanc, bords compris ; le reste du plan, qui ne convient pas, est hachuré'),
    (263, 'lecon263_schema1_droites_secantes.png', s_droites_secantes,
     '*[Schéma : dans un repère orthonormé, les droites d’équations y = 2x + 1 et y = −x + 4, qui se coupent au point I(1 ; 3) ; ordonnées à l’origine 1 et 4 marquées sur l’axe des ordonnées]*',
     'Dans un repère orthonormé, la droite (D) d’équation y = 2x + 1 et la droite (D′) d’équation y = −x + 4 se coupent au point I(1 ; 3) ; leurs ordonnées à l’origine, 1 et 4, sont marquées sur l’axe des ordonnées'),
    (264, 'lecon264_schema1_courbe_trinome.png', s_courbe_trinome,
     '*[Schéma : dans un repère, la courbe de f(x) = x² − 2x − 3 sur [−2 ; 4], en forme de U ; points du tableau de valeurs marqués ; minimum −4 en x = 1 ; pointillés montrant la lecture de l’image de 2 (−3) et des antécédents de 0 (−1 et 3)]*',
     'Courbe de f(x) = x² − 2x − 3 pour x allant de −2 à 4, en forme de U, avec les points du tableau de valeurs ; minimum −4 en x = 1 ; en pointillés, la lecture de l’image de 2, qui vaut −3 ; la courbe coupe l’axe des abscisses en −1 et 3, les antécédents de 0'),
    (265, 'lecon265_schema1_histogramme.png', s_histogramme,
     '*[Schéma : histogramme des tailles des 40 élèves, cinq rectangles accolés de 150 à 175 cm, de hauteurs 4, 10, 14, 8 et 4]*',
     'Histogramme des tailles de 40 élèves : cinq rectangles accolés pour les classes de 150 à 175 cm, de 5 cm chacune, d’effectifs 4, 10, 14, 8 et 4 ; la classe modale va de 160 à 165 cm'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, fichier, fonction, repere, description in SCHEMAS:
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
