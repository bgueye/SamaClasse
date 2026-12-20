"""Dessine les 6 schémas des leçons de mathématiques de 5ème (378, 379, 380, 382, 383 et 387).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_maths_5e.py

Produit dans contenu/schemas_maths_5e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile et la palette du script des sciences physiques de
    4ème, et la classe `Repere` du script des maths de Seconde L : les
    figures sont calculées à partir des données de la leçon (coordonnées,
    angle de 65°, longueurs du prisme), pas placées à l'œil ;
  - symétrie centrale (leçon 379) : le triangle de départ est en trait plein,
    son symétrique en tirets, avec des noms écrits (A′, B′, C′) : la couleur
    n'est jamais le seul moyen de les distinguer ;
  - angles et sécante (leçon 380) : la sécante fait 65° avec les parallèles,
    comme l'exemple de la leçon (Â₁ = 65°) ; la numérotation des angles suit
    exactement le texte (1 en haut à droite, puis sens des aiguilles d'une
    montre), sinon les paires citées dans la leçon seraient fausses ;
  - médiatrices (leçon 382) : triangle à angles aigus, pour que le centre du
    cercle circonscrit tombe à l'intérieur ; angles droits et longueurs
    égales codés comme au tableau ;
  - prisme (leçon 387) : perspective cavalière (fuyantes à 45°, réduites de
    moitié), arêtes cachées en pointillés ; le patron est à l'échelle, les
    longueurs écrites sont celles de la leçon (3, 4, 5 et 6 cm).

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
import math
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import BLEU, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE, ROUGE, VERT
from dessiner_schemas_maths_2nde import Repere, boite

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_maths_5e'


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de la 5ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Petits outils de géométrie ------------------------------------------------------

def milieu(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def marque_egalite(dz, p, q, n, c=GRIS_FONCE):
    """`n` petits traits au milieu de [pq] : codage des longueurs égales."""
    mx, my = milieu(p, q)
    dx, dy = q[0] - p[0], q[1] - p[1]
    lg = math.hypot(dx, dy)
    nx, ny = -dy / lg * 9, dx / lg * 9
    ux, uy = dx / lg * 5, dy / lg * 5
    for i in range(n):
        o = (i - (n - 1) / 2) * 2
        dz.ligne((mx + o * ux - nx, my + o * uy - ny), (mx + o * ux + nx, my + o * uy + ny), c, 2.5)


def angle_droit(dz, sommet, vers1, vers2, t=16, c=NAVY):
    """Petit carré d'angle droit au sommet, entre les directions vers1 et vers2."""
    def unit(v):
        lg = math.hypot(v[0] - sommet[0], v[1] - sommet[1])
        return ((v[0] - sommet[0]) / lg, (v[1] - sommet[1]) / lg)
    u, v = unit(vers1), unit(vers2)
    a = (sommet[0] + u[0] * t, sommet[1] + u[1] * t)
    b = (sommet[0] + (u[0] + v[0]) * t, sommet[1] + (u[1] + v[1]) * t)
    cc = (sommet[0] + v[0] * t, sommet[1] + v[1] * t)
    dz.polyligne([a, b, cc], c, 2)


def chevron(dz, p, q, n=1, c=NAVY):
    """Petites flèches « > » au milieu de [pq] : codage des côtés parallèles."""
    mx, my = milieu(p, q)
    dx, dy = q[0] - p[0], q[1] - p[1]
    lg = math.hypot(dx, dy)
    ux, uy = dx / lg, dy / lg
    nx, ny = -uy, ux
    for i in range(n):
        cx, cy = mx + (i - (n - 1) / 2) * 12 * ux, my + (i - (n - 1) / 2) * 12 * uy
        pointe = (cx + ux * 6, cy + uy * 6)
        dz.polyligne([(cx - ux * 6 + nx * 7, cy - uy * 6 + ny * 7), pointe,
                      (cx - ux * 6 - nx * 7, cy - uy * 6 - ny * 7)], c, 2.5)


# --- Leçon 378 : repère et coordonnées ----------------------------------------------

def s_repere():
    dz = Dessin(470)
    rp = Repere(dz, 50, 40, -4.6, 5.6, -3.2, 4.4, 52)
    rp.quadrillage()
    rp.axes(sauf_x=(-3, 1, 4), sauf_y=(-2, 1, 2, 3))
    # Unités OI et OJ mises en valeur.
    rp.segment((0, 0), (1, 0), BLEU, 5)
    rp.segment((0, 0), (0, 1), BLEU, 5)
    dz.texte(*rp.px(1, -0.15), 'I', BLEU, 17, gras=True, ancre='mt')
    dz.texte(*rp.px(-0.15, 1), 'J', BLEU, 17, gras=True, ancre='rm')

    points = [('A(2 ; 3)', (2, 3), (10, -10, 'lb')),
              ('B(−3 ; 2)', (-3, 2), (-10, -10, 'rb')),
              ('C(−3 ; −2)', (-3, -2), (-10, 12, 'rt')),
              ('D(4 ; 0)', (4, 0), (6, -12, 'lb')),
              ('E(0 ; −2)', (0, -2), (10, 12, 'lt'))]
    # Traits de lecture des coordonnées de A : on avance de 2, puis on monte de 3.
    rp.segment((2, 0), (2, 3), ORANGE, 2.5, tirets=7)
    rp.segment((0, 3), (2, 3), ORANGE, 2.5, tirets=7)
    for nom, (x, y), (dx, dy, an) in points:
        rp.point(x, y, ROUGE, 7)
        px, py = rp.px(x, y)
        boite(dz, px + dx, py + dy, nom, ROUGE, 16, ancre=an[0] + 'm', bord=ROUGE)

    x0 = 640
    dz.texte(x0, 50, 'Repère orthonormal (O, I, J)', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 88, 'OI = OJ : même unité sur les\ndeux axes.', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 160, 'M(x ; y) : x est l’abscisse,\nlue sur l’axe horizontal ;\ny est l’ordonnée, lue sur\nl’axe vertical.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 290, 'Pour placer A(2 ; 3) : on avance\nde 2 vers la droite, puis on\nmonte de 3 (tirets).',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 390, 'D est sur l’axe des abscisses ;\nE est sur l’axe des ordonnées.', NAVY, 16, gras=True, ancre='la')
    return dz


# --- Leçon 379 : symétrique d'un triangle par rapport à un point ---------------------

def s_symetrie_centrale():
    dz = Dessin(500)
    O = (330, 250)
    A, B, C = (100, 100), (260, 60), (190, 190)
    def sym(p):
        return (2 * O[0] - p[0], 2 * O[1] - p[1])
    A2, B2, C2 = sym(A), sym(B), sym(C)

    # Segments [AA′], [BB′], [CC′] qui passent par O, avec le codage OA = OA′, etc.
    for p, q, n in [(A, A2, 1), (B, B2, 2), (C, C2, 3)]:
        dz.ligne(p, q, GRIS, 1.8, tirets=6)
        marque_egalite(dz, p, O, n)
        marque_egalite(dz, O, q, n)
    dz.poly([A, B, C], trait=NAVY, e=3.5)
    for a, b in zip([A2, B2, C2], [B2, C2, A2]):
        dz.ligne(a, b, ORANGE, 3.5, tirets=10)

    for p, nom, dx, dy, an in [(A, 'A', -10, -4, 'rb'), (B, 'B', 0, -12, 'mb'), (C, 'C', -10, 10, 'rt')]:
        dz.point(*p, 6, NAVY)
        dz.texte(p[0] + dx, p[1] + dy, nom, NAVY, 21, gras=True, ancre=an)
    for p, nom, dx, dy, an in [(A2, 'A′', 10, 6, 'lt'), (B2, 'B′', 0, 12, 'mt'), (C2, 'C′', 12, -8, 'lb')]:
        dz.point(*p, 6, ORANGE)
        dz.texte(p[0] + dx, p[1] + dy, nom, ORANGE, 21, gras=True, ancre=an)
    dz.point(*O, 7, ROUGE)
    boite(dz, O[0] + 26, O[1] - 6, 'O', ROUGE, 19, ancre='lm', bord=ROUGE)

    x0 = 660
    dz.texte(x0, 60, 'Symétrie de centre O', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 98, 'O est le milieu de [AA′],\nde [BB′] et de [CC′] :\nles traits codent OA = OA′,\nOB = OB′ et OC = OC′.',
             GRIS_FONCE, 16, ancre='la')
    dz.ligne((x0, 252), (x0 + 50, 252), NAVY, 3.5)
    dz.texte(x0 + 62, 252, 'triangle ABC', GRIS_FONCE, 16, ancre='lm')
    dz.ligne((x0, 288), (x0 + 50, 288), ORANGE, 3.5, tirets=10)
    dz.texte(x0 + 62, 288, 'symétrique A′B′C′', GRIS_FONCE, 16, ancre='lm')
    dz.texte(x0, 330, 'Les deux triangles sont\nsuperposables ; chaque côté\nest parallèle à son symétrique\n(AB) // (A′B′).',
             GRIS_FONCE, 16, ancre='la')
    return dz


# --- Leçon 380 : deux parallèles coupées par une sécante -----------------------------

def s_angles_secante():
    dz = Dessin(520)
    alpha = math.radians(65)                     # angle de la sécante avec les parallèles
    ux, uy = math.cos(alpha), -math.sin(alpha)   # direction « vers le haut à droite » (y vers le bas)
    yA, yB = 160, 360
    A = (300, yA)
    # La sécante monte vers la droite : B, plus bas, est donc à gauche de A.
    B = (A[0] - (yB - yA) / math.tan(alpha), yB)

    # Les deux parallèles et la sécante.
    for y, nom in [(yA, '(D)'), (yB, '(D′)')]:
        dz.ligne((40, y), (590, y), NAVY, 3.5)
        dz.texte(598, y, nom, NAVY, 20, gras=True, ancre='lm')
        chevron(dz, (440, y), (520, y))
    haut = (A[0] + ux * 130, A[1] + uy * 130)
    bas = (B[0] - ux * 130, B[1] - uy * 130)
    dz.ligne(bas, haut, ORANGE, 3.5)
    dz.texte(haut[0] + 10, haut[1], '(Δ)', ORANGE, 20, gras=True, ancre='lm')

    # Numéros des angles, placés sur la bissectrice de chaque secteur.
    # Secteurs en degrés « mathématiques » (sens direct depuis la droite) :
    # 1 en haut à droite, 2 en bas à droite, 3 en bas à gauche, 4 en haut à gauche.
    secteurs = {1: (0, 65), 4: (65, 180), 3: (180, 245), 2: (245, 360)}
    for P, nom, dxn in [(A, 'A', -1), (B, 'B', -1)]:
        dz.point(*P, 7, ROUGE)
        for num, (d1, d2) in secteurs.items():
            m = math.radians((d1 + d2) / 2)
            r = 40 if num in (1, 3) else 34
            x, y = P[0] + r * math.cos(m), P[1] - r * math.sin(m)
            dz.cercle(x, y, 13, fond=(255, 255, 255), trait=GRIS_FONCE, e=1.5)
            dz.texte(x, y, str(num), NAVY, 16, gras=True, ancre='mm')
        # Arc de l'angle 1, celui de l'exemple de la leçon (65°).
        dz.arc(P[0], P[1], 62, -65, 0, VERT, 3)
        dz.texte(P[0] - 70, P[1] - 10, nom, ROUGE, 22, gras=True, ancre='rb')
    dz.texte(A[0] + 70, A[1] - 44, '65°', VERT, 16, gras=True, ancre='lm')
    dz.texte(B[0] + 70, B[1] - 44, '65°', VERT, 16, gras=True, ancre='lm')

    x0 = 690
    dz.texte(x0, 50, '(D) // (D′), sécante (Δ)', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 90, 'Angles numérotés de 1 à 4 dans\nle sens des aiguilles d’une\nmontre, 1 en haut à droite.',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 170, 'Alternes-internes :', NAVY, 16, gras=True, ancre='la')
    dz.texte(x0, 194, '3 en A et 1 en B ;\n2 en A et 4 en B', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 252, 'Alternes-externes :', NAVY, 16, gras=True, ancre='la')
    dz.texte(x0, 276, '1 en A et 3 en B ;\n4 en A et 2 en B', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 334, 'Correspondants :', NAVY, 16, gras=True, ancre='la')
    dz.texte(x0, 358, '1 en A et 1 en B ;\n2 en A et 2 en B…', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 420, 'Les droites étant parallèles,\nces paires d’angles ont la même\nmesure (ici les angles 1 font 65°).',
             GRIS_FONCE, 16, ancre='la')
    return dz


# --- Leçon 382 : médiatrices et cercle circonscrit ----------------------------------

def centre_cercle_circonscrit(A, B, C):
    ax, ay = A
    bx, by = B
    cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    return (ux, uy)


def s_mediatrices():
    dz = Dessin(560)
    A, B, C = (120, 420), (520, 440), (330, 110)
    O = centre_cercle_circonscrit(A, B, C)
    R = math.dist(O, A)

    dz.cercle(*O, R, trait=BLEU, e=2.5)
    # Chaque médiatrice : perpendiculaire au côté en son milieu, prolongée de part et d'autre de O.
    for (p, q), n in [((A, B), 1), ((B, C), 2), ((C, A), 3)]:
        m = milieu(p, q)
        dx, dy = q[0] - p[0], q[1] - p[1]
        lg = math.hypot(dx, dy)
        nx, ny = -dy / lg, dx / lg
        # Orientation de la normale vers O, pour prolonger au-delà de O.
        if (O[0] - m[0]) * nx + (O[1] - m[1]) * ny < 0:
            nx, ny = -nx, -ny
        t_o = (O[0] - m[0]) * nx + (O[1] - m[1]) * ny
        debut = (m[0] - nx * 70, m[1] - ny * 70)
        fin = (m[0] + nx * (t_o + 80), m[1] + ny * (t_o + 80))
        dz.ligne(debut, fin, ORANGE, 2.5)
        angle_droit(dz, m, q, (m[0] + nx, m[1] + ny), 13, ORANGE)
        marque_egalite(dz, p, m, n)
        marque_egalite(dz, m, q, n)
    dz.poly([A, B, C], trait=NAVY, e=3.5)
    for p, nom, dx, dy, an in [(A, 'A', -12, 8, 'rt'), (B, 'B', 12, 8, 'lt'), (C, 'C', 0, -14, 'mb')]:
        dz.point(*p, 6, NAVY)
        dz.texte(p[0] + dx, p[1] + dy, nom, NAVY, 22, gras=True, ancre=an)
    # Rayons en pointillés : OA = OB = OC.
    for p in (A, B, C):
        dz.ligne(O, p, GRIS, 1.8, tirets=6)
    dz.point(*O, 7, ROUGE)
    boite(dz, O[0] + 16, O[1] - 18, 'O', ROUGE, 20, ancre='lm', bord=ROUGE)

    x0 = 700
    dz.texte(x0, 60, 'Médiatrices du triangle ABC', NAVY, 20, gras=True, ancre='la')
    dz.texte(x0, 100, 'Chaque médiatrice est\nperpendiculaire à un côté\nen son milieu (codages).',
             GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 200, 'Les trois médiatrices se\ncoupent en un même point O.', GRIS_FONCE, 16, ancre='la')
    dz.texte(x0, 280, 'OA = OB = OC : O est le\ncentre du cercle circonscrit,\nqui passe par A, B et C.',
             NAVY, 16, gras=True, ancre='la')
    dz.ligne((x0, 400), (x0 + 50, 400), ORANGE, 2.5)
    dz.texte(x0 + 62, 400, 'médiatrice', GRIS_FONCE, 16, ancre='lm')
    dz.cercle(x0 + 25, 440, 14, trait=BLEU, e=2.5)
    dz.texte(x0 + 62, 440, 'cercle circonscrit', GRIS_FONCE, 16, ancre='lm')
    return dz


# --- Leçon 383 : trois sortes de trapèzes -------------------------------------------

def s_trapezes():
    dz = Dessin(430)

    def panneau(g, titre, pts, legende):
        dz.rect(g, 30, g + 340, 400, fond=None, trait=GRIS_CLAIR, e=2, rayon=8)
        dz.texte(g + 170, 62, titre, NAVY, 19, gras=True, ancre='mm')
        dz.poly(pts, trait=NAVY, e=3.5)
        # Bases : côtés [pts0 pts1] (grande base, en bas) et [pts3 pts2] (petite base, en haut).
        chevron(dz, pts[0], pts[1])
        chevron(dz, pts[3], pts[2])
        dz.texte(g + 170, 370, legende, GRIS_FONCE, 15, ancre='mm')

    # 1. Trapèze quelconque.
    g = 20
    t1 = [(g + 40, 300), (g + 300, 300), (g + 250, 140), (g + 110, 140)]
    panneau(g, 'Trapèze', t1, 'deux côtés parallèles (bases)')
    dz.texte(g + 170, 318, 'grande base', GRIS_FONCE, 14, ancre='mt')
    dz.texte(g + 180, 122, 'petite base', GRIS_FONCE, 14, ancre='mb')

    # 2. Trapèze isocèle : côtés non parallèles égaux, axe de symétrie.
    g = 385
    t2 = [(g + 40, 300), (g + 300, 300), (g + 235, 140), (g + 105, 140)]
    panneau(g, 'Trapèze isocèle', t2, 'côtés non parallèles égaux, un axe')
    marque_egalite(dz, t2[0], t2[3], 2)
    marque_egalite(dz, t2[1], t2[2], 2)
    dz.ligne((g + 170, 100), (g + 170, 335), ROUGE, 2.5, tirets=8)
    dz.texte(g + 178, 104, 'axe', ROUGE, 15, gras=True, ancre='lt')

    # 3. Trapèze rectangle : un côté perpendiculaire aux bases, deux angles droits.
    g = 750
    t3 = [(g + 60, 300), (g + 300, 300), (g + 210, 140), (g + 60, 140)]
    panneau(g, 'Trapèze rectangle', t3, 'deux angles droits')
    angle_droit(dz, t3[0], t3[1], t3[3], 16)
    angle_droit(dz, t3[3], t3[0], t3[2], 16)
    dz.texte(g + 50, 220, 'hauteur', GRIS_FONCE, 14, ancre='rm')
    return dz


# --- Leçon 387 : prisme droit à base triangulaire et son patron ----------------------

def s_prisme_patron():
    dz = Dessin(560)

    # Prisme en perspective cavalière : 1 cm = 40 px ; bases triangulaires devant et derrière.
    u = 40
    fx = fy = 6 * u * 0.5 * math.cos(math.radians(45))   # fuyante : 6 cm réduits de moitié, à 45°
    N = (90, 400)
    E = (N[0] + 4 * u, N[1])          # côté de l'angle droit de 4 cm, horizontal
    K = (N[0], N[1] - 3 * u)          # côté de l'angle droit de 3 cm, vertical
    N2, E2, K2 = [(p[0] + fx, p[1] - fy) for p in (N, E, K)]

    for p, q in [(N, N2), (N2, E2), (N2, K2)]:
        dz.ligne(p, q, GRIS_FONCE, 2.5, tirets=8)
    for p, q in [(N, E), (E, K), (K, N), (E, E2), (K, K2), (E2, K2)]:
        dz.ligne(p, q, NAVY, 3.5)
    angle_droit(dz, N, E, K, 14)
    dz.texte(milieu(N, E)[0], N[1] + 12, '4 cm', GRIS_FONCE, 16, ancre='mt')
    dz.texte(N[0] - 10, milieu(N, K)[1], '3 cm', GRIS_FONCE, 16, ancre='rm')
    hx, hy = milieu(E, K)
    dz.texte(hx + 10, hy - 6, '5 cm', GRIS_FONCE, 16, ancre='lb')
    ex, ey = milieu(E, E2)
    dz.texte(ex + 12, ey + 6, '6 cm', GRIS_FONCE, 16, ancre='lm')
    dz.texte(170, 470, 'Prisme droit\n(arêtes cachées en pointillés)', NAVY, 17, gras=True, ancre='mt')

    # Patron : 1 cm = 30 px. Bande latérale 12 cm × 6 cm (faces de 3, 4 et 5 cm),
    # triangles accolés à la face de 4 cm, angle droit contre la face de 3 cm.
    v = 30
    x0, y0 = 520, 370                 # coin bas gauche de la bande
    def P(x, y):
        return (x0 + x * v, y0 - y * v)
    dz.rect(*P(0, 6), *P(12, 0), fond=(234, 240, 252), trait=NAVY, e=3)
    for x in (3, 7):
        dz.ligne(P(x, 0), P(x, 6), NAVY, 2, tirets=7)
    tri_haut = [P(3, 6), P(7, 6), P(3, 9)]
    tri_bas = [P(3, 0), P(7, 0), P(3, -3)]
    for t in (tri_haut, tri_bas):
        dz.poly(t, fond=(253, 236, 214), trait=NAVY, e=3)
    angle_droit(dz, P(3, 6), P(7, 6), P(3, 9), 12)
    angle_droit(dz, P(3, 0), P(7, 0), P(3, -3), 12)
    for xa, xb, s in [(0, 3, '3'), (3, 7, '4'), (7, 12, '5')]:
        dz.texte((P(xa, 0)[0] + P(xb, 0)[0]) / 2, P(0, 3)[1], s + ' cm', GRIS_FONCE, 16, ancre='mm')
    dz.texte(P(12, 3)[0] + 10, P(12, 3)[1], '6 cm', GRIS_FONCE, 16, ancre='lm')
    # Cote de la longueur, à droite des triangles pour ne pas les chevaucher.
    dz.texte(P(9.8, 0)[0], y0 + 14, 'longueur 12 cm =\npérimètre de la base', GRIS_FONCE, 15, ancre='mt')
    # « base » écrit dans chaque triangle (à son centre de gravité).
    for t in (tri_haut, tri_bas):
        gx, gy = sum(q[0] for q in t) / 3, sum(q[1] for q in t) / 3
        dz.texte(gx, gy, 'base', NAVY, 15, gras=True, ancre='mm')
    dz.texte(P(12, 9)[0] + 10, P(12, 9)[1], 'Patron', NAVY, 19, gras=True, ancre='rt')
    dz.texte(P(12, 8)[0] + 10, P(12, 8)[1], 'pointillés = plis', GRIS_FONCE, 15, ancre='rt')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (378, 'lecon378_schema1_repere.png', s_repere,
     '*[Schéma : repère orthonormal (O, I, J) avec les points A(2 ; 3), B(−3 ; 2), C(−3 ; −2), D(4 ; 0) et E(0 ; −2)]*',
     'Repère orthonormal (O, I, J) sur un quadrillage, avec les points A(2 ; 3), B(−3 ; 2), C(−3 ; −2), D(4 ; 0) sur l’axe des abscisses et E(0 ; −2) sur l’axe des ordonnées ; des tirets montrent comment placer A'),
    (379, 'lecon379_schema1_symetrie_centrale.png', s_symetrie_centrale,
     '*[Schéma : triangle ABC et son symétrique A′B′C′ par rapport au point O, avec les segments [AA′], [BB′] et [CC′] qui passent par O]*',
     'Triangle ABC en trait plein et son symétrique A′B′C′ en tirets par rapport au point O ; O est le milieu des segments AA′, BB′ et CC′, codé par des petits traits égaux'),
    (380, 'lecon380_schema1_angles_secante.png', s_angles_secante,
     '*[Schéma : deux droites parallèles (D) et (D′) coupées par une sécante (Δ) en A et B ; en A et en B, les angles numérotés 1 (en haut à droite), 2 (en bas à droite), 3 (en bas à gauche) et 4 (en haut à gauche)]*',
     'Deux droites parallèles (D) et (D′) coupées par une sécante (Δ) en A et en B ; en chaque point, les angles sont numérotés 1 en haut à droite, 2 en bas à droite, 3 en bas à gauche et 4 en haut à gauche ; les angles 1 mesurent 65°'),
    (382, 'lecon382_schema1_mediatrices.png', s_mediatrices,
     '*[Schéma : triangle ABC avec ses trois médiatrices qui se coupent en O, et le cercle circonscrit de centre O qui passe par A, B et C]*',
     'Triangle ABC et ses trois médiatrices, perpendiculaires aux côtés en leur milieu, qui se coupent en O ; le cercle de centre O passe par A, B et C'),
    (383, 'lecon383_schema1_trapezes.png', s_trapezes,
     '*[Schéma : trois trapèzes côte à côte, un trapèze quelconque, un trapèze isocèle avec ses côtés égaux codés et son axe de symétrie, et un trapèze rectangle avec ses deux angles droits codés ; les bases parallèles sont repérées]*',
     'Trois trapèzes : un trapèze quelconque avec sa grande et sa petite base, un trapèze isocèle avec ses côtés non parallèles égaux et son axe de symétrie, un trapèze rectangle avec ses deux angles droits ; les bases parallèles sont marquées'),
    (387, 'lecon387_schema1_prisme_patron.png', s_prisme_patron,
     '*[Schéma : un prisme droit à base triangulaire (triangle rectangle de côtés 3 cm et 4 cm, hypoténuse 5 cm, hauteur 6 cm) en perspective cavalière, avec les arêtes cachées en pointillés, et à côté son patron : un rectangle de 12 cm sur 6 cm formé de trois faces et les deux triangles accolés]*',
     'Prisme droit à base triangle rectangle de côtés 3 cm et 4 cm, hypoténuse 5 cm, hauteur 6 cm, en perspective cavalière, arêtes cachées en pointillés ; à côté, son patron : une bande de 12 cm sur 6 cm formée de trois faces et les deux triangles'),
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
