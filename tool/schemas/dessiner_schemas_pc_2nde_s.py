"""Dessine les 14 schémas des leçons de sciences physiques de Seconde S (leçons 347 à 364).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_pc_2nde_s.py

Produit dans contenu/schemas_pc_2nde_s/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - quatre schémas existent déjà pour d'autres classes et conviennent tels
    quels : la plaque suspendue et la distillation (4ème), l'atome de sodium
    et les chronophotographies (Seconde L). On rappelle leurs fonctions et on
    enregistre simplement l'image dans le dossier de la Seconde S
    (`sauver`), sans dupliquer leur code ;
  - les dix autres reprennent la toile `Dessin`, la palette et les petits
    éléments des scripts précédents ;
  - les longueurs qui ont un sens physique sont calculées à partir des
    valeurs des leçons, pas placées à l'œil : forces du plan incliné
    (20 N, 10 N, 17,3 N avec 1 cm pour 5 N), poids et bras de levier de la
    barre (300 N à 2 m, 400 N à 1,5 m), points de la caractéristique de la
    pile (tableau de la leçon), droite du résistor de 100 Ω, seuil de la
    diode à 0,6 V, positions des ions dans la maille de NaCl ;
  - la couleur n'est jamais le seul repère : chaque force porte son nom,
    chaque ion son signe et une taille différente, chaque précipité le nom
    de sa couleur écrit sous le tube ;
  - le texte des repères est recopié à l'identique des brouillons ; le script
    vérifie qu'il s'y trouve, car le dépôt refuse un repère introuvable.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_2nde as l2
import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, CARTON, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY,
                                    ORANGE, ROUGE, S, VERT)

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / 'contenu' / 'schemas_pc_2nde_s'
BROUILLONS = RACINE / 'contenu' / 'lecons' / 'seconde_s' / 'sciences-physiques'

CM = 38  # pixels pour 1 cm (environ 96 points par pouce)
VIOLET = (110, 60, 160)
BOIS = (214, 180, 130)
SOLUTION_MERE = (120, 160, 230)


class Dessin(base.Dessin):
    """Même toile que pour la 4ème."""


def sauver(dz, nom):
    """Réduit la toile suréchantillonnée et l'enregistre dans le dossier de la Seconde S.

    Sert aussi pour les schémas repris d'autres scripts, dont la classe `Dessin`
    enregistrerait l'image dans leur propre dossier.
    """
    img = dz.img.resize((base.LARGEUR, dz.hauteur), Image.LANCZOS)
    img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
    chemin = DOSSIER / nom
    img.save(chemin, optimize=True)
    return chemin


def vecteur(dz, x, y, lettre, c, taille=24, indice=None):
    """Lettre d'un vecteur surmontée d'une petite flèche, avec un indice éventuel (« table/livre »)."""
    dz.texte(x, y, lettre, c, taille, gras=True, ancre='mm')
    dz.fleche((x - 9, y - taille * 0.75), (x + 11, y - taille * 0.75), c, 2, 8)
    if indice:
        dz.texte(x + taille * 0.45, y + taille * 0.35, indice, c, round(taille * 0.62), ancre='lm')


def axe(dz, a, b, nom, ancre_nom, decalage=(0, 0)):
    """Axe fléché de a vers b, avec son nom près de la pointe."""
    dz.fleche(a, b, NAVY, 2.5, 14)
    dz.texte(b[0] + decalage[0], b[1] + decalage[1], nom, NAVY, 18, ancre=ancre_nom)


def nombre(v):
    """Nombre à la française : virgule décimale, vrai signe moins."""
    return f'{v:g}'.replace('.', ',').replace('-', '−')


# --- Leçon 347 : caractéristiques d'un résistor et d'une diode -------------------

def s_caracteristiques_dipoles():
    dz = Dessin(560)
    # Panneau gauche : résistor de 100 Ω, I = U ÷ R (I en mA = 10 × U en V).
    ox, oy = 280, 280
    kx, ky = 34, 3.2  # px par volt, px par milliampère
    axe(dz, (ox - 6.6 * kx, oy), (ox + 6.6 * kx, oy), 'U (V)', 'rb', (0, -10))
    axe(dz, (ox, oy + 62 * ky), (ox, oy - 66 * ky), 'I (mA)', 'lt', (12, 0))
    for u in (-6, -4, -2, 2, 4, 6):
        x = ox + u * kx
        dz.ligne((x, oy - 5), (x, oy + 5), NAVY, 2)
        dz.texte(x, oy + 10, nombre(u), GRIS_FONCE, 15, ancre='mt')
    for i in (-60, -40, -20, 20, 40, 60):
        y = oy - i * ky
        dz.ligne((ox - 5, y), (ox + 5, y), NAVY, 2)
        dz.texte(ox - 9, y, nombre(i), GRIS_FONCE, 15, ancre='rm')
    dz.texte(ox + 8, oy + 8, 'O', NAVY, 16, ancre='lt')
    dz.ligne((ox - 6 * kx, oy + 60 * ky), (ox + 6 * kx, oy - 60 * ky), BLEU, 4)
    dz.point(ox + 4 * kx, oy - 40 * ky, 6, BLEU)
    dz.ligne((ox + 4 * kx, oy), (ox + 4 * kx, oy - 40 * ky), GRIS, 1.5, tirets=6)
    dz.ligne((ox, oy - 40 * ky), (ox + 4 * kx, oy - 40 * ky), GRIS, 1.5, tirets=6)
    dz.texte(ox + 4 * kx + 14, oy - 40 * ky + 12, 'U = 4 V ; I = 40 mA\nR = 4 ÷ 0,040 = 100 Ω', BLEU, 15, ancre='lt')
    dz.texte(ox, 40, 'Résistor (R = 100 Ω)', NAVY, 21, gras=True, ancre='mm')
    dz.texte(ox, 515, 'Droite passant par l’origine :\nU = R × I, même courbe si on le retourne.', GRIS_FONCE, 16, ancre='mm')

    # Panneau droit : diode au silicium, seuil 0,6 V.
    ox, oy = 840, 420
    kx, ky = 115, 5.2
    axe(dz, (ox - 2.2 * kx, oy), (ox + 1.25 * kx, oy), 'U (V)', 'rb', (0, -10))
    axe(dz, (ox, oy + 12), (ox, oy - 62 * ky), 'I (mA)', 'lt', (12, 0))
    for u in (-2, -1, 0.5, 1):
        x = ox + u * kx
        dz.ligne((x, oy - 5), (x, oy + 5), NAVY, 2)
        dz.texte(x, oy + 10, nombre(u), GRIS_FONCE, 15, ancre='mt')
    for i in (20, 40, 60):
        y = oy - i * ky
        dz.ligne((ox - 5, y), (ox + 5, y), NAVY, 2)
        dz.texte(ox - 9, y, nombre(i), GRIS_FONCE, 15, ancre='rm')
    dz.texte(ox - 8, oy + 8, 'O', NAVY, 16, ancre='rt')
    us = 0.6

    def i_diode(u):
        # Nulle avant le seuil, puis montée très rapide (modèle simple pour le dessin).
        return 0 if u <= us else 60 * ((u - us) / 0.3) ** 2

    pts = [(ox + u * kx, oy - i_diode(u) * ky) for u in [-2 + k * 0.01 for k in range(0, 291)]]
    dz.polyligne(pts, ROUGE, 4)
    xs = ox + us * kx
    dz.ligne((xs, oy), (xs, oy - 62 * ky), GRIS, 1.5, tirets=6)
    dz.texte(xs + 6, oy + 34, 'U_s = 0,6 V', ROUGE, 16, ancre='lt')
    dz.texte(ox - 1.1 * kx, oy - 34, 'sens inverse :\nbloquée, I = 0', GRIS_FONCE, 16, ancre='mb')
    dz.texte(ox + 0.95 * kx + 14, oy - 40 * ky, 'sens direct :\nconduit après\nle seuil', GRIS_FONCE, 16, ancre='lm')
    dz.texte(ox - 0.45 * kx, 40, 'Diode à jonction', NAVY, 21, gras=True, ancre='mm')
    dz.texte(ox - 0.45 * kx, 515, 'Courbe non linéaire, non symétrique :\nle courant ne passe que dans un sens.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 348 : caractéristique d'une pile -------------------------------------

def s_caracteristique_pile():
    dz = Dessin(540)
    ox, oy = 140, 440
    kx, ky = 180, 64  # px par ampère, px par volt
    axe(dz, (ox, oy), (ox + 3.45 * kx, oy), 'I (A)', 'rb', (0, -10))
    axe(dz, (ox, oy), (ox, oy - 5.6 * ky), 'U_PN (V)', 'lt', (12, 0))
    for i in (0.5, 1, 1.5, 2, 2.5, 3):
        x = ox + i * kx
        dz.ligne((x, oy - 5), (x, oy + 5), NAVY, 2)
        dz.texte(x, oy + 10, nombre(i), GRIS_FONCE, 15, ancre='mt')
    for u in (1, 2, 3, 4, 5):
        y = oy - u * ky
        dz.ligne((ox - 5, y), (ox + 5, y), NAVY, 2)
        dz.texte(ox - 9, y, nombre(u), GRIS_FONCE, 15, ancre='rm')
    dz.texte(ox - 8, oy + 8, 'O', NAVY, 16, ancre='rt')
    e, r = 4.5, 1.5

    def px(i, u):
        return (ox + i * kx, oy - u * ky)

    # Domaine des mesures en trait plein, prolongement jusqu'au court-circuit en tirets.
    dz.ligne(px(0, e), px(0.8, e - r * 0.8), BLEU, 4)
    dz.ligne(px(0.8, e - r * 0.8), px(e / r, 0), BLEU, 3, tirets=10)
    for i in (0, 0.2, 0.4, 0.6, 0.8):
        dz.point(*px(i, e - r * i), 7, NAVY)
    # Triangle de pente entre 0,4 A et 0,8 A.
    a, b = px(0.4, e - r * 0.4), px(0.8, e - r * 0.8)
    dz.ligne(a, (b[0], a[1]), GRIS_FONCE, 2, tirets=6)
    dz.ligne((b[0], a[1]), b, GRIS_FONCE, 2, tirets=6)
    dz.texte((a[0] + b[0]) / 2, a[1] - 8, 'ΔI = 0,4 A', GRIS_FONCE, 15, ancre='mb')
    dz.texte(b[0] + 8, (a[1] + b[1]) / 2, 'ΔU = − 0,6 V', GRIS_FONCE, 15, ancre='lm')
    # Points remarquables.
    dz.point(*px(0, e), 8, ROUGE)
    dz.texte(ox + 14, px(0, e)[1] - 14, 'E = 4,5 V (I = 0)', ROUGE, 17, gras=True, ancre='lb')
    dz.point(*px(e / r, 0), 8, ROUGE)
    dz.texte(px(e / r, 0)[0], oy + 36, 'I_cc = 3 A', ROUGE, 17, gras=True, ancre='mt')
    # Explications à droite.
    x0 = 800
    dz.texte(x0, 90, 'Pile : U_PN = E − r × I', NAVY, 21, gras=True)
    lignes = ['• points : mesures du tableau', '• E : ordonnée à l’origine,', '  tension à vide',
              '• r = − ΔU ÷ ΔI', '  = 0,6 ÷ 0,4 = 1,5 Ω', '• court-circuit (U = 0) :', '  I_cc = E ÷ r = 3 A']
    for k, l in enumerate(lignes):
        dz.texte(x0, 136 + k * 34, l, NAVY, 18)
    dz.texte(x0, 400, 'Tirets : prolongement\njusqu’au court-circuit.', GRIS_FONCE, 16)
    return dz


# --- Leçon 349 : montage amplificateur inverseur ---------------------------------

def resistor(dz, cx, cy, nom, horizontal=True, place='dessus'):
    """Symbole normalisé du résistor (rectangle), avec son nom."""
    if horizontal:
        dz.rect(cx - 40, cy - 14, cx + 40, cy + 14, fond=BLANC, trait=NAVY, e=3)
        dz.texte(cx, cy - 24 if place == 'dessus' else cy + 24, nom, NAVY, 20, gras=True,
                 ancre='mb' if place == 'dessus' else 'mt')
    else:
        dz.rect(cx - 14, cy - 40, cx + 14, cy + 40, fond=BLANC, trait=NAVY, e=3)
        dz.texte(cx + 24, cy, nom, NAVY, 20, gras=True, ancre='lm')


def borne(dz, x, y):
    dz.cercle(x, y, 7, BLANC, NAVY, 2.5)


def s_inverseur():
    dz = Dessin(600)
    masse = 470
    xe, xn, xg, xa, xs = 120, 470, 560, 760, 950
    ym, yp = 250, 350           # entrées inverseuse (−) et non inverseuse (+)
    ysort = (ym + yp) / 2
    # Amplificateur opérationnel : triangle.
    dz.poly([(xg, ym - 70), (xg, yp + 70), (xa, ysort)], BLANC, NAVY, 3)
    dz.texte(xg + 18, ym, '−', NAVY, 30, gras=True, ancre='lm')
    dz.texte(xg + 18, yp, '+', NAVY, 28, gras=True, ancre='lm')
    dz.texte(xg + 82, ysort, '∞', GRIS_FONCE, 20, ancre='mm')
    # Entrée : borne, R₁, nœud N, entrée inverseuse.
    borne(dz, xe, ym)
    dz.ligne((xe + 7, ym), (255, ym), NAVY, 3)
    resistor(dz, 295, ym, 'R₁')
    dz.ligne((335, ym), (xg, ym), NAVY, 3)
    dz.point(xn, ym, 7)
    dz.texte(xn + 8, ym + 10, 'N', NAVY, 18, gras=True, ancre='lt')
    # Contre-réaction : R₂ du nœud N vers la sortie.
    yh = 120
    dz.ligne((xn, ym), (xn, yh), NAVY, 3)
    dz.ligne((xn, yh), (620, yh), NAVY, 3)
    resistor(dz, 660, yh, 'R₂')
    dz.ligne((700, yh), (870, yh), NAVY, 3)
    dz.ligne((870, yh), (870, ysort), NAVY, 3)
    # Sortie.
    dz.ligne((xa, ysort), (xs - 7, ysort), NAVY, 3)
    dz.point(870, ysort, 7)
    borne(dz, xs, ysort)
    dz.texte(xs + 12, ysort, 'S', NAVY, 18, gras=True, ancre='lm')
    # Entrée non inverseuse reliée à la masse.
    dz.ligne((xg, yp), (510, yp), NAVY, 3)
    dz.ligne((510, yp), (510, masse), NAVY, 3)
    dz.point(510, masse, 7)
    # Ligne de masse et symbole.
    borne(dz, xe, masse)
    borne(dz, xs, masse)
    dz.ligne((xe + 7, masse), (xs - 7, masse), NAVY, 3)
    dz.ligne((620, masse), (620, masse + 22), NAVY, 3)
    for k, demi in enumerate((24, 15, 6)):
        y = masse + 22 + k * 8
        dz.ligne((620 - demi, y), (620 + demi, y), NAVY, 3)
    dz.texte(660, masse + 30, 'masse', GRIS_FONCE, 16, ancre='lm')
    # Tensions : flèches de la masse vers la borne.
    dz.fleche((xe - 34, masse - 10), (xe - 34, ym + 10), ROUGE, 3, 16)
    dz.texte(xe - 46, (ym + masse) / 2, 'U_e', ROUGE, 20, gras=True, ancre='rm')
    dz.fleche((xs + 40, masse - 10), (xs + 40, ysort + 10), ROUGE, 3, 16)
    dz.texte(xs + 52, (ysort + masse) / 2, 'U_s', ROUGE, 20, gras=True, ancre='lm')
    # Courant : le même I traverse R₁ et R₂ (i⁻ = 0).
    dz.fleche_milieu((180, ym), (240, ym), tracer=False)
    dz.texte(210, ym - 22, 'I', ROUGE, 18, gras=True, ancre='mm')
    dz.fleche_milieu((740, yh), (820, yh), tracer=False)
    dz.texte(780, yh - 22, 'I', ROUGE, 18, gras=True, ancre='mm')
    dz.texte(xg - 6, ym - 30, 'i⁻ = 0', GRIS_FONCE, 15, ancre='rb')
    # Formule.
    dz.texte(555, 565, 'Régime linéaire : V⁻ = V⁺ = 0, donc U_e = R₁ × I et U_s = − R₂ × I, '
             'soit A = U_s ÷ U_e = − R₂ ÷ R₁', NAVY, 17, ancre='mm')
    return dz


# --- Leçon 351 : forces réciproques entre un livre et une table -----------------

def s_forces_reciproques():
    dz = Dessin(540)
    cx = 360
    # Livre, légèrement soulevé pour montrer sur quel corps s'exerce chaque force.
    haut_livre, bas_livre = 150, 210
    dz.rect(cx - 120, haut_livre, cx + 120, bas_livre, fond=BLEU_CLAIR, trait=NAVY, e=3, rayon=4)
    dz.ligne((cx - 114, haut_livre + 12), (cx + 114, haut_livre + 12), BLEU, 2)
    dz.texte(cx - 132, (haut_livre + bas_livre) / 2, 'livre', NAVY, 18, ancre='rm')
    # Table.
    plateau = 300
    dz.rect(110, plateau, 610, plateau + 22, fond=BOIS, trait=NAVY, e=3)
    for x in (140, 560):
        dz.rect(x, plateau + 22, x + 22, 500, fond=BOIS, trait=NAVY, e=3)
    dz.texte(622, plateau + 11, 'table', NAVY, 18, ancre='lm')
    # Pointillés : en réalité, le livre est posé sur la table.
    dz.ligne((cx - 120, bas_livre + 4), (cx - 120, plateau - 4), GRIS, 1.5, tirets=5)
    dz.ligne((cx + 120, bas_livre + 4), (cx + 120, plateau - 4), GRIS, 1.5, tirets=5)
    lg = 3 * CM  # même longueur pour les deux forces
    # Force de la table sur le livre : appliquée au livre (face du dessous), vers le haut.
    dz.fleche((cx, bas_livre), (cx, bas_livre - lg), BLEU, 4, 18)
    dz.point(cx, bas_livre, 6, BLEU)
    vecteur(dz, cx + 30, bas_livre - lg + 14, 'F', BLEU, indice='table/livre')
    # Force du livre sur la table : appliquée à la table (dessus du plateau), vers le bas.
    dz.fleche((cx, plateau), (cx, plateau + lg), ROUGE, 4, 18)
    dz.point(cx, plateau, 6, ROUGE)
    vecteur(dz, cx + 30, plateau + lg - 14, 'F', ROUGE, indice='livre/table')
    # Texte à droite.
    x0 = 720
    dz.texte(x0, 80, 'Actions réciproques :', NAVY, 22, gras=True)
    lignes = ['• même droite d’action', '  (la verticale),', '• sens contraires,', '• même valeur.',
              '', 'Elles s’exercent sur deux', 'corps différents : elles', 'ne s’annulent pas.']
    for k, l in enumerate(lignes):
        dz.texte(x0, 126 + k * 32, l, NAVY, 19)
    dz.texte(x0, 420, 'Vue éclatée : on a séparé\nle livre de la table.', GRIS_FONCE, 17)
    return dz


# --- Leçon 353 : caisse sur un plan incliné de 30° -------------------------------

def s_plan_incline():
    dz = Dessin(560)
    alpha = math.radians(30)
    a = (90, 480)                       # pied du plan
    long_plan = 640
    u = (math.cos(alpha), -math.sin(alpha))   # le long de la pente, vers le haut
    n = (-math.sin(alpha), -math.cos(alpha))  # perpendiculaire au plan, vers l'extérieur
    sommet = (a[0] + long_plan * u[0], a[1] + long_plan * u[1])
    dz.poly([a, (sommet[0], a[1]), sommet], (236, 232, 220), NAVY, 3)
    dz.hachures(a, (sommet[0], a[1]), cote=1, lg=10, pas=14)
    dz.arc(a[0], a[1], 70, 330, 360, NAVY, 2.5)
    dz.texte(a[0] + 80, a[1] - 18, 'α = 30°', NAVY, 18, ancre='lm')

    def pt(base_pt, du, dn):
        return (base_pt[0] + du * u[0] + dn * n[0], base_pt[1] + du * u[1] + dn * n[1])

    # Caisse : contact centré à 330 px du pied, 100 × 64 px.
    c = pt(a, 330, 0)
    caisse = [pt(c, -50, 0), pt(c, 50, 0), pt(c, 50, 64), pt(c, -50, 64)]
    dz.poly(caisse, CARTON, NAVY, 3)
    g = pt(c, 0, 32)
    # Fil parallèle à la pente, jusqu'à un piquet près du sommet.
    attache = pt(c, 50, 32)
    piquet = pt(a, 590, 32)
    dz.ligne(attache, piquet, GRIS_FONCE, 2)
    dz.ligne(pt(a, 590, 0), pt(a, 590, 46), NAVY, 5)
    # Forces, 1 cm pour 5 N : P = 20 N, T = P sin α = 10 N, R = P cos α ≈ 17,3 N.
    p, t, r = 20, 20 * math.sin(alpha), 20 * math.cos(alpha)
    k = CM / 5
    dz.fleche(g, (g[0], g[1] + p * k), ROUGE, 4, 18)
    vecteur(dz, g[0] - 24, g[1] + p * k - 12, 'P', ROUGE)
    dz.point(*g, 6)
    dz.texte(g[0] - 10, g[1] + 6, 'G', NAVY, 20, gras=True, ancre='rt')
    dz.fleche(c, pt(c, 0, r * k), BLEU, 4, 18)
    fin_r = pt(c, 0, r * k)
    vecteur(dz, fin_r[0] - 26, fin_r[1] + 4, 'R', BLEU)
    dz.fleche(attache, pt(attache, t * k, 0), VERT, 4, 18)
    lab_t = pt(attache, t * k * 0.5, 34)
    vecteur(dz, lab_t[0], lab_t[1], 'T', VERT)
    # Repère : Ox le long de la pente, Oy perpendiculaire (dessiné à part, mêmes directions).
    o = (840, 330)
    axe(dz, o, (o[0] + 130 * u[0], o[1] + 130 * u[1]), 'x', 'lm', (8, 0))
    axe(dz, o, (o[0] + 130 * n[0], o[1] + 130 * n[1]), 'y', 'rm', (-8, 0))
    dz.texte(o[0] - 10, o[1] + 8, 'O', NAVY, 18, ancre='rt')
    dz.texte(o[0] - 40, o[1] + 60, 'Ox : le long de la pente\nOy : perpendiculaire au plan', GRIS_FONCE, 16, ancre='la')
    # Résultats.
    x0 = 760
    dz.texte(x0, 40, 'Projections :', NAVY, 20, gras=True)
    dz.texte(x0, 76, 'sur Ox : T = P × sin α = 10 N', NAVY, 17)
    dz.texte(x0, 104, 'sur Oy : R = P × cos α ≈ 17,3 N', NAVY, 17)
    dz.texte(x0, 140, 'P = m × g = 2 × 10 = 20 N', GRIS_FONCE, 16)
    dz.texte(x0, 166, 'Échelle : 1 cm pour 5 N', GRIS_FONCE, 16)
    return dz


# --- Leçon 354 : barre en équilibre autour d'un axe O ----------------------------

def s_moments():
    dz = Dessin(560)
    ox, yb = 470, 170          # axe O et ligne de la barre
    m = 110                    # px par mètre
    d1, d2 = 2, 1.5
    p1, p2 = 300, 400
    k = CM / 100               # 1 cm pour 100 N
    dz.rect(ox - 2.6 * m, yb - 9, ox + 2.6 * m, yb + 9, fond=BOIS, trait=NAVY, e=3, rayon=4)
    # Support triangulaire et axe.
    dz.poly([(ox, yb + 9), (ox - 34, yb + 70), (ox + 34, yb + 70)], GRIS_CLAIR, NAVY, 3)
    dz.ligne((ox - 60, yb + 70), (ox + 60, yb + 70), NAVY, 3)
    dz.hachures((ox - 60, yb + 70), (ox + 60, yb + 70), cote=1, lg=10, pas=12)
    dz.cercle(ox, yb, 7, BLANC, NAVY, 3)
    dz.texte(ox + 12, yb + 30, 'O', NAVY, 22, gras=True, ancre='lm')
    # Charges accrochées, poids dessinés à l'échelle.
    for x, poids, nom, c in ((ox - d1 * m, p1, 'P₁', ROUGE), (ox + d2 * m, p2, 'P₂', BLEU)):
        dz.ligne((x, yb + 9), (x, yb + 60), GRIS_FONCE, 2)
        dz.rect(x - 26, yb + 60, x + 26, yb + 108, fond=GRIS_CLAIR, trait=NAVY, e=3, rayon=4)
        gy = yb + 84
        dz.fleche((x, gy), (x, gy + poids * k), c, 4, 18)
        dz.point(x, gy, 5)
        vecteur(dz, x - 34, gy + poids * k - 14, 'P', c, indice=nom[1])
        dz.texte(x + 16, gy + poids * k - 10, f'{poids} N', c, 17, gras=True, ancre='lm')
    # Bras de levier (cotes au-dessus de la barre).
    yc = yb - 50
    for x1, x2, s in ((ox - d1 * m, ox, 'd₁ = 2 m'), (ox, ox + d2 * m, 'd₂ = 1,5 m')):
        dz.ligne((x1, yb - 14), (x1, yc - 10), GRIS, 1.5)
        dz.ligne((x2, yb - 14), (x2, yc - 10), GRIS, 1.5)
        dz.fleche(((x1 + x2) / 2, yc), (x1, yc), NAVY, 2, 12)
        dz.fleche(((x1 + x2) / 2, yc), (x2, yc), NAVY, 2, 12)
        dz.texte((x1 + x2) / 2, yc - 10, s, NAVY, 18, gras=True, ancre='mb')
    # Sens positif choisi.
    # Sens positif choisi : celui dans lequel P₁ ferait tourner la barre (sens inverse des aiguilles).
    sx, sy, sr = 930, 150, 34
    dz.arc(sx, sy, sr, 205, 335, VERT, 3)
    a1, a2 = math.radians(212), math.radians(200)
    dz.pointe((sx + sr * math.cos(a1), sy + sr * math.sin(a1)),
              (sx + sr * math.cos(a2), sy + sr * math.sin(a2)), VERT, 16)
    dz.point(sx, sy, 4, VERT)
    dz.texte(sx, sy + 20, 'sens positif choisi\n(celui de P₁)', VERT, 16, ancre='mt')
    # Conclusion.
    dz.texte(555, 470, 'Théorème des moments par rapport à O :  P₁ × d₁ − P₂ × d₂ = 0', NAVY, 19, ancre='mm')
    dz.texte(555, 505, '300 × 2 − 400 × 1,5 = 600 − 600 = 0 : la barre est en équilibre.', NAVY, 19, ancre='mm')
    dz.texte(555, 538, 'La réaction de l’axe passe par O : son moment est nul.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 357 : maille du chlorure de sodium -------------------------------------

def s_maille_nacl():
    dz = Dessin(560)
    o = (300, 470)
    pas = 150
    prof = (0.5 * pas * math.cos(math.radians(45)), -0.5 * pas * math.sin(math.radians(45)))

    def p(i, j, k):
        return (o[0] + i * pas + k * prof[0], o[1] - j * pas + k * prof[1])

    # Traits du réseau (fins) puis arêtes du cube (épaisses).
    for a in range(3):
        for b in range(3):
            dz.ligne(p(0, a, b), p(2, a, b), GRIS_CLAIR, 1.5)
            dz.ligne(p(a, 0, b), p(a, 2, b), GRIS_CLAIR, 1.5)
            dz.ligne(p(a, b, 0), p(a, b, 2), GRIS_CLAIR, 1.5)
    for a in (0, 2):
        for b in (0, 2):
            dz.ligne(p(0, a, b), p(2, a, b), NAVY, 2.5)
            dz.ligne(p(a, 0, b), p(a, 2, b), NAVY, 2.5)
            dz.ligne(p(a, b, 0), p(a, b, 2), NAVY, 2.5)
    # Ions, de l'arrière vers l'avant : Cl⁻ (gros) et Na⁺ (petit) alternent.
    ions = [(i, j, k) for i in range(3) for j in range(3) for k in range(3)]
    ions.sort(key=lambda q: (-q[2], q[1]))
    for i, j, k in ions:
        x, y = p(i, j, k)
        if (i + j + k) % 2 == 0:
            dz.cercle(x, y, 25, VERT, NAVY, 2)
            dz.texte(x, y - 1, 'Cl⁻', BLANC, 14, gras=True, ancre='mm')
        else:
            dz.cercle(x, y, 14, ORANGE, NAVY, 2)
            dz.texte(x, y - 1, '+', NAVY, 16, gras=True, ancre='mm')
    # Légende à droite.
    x0 = 760
    dz.texte(x0, 70, 'Cristal de chlorure de sodium', NAVY, 21, gras=True)
    dz.cercle(x0 + 25, 140, 25, VERT, NAVY, 2)
    dz.texte(x0 + 25, 139, 'Cl⁻', BLANC, 14, gras=True, ancre='mm')
    dz.texte(x0 + 62, 140, 'ion chlorure Cl⁻ (gros)', NAVY, 18, ancre='lm')
    dz.cercle(x0 + 25, 200, 14, ORANGE, NAVY, 2)
    dz.texte(x0 + 25, 199, '+', NAVY, 16, gras=True, ancre='mm')
    dz.texte(x0 + 62, 200, 'ion sodium Na⁺ (petit)', NAVY, 18, ancre='lm')
    lignes = ['Les deux sortes d’ions', 'alternent le long de', 'chaque arête.', '',
              'Chaque ion Na⁺ est', 'entouré de 6 ions Cl⁻,', 'et inversement.', '',
              'Formule : NaCl', '(un Na⁺ pour un Cl⁻).']
    for k, l in enumerate(lignes):
        dz.texte(x0, 262 + k * 28, l, GRIS_FONCE if l.startswith('(') else NAVY, 17)
    return dz


# --- Leçon 360 : étapes d'une dilution --------------------------------------------

def becher(dz, cx, bas, larg, haut, niveau, couleur):
    dz.rect(cx - larg / 2, bas - niveau, cx + larg / 2, bas, fond=couleur, trait=None)
    dz.polyligne([(cx - larg / 2 - 6, bas - haut), (cx - larg / 2, bas - haut + 6), (cx - larg / 2, bas),
                  (cx + larg / 2, bas), (cx + larg / 2, bas - haut)], NAVY, 3)


def fiole(dz, cx, bas, plein, couleur):
    """Fiole jaugée : panse ronde à fond plat, long col avec un trait de jauge.

    `plein` : 'peu' (fond de la panse) ou 'jauge' (jusqu'au trait).
    """
    r = 66
    cy = bas - r + 8
    col_g, col_d, col_h, jauge = cx - 13, cx + 13, bas - 270, bas - 215
    if plein == 'jauge':
        dz.cercle(cx, cy, r, couleur, None)
        dz.rect(col_g, jauge, col_d, cy - r + 10, fond=couleur, trait=None)
    else:
        dz.d.chord([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], 20, 160, fill=couleur)
    dz.rect(cx - r, bas, cx + r, bas + 20, fond=BLANC, trait=None)   # fond plat
    dz.arc(cx, cy, r, 0, 360 - 101, NAVY, 3)
    dz.arc(cx, cy, r, 360 - 79, 360, NAVY, 3)
    dz.ligne((cx - 52, bas), (cx + 52, bas), NAVY, 3)
    dz.ligne((col_g, col_h), (col_g, cy - r + 3), NAVY, 3)
    dz.ligne((col_d, col_h), (col_d, cy - r + 3), NAVY, 3)
    dz.ligne((col_g - 8, jauge), (col_d + 8, jauge), ROUGE, 2.5)
    return jauge


def pipette(dz, cx, haut, bas, niveau_liquide, couleur):
    """Pipette jaugée verticale : tube, renflement, pointe, deux traits."""
    renfl = (haut + bas) / 2
    if niveau_liquide is not None:
        dz.rect(cx - 3, niveau_liquide, cx + 3, bas, fond=couleur, trait=None)
        dz.cercle(cx, renfl, 16, couleur, None)
    dz.ligne((cx - 4, haut), (cx - 4, renfl - 15), NAVY, 2.5)
    dz.ligne((cx + 4, haut), (cx + 4, renfl - 15), NAVY, 2.5)
    dz.cercle(cx, renfl, 16, None, NAVY, 2.5)
    dz.ligne((cx - 4, renfl + 15), (cx - 2, bas), NAVY, 2.5)
    dz.ligne((cx + 4, renfl + 15), (cx + 2, bas), NAVY, 2.5)
    for y in (haut + 34, ):
        dz.ligne((cx - 10, y), (cx + 10, y), ROUGE, 2.5)
    dz.rect(cx - 12, haut - 40, cx + 12, haut, fond=GRIS_CLAIR, trait=NAVY, e=2, rayon=6)  # propipette


def s_dilution():
    dz = Dessin(600)
    bas = 470
    # 1. Prélèvement dans la solution mère.
    x1 = 185
    becher(dz, x1, bas, 150, 150, 100, SOLUTION_MERE)
    pipette(dz, x1, 120, bas - 30, 154, SOLUTION_MERE)
    dz.texte(x1 + 84, bas - 50, 'solution\nmère C₁', NAVY, 16, ancre='lm')
    dz.texte(x1 + 24, 154, 'trait de jauge\nde la pipette', ROUGE, 14, ancre='lm')
    # 2. Transfert dans la fiole.
    x2 = 555
    fiole(dz, x2, bas, 'peu', SOLUTION_MERE)
    pipette(dz, x2, 70, 230, None, SOLUTION_MERE)
    for y in (250, 280, 310):
        dz.cercle(x2, y, 4, SOLUTION_MERE, None)
    dz.texte(x2 + 30, 110, 'on laisse\ns’écouler V₁', NAVY, 16, ancre='lm')
    # 3. Ajout d'eau distillée jusqu'au trait de jauge.
    x3 = 925
    jauge = fiole(dz, x3, bas, 'jauge', BLEU_CLAIR)
    dz.texte(x3 + 22, jauge, 'trait de jauge', ROUGE, 15, ancre='lm')
    # Pissette.
    px, py = x3 - 130, 120
    dz.rect(px - 32, py, px + 32, py + 110, fond=(235, 240, 250), trait=NAVY, e=3, rayon=14)
    dz.polyligne([(px, py), (px, py - 30), (x3 - 30, py - 40), (x3 - 8, py + 14)], NAVY, 3)
    dz.cercle(x3 - 5, py + 34, 4, BLEU, None)
    dz.texte(px, py + 55, 'eau\ndistillée', NAVY, 14, ancre='mm')
    dz.texte(x3 + 70, bas - 60, 'solution\nfille C₂', NAVY, 16, ancre='lm')
    # Légendes des étapes.
    etapes = [(x1, '1. On prélève V₁ de solution\nmère à la pipette jaugée.'),
              (x2, '2. On verse V₁ dans une\nfiole jaugée de volume V₂.'),
              (x3, '3. On complète à l’eau distillée\njusqu’au trait, puis on agite.')]
    for x, s in etapes:
        dz.texte(x, 525, s, NAVY, 17, ancre='mm')
    dz.texte(555, 580, 'La quantité de soluté ne change pas :  C₁ × V₁ = C₂ × V₂', VERT, 18, gras=True, ancre='mm')
    return dz


# --- Leçon 363 : échelle de pH ----------------------------------------------------

def s_echelle_ph():
    dz = Dessin(640)
    x0, x1 = 90, 1020
    y1, y2 = 300, 344

    def x_de(ph):
        return x0 + (x1 - x0) * ph / 14

    n = 280
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        dz.rect(a, y1, b + 1, y2, fond=l2.couleur_ph(14 * (i + 0.5) / n), trait=None)
    dz.rect(x0, y1, x1, y2, fond=None, trait=NAVY, e=2.5)
    dz.ligne((x_de(7), y1 - 10), (x_de(7), y2 + 10), NAVY, 4)
    for ph in range(15):
        x = x_de(ph)
        dz.ligne((x, y2), (x, y2 + 10), NAVY, 2)
        dz.texte(x, y2 + 26, str(ph), NAVY, 18, gras=(ph == 7), ancre='mm')
    # Exemples de la leçon ; l'ancre évite que deux étiquettes voisines se chevauchent.
    dessus = [(1.8, 'suc gastrique (1,5 à 2)', 150, 'mb'), (7.4, 'sang (7,4)', 150, 'mb'),
              (8.2, 'eau de mer (8,2)', 230, 'lb'), (11.5, 'eau de Javel (11,5)', 150, 'mb')]
    dessous = [(2.5, 'jus de citron (2,5)', 420, 'rt'), (3, 'vinaigre (3)', 420, 'lt'),
               (7, 'eau pure (7)', 420, 'mt')]
    for ph, nom, y, ancre in dessus:
        x = x_de(ph)
        dz.ligne((x, y + 6), (x, y1), GRIS_FONCE, 2)
        dz.point(x, y1 - 1, 5, NAVY)
        dz.texte(x + (6 if ancre[0] == 'l' else 0), y, nom, NAVY, 18, ancre=ancre)
    for ph, nom, y, ancre in dessous:
        x = x_de(ph)
        dz.ligne((x, y2 + 40), (x, y - 6), GRIS_FONCE, 2)
        dx = 6 if ancre[0] == 'l' else (-6 if ancre[0] == 'r' else 0)
        dz.texte(x + dx, y, nom, NAVY, 18, ancre=ancre)
    dz.texte((x_de(0) + x_de(7)) / 2, 510, 'ACIDE : pH < 7', ROUGE, 21, gras=True, ancre='mm')
    dz.texte(x_de(7), 470, 'NEUTRE : pH = 7', VERT, 19, gras=True, ancre='mm')
    dz.texte((x_de(7) + x_de(14)) / 2, 510, 'BASIQUE : pH > 7', BLEU, 21, gras=True, ancre='mm')
    dz.fleche((x_de(6), 570), (x_de(0.3), 570), ROUGE, 3, 16)
    dz.texte((x_de(0) + x_de(7)) / 2, 596, 'de plus en plus acide', ROUGE, 17, ancre='mm')
    dz.fleche((x_de(8), 570), (x_de(13.7), 570), BLEU, 3, 16)
    dz.texte((x_de(7) + x_de(14)) / 2, 596, 'de plus en plus basique', BLEU, 17, ancre='mm')
    dz.texte(x0, 60, 'Échelle de pH à 25 °C (valeurs approchées)', NAVY, 22, gras=True, ancre='la')
    return dz


# --- Leçon 364 : précipités d'hydroxydes ------------------------------------------

def s_tubes_hydroxydes():
    dz = Dessin(560)
    tubes = [('Cu²⁺', 'Cu(OH)₂', 'bleu', (60, 110, 220)),
             ('Fe²⁺', 'Fe(OH)₂', 'vert', (96, 150, 80)),
             ('Fe³⁺', 'Fe(OH)₃', 'rouille', (176, 92, 40)),
             ('Zn²⁺', 'Zn(OH)₂', 'blanc', (246, 246, 246))]
    haut, bas, demi = 120, 380, 30
    for k, (ion, formule, nom, c) in enumerate(tubes):
        x = 190 + k * 245
        # Liquide, puis précipité au fond.
        dz.rect(x - demi, 190, x + demi, bas - demi, fond=(236, 242, 250), trait=None)
        dz.cercle(x, bas - demi, demi, c, None)
        dz.rect(x - demi, 300, x + demi, bas - demi, fond=c, trait=None)
        # Flocons sur la limite supérieure du précipité.
        for j in range(5):
            dz.cercle(x - 22 + j * 11, 300 - (j % 2) * 5, 6, c, GRIS if nom == 'blanc' else None, 1.5)
        if nom == 'blanc':
            for j in range(9):
                dz.point(x - 18 + (j % 3) * 18, 318 + (j // 3) * 18, 3, GRIS)
        # Verre du tube.
        dz.ligne((x - demi, haut), (x - demi, bas - demi), NAVY, 3)
        dz.ligne((x + demi, haut), (x + demi, bas - demi), NAVY, 3)
        dz.arc(x, bas - demi, demi, 0, 180, NAVY, 3)
        dz.ligne((x - demi - 6, haut), (x + demi + 6, haut), NAVY, 3)
        # Goutte de soude au-dessus.
        dz.point(x, haut - 28, 6, GRIS_FONCE)
        # Étiquettes : ion, formule, couleur écrite en toutes lettres.
        dz.texte(x, bas + 30, ion, NAVY, 22, gras=True, ancre='mm')
        dz.texte(x, bas + 64, formule, NAVY, 18, ancre='mm')
        dz.texte(x, bas + 96, f'précipité {nom}', NAVY, 17, ancre='mm')
    dz.texte(555, 50, 'On verse quelques gouttes de soude (ions OH⁻) dans chaque solution.', NAVY, 19, ancre='mm')
    return dz


# --- Liste des schémas -------------------------------------------------------------
# (leçon, brouillon, fichier, fonction de dessin, repère, description)

SCHEMAS = [
    (347, '04_dipoles_passifs.md', 'lecon347_schema1_caracteristiques_dipoles.png', s_caracteristiques_dipoles,
     '*[Schéma : caractéristiques intensité-tension d’un résistor, droite passant par l’origine, et d’une diode à jonction, nulle en sens inverse et qui monte brusquement après la tension de seuil]*',
     'Caractéristiques intensité-tension : pour un résistor de 100 Ω, une droite qui passe par l’origine ; pour une diode, un courant nul en sens inverse puis une montée brusque après la tension de seuil de 0,6 V'),
    (348, '05_dipoles_actifs.md', 'lecon348_schema1_caracteristique_pile.png', s_caracteristique_pile,
     '*[Schéma : caractéristique d’une pile, droite décroissante U = E − r × I coupant l’axe des tensions en E et l’axe des intensités en I_cc]*',
     'Caractéristique d’une pile : droite décroissante U = E − r × I passant par les points mesurés, qui coupe l’axe des tensions en E = 4,5 V et l’axe des intensités en I_cc = 3 A ; pente − r, avec r = 1,5 Ω'),
    (349, '06_amplificateur_operationnel.md', 'lecon349_schema1_inverseur.png', s_inverseur,
     '*[Schéma : montage amplificateur inverseur, entrée U_e reliée à l’entrée inverseuse par R₁, sortie reliée à l’entrée inverseuse par R₂, entrée non inverseuse à la masse]*',
     'Montage inverseur : la tension d’entrée U_e arrive sur l’entrée inverseuse par R₁, la sortie revient sur cette entrée par R₂, l’entrée non inverseuse est reliée à la masse ; A = U_s ÷ U_e = − R₂ ÷ R₁'),
    (350, '07_mouvement_vitesse.md', 'lecon350_schema1_enregistrements.png', l2.s_chronophotographies,
     '*[Schéma : trois enregistrements de positions à intervalles de temps égaux ; écarts égaux pour un mouvement uniforme, croissants pour un mouvement accéléré, décroissants pour un mouvement ralenti]*',
     'Trois enregistrements de positions prises à intervalles de temps égaux : écarts égaux pour un mouvement uniforme, de plus en plus grands pour un mouvement accéléré, de plus en plus petits pour un mouvement ralenti'),
    (351, '08_forces.md', 'lecon351_schema1_forces_reciproques.png', s_forces_reciproques,
     '*[Schéma : forces réciproques entre un livre et une table ; force du livre sur la table vers le bas et force de la table sur le livre vers le haut, de même longueur]*',
     'Forces réciproques, en vue éclatée : la table exerce sur le livre une force verticale vers le haut, le livre exerce sur la table une force verticale vers le bas ; même droite d’action, même longueur, deux corps différents'),
    (352, '09_poids_masse.md', 'lecon352_schema1_centre_gravite.png', base.s_suspensions,
     '*[Schéma : détermination du centre de gravité d’une plaque suspendue par deux points différents ; les deux verticales tracées au fil à plomb se coupent en G]*',
     'Centre de gravité d’une plaque : on la suspend par le point A puis par le point B et on trace chaque fois la verticale au fil à plomb ; les deux verticales se coupent au centre de gravité G'),
    (353, '10_equilibre_trois_forces.md', 'lecon353_schema1_plan_incline.png', s_plan_incline,
     '*[Schéma : caisse en équilibre sur un plan incliné de 30°, avec le poids vertical, la réaction perpendiculaire au plan et la tension du fil parallèle à la pente ; axes Ox le long de la pente et Oy perpendiculaire]*',
     'Caisse retenue par un fil sur un plan incliné de 30° sans frottement : poids vertical de 20 N, réaction perpendiculaire au plan de 17,3 N, tension du fil parallèle à la pente de 10 N ; axe Ox le long de la pente, Oy perpendiculaire'),
    (354, '11_moment_force.md', 'lecon354_schema1_moments.png', s_moments,
     '*[Schéma : barre en équilibre autour d’un axe O, avec deux poids accrochés de part et d’autre à des distances d₁ et d₂, et les bras de levier indiqués]*',
     'Barre en équilibre autour d’un axe O : une charge de 300 N à 2 m à gauche, une charge de 400 N à 1,5 m à droite ; bras de levier d₁ et d₂ cotés ; 300 × 2 = 400 × 1,5'),
    (355, '12_melanges_corps_purs.md', 'lecon355_schema1_distillation.png', base.s_distillation,
     '*[Schéma : montage de distillation, avec ballon chauffé, thermomètre, réfrigérant à eau et erlenmeyer recueillant le distillat]*',
     'Montage de distillation : ballon d’eau salée sur un chauffe-ballon, thermomètre en haut du col, réfrigérant parcouru d’eau froide, erlenmeyer qui recueille le distillat, de l’eau pure'),
    (356, '13_elements_atomes.md', 'lecon356_schema1_atome_sodium.png', l2.s_sodium,
     '*[Schéma : modèle de l’atome de sodium avec son noyau et ses 11 électrons répartis sur les couches K (2), L (8) et M (1)]*',
     'Modèle en couches de l’atome de sodium, sans échelle : un noyau de 11 protons et 12 neutrons, entouré des couches K, L et M qui portent 2, 8 et 1 électrons'),
    (357, '14_liaisons_chimiques.md', 'lecon357_schema1_maille_nacl.png', s_maille_nacl,
     '*[Schéma : maille du cristal de chlorure de sodium, cube où les ions Na⁺ et Cl⁻ alternent sur les sommets et les milieux des arêtes]*',
     'Maille du cristal de chlorure de sodium : un cube où les gros ions chlorure et les petits ions sodium alternent le long de chaque arête ; chaque ion est entouré de 6 ions de signe contraire'),
    (360, '17_solutions_aqueuses.md', 'lecon360_schema1_dilution.png', s_dilution,
     '*[Schéma : étapes d’une dilution, prélèvement à la pipette jaugée dans la solution mère, transfert dans la fiole jaugée, ajout d’eau distillée jusqu’au trait de jauge]*',
     'Trois étapes d’une dilution : prélever un volume V₁ de solution mère à la pipette jaugée, le verser dans une fiole jaugée, compléter à l’eau distillée jusqu’au trait de jauge ; C₁ × V₁ = C₂ × V₂'),
    (363, '20_ph_indicateurs.md', 'lecon363_schema1_echelle_ph.png', s_echelle_ph,
     '*[Schéma : échelle de pH de 0 à 14, avec la zone acide à gauche, neutre à 7 et basique à droite, et des exemples placés dessus]*',
     'Échelle de pH de 0 à 14 : acide en dessous de 7, neutre à 7, basique au-dessus ; suc gastrique 1,5 à 2, jus de citron 2,5, vinaigre 3, eau pure 7, sang 7,4, eau de mer 8,2, eau de Javel 11,5'),
    (364, '21_caracterisation_ions.md', 'lecon364_schema1_hydroxydes.png', s_tubes_hydroxydes,
     '*[Schéma : quatre tubes à essais avec les précipités d’hydroxydes de cuivre (bleu), de fer II (vert), de fer III (rouille) et de zinc (blanc)]*',
     'Quatre tubes à essais après ajout de soude : précipité bleu d’hydroxyde de cuivre II, vert d’hydroxyde de fer II, rouille d’hydroxyde de fer III et blanc d’hydroxyde de zinc'),
]


def main():
    DOSSIER.mkdir(parents=True, exist_ok=True)
    manifeste = []
    for lecon_id, brouillon, fichier, fonction, repere, description in SCHEMAS:
        # Le repère doit figurer tel quel dans le brouillon (et donc dans lecons.corps).
        assert repere in (BROUILLONS / brouillon).read_text(encoding='utf-8'), fichier
        # Mêmes règles que deposer_schemas.py : au plus 300 caractères, ni crochet ni retour à la ligne.
        assert len(description) <= 300 and not any(c in description for c in '[]\n'), fichier
        chemin = sauver(fonction(), fichier)
        print(f'{fichier} : {chemin.stat().st_size // 1024} Ko')
        manifeste.append({'lecon_id': lecon_id, 'fichier': fichier, 'repere': repere, 'description': description})
    with open(DOSSIER / 'manifeste_schemas.json', 'w', encoding='utf-8') as f:
        json.dump(manifeste, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
