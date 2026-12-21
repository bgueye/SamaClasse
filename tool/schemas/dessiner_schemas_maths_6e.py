"""Dessine les 7 schémas des leçons de mathématiques de 6ème (495, 496, 498, 499, 501, 504 et 505).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_maths_6e.py

Produit dans contenu/schemas_maths_6e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - même toile, même palette et mêmes petits outils (codages, angle droit)
    que pour les maths de 5ème, pour que les schémas du collège se
    ressemblent ;
  - repère (leçon 501) : gradué de −5 à 5 comme le dit la leçon, avec les
    points de la leçon et des pointillés pour lire A(2 ; 4) ;
  - droite, demi-droite, segment (leçon 495) : un tracé par ligne ; ce qui
    distingue les trois est écrit (notation et « illimitée ») et non laissé à
    la seule couleur ;
  - cercle (leçon 496) : chaque élément porte son nom écrit à côté ; l'arc DE
    est repassé en couleur ET en trait épais ;
  - symétrie (leçon 498) : M et M′ à égale distance de (D), angle droit et
    longueurs égales codés comme au tableau ;
  - sortes d'angles (leçon 499) : les mesures de la leçon (0°, 40°, 90°,
    130°, 180°) sont tracées exactement ;
  - pavé (leçon 504) : dimensions de l'exercice (AB = 10 cm, BC = 7 cm,
    BF = 5 cm), ABCD est la base du bas ; perspective cavalière (fuyantes à
    45°, réduites de moitié), arêtes cachées en pointillés ; le patron en
    croix est à l'échelle et ses faces portent leur nom ;
  - globe (leçon 505) : projection calculée (sphère vue un peu du dessus),
    seules les parties visibles des cercles sont tracées ; l'hémisphère Nord
    est teinté ET nommé.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE, ROUGE, VERT
from dessiner_schemas_maths_2nde import Repere, boite
from dessiner_schemas_maths_5e import angle_droit, marque_egalite, milieu

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_maths_6e'


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la 6ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Leçon 501 : repère orthonormal ---------------------------------------------------

def s_repere():
    dz = Dessin(560)
    rp = Repere(dz, 40, 30, -5.6, 5.6, -5.4, 5.6, 46)
    rp.quadrillage()
    # Les « 1 » sont remplacés par I et J, pour ne pas écrire deux fois au même endroit.
    rp.axes(sauf_x=(1,), sauf_y=(1,))
    # Unités OI et OJ mises en valeur.
    rp.segment((0, 0), (1, 0), BLEU, 5)
    rp.segment((0, 0), (0, 1), BLEU, 5)
    dz.texte(*rp.px(1, -0.2), 'I', BLEU, 17, gras=True, ancre='mt')
    dz.texte(*rp.px(-0.2, 1), 'J', BLEU, 17, gras=True, ancre='rm')
    # Lecture des coordonnées de A : on avance de 2, puis on monte de 4.
    rp.segment((2, 0), (2, 4), ORANGE, 2.5, tirets=7)
    rp.segment((0, 4), (2, 4), ORANGE, 2.5, tirets=7)
    points = [('A(2 ; 4)', (2, 4), (12, -10, 'l')),
              ('B(−1 ; −3)', (-1, -3), (-12, 10, 'r')),
              ('S(0 ; 5)', (0, 5), (12, 0, 'l')),
              ('R(−4 ; 0)', (-4, 0), (0, -26, 'm'))]
    for nom, (x, y), (dx, dy, an) in points:
        rp.point(x, y, ROUGE, 7)
        px, py = rp.px(x, y)
        boite(dz, px + dx, py + dy, nom, ROUGE, 16, ancre=an + 'm', bord=ROUGE)

    x0 = 610
    dz.texte(x0, 50, 'Repère orthonormal (O, I, J)', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 88, 'Axes perpendiculaires en O,\net OI = OJ.', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 160, 'M(abscisse ; ordonnée) :\nd’abord l’axe horizontal,\npuis l’axe vertical.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 260, 'Pour placer A(2 ; 4) : on avance\nde 2 vers la droite, puis on\nmonte de 4 (tirets).',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 370, 'R est sur l’axe des abscisses :\nson ordonnée est 0.', NAVY, 16, gras=True, ancre='la')
    dz.texte(x0, 440, 'S est sur l’axe des ordonnées :\nson abscisse est 0.', NAVY, 16, gras=True, ancre='la')
    return dz


# --- Leçon 495 : droite, demi-droite, segment ------------------------------------------

def s_droite_segment():
    dz = Dessin(420)
    xa, xb = 330, 560
    lignes = [
        (90, 'Droite (AB)', 'illimitée des deux côtés', 110, 800),
        (210, 'Demi-droite [AB)', 'origine A, illimitée du côté de B', xa, 800),
        (330, 'Segment [AB]', 'deux extrémités A et B', xa, xb),
    ]
    for y, titre, detail, x1, x2 in lignes:
        dz.texte(40, y - 14, titre, NAVY, 19, gras=True, ancre='lm')
        dz.texte(40, y + 14, detail, GRIS_FONCE, 15, ancre='lm')
        dz.ligne((x1 if x1 != 110 else 300, y), (x2, y), NAVY, 3.5)
        if x1 == 110:
            # Droite : elle continue des deux côtés (pointillés en bout).
            dz.ligne((255, y), (300, y), NAVY, 3.5, tirets=8)
            dz.ligne((800, y), (850, y), NAVY, 3.5, tirets=8)
        elif x2 == 800:
            dz.ligne((800, y), (850, y), NAVY, 3.5, tirets=8)
            # Origine : petit crochet en A.
            dz.ligne((xa, y - 14), (xa, y + 14), NAVY, 3)
        else:
            dz.ligne((xa, y - 14), (xa, y + 14), NAVY, 3)
            dz.ligne((xb, y - 14), (xb, y + 14), NAVY, 3)
        for x, nom in [(xa, 'A'), (xb, 'B')]:
            dz.point(x, y, 6, ROUGE)
            dz.texte(x, y - 18, nom, ROUGE, 20, gras=True, ancre='mb')
    dz.texte(xa + (xb - xa) / 2, 362, 'longueur AB', GRIS_FONCE, 15, ancre='mt')
    return dz


# --- Leçon 496 : vocabulaire du cercle ------------------------------------------------

def s_cercle():
    dz = Dessin(470)
    O = (300, 235)
    r = 175

    def pt(deg):
        a = math.radians(deg)
        return (O[0] + r * math.cos(a), O[1] - r * math.sin(a))

    A, B, C, D, E = pt(35), pt(160), pt(-20), pt(-70), pt(-140)
    dz.cercle(*O, r, trait=NAVY, e=3)
    # Arc DE (le petit arc, en bas) repassé épais et en couleur.
    dz.arc(*O, r, 70, 140, VERT, 7)
    dz.ligne(O, A, BLEU, 3.5)
    dz.ligne(B, C, ORANGE, 3.5)
    dz.ligne(D, E, ROUGE, 3.5)
    for p, nom, dx, dy, an in [(A, 'A', 10, -6, 'lb'), (B, 'B', -10, -4, 'rb'), (C, 'C', 10, 6, 'lt'),
                               (D, 'D', 8, 10, 'lt'), (E, 'E', -10, 10, 'rt')]:
        dz.point(*p, 6, NAVY)
        dz.texte(p[0] + dx, p[1] + dy, nom, NAVY, 21, gras=True, ancre=an)
    dz.point(*O, 6, NAVY)
    dz.texte(O[0] - 4, O[1] + 10, 'O', NAVY, 21, gras=True, ancre='rt')
    # Codage OB = OC (O milieu du diamètre).
    marque_egalite(dz, B, O, 1)
    marque_egalite(dz, O, C, 1)

    x0 = 610
    dz.texte(x0, 40, 'Cercle de centre O', NAVY, 20, gras=True, ancre='la')
    items = [(BLEU, False, '[OA] : un rayon'),
             (ORANGE, False, '[BC] : un diamètre (passe par O)'),
             (ROUGE, False, '[DE] : une corde'),
             (VERT, True, 'arc DE (trait épais)')]
    y = 100
    for c, epais, s in items:
        dz.ligne((x0, y), (x0 + 50, y), c, 7 if epais else 3.5)
        dz.texte(x0 + 64, y, s, GRIS_FONCE, 16, ancre='lm')
        y += 46
    dz.texte(x0, 300, 'Diamètre = 2 × rayon ;\nO est le milieu de [BC]\n(OB = OC, codé).', NAVY, 16, gras=True, ancre='la')
    return dz


# --- Leçon 498 : symétrique d'un point par rapport à une droite ---------------------

def s_symetrie():
    dz = Dessin(420)
    xd = 360
    dz.ligne((xd, 30), (xd, 390), NAVY, 3.5)
    dz.texte(xd + 10, 40, '(D)', NAVY, 20, gras=True, ancre='lt')
    yI = 220
    M, I, M2 = (170, yI), (xd, yI), (550, yI)
    dz.ligne(M, M2, GRIS_FONCE, 2, tirets=7)
    angle_droit(dz, I, M2, (xd, 30), 16)
    marque_egalite(dz, M, I, 2)
    marque_egalite(dz, I, M2, 2)
    for p, nom, c in [(M, 'M', ROUGE), (M2, 'M′', ORANGE)]:
        dz.point(*p, 7, c)
        dz.texte(p[0], p[1] - 16, nom, c, 22, gras=True, ancre='mb')
    dz.point(*I, 6, NAVY)
    dz.texte(xd + 10, yI + 12, 'I', NAVY, 20, gras=True, ancre='lt')

    x0 = 650
    dz.texte(x0, 50, 'M′ symétrique de M par\nrapport à la droite (D)', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 130, '• (MM′) est perpendiculaire\n  à (D) (angle droit codé) ;', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 200, '• I est le milieu de [MM′] :\n  IM = IM′ (traits codés).', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 290, '(D) est la médiatrice\nde [MM′].', NAVY, 17, gras=True, ancre='la')
    return dz


# --- Leçon 499 : les sortes d'angles ---------------------------------------------------

def s_angles():
    dz = Dessin(330)
    largeur = 210
    angles = [(0, 'nul', '0°'), (40, 'aigu', '40°'), (90, 'droit', '90°'),
              (130, 'obtus', '130°'), (180, 'plat', '180°')]
    for i, (deg, nom, mesure) in enumerate(angles):
        g = 15 + i * (largeur + 8)
        dz.rect(g, 20, g + largeur, 310, fond=None, trait=GRIS_CLAIR, e=2, rayon=8)
        dz.texte(g + largeur / 2, 48, f'angle {nom}', NAVY, 18, gras=True, ancre='mm')
        # Sommet placé pour que les deux côtés tiennent dans le panneau.
        sx = g + (largeur / 2 if deg > 90 else 45)
        sy = 220
        lg = 140 if deg <= 90 else 85
        a = math.radians(deg)
        dz.ligne((sx, sy), (sx + lg, sy), NAVY, 3.5)
        dz.ligne((sx, sy), (sx + lg * math.cos(a), sy - lg * math.sin(a)), ORANGE if deg else NAVY, 3.5)
        if deg == 0:
            dz.texte(sx + 70, sy - 14, 'côtés superposés', GRIS_FONCE, 13, ancre='mb')
        elif deg == 90:
            angle_droit(dz, (sx, sy), (sx + 1, sy), (sx, sy - 1), 18, VERT)
        else:
            dz.arc(sx, sy, 34, -deg, 0, VERT, 3)
        dz.point(sx, sy, 5, NAVY)
        dz.texte(g + largeur / 2, 270, mesure, VERT, 20, gras=True, ancre='mm')
    dz.texte(555, 300, '', NAVY, 10)
    return dz


# --- Leçon 504 : pavé droit et son patron ---------------------------------------------

def s_pave_patron():
    dz = Dessin(560)
    # Pavé : 1 cm = 26 px. AB = 10 (de face), BC = 7 (fuyante), hauteur 5.
    u = 26
    f = 7 * u * 0.5 * math.cos(math.radians(45))
    A = (90, 430)
    B = (A[0] + 10 * u, A[1])
    C = (B[0] + f, B[1] - f)
    D = (A[0] + f, A[1] - f)
    E, F, G, H = [(p[0], p[1] - 5 * u) for p in (A, B, C, D)]
    cachees = [(A, D), (D, C), (D, H)]
    visibles = [(A, B), (B, C), (A, E), (B, F), (C, G), (E, F), (F, G), (G, H), (H, E)]
    for p, q in cachees:
        dz.ligne(p, q, GRIS_FONCE, 2.5, tirets=8)
    for p, q in visibles:
        dz.ligne(p, q, NAVY, 3.5)
    for p, nom, dx, dy, an in [(A, 'A', -8, 6, 'rt'), (B, 'B', 8, 6, 'lt'), (C, 'C', 10, 0, 'lm'),
                               (D, 'D', -8, -6, 'rb'), (E, 'E', -10, 0, 'rm'), (F, 'F', 6, 10, 'lt'),
                               (G, 'G', 8, -6, 'lb'), (H, 'H', -6, -8, 'rb')]:
        dz.texte(p[0] + dx, p[1] + dy, nom, ROUGE, 19, gras=True, ancre=an)
    dz.texte(milieu(A, B)[0], A[1] + 14, '10 cm', GRIS_FONCE, 15, ancre='mt')
    mx, my = milieu(B, C)
    dz.texte(mx + 12, my + 6, '7 cm', GRIS_FONCE, 15, ancre='lt')
    mx, my = milieu(A, E)
    dz.texte(mx - 10, my, '5 cm', GRIS_FONCE, 15, ancre='rm')
    dz.texte(200, 490, 'Pavé droit\n(arêtes cachées en pointillés)', NAVY, 17, gras=True, ancre='mt')

    # Patron en croix : 1 cm = 17 px. Colonne : face arrière, base, face avant, dessus.
    v = 17
    x0, y0 = 610, 40                  # coin haut gauche de la colonne (après la face de gauche)
    def R(x, y, w, h, nom, fond):
        p1 = (x0 + x * v, y0 + y * v)
        p2 = (x0 + (x + w) * v, y0 + (y + h) * v)
        dz.rect(*p1, *p2, fond=fond, trait=NAVY, e=2.5)
        dz.texte((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, nom, NAVY, 14, gras=True, ancre='mm')
    clair, beige = (234, 240, 252), (253, 236, 214)
    R(5, 0, 10, 5, 'DCGH', clair)          # face arrière
    R(5, 5, 10, 7, 'ABCD (base)', beige)   # base
    R(0, 5, 5, 7, 'ADHE', clair)           # face gauche
    R(15, 5, 5, 7, 'BCGF', clair)          # face droite
    R(5, 12, 10, 5, 'ABFE', clair)         # face avant
    R(5, 17, 10, 7, 'EFGH (dessus)', beige)
    dz.texte(x0 + 20 * v + 8, y0 + 2 * v, 'Patron en croix', NAVY, 18, gras=True, ancre='lm')
    dz.texte(x0 + 20 * v + 8, y0 + 2 * v + 30, '6 rectangles', GRIS_FONCE, 15, ancre='lm')
    dz.texte(x0 + 10 * v, y0 + 24 * v + 8, '10 cm', GRIS_FONCE, 14, ancre='mt')
    dz.texte(x0 + 15 * v + 6, y0 + 20.5 * v, '7 cm', GRIS_FONCE, 14, ancre='lm')
    dz.texte(x0 + 15 * v + 6, y0 + 14.5 * v, '5 cm', GRIS_FONCE, 14, ancre='lm')
    return dz


# --- Leçon 505 : globe terrestre ------------------------------------------------------

def s_globe():
    dz = Dessin(560)
    cx, cy, R = 300, 285, 210
    t = math.radians(22)              # on voit la Terre un peu du dessus

    def proj(lat, lon):
        """(latitude, longitude) en degrés -> (x, y écran, visible ?)."""
        p, l = math.radians(lat), math.radians(lon)
        x = R * math.cos(p) * math.sin(l)
        y = R * (math.sin(p) * math.cos(t) - math.cos(p) * math.cos(l) * math.sin(t))
        z = R * (math.sin(p) * math.sin(t) + math.cos(p) * math.cos(l) * math.cos(t))
        return (cx + x, cy - y, z >= 0)

    def trace(points, c, e, tirets=None):
        """Trace seulement les morceaux visibles d'une suite de points."""
        morceau = []
        for x, y, vis in points:
            if vis:
                morceau.append((x, y))
            else:
                if len(morceau) > 1:
                    dz.polyligne(morceau, c, e) if not tirets else [dz.ligne(a, b, c, e) for a, b in zip(morceau[::2], morceau[1::2])]
                morceau = []
        if len(morceau) > 1:
            dz.polyligne(morceau, c, e) if not tirets else [dz.ligne(a, b, c, e) for a, b in zip(morceau[::2], morceau[1::2])]

    # Hémisphère Nord teinté : moitié avant de l'équateur + demi-cercle du haut.
    avant = [proj(0, lon)[:2] for lon in range(-90, 91, 3)]
    haut = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a in range(0, 181, 3)]
    dz.poly(avant + haut, fond=(226, 236, 252))
    dz.cercle(cx, cy, R, trait=NAVY, e=3)

    # Parallèles (30° N et 30° S… on garde deux parallèles de chaque côté : 30° et 60°).
    for lat in (30, 60, -30, -60):
        trace([proj(lat, lon) for lon in range(-180, 181, 3)], GRIS, 2)
    # Méridiens ordinaires.
    for lon in (40, 80, -60):
        trace([proj(lat, lon) for lat in range(-90, 91, 3)], GRIS, 2)
    # Méridien de Greenwich (0°) en couleur, placé un peu à gauche du centre de l'image.
    G = -20
    trace([proj(lat, G) for lat in range(-90, 91, 2)], ORANGE, 4)
    # Équateur épais.
    trace([proj(0, lon) for lon in range(-180, 181, 2)], ROUGE, 5)

    # Axe des pôles.
    pn = proj(90, 0)
    ps = proj(-90, 0)
    dz.ligne((pn[0], pn[1] - 55), (pn[0], pn[1]), NAVY, 2.5)
    dz.ligne(pn[:2], ps[:2], NAVY, 2, tirets=8)
    dz.ligne((ps[0], ps[1]), (ps[0], cy + R + 40), NAVY, 2.5)
    dz.point(*pn[:2], 7, NAVY)
    dz.cercle(*ps[:2], 6, fond=(255, 255, 255), trait=NAVY, e=2)
    dz.texte(pn[0] + 12, pn[1] - 40, 'pôle Nord', NAVY, 17, gras=True, ancre='lm')
    dz.texte(ps[0] + 12, cy + R + 28, 'pôle Sud (caché derrière)', NAVY, 16, gras=True, ancre='lm')
    dz.texte(pn[0] - 10, pn[1] - 48, 'axe des\npôles', GRIS_FONCE, 14, ancre='rm')

    # Étiquettes sur la droite.
    x0 = 650
    xe, ye, _ = proj(0, 70)
    dz.legende((xe, ye), (x0 - 20, ye + 30), '', ROUGE)
    dz.texte(x0, ye + 30, 'équateur (0°)', ROUGE, 17, gras=True, ancre='lm')
    xp, yp, _ = proj(30, 70)
    dz.legende((xp, yp), (x0 - 20, yp - 10), '', GRIS)
    dz.texte(x0, yp - 10, 'un parallèle', GRIS_FONCE, 17, ancre='lm')
    xg, yg, _ = proj(-45, G)
    dz.legende((xg, yg), (x0 - 20, cy + 150), '', ORANGE)
    dz.texte(x0, cy + 150, 'méridien de Greenwich (0°)', ORANGE, 17, gras=True, ancre='lm')
    xm, ym, _ = proj(55, 40)
    dz.legende((xm, ym), (x0 - 20, 70), '', GRIS)
    dz.texte(x0, 70, 'un méridien (d’un pôle à l’autre)', GRIS_FONCE, 17, ancre='lm')
    dz.texte(cx - 110, cy - 120, 'hémisphère\nNord', BLEU, 17, gras=True, ancre='mm')
    dz.texte(cx - 60, cy + 120, 'hémisphère\nSud', GRIS_FONCE, 17, gras=True, ancre='mm')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (501, 'lecon501_schema1_repere.png', s_repere,
     '*[Schéma : repère orthonormal (O, I, J) gradué de −5 à 5 sur chaque axe, avec les points A(2 ; 4), B(−1 ; −3), S(0 ; 5) et R(−4 ; 0), et des pointillés montrant comment lire les coordonnées de A]*',
     'Repère orthonormal (O, I, J) gradué de −5 à 5 sur un quadrillage, avec les points A(2 ; 4), B(−1 ; −3), S(0 ; 5) sur l’axe des ordonnées et R(−4 ; 0) sur l’axe des abscisses ; des tirets montrent comment placer A'),
    (495, 'lecon495_schema1_droite_segment.png', s_droite_segment,
     '*[Schéma : trois tracés côte à côte avec deux points A et B : la droite (AB) qui dépasse des deux côtés, la demi-droite [AB) qui part de A et dépasse du côté de B, le segment [AB] qui s’arrête en A et en B]*',
     'Trois tracés avec deux points A et B : la droite (AB), illimitée des deux côtés ; la demi-droite d’origine A, illimitée du côté de B ; le segment AB, qui s’arrête en A et en B'),
    (496, 'lecon496_schema1_cercle.png', s_cercle,
     '*[Schéma : cercle de centre O avec un rayon [OA], un diamètre [BC] passant par O, une corde [DE] qui ne passe pas par O, et un arc de cercle DE repassé en couleur]*',
     'Cercle de centre O avec un rayon OA, un diamètre BC qui passe par O, une corde DE qui ne passe pas par O, et l’arc DE repassé en trait épais'),
    (498, 'lecon498_schema1_symetrie.png', s_symetrie,
     '*[Schéma : une droite (D) verticale, un point M à gauche, la perpendiculaire à (D) passant par M qui coupe (D) en I, et le point M′ à droite tel que IM = IM′, avec le codage de l’angle droit et des deux longueurs égales]*',
     'Une droite (D) verticale, un point M à gauche et son symétrique M′ à droite ; la droite MM′ est perpendiculaire à (D) en I et IM = IM′, avec l’angle droit et les longueurs égales codés'),
    (499, 'lecon499_schema1_angles.png', s_angles,
     '*[Schéma : cinq angles dessinés côte à côte avec leur nom et leur mesure : angle nul (0°), angle aigu (40°), angle droit (90°, avec le petit carré), angle obtus (130°), angle plat (180°)]*',
     'Cinq angles côte à côte avec leur nom et leur mesure : angle nul de 0°, angle aigu de 40°, angle droit de 90° avec son petit carré, angle obtus de 130° et angle plat de 180°'),
    (504, 'lecon504_schema1_pave_patron.png', s_pave_patron,
     '*[Schéma : un pavé droit ABCDEFGH dessiné en perspective cavalière (arêtes cachées en pointillés), de dimensions 10 cm, 7 cm et 5 cm, et à côté un de ses patrons en croix formé de six rectangles]*',
     'Pavé droit ABCDEFGH en perspective cavalière, de 10 cm, 7 cm et 5 cm, arêtes cachées en pointillés ; à côté, son patron en croix formé de six rectangles nommés, avec la base ABCD et le dessus EFGH'),
    (505, 'lecon505_schema1_globe.png', s_globe,
     '*[Schéma : globe terrestre avec l’axe des pôles vertical (pôle Nord en haut, pôle Sud en bas), l’équateur en trait épais, deux parallèles au nord et au sud, le méridien de Greenwich en couleur et deux autres méridiens, l’hémisphère Nord légèrement teinté]*',
     'Globe terrestre avec l’axe des pôles, le pôle Nord en haut et le pôle Sud en bas, l’équateur en trait épais, des parallèles et des méridiens, le méridien de Greenwich en couleur et l’hémisphère Nord teinté'),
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
