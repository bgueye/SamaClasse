"""Dessine les 17 schémas des leçons de SVT de 4ème (186 à 197).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_svt_4e.py

Produit dans contenu/schemas_svt_4e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques (dessiner_schemas_pc_4e.py) : même rendu suréchantillonné, mêmes
    couleurs de trait, même police ; seul le dossier de sortie change ;
  - les schémas d'anatomie sont volontairement simplifiés (vues de face,
    aplats de couleur), comme dans les cahiers ;
  - les placements « au hasard » (cellules du sang, cristaux, microlites)
    utilisent un générateur à graine fixe : relancer le script redonne
    exactement les mêmes images ;
  - les grandeurs dessinées suivent le texte des leçons : proportions du sang
    sédimenté (≈ 55 % / 45 %), rayons du globe à l'échelle (croûte agrandie),
    croissance des bactéries de l'exercice 3 de la leçon 194.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE, ROUGE, S, VERT)

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_svt_4e'

# Couleurs propres à la SVT.
SANG_ROUGE = (205, 45, 55)        # sang riche en dioxygène
SANG_BLEU = (70, 100, 200)        # sang pauvre en dioxygène (convention des schémas)
MUSCLE = (230, 160, 150)
CHAIR = (240, 200, 190)
ORGANE = (235, 170, 170)
PEAU = (238, 200, 170)
PLASMA = (246, 222, 140)
MAGMA = (232, 96, 40)
VIOLET = (110, 60, 150)


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la SVT."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin

    def ellipse(self, cx, cy, rx, ry, fond=None, trait=NAVY, e=3, angle=0):
        """Ellipse, éventuellement tournée de `angle` degrés (sens horaire à l'écran)."""
        self.poly(pts_ellipse(cx, cy, rx, ry, angle), fond, trait, e)

    def tube_epais(self, pts, couleur, e=40, bord=NAVY):
        """Vaisseau ou conduit : trait large bordé d'un trait foncé un peu plus large."""
        self.polyligne(pts, bord, e + 5)
        self.polyligne(pts, couleur, e)


def pts_ellipse(cx, cy, rx, ry, angle=0, n=72):
    """Points d'une ellipse de centre (cx, cy), tournée de `angle` degrés."""
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return pts


def sur_ellipse(cx, cy, rx, ry, deg):
    """Point de l'ellipse à l'angle `deg` (0 = à droite, 90 = en bas)."""
    t = math.radians(deg)
    return (cx + rx * math.cos(t), cy + ry * math.sin(t))


# --- Leçon 187 : le sang ------------------------------------------------------

def hematie(dz, x, y, r=21):
    """Hématie vue de face : disque sans noyau, plus pâle au centre (disque creusé)."""
    dz.cercle(x, y, r, (222, 92, 92), (175, 55, 60), 2)
    dz.cercle(x, y, r * 0.42, (240, 155, 150), None)


def s_frottis():
    dz = Dessin(600)
    cx, cy, R = 470, 285, 250
    dz.cercle(cx, cy, R, (251, 236, 232), NAVY, 3)
    poly, lympho = (380, 200), (585, 390)
    plaquettes = [(600, 175), (360, 430), (480, 330)]
    occupes = [(poly, 62), (lympho, 52)] + [(p, 24) for p in plaquettes]
    rnd = random.Random(7)
    hematies = []
    for _ in range(6000):
        a, d = rnd.uniform(0, 2 * math.pi), R * math.sqrt(rnd.random()) - 26
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        if math.dist((x, y), (cx, cy)) > R - 26:
            continue
        if any(math.dist((x, y), c) < m + 22 for c, m in occupes):
            continue
        if any(math.dist((x, y), h) < 46 for h in hematies):
            continue
        hematies.append((x, y))
    for h in hematies:
        hematie(dz, *h)
    # Polynucléaire : grande cellule, noyau en plusieurs lobes reliés.
    dz.cercle(*poly, 36, (226, 212, 238), (150, 110, 170), 2)
    lobes = [(poly[0] - 14, poly[1] - 7), (poly[0] + 1, poly[1] + 9), (poly[0] + 15, poly[1] - 8)]
    dz.polyligne(lobes, VIOLET, 6)
    for lx, ly in lobes:
        dz.cercle(lx, ly, 11, VIOLET, None)
    # Lymphocyte : à peine plus grand qu'une hématie, gros noyau rond.
    dz.cercle(*lympho, 27, (214, 224, 245), (120, 120, 180), 2)
    dz.cercle(lympho[0] - 2, lympho[1] + 1, 21, VIOLET, None)
    # Plaquettes : petits fragments groupés.
    for px, py in plaquettes:
        for dx, dy in ((-7, -4), (6, -6), (0, 6)):
            dz.cercle(px + dx, py + dy, 4.5, (150, 100, 180), None)
    h_droite = min(hematies, key=lambda h: math.dist(h, (650, 300)))
    h_gauche = min(hematies, key=lambda h: math.dist(h, (300, 330)))
    dz.legende(poly, (190, 150), 'polynucléaire\n(globule blanc,\nnoyau lobé)', NAVY, 18, 'rm')
    dz.legende(h_gauche, (190, 330), 'hématie\n(globule rouge,\nsans noyau)', NAVY, 18, 'rm')
    dz.legende((360, 430), (190, 480), 'plaquettes', NAVY, 18, 'rm')
    dz.legende(lympho, (760, 440), 'lymphocyte\n(globule blanc,\ngros noyau rond)', NAVY, 18, 'lm')
    dz.legende(h_droite, (760, 280), 'hématie', NAVY, 18, 'lm')
    dz.legende((560, 112), (760, 130), 'plasma (liquide\nentre les cellules)', NAVY, 18, 'lm')
    dz.texte(cx, 575, 'Frottis de sang coloré, vu au microscope', GRIS_FONCE, 18, ancre='mm')
    return dz


def bande_tube(dz, x, r, y_fin_droit, y1, y2, couleur):
    """Remplit, dans un tube à fond rond, la tranche comprise entre y1 et y2."""
    gauche, droite = [], []
    y = y1
    while y <= y2:
        if y <= y_fin_droit:
            hw = r
        else:
            hw = math.sqrt(max(0.0, r * r - (y - y_fin_droit) ** 2))
        gauche.append((x - hw, y))
        droite.append((x + hw, y))
        y += 1
    dz.poly(gauche + droite[::-1], couleur)


def contour_tube(dz, x, r, haut, y_fin_droit):
    dz.ligne((x - r, haut), (x - r, y_fin_droit), NAVY, 3)
    dz.ligne((x + r, haut), (x + r, y_fin_droit), NAVY, 3)
    dz.arc(x, y_fin_droit, r, 0, 180, NAVY, 3)
    dz.ligne((x - r - 10, haut), (x - r, haut), NAVY, 3)
    dz.ligne((x + r, haut), (x + r + 10, haut), NAVY, 3)


def s_tubes_sang():
    dz = Dessin(620)
    r, haut, fin = 50, 80, 470
    bas = fin + r
    # Tube 1 : sang sédimenté (≈ 55 % de plasma, ≈ 45 % d'hématies).
    x1 = 330
    debut = 150
    total = bas - debut
    y_plasma = debut + total * 0.53
    y_blanc = y_plasma + 10
    bande_tube(dz, x1, r, fin, debut, y_plasma, PLASMA)
    bande_tube(dz, x1, r, fin, y_plasma, y_blanc, (245, 243, 236))
    bande_tube(dz, x1, r, fin, y_blanc, bas, (190, 35, 45))
    contour_tube(dz, x1, r, haut, fin)
    dz.legende((x1 - 30, 240), (200, 230), 'plasma (≈ 55 %)', NAVY, 18, 'rm')
    dz.legende((x1 - 30, y_plasma + 5), (200, y_plasma + 5), 'globules blancs\net plaquettes', NAVY, 18, 'rm')
    dz.legende((x1 - 30, 450), (200, 450), 'hématies (≈ 45 %)', NAVY, 18, 'rm')
    dz.texte(x1, 560, 'Sang + anticoagulant, laissé au repos :\nles éléments se séparent (sédimentation)', NAVY, 18, ancre='mm')
    # Tube 2 : sang coagulé, caillot dans le sérum.
    x2 = 780
    bande_tube(dz, x2, r, fin, debut, bas, (243, 226, 150))
    rnd = random.Random(3)
    caillot = []
    for k in range(40):
        t = 2 * math.pi * k / 40
        caillot.append((x2 + (36 + rnd.uniform(-4, 3)) * math.cos(t), 380 + (115 + rnd.uniform(-8, 6)) * math.sin(t)))
    dz.poly(caillot, (150, 28, 40), (110, 20, 30), 2)
    for k in range(9):
        y = 300 + k * 18
        dz.ligne((x2 - 24, y), (x2 + 24, y + 10), (205, 120, 125), 1.5)
    contour_tube(dz, x2, r, haut, fin)
    dz.legende((x2 + 30, 200), (880, 200), 'sérum (plasma\nsans fibrinogène)', NAVY, 18, 'lm')
    dz.legende((x2 + 25, 400), (880, 400), 'caillot : filaments\nde fibrine qui\nretiennent les cellules', NAVY, 18, 'lm')
    dz.texte(x2, 560, 'Sang frais laissé à l’air :\nil coagule', NAVY, 18, ancre='mm')
    return dz


# --- Leçon 188 : le cœur et la circulation ---------------------------------

def fleche_blanche(dz, a, b):
    dz.fleche(a, b, BLANC, 4, 16)


def s_coeur():
    dz = Dessin(760)
    # Vaisseaux d'arrivée (dessinés avant les cavités qu'ils rejoignent).
    dz.tube_epais([(355, 30), (355, 215)], SANG_BLEU, 48)            # veine cave supérieure
    dz.tube_epais([(130, 280), (335, 280)], SANG_BLEU, 44)           # veine cave inférieure
    dz.tube_epais([(1000, 250), (775, 250)], SANG_ROUGE, 44)         # veines pulmonaires
    # Oreillettes.
    dz.rect(320, 185, 460, 335, MUSCLE, NAVY, 3, rayon=30)
    dz.rect(334, 199, 446, 321, SANG_BLEU, None, rayon=22)
    dz.rect(650, 185, 790, 335, MUSCLE, NAVY, 3, rayon=30)
    dz.rect(664, 199, 776, 321, SANG_ROUGE, None, rayon=22)
    # Ventricules : paroi du ventricule gauche plus épaisse.
    vd = [(320, 345), (548, 345), (548, 628), (470, 645), (380, 560), (325, 450)]
    vg = [(562, 345), (790, 345), (785, 460), (720, 580), (600, 665), (562, 640)]
    dz.poly(vd, MUSCLE, NAVY, 3)
    dz.poly(vg, MUSCLE, NAVY, 3)
    dz.rect(546, 347, 564, 628, MUSCLE, None)                         # cloison continue
    dz.poly([(546, 626), (564, 626), (564, 642), (550, 630)], MUSCLE)
    dz.ligne((546, 345), (564, 345), NAVY, 3)
    dz.poly([(336, 359), (534, 359), (534, 588), (472, 622), (392, 550), (340, 448)], SANG_BLEU)
    dz.poly([(594, 377), (760, 377), (756, 455), (700, 560), (606, 628), (594, 618)], SANG_ROUGE)
    # Passages oreillette → ventricule, avec leurs valvules.
    dz.rect(360, 315, 420, 372, SANG_BLEU, None)
    dz.rect(690, 315, 750, 390, SANG_ROUGE, None)
    for (a, b) in (((360, 338), (381, 380)), ((420, 338), (399, 380)),
                   ((690, 338), (711, 385)), ((750, 338), (729, 385))):
        dz.ligne(a, b, (250, 240, 215), 6)
    # Artères de départ, avec les valvules sigmoïdes à leur base.
    dz.tube_epais([(500, 380), (500, 100)], SANG_BLEU, 52)
    dz.pointe((500, 120), (500, 62), SANG_BLEU, 40)
    dz.tube_epais([(612, 395), (612, 120), (640, 88), (930, 88)], SANG_ROUGE, 54)
    dz.pointe((925, 88), (985, 88), SANG_ROUGE, 40)
    for x, y in ((500, 372), (612, 388)):
        dz.arc(x - 12, y - 6, 12, 0, 180, (250, 240, 215), 4)
        dz.arc(x + 12, y - 6, 12, 0, 180, (250, 240, 215), 4)
    # Trajet du sang.
    fleche_blanche(dz, (355, 45), (355, 175))
    fleche_blanche(dz, (150, 280), (300, 280))
    fleche_blanche(dz, (390, 250), (390, 450))
    fleche_blanche(dz, (450, 560), (500, 420))
    fleche_blanche(dz, (500, 330), (500, 120))
    fleche_blanche(dz, (980, 250), (810, 250))
    fleche_blanche(dz, (720, 250), (720, 450))
    fleche_blanche(dz, (660, 560), (612, 440))
    fleche_blanche(dz, (612, 330), (612, 140))
    fleche_blanche(dz, (660, 88), (880, 88))
    # Légendes, côté droit du cœur (à gauche du dessin) puis côté gauche.
    dz.texte(500, 22, 'artère pulmonaire\n(vers les poumons)', NAVY, 17, ancre='mm')
    dz.texte(800, 38, 'aorte (vers les organes)', NAVY, 17, ancre='mm')
    dz.legende((332, 70), (210, 70), 'veine cave\nsupérieure', NAVY, 17, 'rm')
    dz.legende((180, 300), (170, 345), 'veine cave inférieure', NAVY, 17, 'mt')
    dz.legende((330, 220), (210, 200), 'oreillette\ndroite', NAVY, 17, 'rm')
    dz.legende((365, 365), (210, 410), 'valvule', NAVY, 17, 'rm')
    dz.legende((345, 500), (210, 500), 'ventricule\ndroit', NAVY, 17, 'rm')
    dz.legende((920, 270), (920, 300), 'veines\npulmonaires', NAVY, 17, 'mt')
    dz.legende((780, 200), (850, 170), 'oreillette\ngauche', NAVY, 17, 'lm')
    dz.legende((745, 370), (850, 390), 'valvule', NAVY, 17, 'lm')
    dz.legende((775, 470), (850, 500), 'ventricule gauche\n(paroi épaisse)', NAVY, 17, 'lm')
    dz.legende((555, 625), (555, 690), 'cloison', NAVY, 17, 'mt')
    dz.texte(555, 735, 'Cœur vu de face : sa moitié droite est à gauche du dessin.', GRIS_FONCE, 17, ancre='mm')
    return dz


def boite(dz, x1, y1, x2, y2, fond, texte, taille=15):
    dz.rect(x1, y1, x2, y2, fond, NAVY, 2.5, rayon=8)
    dz.texte((x1 + x2) / 2, (y1 + y2) / 2, texte, NAVY, taille, ancre='mm')


def vaisseau(dz, pts, couleur):
    """Trajet du sang : épaisse ligne colorée terminée par une pointe."""
    dz.polyligne(pts[:-1] + [pts[-1]], couleur, 9)
    dz.pointe(pts[-2], pts[-1], couleur, 24)


def s_double_circulation():
    dz = Dessin(780)
    bleu_clair, rouge_clair = (210, 220, 245), (247, 212, 212)
    # Poumons et organes.
    dz.rect(380, 50, 730, 150, (250, 236, 240), NAVY, 2.5, rayon=14)
    dz.texte(555, 78, 'POUMONS', NAVY, 17, gras=True, ancre='mm')
    dz.texte(555, 104, 'le sang rejette le CO₂ et se charge en O₂', NAVY, 15, ancre='mm')
    dz.rect(380, 560, 730, 670, (240, 238, 225), NAVY, 2.5, rayon=14)
    dz.texte(555, 588, 'ORGANES (muscles, cerveau, intestin…)', NAVY, 17, gras=True, ancre='mm')
    dz.texte(555, 618, 'le sang cède O₂ et nutriments,', NAVY, 15, ancre='mm')
    dz.texte(555, 640, 'il reçoit CO₂ et déchets', NAVY, 15, ancre='mm')
    # Capillaires : réseau ondulé, bleu à l'entrée, rouge à la sortie.
    for (y, c1, c2) in ((132, SANG_BLEU, SANG_ROUGE), (656, SANG_ROUGE, SANG_BLEU)):
        pts = [(400 + k * 5, y + 6 * math.sin(k / 2.2)) for k in range(63)]
        dz.polyligne(pts[:32], c1, 3)
        dz.polyligne(pts[31:], c2, 3)
    # Cœur : moitié droite (sang pauvre en O₂) à gauche du dessin.
    boite(dz, 380, 230, 510, 320, bleu_clair, 'oreillette\ndroite')
    boite(dz, 380, 330, 545, 440, bleu_clair, 'ventricule\ndroit')
    boite(dz, 600, 230, 730, 320, rouge_clair, 'oreillette\ngauche')
    boite(dz, 565, 330, 730, 440, rouge_clair, 'ventricule\ngauche')
    dz.ligne((555, 330), (555, 440), NAVY, 6)
    dz.fleche((470, 300), (470, 355), SANG_BLEU, 5, 16)
    dz.fleche((640, 300), (640, 355), SANG_ROUGE, 5, 16)
    # Petite circulation.
    vaisseau(dz, [(527, 330), (527, 154)], SANG_BLEU)
    vaisseau(dz, [(730, 100), (820, 100), (820, 275), (734, 275)], SANG_ROUGE)
    # Grande circulation.
    vaisseau(dz, [(655, 440), (655, 556)], SANG_ROUGE)
    vaisseau(dz, [(380, 615), (290, 615), (290, 275), (376, 275)], SANG_BLEU)
    # Noms des vaisseaux et des circuits.
    dz.texte(540, 192, 'artère pulmonaire', NAVY, 15, ancre='lm')
    dz.texte(832, 190, 'veines\npulmonaires', NAVY, 15, ancre='lm')
    dz.texte(667, 500, 'aorte', NAVY, 15, ancre='lm')
    dz.texte(278, 450, 'veines\ncaves', NAVY, 15, ancre='rm')
    dz.texte(970, 120, 'PETITE\nCIRCULATION\n(cœur → poumons\n→ cœur)', VERT, 16, gras=True, ancre='mm')
    dz.texte(970, 560, 'GRANDE\nCIRCULATION\n(cœur → organes\n→ cœur)', VERT, 16, gras=True, ancre='mm')
    # Légende des couleurs.
    dz.ligne((250, 735), (300, 735), SANG_ROUGE, 9)
    dz.texte(312, 735, 'sang riche en dioxygène', NAVY, 16, ancre='lm')
    dz.ligne((610, 735), (660, 735), SANG_BLEU, 9)
    dz.texte(672, 735, 'sang pauvre en dioxygène', NAVY, 16, ancre='lm')
    return dz


# --- Leçon 189 : mesure de la tension -----------------------------------------

def s_tension():
    dz = Dessin(600)
    # Bras tendu, paume vers le haut ; l'artère court le long du bras.
    bras = [(90, 268), (580, 282), (930, 300), (930, 360), (580, 380), (90, 392)]
    dz.poly(bras, PEAU, (170, 120, 90), 3)
    dz.ellipse(985, 330, 62, 40, PEAU, (170, 120, 90), 3)
    dz.ligne((90, 340), (920, 338), ROUGE, 3, tirets=10)
    # Manomètre et tuyau.
    mx, my, mr = 330, 105, 72
    dz.tube_epais([(330, 255), (330, my + mr)], GRIS_FONCE, 8, NAVY)
    dz.cercle(mx, my, mr, BLANC, NAVY, 4)
    for v in range(0, 31, 2):
        ang = math.radians(135 + v * 9)
        long = 14 if v % 10 == 0 else 7
        dz.ligne((mx + (mr - 6) * math.cos(ang), my + (mr - 6) * math.sin(ang)),
                 (mx + (mr - 6 - long) * math.cos(ang), my + (mr - 6 - long) * math.sin(ang)), NAVY, 2)
        if v % 10 == 0:
            dz.texte(mx + (mr - 34) * math.cos(ang), my + (mr - 34) * math.sin(ang), str(v), NAVY, 14, ancre='mm')
    ang = math.radians(135 + 12 * 9)
    dz.ligne((mx, my), (mx + (mr - 18) * math.cos(ang), my + (mr - 18) * math.sin(ang)), ROUGE, 3)
    dz.point(mx, my, 5)
    dz.texte(mx, my + 52, 'cm Hg', GRIS_FONCE, 13, ancre='mm')
    # Brassard gonflable autour du haut du bras.
    dz.rect(250, 250, 470, 410, (120, 140, 180), NAVY, 3, rayon=12)
    for x in range(272, 460, 26):
        dz.ligne((x, 262), (x, 398), (150, 168, 205), 2)
    # Poire pour gonfler.
    dz.tube_epais([(420, 410), (420, 448)], GRIS_FONCE, 8, NAVY)
    dz.ellipse(420, 500, 34, 52, (60, 60, 72), NAVY, 3)
    # Stéthoscope : pavillon au pli du coude, embouts dans les oreilles.
    noir = (50, 50, 60)
    dz.polyligne([(560, 312), (600, 230), (690, 170), (720, 140)], noir, 6)
    dz.polyligne([(720, 140), (692, 80), (684, 48)], noir, 6)
    dz.polyligne([(720, 140), (748, 80), (756, 48)], noir, 6)
    dz.point(684, 44, 7, noir)
    dz.point(756, 44, 7, noir)
    dz.cercle(560, 330, 26, (192, 196, 208), NAVY, 3)
    dz.cercle(560, 330, 14, (220, 224, 232), GRIS_FONCE, 2)
    # Légendes.
    dz.legende((260, 90), (200, 70), 'manomètre\n(gradué en cm Hg)', NAVY, 18, 'rm')
    dz.legende((255, 380), (200, 450), 'brassard\ngonflable', NAVY, 18, 'rm')
    dz.legende((388, 510), (300, 560), 'poire pour gonfler', NAVY, 18, 'rm')
    dz.legende((728, 150), (800, 200), 'stéthoscope : on écoute le passage\ndu sang dans l’artère du pli du coude', NAVY, 18, 'lm')
    dz.legende((760, 340), (800, 460), 'artère du bras', ROUGE, 18, 'lm')
    return dz


# --- Leçon 190 : puberté --------------------------------------------------------

def appareil_feminin(dz, cx, cy, k=1.0, e_trompe=10):
    """Appareil reproducteur féminin, vu de face ; (cx, cy) = centre du haut de l'utérus."""
    def P(dx, dy):
        return (cx + k * dx, cy + k * dy)
    # Trompes et ovaires (sous l'utérus pour que les trompes y entrent).
    for s in (-1, 1):
        trompe = [P(s * 70, -8), P(s * 112, -25), P(s * 150, -30), P(s * 180, -15), P(s * 190, 15)]
        dz.polyligne(trompe, NAVY, e_trompe * k + 4)
        dz.polyligne(trompe, ORGANE, e_trompe * k)
        for a in (-40, -10, 20, 50):
            t = math.radians(a + (0 if s > 0 else 180))
            bout = P(s * 190, 15)
            dz.ligne(bout, (bout[0] + 18 * k * math.cos(t), bout[1] + 18 * k * math.sin(t)), NAVY, 2)
        ox, oy = P(s * 150, 35)
        dz.ellipse(ox, oy, 28 * k, 18 * k, (245, 215, 170), NAVY, 2.5)
    # Utérus en forme de poire renversée, col en bas.
    contour = [P(85 * math.cos(math.radians(a)), 85 * math.sin(math.radians(a)) * 0.75)
               for a in range(180, 361, 10)]
    contour += [P(70, 70), P(32, 140), P(30, 162), P(-30, 162), P(-32, 140), P(-70, 70)]
    dz.poly(contour, ORGANE, NAVY, 3)
    dz.poly([P(-42, 0), P(42, 0), P(0, 110)], (250, 226, 226), (200, 130, 130), 2)
    dz.ligne(P(0, 110), P(0, 162), (200, 130, 130), 3)
    for s in (-1, 1):
        dz.ligne(P(s * 38, 1), P(s * 72, -8), (250, 226, 226), 4 * k)
    # Vagin.
    dz.rect(cx - 20 * k, cy + 162 * k, cx + 20 * k, cy + 280 * k, CHAIR, NAVY, 3)
    dz.ligne(P(0, 165), P(0, 278), (200, 130, 130), 2)


def appareil_masculin(dz, cx):
    """Appareil reproducteur masculin, vu de face et simplifié."""
    for s in (-1, 1):
        dz.polyligne([(cx + s * 75, 370), (cx + s * 115, 320), (cx + s * 132, 240), (cx + s * 122, 150),
                      (cx + s * 75, 100), (cx + s * 30, 130), (cx + s * 14, 215)], (120, 90, 160), 5)
    dz.ellipse(cx, 410, 125, 64, CHAIR, NAVY, 2.5)
    for s in (-1, 1):
        dz.ellipse(cx + s * 70, 412, 38, 46, ORGANE, NAVY, 3)
    dz.ellipse(cx, 140, 62, 48, (250, 236, 180), NAVY, 3)
    for s in (-1, 1):
        dz.ellipse(cx + s * 52, 198, 14, 28, (225, 190, 210), NAVY, 2.5, angle=s * 20)
    dz.ellipse(cx, 222, 34, 24, (225, 170, 150), NAVY, 3)
    dz.rect(cx - 22, 246, cx + 22, 470, CHAIR, NAVY, 3, rayon=22)
    dz.ligne((cx, 188), (cx, 466), (200, 90, 60), 4)


def s_appareils():
    dz = Dessin(600)
    mx, fx = 280, 830
    appareil_masculin(dz, mx)
    appareil_feminin(dz, fx, 190)
    dz.ligne((555, 40), (555, 520), GRIS_CLAIR, 2, tirets=8)
    # Légendes de l'appareil masculin.
    dz.legende((mx - 121, 305), (130, 300), 'spermiducte', NAVY, 17, 'rm')
    dz.legende((mx - 80, 420), (100, 400), 'testicule', NAVY, 17, 'rm')
    dz.legende((mx - 110, 450), (100, 490), 'bourses', NAVY, 17, 'rm')
    dz.legende((mx + 50, 125), (420, 110), 'vessie', NAVY, 17, 'lm')
    dz.legende((mx + 56, 190), (420, 170), 'vésicule\nséminale', NAVY, 17, 'lm')
    dz.legende((mx + 30, 230), (420, 235), 'prostate', NAVY, 17, 'lm')
    dz.legende((mx, 320), (420, 300), 'urètre', NAVY, 17, 'lm')
    dz.legende((mx + 18, 462), (420, 505), 'pénis', NAVY, 17, 'lm')
    # Légendes de l'appareil féminin.
    dz.legende((fx - 150, 160), (640, 95), 'trompe', NAVY, 17, 'rm')
    dz.legende((fx - 160, 236), (640, 300), 'ovaire', NAVY, 17, 'rm')
    dz.legende((fx + 60, 230), (960, 300), 'utérus', NAVY, 17, 'lm')
    dz.legende((fx + 28, 340), (960, 360), 'col de l’utérus', NAVY, 17, 'lm')
    dz.legende((fx + 20, 410), (960, 420), 'vagin', NAVY, 17, 'lm')
    dz.legende((fx, 470), (960, 480), 'vulve', NAVY, 17, 'lm')
    dz.texte(mx, 545, 'Appareil reproducteur masculin', NAVY, 18, gras=True, ancre='mm')
    dz.texte(fx, 545, 'Appareil reproducteur féminin', NAVY, 18, gras=True, ancre='mm')
    dz.texte(555, 580, 'Schémas simplifiés, vus de face', GRIS_FONCE, 16, ancre='mm')
    return dz


def s_cycle():
    dz = Dessin(640)
    x0, x1 = 190, 1040
    w = (x1 - x0) / 28

    def xj(j):  # centre du jour j
        return x0 + (j - 0.5) * w

    # Repère de l'ovulation, sur toute la hauteur.
    dz.ligne((xj(14), 50), (xj(14), 545), GRIS, 2, tirets=7)
    # Règles.
    dz.texte(170, 85, 'règles', NAVY, 17, ancre='rm')
    dz.rect(x0, 70, x0 + 5 * w, 100, (205, 45, 55), None, rayon=6)
    # Muqueuse de l'utérus : mince après les règles, de plus en plus épaisse ensuite.
    dz.texte(170, 180, 'muqueuse\nde l’utérus', NAVY, 17, ancre='rm')

    def epaisseur(j):
        if j <= 5:
            return 0.55 - 0.4 * (j / 5)
        if j <= 14:
            return 0.15 + 0.45 * (j - 5) / 9
        return 0.6 + 0.4 * (j - 14) / 14

    pts = [(x0 + t * w, 230 - 100 * epaisseur(t)) for t in [i / 4 for i in range(0, 113)]]
    dz.poly(pts + [(x1, 230), (x0, 230)], (238, 160, 160), None)
    dz.polyligne(pts, (180, 80, 90), 2)
    dz.ligne((x0, 230), (x1, 230), NAVY, 2)
    # Ovaire : ovulation vers le 14e jour.
    dz.texte(170, 280, 'ovaire', NAVY, 17, ancre='rm')
    dz.ellipse(xj(14), 280, 34, 20, (245, 215, 170), NAVY, 2.5)
    dz.cercle(xj(14) + 44, 262, 9, (250, 240, 200), NAVY, 2)
    dz.fleche((xj(14) + 22, 272), (xj(14) + 36, 266), NAVY, 2, 8)
    dz.texte(xj(14) + 62, 262, 'ovulation : l’ovaire libère un ovule', NAVY, 16, ancre='lm')
    # Courbe de température du matin.
    dz.texte(170, 430, 'température\ndu matin', NAVY, 17, ancre='rm')

    def yt(t):
        return 520 - (t - 36.3) / 0.9 * 180

    for t, lib in ((36.5, '36,5 °C'), (37.0, '37 °C')):
        dz.ligne((x0, yt(t)), (x1, yt(t)), GRIS_CLAIR, 1.5)
        dz.texte(x0 - 6, yt(t), lib, GRIS_FONCE, 14, ancre='rm')
    temps = [36.55, 36.5, 36.6, 36.5, 36.55, 36.6, 36.5, 36.55, 36.5, 36.6, 36.55, 36.5, 36.55,
             36.4, 36.95, 37.0, 37.05, 37.0, 36.95, 37.0, 37.05, 37.0, 37.0, 36.95, 37.05, 37.0, 36.9, 36.6]
    pts = [(xj(j + 1), yt(t)) for j, t in enumerate(temps)]
    dz.polyligne(pts, BLEU, 3)
    for p in pts:
        dz.cercle(*p, 4.5, BLEU, BLANC, 1.5)
    dz.texte(xj(21), yt(37.0) - 28, 'plus haute après l’ovulation', BLEU, 16, ancre='mm')
    # Axe des jours.
    dz.ligne((x0, 545), (x1, 545), NAVY, 2)
    for j in (1, 5, 10, 14, 20, 28):
        dz.ligne((xj(j), 545), (xj(j), 553), NAVY, 2)
        dz.texte(xj(j), 568, str(j), NAVY, 15, ancre='mm')
    dz.texte((x0 + x1) / 2, 605, 'jours du cycle (cycle de 28 jours)', NAVY, 17, ancre='mm')
    return dz


# --- Leçon 191 : fécondation, grossesse ---------------------------------------

def spermatozoide(dz, x, y, angle=-90, k=1.0):
    """Petite tête ovale et flagelle ondulé, nageant dans la direction `angle` (degrés)."""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    queue = [(x - ux * t * k + nx * 3 * math.sin(t / 3) * k, y - uy * t * k + ny * 3 * math.sin(t / 3) * k)
             for t in range(4, 30, 2)]
    dz.polyligne(queue, (90, 90, 120), 1.5)
    dz.ellipse(x, y, 5 * k, 3.5 * k, (90, 90, 120), None, angle=angle)


def amas(dz, x, y, n, r=15):
    """Embryon aux premières divisions : n cellules dans une enveloppe."""
    dz.cercle(x, y, r, (252, 240, 210), NAVY, 2)
    if n == 1:
        dz.cercle(x, y, r * 0.35, (200, 140, 60), None)
        return
    pos = {2: [(-0.4, 0), (0.4, 0)],
           4: [(-0.38, -0.38), (0.38, -0.38), (-0.38, 0.38), (0.38, 0.38)],
           8: [(0.48 * math.cos(t), 0.48 * math.sin(t)) for t in [i * math.pi / 4 for i in range(8)]]}[n]
    rc = r * (0.5 if n == 2 else 0.4 if n == 4 else 0.28)
    for dx, dy in pos:
        dz.cercle(x + dx * r, y + dy * r, rc, (245, 215, 160), (190, 150, 90), 1.5)


def s_fecondation():
    dz = Dessin(720)
    cx, cy, k = 520, 210, 1.7

    def P(dx, dy):
        return (cx + k * dx, cy + k * dy)

    appareil_feminin(dz, cx, cy, k, e_trompe=16)
    # 1. Trajet des spermatozoïdes : vagin → col → utérus → trompe.
    for (dx, dy, ang) in ((-6, 250, -90), (6, 215, -95), (-4, 180, -85), (2, 140, -90),
                          (4, 95, -85), (12, 55, -70), (26, 20, -50), (56, -4, -20), (100, -22, -15)):
        spermatozoide(dz, *P(dx, dy), ang)
    # 2. Ovulation.
    ov = P(150, 35)
    dz.cercle(ov[0] + 52, ov[1] - 4, 9, (252, 240, 210), NAVY, 2)
    # 3. Fécondation, puis divisions pendant la descente de la trompe.
    fec = P(168, -25)
    dz.cercle(*fec, 13, (252, 240, 210), ROUGE, 3)
    dz.cercle(*fec, 4.5, (200, 140, 60), None)
    for (dx, dy, n) in ((140, -30, 2), (112, -25, 4), (86, -14, 8)):
        amas(dz, *P(dx, dy), n, 12)
    # 4. Arrivée dans l'utérus et nidation dans sa paroi.
    amas(dz, *P(8, 14), 8, 13)
    nid = P(26, 40)
    dz.cercle(nid[0] + 6, nid[1], 12, (245, 200, 120), (190, 120, 60), 2.5)
    # Légendes des organes (à gauche).
    dz.legende(P(-150, -30), (170, 90), 'trompe', NAVY, 17, 'rm')
    dz.legende(P(-165, 40), (170, 300), 'ovaire', NAVY, 17, 'rm')
    dz.legende(P(-60, 50), (170, 400), 'utérus', NAVY, 17, 'rm')
    dz.legende(P(-20, 240), (170, 620), 'vagin', NAVY, 17, 'rm')
    # Étapes (à droite).
    dz.legende((ov[0] + 60, ov[1] - 4), (880, 300), '2. ovulation : l’ovaire\nlibère un ovule', NAVY, 16, 'lm')
    dz.legende(fec, (880, 60), '3. fécondation : un\nspermatozoïde entre\ndans l’ovule → cellule-œuf', ROUGE, 16, 'lm')
    dz.legende(P(112, -25), (880, 170), '4. divisions (2, 4, 8\ncellules…) pendant la\ndescente de la trompe', NAVY, 16, 'lm')
    dz.legende((nid[0] + 16, nid[1] + 4), (880, 420), '5. nidation dans la paroi\nde l’utérus, vers le\n7e jour', NAVY, 16, 'lm')
    dz.legende(P(8, 140), (880, 560), '1. les spermatozoïdes\nremontent le vagin,\nl’utérus et la trompe', GRIS_FONCE, 16, 'lm')
    return dz


def s_foetus():
    dz = Dessin(640)
    cx, cy = 540, 290
    # Paroi musclée de l'utérus, col fermé en bas.
    dz.rect(cx - 32, 500, cx + 32, 600, MUSCLE, NAVY, 3)
    dz.ellipse(cx, cy, 255, 240, MUSCLE, NAVY, 3)
    dz.rect(cx - 29, 520, cx + 29, 598, MUSCLE, None)
    dz.ligne((cx, 540), (cx, 598), (180, 100, 100), 3)
    # Amnios et liquide amniotique.
    dz.ellipse(cx, cy, 200, 186, (208, 228, 246), (110, 140, 200), 3)
    # Placenta collé à la paroi, en haut à gauche.
    pla = (cx - 150, cy - 152)
    dz.ellipse(*pla, 92, 38, (165, 55, 75), NAVY, 3, angle=-42)
    # Fœtus recroquevillé, tête en bas, dos vers la droite, visage vers la gauche.
    peau, trait = (246, 208, 188), NAVY
    dz.ellipse(cx + 40, cy - 30, 78, 118, peau, trait, 3, angle=-28)          # tronc
    dz.ellipse(cx + 5, cy - 120, 62, 32, peau, trait, 3, angle=-20)           # cuisse repliée
    dz.ellipse(cx - 40, cy - 70, 22, 58, peau, trait, 3, angle=15)            # jambe
    dz.ellipse(cx - 52, cy - 18, 28, 14, peau, trait, 3, angle=10)            # pied
    tete = (cx - 30, cy + 110)
    dz.cercle(*tete, 66, peau, trait, 3)
    dz.ellipse(cx - 10, cy + 20, 18, 52, peau, trait, 3, angle=-35)           # bras devant le visage
    dz.arc(tete[0] - 30, tete[1] - 4, 10, 20, 160, trait, 2)                    # œil fermé
    dz.arc(tete[0] + 36, tete[1] - 6, 12, -80, 80, trait, 2)                    # oreille
    # Cordon ombilical : du ventre (côté gauche du tronc) au placenta.
    a, b = (cx - 8, cy - 40), (pla[0] + 20, pla[1] + 20)
    cordon = []
    for i in range(41):
        t = i / 40
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        x += -26 * math.sin(t * math.pi) + 5 * math.sin(t * 30)
        cordon.append((x, y))
    dz.polyligne(cordon, NAVY, 10)
    dz.polyligne(cordon, (190, 200, 228), 6)
    # Légendes.
    dz.legende((pla[0] - 40, pla[1] - 20), (210, 60), 'placenta', NAVY, 17, 'rm')
    dz.legende(cordon[24], (210, 170), 'cordon ombilical', NAVY, 17, 'rm')
    dz.legende(sur_ellipse(cx, cy, 228, 213, 180), (210, 280), 'paroi musclée\nde l’utérus', NAVY, 17, 'rm')
    dz.legende((cx - 150, cy + 60), (210, 390), 'liquide\namniotique', NAVY, 17, 'rm')
    dz.legende((cx + 12, 590), (210, 520), 'col de l’utérus\n(fermé)', NAVY, 17, 'rm')
    dz.legende(sur_ellipse(cx, cy, 200, 186, -30), (850, 120), 'amnios\n(poche des eaux)', NAVY, 17, 'lm')
    dz.legende((cx + 70, cy - 40), (850, 330), 'fœtus', NAVY, 17, 'lm')
    return dz


# --- Leçon 193 : hérédité ------------------------------------------------------

def personne(dz, x, y, homme, atteint, num):
    c = 25
    fond = NAVY if atteint else BLANC
    if homme:
        dz.rect(x - c, y - c, x + c, y + c, fond, NAVY, 3)
    else:
        dz.cercle(x, y, c, fond, NAVY, 3)
    dz.texte(x, y + c + 16, num, GRIS_FONCE, 15, ancre='mm')


def s_arbre():
    dz = Dessin(540)
    yI, yII, yIII = 90, 250, 410
    # Génération I.
    dz.ligne((355, yI), (425, yI), NAVY, 3)
    dz.ligne((390, yI), (390, 170), NAVY, 3)
    dz.ligne((300, 170), (480, 170), NAVY, 3)
    personne(dz, 330, yI, True, True, '1')
    personne(dz, 450, yI, False, False, '2')
    # Génération II.
    dz.ligne((300, 170), (300, yII - 25), NAVY, 3)
    dz.ligne((480, 170), (480, yII - 25), NAVY, 3)
    dz.ligne((505, yII), (655, yII), NAVY, 3)
    dz.ligne((580, yII), (580, 330), NAVY, 3)
    dz.ligne((460, 330), (700, 330), NAVY, 3)
    personne(dz, 300, yII, True, False, '1')
    personne(dz, 480, yII, False, False, '2')
    personne(dz, 680, yII, True, False, '3')
    # Génération III.
    for x in (460, 580, 700):
        dz.ligne((x, 330), (x, yIII - 25), NAVY, 3)
    personne(dz, 460, yIII, False, True, '1')
    personne(dz, 580, yIII, True, False, '2')
    personne(dz, 700, yIII, False, False, '3')
    for y, g in ((yI, 'I'), (yII, 'II'), (yIII, 'III')):
        dz.texte(150, y, g, NAVY, 22, gras=True, ancre='mm')
    dz.texte(150, 30, 'Générations', GRIS_FONCE, 15, ancre='mm')
    # Légende.
    dz.rect(840, 70, 880, 110, BLANC, NAVY, 3)
    dz.texte(895, 90, 'homme', NAVY, 17, ancre='lm')
    dz.cercle(860, 145, 20, BLANC, NAVY, 3)
    dz.texte(895, 145, 'femme', NAVY, 17, ancre='lm')
    dz.rect(840, 180, 880, 220, NAVY, NAVY, 3)
    dz.cercle(860, 255, 20, NAVY, NAVY, 3)
    dz.texte(895, 218, 'personne\nalbinos', NAVY, 17, ancre='lm')
    dz.texte(555, 505, 'II-2 et II-3 ne sont pas albinos, mais leur fille III-1 l’est :\n'
                       'le caractère était caché chez ses parents.', NAVY, 17, ancre='mm')
    return dz


def vache(dz, x, y, k, robe, nom=None):
    """Vache stylisée, tournée vers la droite ; (x, y) = centre du corps."""
    contour = NAVY
    for dx in (-52, -28, 18, 40):
        dz.rect(x + dx * k, y + 18 * k, x + (dx + 11) * k, y + 62 * k, robe, contour, 2.5)
    dz.ligne((x - 70 * k, y - 18 * k), (x - 86 * k, y + 30 * k), contour, 3)
    dz.rect(x - 72 * k, y - 32 * k, x + 58 * k, y + 28 * k, robe, contour, 3, rayon=22 * k)
    dz.ligne((x + 66 * k, y - 40 * k), (x + 60 * k, y - 54 * k), contour, 3)
    dz.ligne((x + 88 * k, y - 40 * k), (x + 94 * k, y - 54 * k), contour, 3)
    dz.rect(x + 50 * k, y - 44 * k, x + 102 * k, y - 2 * k, robe, contour, 3, rayon=12 * k)
    oeil_c = BLANC if robe[0] < 100 else NAVY
    dz.point(x + 84 * k, y - 28 * k, 3.5 * k, oeil_c)
    if nom:
        dz.texte(x + 10 * k, y + 82 * k, nom, NAVY, 16, ancre='mm')


def cellule(dz, x, y, r, noyau=None):
    dz.cercle(x, y, r, (252, 244, 220), NAVY, 2.5)
    if noyau:
        dz.cercle(x, y, r * 0.32, noyau, NAVY, 2)


def s_transfert_noyau():
    dz = Dessin(580)
    noir, blanc_robe, roux = (45, 45, 50), (250, 250, 250), (176, 112, 64)
    n_noir, n_blanc = (60, 60, 80), ORANGE
    vache(dz, 110, 105, 0.85, noir, 'vache noire')
    vache(dz, 110, 335, 0.85, blanc_robe, 'vache blanche')
    dz.fleche((200, 105), (275, 105), NAVY, 3, 14)
    cellule(dz, 325, 105, 42, n_noir)
    dz.texte(325, 40, 'son ovule', NAVY, 16, ancre='mm')
    dz.fleche((380, 105), (480, 105), NAVY, 3, 14)
    dz.texte(430, 140, 'on retire\nson noyau', GRIS_FONCE, 15, ancre='mm')
    cellule(dz, 530, 105, 42)
    dz.cercle(530, 40, 12, n_noir, NAVY, 2)
    dz.ligne((518, 28), (542, 52), ROUGE, 3)
    dz.ligne((518, 52), (542, 28), ROUGE, 3)
    dz.texte(530, 170, 'ovule\nsans noyau', NAVY, 15, ancre='mm')
    dz.fleche((200, 335), (275, 335), NAVY, 3, 14)
    cellule(dz, 325, 335, 30, n_blanc)
    dz.texte(325, 270, 'une de ses cellules', NAVY, 16, ancre='mm')
    dz.fleche((370, 335), (490, 335), NAVY, 3, 14)
    dz.texte(430, 370, 'on prélève\nson noyau', GRIS_FONCE, 15, ancre='mm')
    dz.cercle(530, 335, 13, n_blanc, NAVY, 2)
    dz.texte(530, 370, 'noyau', NAVY, 15, ancre='mm')
    # Réunion de l'ovule sans noyau et du noyau de la vache blanche.
    dz.fleche((575, 125), (665, 195), NAVY, 3, 14)
    dz.fleche((550, 320), (665, 250), NAVY, 3, 14)
    cellule(dz, 710, 222, 42, n_blanc)
    dz.texte(710, 290, 'ovule + noyau\nde la vache blanche', NAVY, 15, ancre='mm')
    dz.fleche((760, 222), (830, 222), NAVY, 3, 14)
    vache(dz, 920, 210, 0.85, roux)
    dz.texte(940, 120, 'placé dans l’utérus\nd’une vache porteuse', NAVY, 15, ancre='mm')
    dz.fleche((930, 290), (930, 365), NAVY, 3, 14)
    vache(dz, 920, 420, 0.6, blanc_robe)
    dz.texte(930, 520, 'naissance d’un veau blanc,\ncomme la vache qui a donné le noyau', VERT, 16, gras=True, ancre='mm')
    return dz


# --- Leçon 194 : microbes -------------------------------------------------------

def s_bacteries():
    dz = Dessin(340)
    violet, bord = (130, 80, 170), (80, 45, 120)
    panneaux = ['coques\nisolés', 'staphylocoques\n(en amas)', 'streptocoques\n(en chaînette)',
                'bacilles\n(en bâtonnet)', 'vibrions\n(en virgule)']
    for i, nom in enumerate(panneaux):
        x0 = 12 + i * 219
        dz.rect(x0, 20, x0 + 207, 200, (246, 242, 250), GRIS_CLAIR, 2, rayon=12)
        dz.texte(x0 + 103, 240, nom, NAVY, 17, gras=True, ancre='mm')
    # Coques isolés.
    for x, y in ((60, 70), (150, 60), (100, 120), (175, 150), (55, 165)):
        dz.cercle(x, y, 11, violet, bord, 2)
    # Staphylocoques : grappe.
    rnd = random.Random(5)
    centres = []
    for _ in range(400):
        a, d = rnd.uniform(0, 2 * math.pi), 48 * math.sqrt(rnd.random())
        p = (334 + d * math.cos(a), 110 + d * math.sin(a))
        if all(math.dist(p, q) > 19 for q in centres):
            centres.append(p)
    for p in centres:
        dz.cercle(*p, 10, violet, bord, 2)
    # Streptocoques : chaînette de coques qui se touchent.
    for j in range(8):
        t = j / 7
        dz.cercle(480 + 130 * t, 140 - 70 * t + 18 * math.sin(t * math.pi * 1.6), 11, violet, bord, 2)
    # Bacilles : bâtonnets à bouts arrondis.
    for (x, y, ang) in ((720, 60, 20), (800, 70, -30), (700, 140, -60), (780, 150, 10), (850, 120, 70)):
        a = math.radians(ang)
        dx, dy = 22 * math.cos(a), 22 * math.sin(a)
        dz.ligne((x - dx, y - dy), (x + dx, y + dy), bord, 17)
        dz.ligne((x - dx, y - dy), (x + dx, y + dy), violet, 13)
        dz.cercle(x - dx, y - dy, 8.5, violet, None)
        dz.cercle(x + dx, y + dy, 8.5, violet, None)
    # Vibrions : virgules avec un flagelle.
    for (x, y, rot) in ((935, 70, 0), (1020, 100, 60), (960, 150, -40)):
        # Corps courbe tracé le long d'un arc (ligne médiane de rayon 18), bouts arrondis.
        arc = [(x + 18 * math.cos(math.radians(a)), y + 18 * math.sin(math.radians(a)))
               for a in range(200 + rot, 311 + rot, 10)]
        dz.polyligne(arc, violet, 11)
        for p in (arc[0], arc[-1]):
            dz.cercle(*p, 5.5, violet, None)
        bout = arc[-1]
        dz.polyligne([(bout[0] + k * 3, bout[1] + 4 * math.sin(k)) for k in range(9)], bord, 1.5)
    dz.texte(555, 312, 'Bactéries vues au microscope (environ × 1 000) ; une bactérie mesure de 1 à 10 µm.',
             GRIS_FONCE, 16, ancre='mm')
    return dz


def s_proliferation():
    dz = Dessin(620)
    x0, x1, y0, y1 = 170, 1020, 520, 70     # cadre du graphique (y0 = axe horizontal)

    def X(h):
        return x0 + h / 6 * (x1 - x0)

    def Y(n):
        return y0 - n / 45000 * (y0 - y1)

    for n in range(10000, 45000, 10000):
        dz.ligne((x0, Y(n)), (x1, Y(n)), GRIS_CLAIR, 1.5)
        dz.texte(x0 - 10, Y(n), f'{n:,}'.replace(',', ' '), GRIS_FONCE, 15, ancre='rm')
    dz.texte(x0 - 10, y0, '0', GRIS_FONCE, 15, ancre='rm')
    dz.ligne((x0, y0), (x1 + 10, y0), NAVY, 2)
    dz.ligne((x0, y0), (x0, y1 - 15), NAVY, 2)
    for h in range(7):
        dz.ligne((X(h), y0), (X(h), y0 + 8), NAVY, 2)
        dz.texte(X(h), y0 + 22, f'{h} h', NAVY, 15, ancre='mm')
    pts = [(X(i / 2), Y(10 * 2 ** i)) for i in range(13)]
    dz.polyligne(pts, BLEU, 3)
    for p in pts:
        dz.cercle(*p, 5, BLEU, BLANC, 2)
    dz.legende(pts[6], (X(3), Y(12000)), 'après 3 h : 640', NAVY, 16, 'mb')
    dz.legende(pts[12], (X(5.2), Y(40960)), 'après 6 h : 40 960', NAVY, 16, 'rm')
    dz.texte(x0, 40, 'nombre de bactéries', NAVY, 16, ancre='lm')
    dz.texte((x0 + x1) / 2, 570, 'temps (en heures)', NAVY, 16, ancre='mm')
    dz.texte((x0 + x1) / 2, 602, '10 bactéries au départ ; leur nombre double toutes les 30 minutes',
             GRIS_FONCE, 15, ancre='mm')
    return dz


# --- Leçon 195 : volcan ----------------------------------------------------------

def s_volcan():
    dz = Dessin(660)
    sol = 330
    couches = [(226, 206, 160), (205, 178, 128), (232, 216, 180), (190, 160, 118)]
    for i, (a, b) in enumerate(((sol, 400), (400, 470), (470, 540), (540, 660))):
        dz.rect(0, a, 1110, b, couches[i], None)
    # Chambre magmatique, cheminée principale et cheminée secondaire.
    dz.ellipse(555, 575, 160, 55, MAGMA, NAVY, 3)
    # Cône : couches de lave et de cendres parallèles aux pentes.
    gauche, droite, sommet_g, sommet_d = (220, sol), (890, sol), (512, 112), (598, 112)
    dz.poly([gauche, sommet_g, (535, 132), (575, 132), sommet_d, droite], (196, 186, 172), NAVY, 3)
    for k in range(1, 6):
        t = (525 - 220 - 52 * k) / (512 - 220)
        dz.ligne((220 + 52 * k, sol), (525, sol - t * (sol - 112)), (120, 108, 104), 6)
        t = (890 - 52 * k - 585) / (890 - 598)
        dz.ligne((890 - 52 * k, sol), (585, sol - t * (sol - 112)), (120, 108, 104), 6)
    dz.poly([(538, 530), (538, 130), (572, 130), (572, 530)], MAGMA)
    # Cheminée secondaire jusqu'à un petit cône sur le flanc droit.
    xf = 730
    yf = sol - (890 - xf) / (890 - 598) * (sol - 112)
    dz.poly([(572, 300), (572, 330), (xf + 8, yf + 10), (xf - 6, yf - 6)], MAGMA)
    dz.poly([(xf - 24, yf + 6), (xf + 2, yf - 22), (xf + 24, yf + 14)], (196, 186, 172), NAVY, 2.5)
    dz.ligne((xf - 2, yf + 4), (xf + 4, yf - 18), MAGMA, 8)
    dz.ligne((538, 130), (538, 528), NAVY, 2)
    dz.ligne((572, 130), (572, 300), NAVY, 2)
    dz.ligne((572, 330), (572, 528), NAVY, 2)
    # Coulée de lave sur le flanc gauche, jusqu'au pied du volcan.
    dz.poly([(514, 110), (520, 128), (232, sol - 2), (60, sol - 2), (60, sol - 16), (226, sol - 16)],
            (240, 120, 40), (190, 70, 30), 2)
    # Panache de cendres et de gaz.
    for (x, y, r) in ((555, 70, 34), (520, 52, 28), (592, 48, 30), (560, 28, 26), (630, 30, 22), (490, 30, 20)):
        dz.cercle(x, y, r, (150, 150, 160), None)
    for (x, y) in ((470, 70), (650, 75), (450, 100), (680, 100)):
        dz.point(x, y, 5, (60, 50, 50))
    # Légendes.
    dz.legende((150, sol - 10), (120, 250), 'coulée de lave', NAVY, 17, 'mb')
    dz.legende((360, 240), (230, 160), 'cône : couches de\nlave et de cendres', NAVY, 17, 'rm')
    dz.legende((555, 128), (380, 120), 'cratère', NAVY, 17, 'rm')
    dz.legende((625, 40), (760, 40), 'panache de cendres et de gaz,\nprojections (bombes)', NAVY, 17, 'lm')
    dz.legende((xf + 6, yf - 8), (840, 150), 'cheminée secondaire\net petit cône', NAVY, 17, 'lm')
    dz.legende((572, 440), (760, 430), 'cheminée', NAVY, 17, 'lm')
    dz.legende((700, 590), (780, 625), 'chambre magmatique (magma)', NAVY, 17, 'lm')
    dz.texte(40, 470, 'roches de l’écorce terrestre', NAVY, 16, ancre='lm')
    return dz


# --- Leçon 196 : textures des roches ---------------------------------------------

def vue_microscope(dz, cx, cy, r, dessiner):
    """Dessine dans un disque (champ du microscope) : `dessiner(draw, k)` reçoit un
    ImageDraw en coordonnées locales agrandies et la fonction de conversion k(x, y)."""
    taille = 2 * r * S
    calque = Image.new('RGB', (taille, taille), BLANC)
    d = ImageDraw.Draw(calque)

    def k(x, y):  # coordonnées finales → coordonnées du calque
        return ((x - (cx - r)) * S, (y - (cy - r)) * S)

    dessiner(d, k)
    masque = Image.new('L', (taille, taille), 0)
    ImageDraw.Draw(masque).ellipse([0, 0, taille - 1, taille - 1], fill=255)
    dz.img.paste(calque, (int((cx - r) * S), int((cy - r) * S)), masque)
    dz.cercle(cx, cy, r, None, NAVY, 3)


def s_textures():
    dz = Dessin(600)
    r = 205
    # Granite : grille de sommets décalés → cristaux jointifs.
    gx, gy = 330, 260
    pas = 44
    rnd = random.Random(11)
    n = int(2 * r / pas) + 3
    som = [[(gx - r - pas + i * pas + rnd.uniform(-14, 14), gy - r - pas + j * pas + rnd.uniform(-14, 14))
            for j in range(n)] for i in range(n)]
    cellules = []
    for i in range(n - 1):
        for j in range(n - 1):
            q = [som[i][j], som[i + 1][j], som[i + 1][j + 1], som[i][j + 1]]
            c = (sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4)
            t = rnd.random()
            cellules.append([q, c, 'quartz' if t < 0.32 else 'feldspath' if t < 0.75 else 'mica'])
    cibles = {'quartz': (gx - 120, gy - 90), 'feldspath': (gx - 150, gy + 10), 'mica': (gx - 110, gy + 110)}
    choisies = {}
    for nom, cible in cibles.items():
        cel = min(cellules, key=lambda c: math.dist(c[1], cible))
        cel[2] = nom
        choisies[nom] = cel[1]
    couleurs = {'quartz': (226, 230, 238), 'feldspath': (240, 204, 182), 'mica': (64, 52, 46)}

    def granite(d, k):
        for q, c, nom in cellules:
            d.polygon([k(*p) for p in q], fill=couleurs[nom], outline=None)
            d.line([k(*p) for p in q + [q[0]]], fill=(90, 90, 100), width=2 * S // 2 + 1)
            if nom == 'mica':
                for o in (-8, 0, 8):
                    d.line([k(c[0] - 12, c[1] + o - 6), k(c[0] + 12, c[1] + o + 6)], fill=(120, 105, 90), width=S)

    vue_microscope(dz, gx, gy, r, granite)
    dz.legende(choisies['quartz'], (100, 130), 'quartz', NAVY, 17, 'rm')
    dz.legende(choisies['feldspath'], (100, 270), 'feldspath', NAVY, 17, 'rm')
    dz.legende(choisies['mica'], (100, 400), 'mica', NAVY, 17, 'rm')
    dz.texte(gx, 500, 'Granite : texture grenue', NAVY, 18, gras=True, ancre='mm')
    dz.texte(gx, 528, 'cristaux jointifs, refroidi lentement en profondeur', GRIS_FONCE, 16, ancre='mm')
    # Basalte : verre, microlites en bâtonnets, quelques phénocristaux.
    bx, by = 790, 260
    rnd = random.Random(21)
    phenos = [(bx - 80, by - 60, 46, (150, 170, 90)), (bx + 90, by + 40, 40, (150, 170, 90)),
              (bx - 30, by + 110, 34, (235, 235, 228)), (bx + 60, by - 120, 30, (150, 170, 90))]
    microlites = []
    for _ in range(170):
        x, y = bx + rnd.uniform(-r, r), by + rnd.uniform(-r, r)
        a = rnd.uniform(0, math.pi)
        lg = rnd.uniform(9, 16)
        microlites.append(((x - lg * math.cos(a), y - lg * math.sin(a)), (x + lg * math.cos(a), y + lg * math.sin(a))))
    verre = (bx + 140, by + 130)

    def basalte(d, k):
        d.rectangle([0, 0, 2 * r * S, 2 * r * S], fill=(212, 196, 164))
        for a, b in microlites:
            if math.dist(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), verre) < 26:
                continue  # garder un coin de verre visible pour la légende
            d.line([k(*a), k(*b)], fill=(250, 250, 244), width=4 * S)
            d.line([k(*a), k(*b)], fill=(150, 140, 120), width=1)
        for x, y, t, c in phenos:
            pts = [(x + t * math.cos(math.radians(30 + 60 * i)) * (1 if i % 3 else 0.8),
                    y + t * 0.8 * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
            d.polygon([k(*p) for p in pts], fill=c, outline=None)
            d.line([k(*p) for p in pts + [pts[0]]], fill=(70, 80, 60), width=2 * S)
            d.line([k(x - t * 0.5, y - t * 0.2), k(x + t * 0.4, y + t * 0.3)], fill=(90, 100, 70), width=S)

    vue_microscope(dz, bx, by, r, basalte)
    dz.legende((bx + 60, by - 120), (1010, 110), 'phéno-\ncristal', NAVY, 17, 'lm')
    m = min(microlites, key=lambda s: math.dist(((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2),
                                                 (bx + 150, by - 20)))
    dz.legende(((m[0][0] + m[1][0]) / 2, (m[0][1] + m[1][1]) / 2), (1010, 250), 'microlite', NAVY, 17, 'lm')
    dz.legende(verre, (1010, 400), 'verre', NAVY, 17, 'lm')
    dz.texte(bx, 500, 'Basalte : texture microlitique', NAVY, 18, gras=True, ancre='mm')
    dz.texte(bx, 528, 'refroidi vite en surface', GRIS_FONCE, 16, ancre='mm')
    dz.texte(555, 575, 'Lames minces de roches vues au microscope', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 197 : séismes et globe ------------------------------------------------

def s_faille():
    dz = Dessin(620)
    haut, bas, xg, xd = 160, 580, 60, 1050

    def xf(y):
        return 430 + (y - haut) * 290 / 420

    teintes = [(226, 206, 160), (200, 170, 120), (236, 222, 190), (185, 150, 110), (215, 190, 140), (226, 206, 160)]
    g = [160, 240, 320, 400, 480, 580]
    d = [160, 280, 360, 440, 520, 580]
    for i in range(5):
        dz.poly([(xg, g[i]), (xf(g[i]), g[i]), (xf(g[i + 1]), g[i + 1]), (xg, g[i + 1])], teintes[i])
        dz.poly([(xf(d[i]), d[i]), (xd, d[i]), (xd, d[i + 1]), (xf(d[i + 1]), d[i + 1])], teintes[i])
    foyer = (xf(430), 430)
    for rr in (60, 115, 170, 225):
        dz.cercle(*foyer, rr, None, ROUGE, 2.5)
    # On efface ce qui dépasse du bloc de roches.
    dz.rect(0, 0, 1110, haut - 1, BLANC, None)
    dz.rect(0, bas + 1, 1110, 620, BLANC, None)
    dz.rect(0, 0, xg - 1, 620, BLANC, None)
    dz.rect(xd + 1, 0, 1110, 620, BLANC, None)
    dz.rect(xg, haut, xd, bas, None, NAVY, 3)
    dz.ligne((xf(haut), haut), (xf(bas), bas), NAVY, 5)
    # Mouvement des deux blocs le long de la faille.
    ux, uy = 290 / math.hypot(290, 420), 420 / math.hypot(290, 420)
    for (cy_, s) in ((270, -1), (300, 1)):
        p = (xf(cy_) + s * 22 * uy * -1 * -1, cy_)
        a = (p[0] - s * 40 * ux + (-18 if s < 0 else 18), p[1] - s * 40 * uy)
        b = (p[0] + s * 40 * ux + (-18 if s < 0 else 18), p[1] + s * 40 * uy)
        dz.fleche(a, b, NAVY, 3, 14)
    # Foyer, épicentre, maisons.
    epi = (foyer[0], haut)
    dz.ligne(epi, foyer, GRIS_FONCE, 2, tirets=8)
    etoile = [(foyer[0] + (16 if i % 2 == 0 else 7) * math.cos(math.radians(-90 + i * 36)),
               foyer[1] + (16 if i % 2 == 0 else 7) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
    dz.poly(etoile, ROUGE, NAVY, 2)
    dz.point(*epi, 7, ROUGE)
    for x in (520, 700, 760):
        dz.rect(x - 18, haut - 30, x + 18, haut, (240, 236, 226), NAVY, 2)
        dz.poly([(x - 22, haut - 30), (x, haut - 48), (x + 22, haut - 30)], (200, 90, 70), NAVY, 2)
    dz.texte(epi[0], 70, 'épicentre', ROUGE, 18, gras=True, ancre='mm')
    dz.ligne((epi[0], 82), (epi[0], haut - 10), ROUGE, 2)
    dz.legende((xf(190), 190), (300, 110), 'faille', NAVY, 18, 'rm')
    dz.legende((foyer[0] + 14, foyer[1] + 6), (860, 470), 'foyer : rupture\ndes roches', ROUGE, 18, 'lm')
    p_onde = (foyer[0] + 170 * math.cos(math.radians(-25)), foyer[1] + 170 * math.sin(math.radians(-25)))
    dz.legende(p_onde, (870, 240), 'ondes sismiques', NAVY, 18, 'lm')
    dz.texte(555, 605, 'Coupe du sous-sol (les couches de roches sont décalées de part et d’autre de la faille)',
             GRIS_FONCE, 15, ancre='mm')
    return dz


def s_globe():
    dz = Dessin(660)
    cx, cy, R = 330, 340, 270
    r_ext = R * 3470 / 6370     # noyau externe : de 2 900 à 5 100 km de profondeur
    r_int = R * 1270 / 6370     # noyau interne : de 5 100 km au centre
    croute, manteau, n_ext, n_int = (150, 110, 80), (236, 158, 92), (248, 206, 96), (214, 92, 60)
    dz.secteur(cx, cy, R, -90, 90, croute)
    dz.secteur(cx, cy, R - 10, -90, 90, manteau)
    dz.secteur(cx, cy, r_ext, -90, 90, n_ext)
    dz.secteur(cx, cy, r_int, -90, 90, n_int)
    for rr in (R, R - 10, r_ext, r_int):
        dz.arc(cx, cy, rr, -90, 90, NAVY, 2)
    dz.ligne((cx, cy - R), (cx, cy + R), NAVY, 3)
    # Profondeurs, le long du rayon vertical.
    for prof, lib in ((0, 'surface : 0 km'), (2900, '2 900 km'), (5100, '5 100 km'), (6370, 'centre : 6 370 km')):
        y = cy - R + R * prof / 6370
        dz.ligne((cx - 10, y), (cx, y), NAVY, 2)
        dz.texte(cx - 16, y, lib, NAVY, 16, ancre='rm')
    def sur_rayon(rr):
        return (cx + rr * math.cos(math.radians(40)), cy + rr * math.sin(math.radians(40)))
    dz.legende(sur_rayon(30), (640, 470), 'noyau interne ou graine (solide)', NAVY, 17, 'lm')
    dz.legende(sur_rayon(100), (640, 530), 'noyau externe (liquide)', NAVY, 17, 'lm')
    dz.legende(sur_rayon(205), (640, 590), 'manteau (solide)', NAVY, 17, 'lm')
    dz.texte(cx, 635, 'Coupe du globe (rayon ≈ 6 370 km ; croûte dessinée plus épaisse)', GRIS_FONCE, 15, ancre='mm')
    # Zoom sur la surface : croûtes, Moho, lithosphère sur l'asthénosphère.
    pz = (cx + R * math.cos(math.radians(-55)), cy + R * math.sin(math.radians(-55)))
    dz.rect(pz[0] - 10, pz[1] - 10, pz[0] + 10, pz[1] + 10, None, GRIS_FONCE, 2)
    zx1, zy1, zx2, zy2 = 680, 70, 1090, 400
    dz.ligne((pz[0] + 10, pz[1] - 10), (zx1, zy1), GRIS, 1.5, tirets=6)
    dz.ligne((pz[0] + 10, pz[1] + 10), (zx1, zy2), GRIS, 1.5, tirets=6)
    milieu = 880
    dz.rect(zx1, zy1, zx2, zy2, (250, 222, 186), None)                           # asthénosphère
    dz.poly([(zx1, 300), (zx2, 300), (zx2, 200), (milieu + 40, 200), (milieu, 250), (zx1, 250)], manteau)
    dz.poly([(zx1, 120), (milieu, 120), (milieu + 40, 170), (zx2, 170), (zx2, 200), (milieu + 40, 200),
             (milieu, 250), (zx1, 250)], croute)
    dz.rect(zx1, zy1, milieu, 120, (240, 246, 252), None)                       # air
    dz.rect(milieu, zy1, zx2, 130, (240, 246, 252), None)
    dz.poly([(milieu, 130), (zx2, 130), (zx2, 170), (milieu + 40, 170), (milieu, 140)], (190, 214, 240))  # océan
    dz.ligne((zx1, 120), (milieu, 120), NAVY, 2)
    dz.ligne((zx1, 250), (milieu, 250), NAVY, 2, tirets=6)
    dz.ligne((milieu, 250), (milieu + 40, 200), NAVY, 2, tirets=6)
    dz.ligne((milieu + 40, 200), (zx2, 200), NAVY, 2, tirets=6)
    dz.ligne((zx1, 300), (zx2, 300), NAVY, 3)
    dz.rect(zx1, zy1, zx2, zy2, None, NAVY, 2.5)
    dz.texte(780, 180, 'croûte continentale\n(30 à 70 km)', BLANC, 15, ancre='mm')
    dz.texte(985, 150, 'océan', NAVY, 15, ancre='mm')
    dz.texte(985, 186, 'croûte océanique (≈ 7 km)', BLANC, 13, ancre='mm')
    dz.texte(990, 214, 'Moho', NAVY, 14, ancre='mm')
    dz.texte(885, 280, 'haut du manteau, rigide', NAVY, 15, ancre='mm')
    dz.texte(885, 350, 'asthénosphère (plus chaude,\nplus déformable)', NAVY, 15, ancre='mm')
    dz.texte(zx2 - 6, 312, 'base de la lithosphère (≈ 100 km)', NAVY, 13, ancre='rt')
    dz.texte(885, 48, 'Zoom sur la surface (sans échelle)', GRIS_FONCE, 15, ancre='mm')
    dz.texte(885, 425, 'lithosphère = croûte + haut du manteau : rigide,\ndécoupée en plaques', NAVY, 15, ancre='mt')
    return dz


# --- Liste des schémas et manifeste -------------------------------------------

SCHEMAS = [
    (187, 'lecon187_schema1_frottis.png', s_frottis,
     '*[Schéma : frottis sanguin observé au microscope, avec de nombreuses hématies sans noyau, un polynucléaire au noyau lobé, un lymphocyte au gros noyau rond et quelques plaquettes]*',
     'Frottis de sang vu au microscope : de nombreuses hématies sans noyau, un polynucléaire au noyau lobé, un lymphocyte au gros noyau rond et quelques plaquettes, dans le plasma'),
    (187, 'lecon187_schema2_tubes_sang.png', s_tubes_sang,
     '*[Schéma : à gauche, tube de sang sédimenté (hématies au fond, couche blanchâtre de leucocytes et plaquettes, plasma au-dessus) ; à droite, tube de sang coagulé (caillot baignant dans le sérum)]*',
     'À gauche, sang additionné d’anticoagulant et laissé au repos : hématies au fond (≈ 45 %), fine couche de globules blancs et de plaquettes, plasma au-dessus (≈ 55 %) ; à droite, sang frais coagulé : un caillot de fibrine qui retient les cellules baigne dans le sérum'),
    (188, 'lecon188_schema1_coeur.png', s_coeur,
     '*[Schéma : coupe du cœur, avec les deux oreillettes, les deux ventricules, la cloison, les valvules, l’aorte, l’artère pulmonaire, les veines caves et les veines pulmonaires ; flèches du trajet du sang]*',
     'Cœur vu de face : à gauche du dessin, le cœur droit (sang pauvre en dioxygène, en bleu) reçoit les veines caves et envoie le sang dans l’artère pulmonaire ; à droite, le cœur gauche (sang riche en dioxygène, en rouge) reçoit les veines pulmonaires et envoie le sang dans l’aorte'),
    (188, 'lecon188_schema2_double_circulation.png', s_double_circulation,
     '*[Schéma : double circulation, avec le cœur au centre, la petite circulation vers les poumons et la grande circulation vers les organes ; sang riche en dioxygène en rouge, sang pauvre en dioxygène en bleu]*',
     'Double circulation : petite circulation du ventricule droit aux poumons (artère pulmonaire), retour à l’oreillette gauche (veines pulmonaires) ; grande circulation du ventricule gauche aux organes (aorte), retour à l’oreillette droite (veines caves) ; sang riche en dioxygène en rouge, pauvre en bleu'),
    (189, 'lecon189_schema1_tension.png', s_tension,
     '*[Schéma : mesure de la tension artérielle avec un brassard gonflable autour du bras, relié à un manomètre, et un stéthoscope posé au pli du coude]*',
     'Mesure de la tension artérielle : un brassard gonflé avec une poire serre le haut du bras, un manomètre gradué en cm Hg indique la pression, un stéthoscope posé au pli du coude permet d’entendre le passage du sang dans l’artère'),
    (190, 'lecon190_schema1_appareils_reproducteurs.png', s_appareils,
     '*[Schéma : appareils reproducteurs masculin et féminin, vus en coupe simplifiée, avec leurs organes annotés]*',
     'Appareils reproducteurs simplifiés, vus de face : chez l’homme, testicules dans les bourses, spermiductes, vésicules séminales, prostate, urètre et pénis ; chez la femme, ovaires, trompes, utérus et son col, vagin et vulve'),
    (190, 'lecon190_schema2_cycle_menstruel.png', s_cycle,
     '*[Schéma : cycle menstruel de 28 jours sur une frise, avec les règles, la croissance de la muqueuse utérine, l’ovulation vers le 14e jour, et la courbe de température qui monte après l’ovulation]*',
     'Cycle menstruel de 28 jours : règles du 1er au 5e jour, muqueuse de l’utérus qui s’épaissit ensuite, ovulation vers le 14e jour, température du matin plus haute (vers 37 °C) après l’ovulation jusqu’aux règles suivantes'),
    (191, 'lecon191_schema1_fecondation_nidation.png', s_fecondation,
     '*[Schéma : trajet des spermatozoïdes du vagin jusqu’à la trompe, fécondation dans la trompe, divisions de la cellule-œuf pendant sa descente, nidation dans la paroi de l’utérus vers le 7e jour]*',
     'Les spermatozoïdes remontent le vagin, l’utérus puis la trompe ; l’ovule libéré par l’ovaire est fécondé dans la trompe ; la cellule-œuf se divise (2, 4, 8 cellules…) en descendant la trompe, puis l’embryon s’implante dans la paroi de l’utérus vers le 7e jour : c’est la nidation'),
    (191, 'lecon191_schema2_foetus.png', s_foetus,
     '*[Schéma : fœtus dans l’utérus, entouré de l’amnios et du liquide amniotique, relié au placenta par le cordon ombilical]*',
     'Fœtus dans l’utérus, tête en bas : il baigne dans le liquide amniotique, à l’intérieur de l’amnios (la poche des eaux), et il est relié au placenta, collé à la paroi musclée de l’utérus, par le cordon ombilical ; le col de l’utérus est fermé'),
    (193, 'lecon193_schema1_arbre_albinisme.png', s_arbre,
     '*[Schéma : arbre généalogique sur trois générations d’une famille où apparaît l’albinisme, avec carrés pour les hommes, ronds pour les femmes, symboles coloriés pour les personnes albinos]*',
     'Arbre généalogique sur trois générations : le grand-père (I-1) est albinos ; ses enfants ne le sont pas ; sa fille II-2 et son mari II-3, non albinos, ont une fille albinos (III-1) : le caractère était caché chez ses parents'),
    (193, 'lecon193_schema2_transfert_noyau.png', s_transfert_noyau,
     '*[Schéma : expérience de transfert de noyau, ovule de la vache noire privé de son noyau, noyau d’une cellule de la vache blanche introduit, cellule placée dans l’utérus d’une vache porteuse, naissance d’un veau blanc]*',
     'Transfert de noyau : on retire le noyau d’un ovule de vache noire, on y place le noyau d’une cellule de vache blanche, puis on implante la cellule dans l’utérus d’une vache porteuse ; il naît un veau blanc, comme la vache qui a donné le noyau'),
    (194, 'lecon194_schema1_formes_bacteries.png', s_bacteries,
     '*[Schéma : formes des bactéries vues au microscope, coques isolés, staphylocoques en amas, streptocoques en chaînette, bacilles en bâtonnet et vibrions en virgule]*',
     'Formes des bactéries vues au microscope : coques isolés (ronds), staphylocoques en amas, streptocoques en chaînette, bacilles en bâtonnet et vibrions en virgule'),
    (194, 'lecon194_schema2_proliferation.png', s_proliferation,
     '*[Schéma : courbe de prolifération montrant le nombre de bactéries d’une plaie qui augmente très vite en fonction du temps]*',
     'Courbe de prolifération : 10 bactéries déposées dans une plaie, nombre qui double toutes les 30 minutes ; 640 après 3 heures, 40 960 après 6 heures'),
    (195, 'lecon195_schema1_coupe_volcan.png', s_volcan,
     '*[Schéma : coupe d’un volcan, avec la chambre magmatique en profondeur, la cheminée, le cratère au sommet, le cône formé de couches de lave et de cendres, une cheminée secondaire et une coulée de lave]*',
     'Coupe d’un volcan : le magma de la chambre magmatique monte par la cheminée jusqu’au cratère ; le cône est fait de couches de lave et de cendres ; une cheminée secondaire alimente un petit cône ; une coulée de lave descend la pente ; un panache de cendres s’élève du cratère'),
    (196, 'lecon196_schema1_textures.png', s_textures,
     '*[Schéma : à gauche, texture grenue du granite au microscope, cristaux jointifs de quartz, feldspath et mica ; à droite, texture microlitique du basalte, phénocristaux et microlites dans du verre]*',
     'À gauche, granite vu au microscope : texture grenue, cristaux jointifs de quartz, de feldspath et de mica ; à droite, basalte : texture microlitique, quelques phénocristaux et de nombreux microlites dans du verre'),
    (197, 'lecon197_schema1_faille_foyer_epicentre.png', s_faille,
     '*[Schéma : coupe du sous-sol montrant une faille, le foyer en profondeur, l’épicentre à la verticale en surface et les ondes sismiques qui se propagent en cercles]*',
     'Coupe du sous-sol : les roches se sont rompues le long d’une faille ; le foyer est le point de rupture en profondeur, l’épicentre est le point de la surface à sa verticale ; les ondes sismiques partent du foyer dans toutes les directions'),
    (197, 'lecon197_schema2_structure_globe.png', s_globe,
     '*[Schéma : coupe du globe terrestre avec la croûte, le manteau, le noyau externe liquide et le noyau interne solide, les profondeurs (Moho, 2 900 km, 5 100 km, 6 370 km), et la lithosphère sur l’asthénosphère]*',
     'Coupe du globe : croûte, manteau solide jusqu’à 2 900 km, noyau externe liquide jusqu’à 5 100 km, noyau interne solide jusqu’au centre (6 370 km) ; en zoom, croûte continentale (30 à 70 km) et océanique (≈ 7 km), Moho, et lithosphère rigide (≈ 100 km) posée sur l’asthénosphère'),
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
