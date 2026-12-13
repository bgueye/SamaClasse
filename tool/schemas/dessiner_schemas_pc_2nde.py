"""Dessine les 7 schémas des leçons de sciences physiques de Seconde L (266 à 270, 272 et 275).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_pc_2nde.py

Produit dans contenu/schemas_pc_2nde/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin`, la palette et les symboles électriques
    (pile, lampe, interrupteur, appareil, fil) du script des sciences
    physiques de 4ème ; seul le dossier d'enregistrement change ;
  - les longueurs qui ont un sens physique sont calculées, pas placées à
    l'œil : flèche du poids de 4,9 cm avec 1 cm pour 1 N (1 cm = 38 px),
    positions des chronophotographies (écarts constants, en k² ou
    décroissants), répartition 2, 8, 1 des électrons du sodium, graduations
    de l'échelle de pH ;
  - la couleur n'est jamais le seul repère : chaque flèche porte sa lettre,
    chaque zone de pH son nom écrit, chaque borne d'appareil son nom ;
  - les vecteurs sont écrits avec une petite flèche dessinée au-dessus de la
    lettre (le caractère combinant « ⃗ » s'affiche mal dans la police) ;
  - le texte des repères est recopié à l'identique des brouillons ; le script
    vérifie qu'il s'y trouve, car le dépôt refuse un repère introuvable.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT, appareil, fil, interrupteur, lampe, pile)

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / 'contenu' / 'schemas_pc_2nde'
BROUILLONS = RACINE / 'contenu' / 'lecons' / 'seconde_l' / 'sciences-physiques'

CM = 38  # pixels pour 1 cm (environ 96 points par pouce)


class Dessin(base.Dessin):
    """Même toile que pour la 4ème, enregistrée dans le dossier de la Seconde."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


def vecteur(dz, x, y, lettre, c, taille=24):
    """Lettre d'un vecteur, surmontée d'une petite flèche dessinée."""
    dz.texte(x, y, lettre, c, taille, gras=True, ancre='mm')
    dz.fleche((x - 9, y - taille * 0.75), (x + 11, y - taille * 0.75), c, 2, 8)


# --- Leçon 266 : poids d'un objet suspendu à un dynamomètre -----------------------

def s_dynamometre():
    dz = Dessin(640)
    cx = 300
    # Potence.
    dz.rect(150, 30, 450, 44, fond=GRIS_CLAIR, trait=NAVY, e=2.5)
    dz.ligne((cx, 44), (cx, 70), NAVY, 3)
    # Corps du dynamomètre, gradué de 0 à 10 N.
    haut, bas = 70, 300
    dz.rect(cx - 34, haut, cx + 34, bas, fond=BLANC, trait=NAVY, e=3, rayon=8)
    y0, pas = 92, 19  # 0 N en haut, 19 px par newton
    for n in range(0, 11):
        y = y0 + n * pas
        dz.ligne((cx + 6, y), (cx + 22, y), NAVY, 1.5)
        dz.texte(cx + 26, y, str(n), GRIS_FONCE, 13, ancre='lm')
    # Ressort jusqu'à l'index (4,9 N), puis tige et crochet.
    y_index = y0 + 4.9 * pas
    pts = []
    for k in range(0, 15):
        y = haut + 12 + k * (y_index - haut - 12) / 14
        pts.append((cx - 14 if k % 2 else cx + 2, y))
    dz.polyligne(pts, GRIS_FONCE, 2.5)
    dz.ligne((cx - 22, y_index), (cx + 4, y_index), ROUGE, 3)
    dz.ligne((cx - 6, y_index), (cx - 6, bas + 24), NAVY, 3)
    dz.arc(cx - 6, bas + 34, 10, 270, 180 + 360, NAVY, 3)
    # Objet de 500 g, centre de gravité G.
    gx, gy = cx - 6, 400
    dz.ligne((cx - 6, bas + 44), (cx - 6, 350), NAVY, 3)
    dz.rect(gx - 60, 350, gx + 60, 450, fond=BLEU_CLAIR, trait=NAVY, e=3, rayon=6)
    dz.texte(gx + 48, 430, '500 g', NAVY, 17, ancre='rm')
    # Poids : 4,9 cm pour 4,9 N.
    dz.fleche((gx, gy), (gx, gy + 4.9 * CM), ROUGE, 4, 18)
    dz.point(gx, gy, 6, NAVY)
    dz.texte(gx - 14, gy - 4, 'G', NAVY, 22, gras=True, ancre='rm')
    vecteur(dz, gx + 26, gy + 4.9 * CM - 18, 'P', ROUGE)
    dz.texte(cx + 60, y_index, '← index : 4,9 N', ROUGE, 17, ancre='lm')
    # Texte à droite.
    x0 = 560
    dz.texte(x0, 90, 'Poids de l’objet de 500 g :', NAVY, 22, gras=True)
    lignes = ['• point d’application : G', '• direction : la verticale', '• sens : vers le bas',
              '• valeur : P = m × g = 0,5 × 9,8', '   P = 4,9 N']
    for i, l in enumerate(lignes):
        dz.texte(x0, 136 + i * 36, l, NAVY, 20)
    # Échelle, dessinée à sa vraie longueur.
    dz.texte(x0, 360, 'Échelle : 1 cm pour 1 N', GRIS_FONCE, 19)
    dz.ligne((x0, 400), (x0 + CM, 400), NAVY, 3)
    for x in (x0, x0 + CM):
        dz.ligne((x, 392), (x, 408), NAVY, 2)
    dz.texte(x0 + CM + 12, 400, '1 N', GRIS_FONCE, 17, ancre='lm')
    dz.texte(x0, 440, 'La flèche du poids mesure donc 4,9 cm.', GRIS_FONCE, 19)
    return dz


# --- Leçon 267 : livre posé sur une table --------------------------------------

def s_livre_table():
    dz = Dessin(520)
    # Table : plateau et pieds.
    dz.rect(120, 330, 620, 352, fond=(214, 180, 130), trait=NAVY, e=3)
    for x in (150, 570):
        dz.rect(x, 352, x + 22, 480, fond=(214, 180, 130), trait=NAVY, e=3)
    # Livre.
    cx = 370
    dz.rect(cx - 110, 270, cx + 110, 330, fond=BLEU_CLAIR, trait=NAVY, e=3, rayon=4)
    dz.ligne((cx - 104, 282), (cx + 104, 282), BLEU, 2)
    gy = 300
    # Réaction R : appliquée au milieu de la surface de contact, vers le haut.
    dz.fleche((cx + 4, 330), (cx + 4, 330 - 4 * CM), BLEU, 4, 18)
    vecteur(dz, cx + 30, 330 - 4 * CM + 16, 'R', BLEU)
    # Poids P : appliqué en G, vers le bas, même longueur.
    dz.fleche((cx - 4, gy), (cx - 4, gy + 4 * CM), ROUGE, 4, 18)
    vecteur(dz, cx - 30, gy + 4 * CM - 16, 'P', ROUGE)
    dz.point(cx - 4, gy, 6, NAVY)
    dz.texte(cx - 18, gy - 4, 'G', NAVY, 20, gras=True, ancre='rm')
    # Texte à droite.
    x0 = 680
    dz.texte(x0, 90, 'Le livre est immobile :', NAVY, 22, gras=True)
    lignes = ['• P : poids, action à distance', '  de la Terre, appliqué en G', '• R : réaction de la table,',
              '  action de contact', '• même droite d’action (la verticale),', '  sens contraires,',
              '  même valeur : R = P']
    for i, l in enumerate(lignes):
        dz.texte(x0, 136 + i * 32, l, NAVY, 19)
    dz.texte(x0, 380, 'Les deux flèches ont la même\nlongueur : elles se compensent.', GRIS_FONCE, 18)
    return dz


# --- Leçon 268 : trois chronophotographies --------------------------------------

def s_chronophotographies():
    dz = Dessin(560)
    x0 = 360
    lignes = [
        ('Uniforme', 'écarts égaux', [80 * k for k in range(9)]),
        ('Accéléré', 'écarts de plus en plus grands', [10 * k * k for k in range(9)]),
        ('Ralenti', 'écarts de plus en plus petits', [10 * (16 * k - k * k) for k in range(9)]),
    ]
    for i, (nom, detail, xs) in enumerate(lignes):
        y = 110 + i * 150
        dz.texte(40, y, nom, NAVY, 22, gras=True, ancre='lm')
        dz.texte(40, y + 30, detail, GRIS_FONCE, 16, ancre='lm')
        dz.ligne((x0 - 20, y), (x0 + 690, y), GRIS, 2)
        dz.pointe((x0 + 670, y), (x0 + 702, y), GRIS, 16)
        for k, x in enumerate(xs):
            dz.point(x0 + x, y, 6, BLEU)
            if k in (0, 8):
                dz.texte(x0 + x, y - 24, f'M{k}', NAVY, 16, ancre='mm')
    dz.texte(555, 520, 'Une position est photographiée toutes les τ secondes (même durée entre deux points).',
             GRIS_FONCE, 18, ancre='mm')
    return dz


# --- Leçon 269 : circuit en dérivation, nœuds A et B -----------------------------

def s_derivation():
    dz = Dessin(560)
    g, m, d = 180, 520, 860
    h, b = 110, 420
    ym = (h + b) / 2
    # Branche principale : pile (à gauche) et interrupteur (en haut).
    fil(dz, (g, h), (g, b), [(ym - h, 8)])
    pile(dz, g, ym, vertical=True)
    fil(dz, (g, h), (m, h), [(170, 32)])
    interrupteur(dz, g + 170, h)
    fil(dz, (g, b), (m, b), [])
    # Branches dérivées : L1 entre A et B, L2 par la droite.
    fil(dz, (m, h), (m, b), [(ym - h, 24)])
    lampe(dz, m, ym)
    fil(dz, (m, h), (d, h), [])
    fil(dz, (d, h), (d, b), [(ym - h, 24)])
    lampe(dz, d, ym)
    fil(dz, (m, b), (d, b), [])
    # Nœuds.
    for y, nom in ((h, 'A'), (b, 'B')):
        dz.point(m, y, 8)
        dz.texte(m, y - 26 if y == h else y + 28, nom, NAVY, 22, gras=True, ancre='mm')
    dz.texte(g + 170, h - 40, 'K', NAVY, 20, gras=True, ancre='mm')
    dz.texte(m - 38, ym, 'L₁', NAVY, 20, gras=True, ancre='rm')
    dz.texte(d - 38, ym, 'L₂', NAVY, 20, gras=True, ancre='rm')
    # Sens conventionnel : sort par la borne + (en haut de la pile).
    dz.fleche_milieu((g + 240, h), (g + 310, h), tracer=False)
    dz.texte(g + 278, h - 24, 'I', ROUGE, 20, gras=True, ancre='mm')
    dz.fleche_milieu((m, 150), (m, 210), tracer=False)
    dz.texte(m + 16, 180, 'I₁', ROUGE, 20, gras=True, ancre='lm')
    dz.fleche_milieu((d, 150), (d, 210), tracer=False)
    dz.texte(d + 16, 180, 'I₂', ROUGE, 20, gras=True, ancre='lm')
    dz.fleche_milieu((m + 200, b), (m + 120, b), tracer=False)
    dz.fleche_milieu((g + 200, b), (g + 120, b), tracer=False)
    dz.texte(g + 160, b + 24, 'I', ROUGE, 20, gras=True, ancre='mm')
    # Noms des branches.
    dz.texte(g - 66, ym, 'branche\nprincipale', GRIS_FONCE, 17, ancre='rm')
    dz.texte(d + 110, ym, 'branches\ndérivées :\nL₁ et L₂', GRIS_FONCE, 17, ancre='mm')
    dz.pointe((180, 510), (198, 510), ROUGE, 16)
    dz.texte(210, 510, 'sens conventionnel du courant ; loi des nœuds en A : I = I₁ + I₂', GRIS_FONCE, 18, ancre='lm')
    return dz


# --- Leçon 270 : branchement de l'ampèremètre et du voltmètre --------------------

def s_appareils():
    dz = Dessin(560)
    g, d = 180, 620
    h, b = 110, 420
    ym = (h + b) / 2
    fil(dz, (g, h), (g, b), [(ym - h, 8)])
    pile(dz, g, ym, vertical=True)
    fil(dz, (g, h), (d, h), [(220, 32)])
    interrupteur(dz, g + 220, h)
    dz.texte(g + 220, h - 40, 'K', NAVY, 20, gras=True, ancre='mm')
    # Lampe sur le côté droit, entre P (en haut) et N (en bas).
    yp, yn = ym - 80, ym + 80
    fil(dz, (d, h), (d, b), [(ym - h, 24)])
    lampe(dz, d, ym)
    dz.texte(d - 38, ym, 'L', NAVY, 20, gras=True, ancre='rm')
    # Ampèremètre en série, en bas.
    xa = g + 220
    fil(dz, (g, b), (d, b), [(xa - g, 26)])
    appareil(dz, xa, b, 'A', 26)
    dz.texte(xa + 34, b + 30, 'borne A', ROUGE, 16, ancre='lm')
    dz.texte(xa - 34, b + 30, 'COM', NAVY, 16, gras=True, ancre='rm')
    # Voltmètre en dérivation aux bornes de la lampe.
    xv = d + 170
    for y in (yp, yn):
        dz.point(d, y, 7)
        dz.ligne((d, y), (xv, y), NAVY, 3)
    dz.ligne((xv, yp), (xv, ym - 26), NAVY, 3)
    dz.ligne((xv, ym + 26), (xv, yn), NAVY, 3)
    appareil(dz, xv, ym, 'V', 26)
    dz.texte(xv + 16, ym - 44, 'borne V', ROUGE, 16, ancre='lm')
    dz.texte(xv + 16, ym + 44, 'COM', NAVY, 16, gras=True, ancre='lm')
    dz.texte(d - 14, yp, 'P', NAVY, 18, gras=True, ancre='rm')
    dz.texte(d - 14, yn, 'N', NAVY, 18, gras=True, ancre='rm')
    # Sens du courant.
    dz.fleche_milieu((g + 300, h), (g + 380, h), tracer=False)
    dz.fleche_milieu((d, 140), (d, 180), tracer=False)
    dz.fleche_milieu((d - 60, b), (d - 140, b), tracer=False)
    dz.texte(d - 100, b - 24, 'I', ROUGE, 20, gras=True, ancre='mm')
    # Légendes.
    dz.texte(90, 480, 'Ampèremètre en série : le courant entre par la borne A et sort par la borne COM.', NAVY, 18, ancre='lm')
    dz.texte(90, 512, 'Voltmètre en dérivation : borne V du côté de P, borne COM du côté de N ; il mesure la tension entre P et N.', NAVY, 18, ancre='lm')
    return dz


# --- Leçon 272 : modèle en couches de l'atome de sodium --------------------------

def s_sodium():
    dz = Dessin(580)
    cx, cy = 300, 290
    couches = [('K', 105, 2), ('L', 170, 8), ('M', 235, 1)]
    for nom, r, n in couches:
        dz.cercle(cx, cy, r, None, GRIS, 2.5)
        dz.texte(cx + r * math.cos(math.radians(-50)) + 14, cy + r * math.sin(math.radians(-50)) - 10,
                 nom, NAVY, 20, gras=True, ancre='lm')
        for k in range(n):
            a = math.radians(-90 + 360 * k / n + (20 if n == 2 else 0))
            ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
            dz.point(ex, ey, 11, BLEU)
            dz.texte(ex, ey, '−', BLANC, 18, gras=True, ancre='mm')
    # Noyau (sans échelle).
    dz.cercle(cx, cy, 52, (250, 214, 170), NAVY, 3)
    dz.texte(cx, cy, '11 protons\n12 neutrons', NAVY, 15, gras=True, ancre='mm', interligne=1.25)
    # Texte à droite.
    x0 = 640
    dz.texte(x0, 80, 'Atome de sodium Na', NAVY, 23, gras=True)
    lignes = ['• Z = 11 : 11 protons', '• A = 23 : 23 nucléons,', '  donc 23 − 11 = 12 neutrons',
              '• 11 électrons : l’atome est neutre', '• répartition : K2 L8 M1',
              '• couche externe M : 1 électron']
    for i, l in enumerate(lignes):
        dz.texte(x0, 128 + i * 36, l, NAVY, 19)
    dz.point(x0 + 10, 380, 11, BLEU)
    dz.texte(x0 + 10, 380, '−', BLANC, 18, gras=True, ancre='mm')
    dz.texte(x0 + 32, 380, 'électron', GRIS_FONCE, 18, ancre='lm')
    dz.texte(x0, 430, 'Sans échelle : le noyau est en réalité\nenviron 100 000 fois plus petit\nque l’atome.',
             GRIS_FONCE, 17)
    return dz


# --- Leçon 275 : échelle de pH -------------------------------------------------

def couleur_ph(ph):
    """Couleur de repère le long de l'échelle (interpolation entre quelques étapes)."""
    etapes = [(0, (214, 40, 57)), (3.5, (240, 150, 50)), (6.3, (232, 214, 90)), (7, (46, 139, 58)),
              (8, (90, 170, 200)), (10.5, (43, 79, 216)), (14, (95, 50, 150))]
    for (p1, c1), (p2, c2) in zip(etapes, etapes[1:]):
        if p1 <= ph <= p2:
            t = (ph - p1) / (p2 - p1)
            return tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))
    return etapes[-1][1]


def s_echelle_ph():
    dz = Dessin(640)
    x0, x1 = 90, 1020
    y1, y2 = 300, 344

    def x_de(ph):
        return x0 + (x1 - x0) * ph / 14

    # Barre colorée.
    n = 280
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        dz.rect(a, y1, b + 1, y2, fond=couleur_ph(14 * (i + 0.5) / n), trait=None)
    dz.rect(x0, y1, x1, y2, fond=None, trait=NAVY, e=2.5)
    dz.ligne((x_de(7), y1 - 10), (x_de(7), y2 + 10), NAVY, 4)
    for ph in range(15):
        x = x_de(ph)
        dz.ligne((x, y2), (x, y2 + 10), NAVY, 2)
        dz.texte(x, y2 + 26, str(ph), NAVY, 18, gras=(ph == 7), ancre='mm')
    # Produits : au-dessus ou au-dessous, reliés par un trait.
    dessus = [(2.5, 'jus de citron (2,5)', 230), (6.5, 'lait (6,5)', 150), (8, 'eau de mer (8)', 230),
              (11.5, 'eau de Javel (11,5)', 230)]
    dessous = [(3, 'vinaigre (3)', 420), (7, 'eau pure (7)', 420), (10, 'eau savonneuse (10)', 420)]
    for ph, nom, y in dessus:
        x = x_de(ph)
        dz.ligne((x, y + 12), (x, y1), GRIS_FONCE, 2)
        dz.point(x, y1 - 1, 5, NAVY)
        dz.texte(x, y, nom, NAVY, 18, ancre='mb')
    for ph, nom, y in dessous:
        x = x_de(ph)
        dz.ligne((x, y2 + 40), (x, y - 14), GRIS_FONCE, 2)
        dz.texte(x, y, nom, NAVY, 18, ancre='mt')
    # Zones, nommées en toutes lettres.
    dz.texte((x_de(0) + x_de(7)) / 2, 510, 'ACIDE : pH < 7', ROUGE, 21, gras=True, ancre='mm')
    dz.texte(x_de(7), 470, 'NEUTRE : pH = 7', VERT, 19, gras=True, ancre='mm')
    dz.texte((x_de(7) + x_de(14)) / 2, 510, 'BASIQUE : pH > 7', BLEU, 21, gras=True, ancre='mm')
    dz.fleche((x_de(6), 570), (x_de(0.3), 570), ROUGE, 3, 16)
    dz.texte((x_de(0) + x_de(7)) / 2, 596, 'de plus en plus acide', ROUGE, 17, ancre='mm')
    dz.fleche((x_de(8), 570), (x_de(13.7), 570), BLEU, 3, 16)
    dz.texte((x_de(7) + x_de(14)) / 2, 596, 'de plus en plus basique', BLEU, 17, ancre='mm')
    dz.texte(x0, 60, 'Échelle de pH à 25 °C (valeurs approchées)', NAVY, 22, gras=True, ancre='la')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (266, '01_poids_masse.md', 'lecon266_schema1_dynamometre.png', s_dynamometre,
     '*[Schéma : un objet de 500 g accroché à un dynamomètre ; son poids représenté par une flèche verticale vers le bas partant du centre de gravité G, de longueur 4,9 cm avec l’échelle 1 cm pour 1 N]*',
     'Objet de 500 g accroché à un dynamomètre qui indique 4,9 N ; son poids est une flèche verticale vers le bas, partant du centre de gravité G, longue de 4,9 cm avec l’échelle 1 cm pour 1 N'),
    (267, '02_force.md', 'lecon267_schema1_livre_table.png', s_livre_table,
     '*[Schéma : un livre posé sur une table ; son poids P⃗ vertical vers le bas, partant du centre de gravité G, et la réaction R⃗ de la table, verticale vers le haut, de même longueur]*',
     'Livre posé sur une table : son poids P, vertical vers le bas, part du centre de gravité G ; la réaction R de la table, verticale vers le haut, part de la surface de contact ; les deux flèches ont la même longueur'),
    (268, '03_mouvement_vitesse.md', 'lecon268_schema1_chronophotographies.png', s_chronophotographies,
     '*[Schéma : trois chronophotographies d’un mobile sur une droite, positions marquées à intervalles de temps égaux ; écarts égaux (uniforme), écarts croissants (accéléré), écarts décroissants (ralenti)]*',
     'Trois chronophotographies d’un mobile sur une droite, une position toutes les τ secondes : écarts égaux pour le mouvement uniforme, de plus en plus grands pour l’accéléré, de plus en plus petits pour le ralenti'),
    (269, '04_circuit_electrique.md', 'lecon269_schema1_derivation.png', s_derivation,
     '*[Schéma : circuit en dérivation, une pile et un interrupteur dans la branche principale, deux lampes L₁ et L₂ dans deux branches dérivées reliées aux nœuds A et B ; le sens conventionnel du courant indiqué par des flèches]*',
     'Circuit en dérivation : la pile et l’interrupteur K dans la branche principale, les lampes L₁ et L₂ dans deux branches dérivées reliées aux nœuds A et B ; flèches du sens conventionnel, I = I₁ + I₂ au nœud A'),
    (270, '05_intensite_tension.md', 'lecon270_schema1_amperemetre_voltmetre.png', s_appareils,
     '*[Schéma : circuit avec une pile, un interrupteur et une lampe ; un ampèremètre branché en série dans la boucle, un voltmètre branché en dérivation aux bornes de la lampe ; bornes A, V et COM indiquées]*',
     'Circuit avec une pile, un interrupteur et une lampe : l’ampèremètre est en série, le courant entre par la borne A et sort par COM ; le voltmètre est en dérivation aux bornes de la lampe, borne V côté P, COM côté N'),
    (272, '08_structure_matiere.md', 'lecon272_schema1_atome_sodium.png', s_sodium,
     '*[Schéma : modèle en couches de l’atome de sodium, un noyau marqué 11 protons et 12 neutrons, entouré de trois cercles K, L, M portant 2, 8 et 1 électrons]*',
     'Modèle en couches de l’atome de sodium, sans échelle : un noyau de 11 protons et 12 neutrons, entouré des couches K, L et M qui portent 2, 8 et 1 électrons'),
    (275, '11_solutions_acides_basiques.md', 'lecon275_schema1_echelle_ph.png', s_echelle_ph,
     '*[Schéma : échelle de pH de 0 à 14 graduée, zone acide de 0 à 7, neutre à 7, basique de 7 à 14 ; quelques produits placés sur l’échelle : jus de citron, vinaigre, lait, eau pure, eau de mer, eau savonneuse, eau de Javel]*',
     'Échelle de pH de 0 à 14 : acide en dessous de 7, neutre à 7, basique au-dessus ; jus de citron 2,5, vinaigre 3, lait 6,5, eau pure 7, eau de mer 8, eau savonneuse 10, eau de Javel 11,5'),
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
