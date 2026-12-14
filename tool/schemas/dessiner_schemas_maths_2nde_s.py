"""Dessine les 5 schémas des leçons de mathématiques de Seconde S (333, 335, 340, 342 et 343).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_maths_2nde_s.py

Produit dans contenu/schemas_maths_2nde_s/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile, la palette (script des sciences physiques de 4ème)
    et la classe `Repere` du script des maths de Seconde L : tout ce qui est
    tracé dans un repère est calculé à partir des données de la leçon ;
  - région solution (leçon 333) : même convention que la Seconde L, on hachure
    ce qui NE convient PAS et la région solution reste blanche ; une étiquette
    le redit, la hachure n'est pas le seul repère ;
  - transformations (leçon 342) : trois panneaux côte à côte plutôt qu'une
    seule figure, pour que les trois images ne se chevauchent pas ; dans chaque
    panneau, le triangle de départ est en trait plein et son image en tirets,
    avec des noms écrits (A′, B′, C′) : la couleur n'est jamais le seul moyen
    de les distinguer ;
  - cube (leçon 343) : perspective cavalière (fuyantes à 45°, réduites de
    moitié), arêtes cachées en pointillés, comme le décrit la leçon.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import BLANC, BLEU, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE, ROUGE, VERT
from dessiner_schemas_maths_2nde import Repere, boite

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_maths_2nde_s'


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la Seconde S."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


def hachurer_cadre(dz, g, h, d, b, pas=14):
    """Hachures à 45° sur tout le rectangle (g, h)-(d, b)."""
    k = g + h
    while k < d + b:
        x1, x2 = max(g, k - b), min(d, k - h)
        if x1 < x2:
            dz.ligne((x1, k - x1), (x2, k - x2), GRIS, 1.5)
        k += pas


# --- Leçon 333 : région solution et programmation linéaire ----------------------------

def s_region_solution():
    dz = Dessin(620)
    rp = Repere(dz, 80, 30, -1.2, 8.4, -1.2, 5.8, 58)

    hachurer_cadre(dz, rp.gauche, rp.haut, rp.droite, rp.bas)
    sommets = [(0, 0), (6, 0), (4, 2), (0, 4)]
    dz.poly([rp.px(*p) for p in sommets], fond=BLANC)

    rp.axes(sauf_x=(4, 6), sauf_y=(2, 4), fond=True)
    # Les deux droites frontières, coupées au cadre, puis le bord de la région.
    rp.segment((0.2, 5.8), (7.2, -1.2), BLEU, 3)                 # x + y = 6, coupée au cadre
    rp.segment((-1.2, 4.6), (8.4, -0.2), ORANGE, 3)              # x + 2y = 8
    dz.poly([rp.px(*p) for p in sommets], trait=NAVY, e=4)
    boite(dz, *rp.px(2.9, 3.6), 'x + y = 6', BLEU, 17, ancre='lm', bord=BLEU)
    boite(dz, *rp.px(5.6, 1.75), 'x + 2y = 8', ORANGE, 17, ancre='lm', bord=ORANGE)

    for (x, y), s, dx, dy, a in [((0, 4), '(0 ; 4)', 12, -18, 'lm'), ((6, 0), '(6 ; 0)', 4, 22, 'lm'),
                                 ((4, 2), '(4 ; 2)', 14, -16, 'lm')]:
        rp.point(x, y, ROUGE, 7)
        px, py = rp.px(x, y)
        boite(dz, px + dx, py + dy, s, ROUGE, 16, ancre=a, bord=ROUGE)
    dz.texte(*rp.px(1.9, 1.4), 'région solution\n(laissée blanche)', NAVY, 17, gras=True, ancre='mm')

    x0 = 690
    dz.texte(x0, 60, 'Système :', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 94, 'x ≥ 0 ;  y ≥ 0\nx + y ≤ 6\nx + 2y ≤ 8', NAVY, 19, ancre='la')
    dz.texte(x0, 220, 'Bénéfice B = 3 000x + 5 000y', NAVY, 17, gras=True, ancre='la')
    dz.texte(x0, 254, 'aux sommets :\n(6 ; 0) : 18 000 F\n(4 ; 2) : 22 000 F  ← maximum\n(0 ; 4) : 20 000 F',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 410, 'Partie hachurée : points qui ne\nvérifient pas au moins une\ninéquation.',
             GRIS_FONCE, 15, ancre='la')
    return dz


# --- Leçon 335 : barycentre par associativité ----------------------------------------

def s_barycentre():
    dz = Dessin(520)
    A, B, C = (120, 440), (560, 440), (420, 80)
    H = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    G = ((H[0] + C[0]) / 2, (H[1] + C[1]) / 2)

    dz.poly([A, B, C], trait=NAVY, e=3)
    dz.ligne(H, C, ORANGE, 3, tirets=10)
    # Marques d'égalité : deux traits sur [AH] et [HB], un sur [HG] et [GC].
    def marque(p, q, n):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        lg = math.hypot(dx, dy)
        nx, ny = -dy / lg * 9, dx / lg * 9
        ux, uy = dx / lg * 5, dy / lg * 5
        for i in range(n):
            o = (i - (n - 1) / 2) * 2
            dz.ligne((mx + o * ux - nx, my + o * uy - ny), (mx + o * ux + nx, my + o * uy + ny), GRIS_FONCE, 2.5)
    marque(A, H, 2)
    marque(H, B, 2)
    marque(H, G, 1)
    marque(G, C, 1)

    for (x, y), nom, dx, dy, a in [(A, 'A (1)', -10, 16, 'rm'), (B, 'B (1)', 10, 16, 'lm'),
                                   (C, 'C (2)', 12, -8, 'lm')]:
        dz.point(x, y, 7, NAVY)
        dz.texte(x + dx, y + dy, nom, NAVY, 20, gras=True, ancre=a)
    dz.point(*H, 7, ORANGE)
    dz.texte(H[0], H[1] + 24, 'H (2)', ORANGE, 20, gras=True, ancre='mt')
    dz.point(*G, 8, ROUGE)
    boite(dz, G[0] + 22, G[1], 'G', ROUGE, 20, ancre='lm', bord=ROUGE)

    x0 = 680
    dz.texte(x0, 70, 'Construction de G,\nbarycentre de (A ; 1), (B ; 1), (C ; 2)', NAVY, 18, gras=True, ancre='la')
    dz.texte(x0, 160, '1. H, barycentre de (A ; 1), (B ; 1),\n    est le milieu de [AB] ;\n    on lui donne le poids 1 + 1 = 2.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 270, '2. G est le barycentre de (H ; 2)\n    et (C ; 2) : c’est le milieu\n    de [HC].',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 380, 'Les traits sur les segments\nmarquent les longueurs égales.', GRIS_FONCE, 15, ancre='la')
    return dz


# --- Leçon 340 : cercle trigonométrique -----------------------------------------------

def s_cercle_trigo():
    dz = Dessin(620)
    cx, cy, r = 330, 310, 220
    x = math.radians(50)
    M = (cx + r * math.cos(x), cy - r * math.sin(x))

    # Axes et cercle.
    dz.fleche((cx - r - 60, cy), (cx + r + 70, cy), NAVY, 2.5, 14)
    dz.fleche((cx, cy + r + 50), (cx, cy - r - 60), NAVY, 2.5, 14)
    dz.cercle(cx, cy, r, trait=BLEU, e=3.5)
    dz.texte(cx - 10, cy + 10, 'O', NAVY, 18, ancre='rt')

    # Angle x : arc fléché dans le sens direct.
    dz.arc(cx, cy, 62, -50, 0, ORANGE, 3)
    a = math.radians(50)
    bout = (cx + 62 * math.cos(a), cy - 62 * math.sin(a))
    avant = (cx + 62 * math.cos(a - 0.15), cy - 62 * math.sin(a - 0.15))
    dz.pointe(avant, bout, ORANGE, 14)
    dz.texte(cx + 80, cy - 34, 'x', ORANGE, 22, gras=True, ancre='lm')

    # Rayon OM et projections.
    dz.ligne((cx, cy), M, NAVY, 3)
    dz.ligne(M, (M[0], cy), VERT, 2.5, tirets=8)
    dz.ligne(M, (cx, M[1]), VERT, 2.5, tirets=8)
    dz.ligne((cx, cy), (M[0], cy), VERT, 6)
    dz.ligne((cx, cy), (cx, M[1]), VERT, 6)
    boite(dz, M[0], cy + 26, 'cos x', VERT, 17, bord=VERT)
    boite(dz, cx - 14, M[1], 'sin x', VERT, 17, ancre='rm', bord=VERT)
    dz.point(*M, 8, ROUGE)
    boite(dz, M[0] + 18, M[1] - 22, 'M(cos x ; sin x)', ROUGE, 17, ancre='lm', bord=ROUGE)

    # Points remarquables du cercle.
    for (px, py), s, dx, dy, an in [((cx + r, cy), '0 (point I)', 10, 20, 'lt'),
                                    ((cx, cy - r), 'π/2', 12, -14, 'lb'),
                                    ((cx - r, cy), 'π', -10, -14, 'rb'),
                                    ((cx, cy + r), '−π/2', 12, 14, 'lt')]:
        dz.point(px, py, 6, NAVY)
        dz.texte(px + dx, py + dy, s, NAVY, 18, ancre=an)
    dz.texte(cx + r * 0.72, cy + r * 0.78, 'rayon 1', BLEU, 16, ancre='lm')

    x0 = 700
    dz.texte(x0, 80, 'Cercle trigonométrique', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 116, 'centre O, rayon 1,\nparcouru dans le sens direct\n(contraire des aiguilles\nd’une montre).',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 250, 'Le point M associé au réel x\na pour coordonnées\n(cos x ; sin x).', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 370, 'cos² x + sin² x = 1', NAVY, 19, gras=True, ancre='la')
    dz.texte(x0, 410, 'Sur la figure, x = 50° (5π/18) :\ncos x ≈ 0,64 et sin x ≈ 0,77.', GRIS_FONCE, 15, ancre='la')
    return dz


# --- Leçon 342 : trois transformations -----------------------------------------------

def s_transformations():
    dz = Dessin(520)
    tri = [(0, 0), (2, 0), (0.5, 1.5)]
    noms = ['A', 'B', 'C']

    def panneau(gauche, titre, image, omega, fleche_u=None):
        rp = Repere(dz, gauche, 90, -1.3, 4.9, -1.3, 5.0, 54)
        dz.texte((rp.gauche + rp.droite) / 2, 50, titre, NAVY, 18, gras=True, ancre='mm')
        dz.rect(rp.gauche - 6, rp.haut - 6, rp.droite + 6, rp.bas + 6, fond=None, trait=GRIS_CLAIR, e=2, rayon=8)
        depart = [rp.px(*p) for p in tri]
        arrivee = [rp.px(*image(p)) for p in tri]
        dz.poly(depart, trait=NAVY, e=3)
        for i, (a, b) in enumerate(zip(arrivee, arrivee[1:] + arrivee[:1])):
            dz.ligne(a, b, ORANGE, 3, tirets=9)
        for p, q, n in zip(depart, arrivee, noms):
            dz.point(*p, 5, NAVY)
            dz.point(*q, 5, ORANGE)
            dz.texte(p[0] - 6, p[1] + 6, n, NAVY, 17, gras=True, ancre='rt')
            dz.texte(q[0] + 6, q[1] - 6, n + '′', ORANGE, 17, gras=True, ancre='lb')
        if omega is not None:
            o = rp.px(*omega)
            dz.point(*o, 7, ROUGE)
            dz.texte(o[0] - 8, o[1] + 8, 'Ω', ROUGE, 20, gras=True, ancre='rt')
        if fleche_u is not None:
            a, b = rp.px(*fleche_u[0]), rp.px(*fleche_u[1])
            dz.fleche(a, b, VERT, 3, 14)
            tx, ty = (a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2 + 14
            dz.texte(tx, ty, 'u', VERT, 22, gras=True, ancre='lt')
            dz.fleche((tx, ty - 4), (tx + 16, ty - 4), VERT, 2, 7)
        return rp

    # 1. Translation de vecteur u⃗(2 ; 2,5).
    panneau(30, 'Translation de vecteur u', lambda p: (p[0] + 2, p[1] + 2.5), None,
            fleche_u=((-0.9, 2.4), (1.1, 4.9)))
    # 2. Homothétie de centre Ω(0,7 ; −0,8) et de rapport 2.
    om = (0.7, -0.8)
    rp2 = panneau(385, 'Homothétie de centre Ω, rapport 2',
                  lambda p: (om[0] + 2 * (p[0] - om[0]), om[1] + 2 * (p[1] - om[1])), om)
    for p in tri[1:]:
        q = (om[0] + 2 * (p[0] - om[0]), om[1] + 2 * (p[1] - om[1]))
        dz.ligne(rp2.px(*om), rp2.px(*q), GRIS, 1.5, tirets=5)
    # 3. Rotation de centre Ω(2,6 ; 1,8) et d'angle π/2 (sens direct).
    o3 = (2.6, 1.8)

    def rot(p):
        dx, dy = p[0] - o3[0], p[1] - o3[1]
        return (o3[0] - dy, o3[1] + dx)
    rp3 = panneau(740, 'Rotation de centre Ω, angle π/2', rot, o3)
    # Angle droit entre ΩB et ΩB′ pour montrer le quart de tour.
    dz.ligne(rp3.px(*o3), rp3.px(*tri[1]), GRIS, 1.5, tirets=5)
    dz.ligne(rp3.px(*o3), rp3.px(*rot(tri[1])), GRIS, 1.5, tirets=5)

    dz.texte(555, 480, 'Triangle de départ ABC en trait plein ; image A′B′C′ en tirets.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 343 : cube en perspective cavalière ----------------------------------------

def s_cube():
    dz = Dessin(520)
    a, k = 260, 0.5                         # arête de face, coefficient des fuyantes
    fx, fy = a * k * math.cos(math.radians(45)), a * k * math.sin(math.radians(45))
    ox, oy = 150, 440                       # sommet A (devant, en bas, à gauche)
    P = {
        'A': (ox, oy), 'B': (ox + a, oy), 'C': (ox + a + fx, oy - fy), 'D': (ox + fx, oy - fy),
    }
    for bas, haut in zip('ABCD', 'EFGH'):
        P[haut] = (P[bas][0], P[bas][1] - a)

    cachees = [('A', 'D'), ('D', 'C'), ('D', 'H')]
    visibles = [('A', 'B'), ('B', 'C'), ('A', 'E'), ('B', 'F'), ('C', 'G'),
                ('E', 'F'), ('F', 'G'), ('G', 'H'), ('H', 'E')]
    for p, q in cachees:
        dz.ligne(P[p], P[q], GRIS_FONCE, 2.5, tirets=9)
    for p, q in visibles:
        dz.ligne(P[p], P[q], NAVY, 3.5)

    decal = {'A': (-12, 10, 'rt'), 'B': (10, 10, 'lt'), 'C': (12, 4, 'lm'), 'D': (-12, -6, 'rb'),
             'E': (-12, -4, 'rb'), 'F': (10, 8, 'lt'), 'G': (12, -4, 'lb'), 'H': (-12, -8, 'rb')}
    for n, (x, y) in P.items():
        dx, dy, an = decal[n]
        dz.point(x, y, 5, NAVY)
        dz.texte(x + dx, y + dy, n, NAVY, 22, gras=True, ancre=an)

    x0 = 640
    dz.texte(x0, 70, 'Cube ABCDEFGH', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 108, 'Face ABCD en bas, EFGH en haut ;\nE au-dessus de A, F de B,\nG de C, H de D.',
             GRIS_FONCE, 16, ancre='la')
    dz.ligne((x0, 220), (x0 + 50, 220), NAVY, 3.5)
    dz.texte(x0 + 62, 220, 'arête visible', GRIS_FONCE, 16, ancre='lm')
    dz.ligne((x0, 256), (x0 + 50, 256), GRIS_FONCE, 2.5, tirets=9)
    dz.texte(x0 + 62, 256, 'arête cachée (pointillés)', GRIS_FONCE, 16, ancre='lm')
    dz.texte(x0, 300, 'Perspective cavalière : la face\nde devant ABFE est en vraie\ngrandeur ; les fuyantes (AD, BC…)\nsont inclinées à 45° et réduites.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 430, '(AB) et (CG) : non coplanaires.', NAVY, 16, gras=True, ancre='la')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (333, 'lecon333_schema1_region_solution.png', s_region_solution,
     '*[Schéma : région du plan solution du système x ≥ 0, y ≥ 0, x + y ≤ 6, x + 2y ≤ 8, avec les quatre sommets (0 ; 0), (6 ; 0), (4 ; 2) et (0 ; 4)]*',
     'Région solution du système x ≥ 0, y ≥ 0, x + y ≤ 6, x + 2y ≤ 8 : le quadrilatère de sommets (0 ; 0), (6 ; 0), (4 ; 2) et (0 ; 4) est laissé blanc, le reste est hachuré ; le bénéfice est maximal au sommet (4 ; 2)'),
    (335, 'lecon335_schema1_barycentre.png', s_barycentre,
     '*[Schéma : construction du barycentre G de (A ; 1), (B ; 1), (C ; 2) : H milieu de [AB], puis G milieu de [HC]]*',
     'Construction du barycentre G de (A ; 1), (B ; 1), (C ; 2) : H est le milieu du segment AB, affecté du poids 2, puis G est le milieu du segment HC'),
    (340, 'lecon340_schema1_cercle_trigonometrique.png', s_cercle_trigo,
     '*[Schéma : cercle trigonométrique de centre O et de rayon 1, avec un point M repéré par l’angle x, ses coordonnées cos x sur l’axe des abscisses et sin x sur l’axe des ordonnées, et les points des angles 0, π/2, π et −π/2]*',
     'Cercle trigonométrique de centre O et de rayon 1 : le point M associé à l’angle x a pour coordonnées cos x, lue sur l’axe des abscisses, et sin x, lue sur l’axe des ordonnées ; les points des angles 0, π/2, π et −π/2 sont marqués'),
    (342, 'lecon342_schema1_transformations.png', s_transformations,
     '*[Schéma : un triangle ABC et ses images par une translation de vecteur u⃗, par une homothétie de centre Ω et de rapport 2, et par une rotation de centre Ω et d’angle π/2]*',
     'Trois panneaux : un triangle ABC et son image A′B′C′ par une translation de vecteur u, par une homothétie de centre Ω et de rapport 2, puis par une rotation de centre Ω et d’angle π/2'),
    (343, 'lecon343_schema1_cube.png', s_cube,
     '*[Schéma : cube ABCDEFGH en perspective cavalière, face ABCD en bas et EFGH en haut, avec les arêtes cachées en pointillés]*',
     'Cube ABCDEFGH en perspective cavalière, face ABCD en bas et EFGH en haut, E au-dessus de A ; les arêtes cachées AD, DC et DH sont en pointillés'),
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
