"""Dessine les 3 schémas des leçons d'histoire de 4ème (242, 252 et 257).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_hist_4e.py

Produit dans contenu/schemas_hist_4e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques (dessiner_schemas_pc_4e.py) ; seul le dossier de sortie change ;
  - commerce triangulaire : carte simplifiée de l'Atlantique tracée à partir
    de coordonnées réelles (longitude, latitude) projetées à plat, côtes très
    lissées ; chaque trajet porte un numéro d'étape ET une étiquette écrite
    (ce qui est transporté), la couleur n'est qu'un repère de plus ;
  - cornes du buffle : schéma de principe vu de dessus, sans échelle ; les
    flèches montrent le mouvement des cornes qui se referment sur l'ennemi ;
  - pouvoirs aux États-Unis : on reste exact sur la Constitution de 1787 :
    les citoyens élisent la Chambre des représentants, le Président est élu
    par de grands électeurs, les sénateurs étaient alors choisis par les
    assemblées des États (élus par les citoyens seulement depuis 1913) ; le
    schéma le dit en note plutôt que de simplifier à tort.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_hist_4e'

# Couleurs propres à l'histoire.
TERRE = (236, 226, 196)        # continents, beige clair
OCEAN = BLEU_CLAIR
OCRE = (196, 140, 70)          # guerriers zoulous
OCRE_CLAIR = (238, 214, 176)
ENNEMI = (150, 156, 176)


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de l'histoire."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


def etiquette(dz, x, y, s, c, taille=16):
    """Texte dans une boîte blanche à bord coloré, centrée en (x, y)."""
    lignes = s.split('\n')
    largeur = max(dz.d.textlength(l, font=dz.police(taille)) for l in lignes) / base.S
    hauteur = taille * 1.35 * len(lignes)
    dz.rect(x - largeur / 2 - 10, y - hauteur / 2 - 6, x + largeur / 2 + 10, y + hauteur / 2 + 6,
            fond=BLANC, trait=c, e=2, rayon=8)
    dz.texte(x, y, s, NAVY, taille, ancre='mm')


def pastille(dz, x, y, n, c):
    """Numéro d'étape dans un disque de couleur."""
    dz.cercle(x, y, 17, fond=c, trait=None)
    dz.texte(x, y, str(n), BLANC, 20, gras=True, ancre='mm')


# --- Commerce triangulaire -----------------------------------------------------------

LON0, LON1, LAT0, LAT1 = -100, 55, -40, 62
ECH = 6.6   # pixels par degré

# Côtes très simplifiées (longitude, latitude).
AFRIQUE = [(-17, 15), (-17, 21), (-13, 27), (-9, 32), (-6, 36), (10, 37), (11, 33), (20, 31), (25, 32),
           (32, 31), (34, 27), (38, 18), (43, 12), (51, 11), (48, 4), (41, -2), (40, -11), (35, -20),
           (33, -26), (27, -34), (20, -35), (18, -30), (15, -25), (12, -17), (13, -10), (12, -5), (9, -1),
           (9, 4), (5, 5), (0, 5), (-5, 5), (-8, 4.5), (-12, 7), (-15, 11)]
EUROPE = [(-9, 37), (-9, 43), (-2, 43.5), (-1, 46), (-4.5, 48.5), (-1.5, 49.5), (2, 51), (5, 53.5),
          (8, 54), (8, 57), (10.5, 57.5), (12, 55), (14, 54), (20, 54.5), (21, 57), (24, 60), (30, 60),
          (40, 62), (55, 62), (55, 45), (40, 41), (28, 41), (26, 40), (23, 36.5), (21, 39), (19.5, 41.5),
          (13, 45.5), (16, 41), (18, 40), (15.5, 38), (12, 41), (10, 44), (7, 43.5), (3, 43), (3, 42),
          (0, 39), (-2, 36.7), (-5.5, 36)]
ASIE = [(26, 40), (27, 37), (30, 36.3), (36, 36.5), (35.5, 34), (34.5, 31.5), (32.5, 30.5), (35, 28),
        (39, 21), (43, 13), (45, 13), (52, 16), (55, 17), (55, 45), (40, 41), (28, 41)]
GRANDE_BRETAGNE = [(-5.5, 50), (1.5, 51), (1.7, 53), (-0.2, 54.5), (-2, 56), (-1.8, 57.6), (-3.5, 58.6),
                   (-5, 58.6), (-6, 57), (-5, 55), (-3, 54.5), (-3, 53.3), (-4.6, 53), (-5.2, 51.7),
                   (-3.5, 51.5)]
IRLANDE = [(-10, 51.5), (-6, 52), (-6, 54), (-7.5, 55.3), (-10, 54.2)]
AMERIQUE_NORD = [(-100, 62), (-65, 62), (-61, 56), (-56, 52), (-60, 47), (-66, 44), (-70, 41.5),
                 (-74, 40.5), (-76, 37), (-75.5, 35), (-78, 33.8), (-81, 31.5), (-80, 27), (-80.5, 25.2),
                 (-82, 26.5), (-82.7, 28), (-84, 30), (-89, 30.2), (-94, 29.5), (-97, 27.8), (-97.5, 25),
                 (-97.8, 22), (-96, 19), (-94.5, 18.2), (-91, 19), (-90.3, 21), (-87, 21.5), (-88, 18),
                 (-88.6, 15.8), (-84, 15.8), (-83.3, 11), (-81.5, 8.8), (-79.5, 9.5), (-77.5, 8.5),
                 (-78, 7), (-80, 7.3), (-81.7, 8.1), (-85.5, 10), (-87.7, 13), (-91.5, 14), (-94.5, 16),
                 (-100, 17)]
AMERIQUE_SUD = [(-77.5, 8.5), (-75, 11), (-72, 12), (-68, 10.5), (-62, 10.7), (-60, 8.5), (-57, 6),
                (-52, 5), (-50, 1.5), (-48, -1), (-44, -2.5), (-39, -3.5), (-35, -5.5), (-35, -9),
                (-39, -14), (-39.5, -18), (-41, -22), (-44, -23), (-48.5, -26), (-48.7, -28.5), (-52, -32),
                (-55, -35), (-58, -34.5), (-57, -38.5), (-62, -39), (-63, -40), (-73, -40), (-73.5, -37),
                (-71.5, -30), (-70.5, -23), (-70.3, -18.3), (-75, -15.5), (-77, -12), (-79, -8),
                (-81, -5.5), (-80, -1), (-80, 1), (-78, 3), (-77.3, 7)]
CUBA = [(-84.9, 21.9), (-82, 23.1), (-77, 22.2), (-74.2, 20.2), (-77.7, 19.9), (-80, 21.8), (-84, 21.8)]
HISPANIOLA = [(-74.4, 19.9), (-72.8, 19.9), (-69, 19.2), (-68.4, 18.4), (-71, 17.8), (-74.4, 18.4)]


def s_commerce_triangulaire():
    x0, y0 = 40, 70
    largeur, hauteur = (LON1 - LON0) * ECH, (LAT1 - LAT0) * ECH
    dz = Dessin(int(y0 + hauteur + 60))

    def p(lon, lat):
        return (x0 + (lon - LON0) * ECH, y0 + (LAT1 - lat) * ECH)

    dz.texte(base.LARGEUR / 2, 20, 'Le commerce triangulaire (XVIe–XIXe siècle)', NAVY, 26, gras=True,
             ancre='mt')
    dz.rect(x0, y0, x0 + largeur, y0 + hauteur, fond=OCEAN, trait=None)
    for forme in (AFRIQUE, EUROPE, ASIE, GRANDE_BRETAGNE, IRLANDE, AMERIQUE_NORD, AMERIQUE_SUD, CUBA,
                  HISPANIOLA):
        dz.poly([p(*q) for q in forme], fond=TERRE, trait=GRIS_FONCE, e=1.5)
    dz.rect(x0, y0, x0 + largeur, y0 + hauteur, fond=None, trait=GRIS_FONCE, e=2)

    dz.texte(*p(-96, 45), 'AMÉRIQUE\nDU NORD', NAVY, 18, gras=True, ancre='lm')
    dz.texte(*p(-62, -14), 'AMÉRIQUE\nDU SUD', NAVY, 18, gras=True, ancre='mm')
    dz.texte(*p(20, 10), 'AFRIQUE', NAVY, 20, gras=True, ancre='mm')
    dz.texte(*p(30, 52), 'EUROPE', NAVY, 20, gras=True, ancre='mm')
    dz.texte(*p(-33, -30), 'Océan\nAtlantique', BLEU, 20, gras=True, ancre='mm')

    # Quelques ports, nommés.
    ports = [((-1.6, 47.2), 'Nantes', 'lm', (8, 0)), ((-3, 53.4), 'Liverpool', 'lm', (8, 0)),
             ((-17.4, 14.7), 'Gorée', 'rm', (-8, 0)), ((2.1, 6.4), 'Ouidah', 'mt', (0, 8)),
             ((-72.3, 18.6), 'Saint-Domingue', 'mt', (0, 9)), ((-38.5, -13), 'Bahia', 'lm', (8, 0))]
    for (lon, lat), nom, ancre, (dx, dy) in ports:
        x, y = p(lon, lat)
        dz.point(x, y, 5, NAVY)
        dz.texte(x + dx, y + dy, nom, NAVY, 15, ancre=ancre)

    # Étape 1 : Europe -> Afrique (marchandises).
    a, b = p(-8, 45), p(-19, 17)
    dz.fleche(a, b, BLEU, 7, 28)
    pastille(dz, *p(-11, 39.5), 1, BLEU)
    etiquette(dz, *p(-31, 26), 'Europe → Afrique\ntissus, armes, alcool,\nbarres de fer, pacotille', BLEU)

    # Étape 2 : Afrique -> Amérique (captifs), vers les Antilles et vers le Brésil.
    a, b = p(-18, 10), p(-60, 15)
    dz.fleche(a, b, ROUGE, 8, 30)
    a2, b2 = p(-12, 3), p(-33, -9)
    dz.fleche(a2, b2, ROUGE, 8, 30)
    pastille(dz, *p(-39, 15.8), 2, ROUGE)
    etiquette(dz, *p(-39, 5), 'Afrique → Amérique\ncaptifs africains\n(« passage du milieu »)', ROUGE)

    # Étape 3 : Amérique -> Europe (produits des plantations).
    a, b = p(-70, 33), p(-14, 47)
    dz.fleche(a, b, VERT, 7, 28)
    pastille(dz, *p(-42, 40), 3, VERT)
    etiquette(dz, *p(-50, 52), 'Amérique → Europe\nsucre, café, coton, tabac', VERT)

    dz.texte(x0, y0 + hauteur + 14, 'Carte simplifiée. Les numéros donnent l’ordre des trois étapes du '
             'voyage d’un navire négrier (18 mois à 2 ans).', GRIS_FONCE, 15)
    return dz


# --- Cornes du buffle --------------------------------------------------------------------

def guerriers(dz, pts, r=7):
    """Rangée de petits boucliers (ovales) le long d'une liste de points."""
    for x, y in pts:
        dz.d.ellipse([(x - r * 0.7) * base.S, (y - r) * base.S, (x + r * 0.7) * base.S, (y + r) * base.S],
                     fill=OCRE, outline=NAVY, width=base.S)


def bloc(x1, y1, x2, y2, pas=20):
    """Points d'une grille rectangulaire (pour remplir un bloc de guerriers)."""
    pts = []
    y = y1
    while y <= y2:
        x = x1
        while x <= x2:
            pts.append((x, y))
            x += pas
        y += pas
    return pts


def corne(cx, cy, cote):
    """Points d'une corne : arc autour de l'ennemi (centre cx, cy), du flanc de la poitrine vers l'avant.

    L'angle est compté depuis la verticale vers le haut : 125° = en bas sur le côté (près de la
    poitrine), 45° = en haut sur le côté ; on s'arrête là pour laisser libre le nom de l'ennemi.
    """
    import math
    pts = []
    for rayon in (190, 212):
        for k in range(12):
            a = math.radians(125 - k * 6.9)
            pts.append((cx + cote * rayon * math.sin(a), cy - rayon * math.cos(a)))
    return pts


def s_cornes_buffle():
    dz = Dessin(820)
    cx = base.LARGEUR / 2
    dz.texte(cx, 20, 'La tactique des « cornes du buffle » (vue de dessus)', NAVY, 26, gras=True, ancre='mt')

    # L'ennemi, en haut au centre.
    ey = 270
    dz.rect(cx - 120, ey - 55, cx + 120, ey + 55, fond=ENNEMI, trait=GRIS_FONCE, e=2, rayon=10)
    for x, y in bloc(cx - 100, ey - 38, cx + 100, ey + 38, 22):
        dz.point(x, y, 5, GRIS_FONCE)
    etiquette(dz, cx, ey - 85, 'L’ARMÉE ENNEMIE', GRIS_FONCE, 17)

    # La poitrine, face à l'ennemi.
    py = 470
    guerriers(dz, bloc(cx - 130, py - 30, cx + 130, py + 30, 20))
    dz.fleche((cx, py - 45), (cx, ey + 70), NAVY, 5, 22)
    dz.texte(cx + 150, py, '« la poitrine »\nattaque de face', NAVY, 18, gras=False, ancre='lm')

    # Les deux cornes, qui partent des côtés et se referment autour de l'ennemi.
    import math
    for cote in (-1, 1):
        guerriers(dz, corne(cx, ey, cote))
        r = 245
        a1, a2 = math.radians(85), math.radians(50)
        dz.fleche((cx + cote * r * math.sin(a1), ey - r * math.cos(a1)),
                  (cx + cote * r * math.sin(a2), ey - r * math.cos(a2)), ORANGE, 5, 22)
    etiquette(dz, cx - 380, 270, '« les cornes »\nencerclent l’ennemi\npar les côtés', ORANGE, 17)
    etiquette(dz, cx + 380, 270, '« les cornes »\nencerclent l’ennemi\npar les côtés', ORANGE, 17)

    # Les reins, en réserve derrière la poitrine.
    ry = 630
    guerriers(dz, bloc(cx - 110, ry - 30, cx + 110, ry + 30, 20))
    dz.texte(cx + 150, ry, '« les reins »\nen réserve, prêts à\nrenforcer un point faible', NAVY, 18,
             ancre='lm')

    dz.texte(cx, 735, 'Schéma de principe, sans échelle : chaque ovale représente un groupe de guerriers.',
             GRIS_FONCE, 15, ancre='mt')
    dz.texte(cx, 763, 'Les flèches montrent le mouvement de chaque partie de l’armée.', GRIS_FONCE, 15,
             ancre='mt')
    return dz


# --- Pouvoirs aux États-Unis -----------------------------------------------------------------

def boite(dz, x, y, l, h, titre, sous_titre, corps, c):
    """Case d'une institution : titre de pouvoir en couleur, institution, détail."""
    dz.rect(x, y, x + l, y + h, fond=BLANC, trait=c, e=3, rayon=12)
    dz.rect(x, y, x + l, y + 44, fond=c, trait=None, rayon=12)
    dz.rect(x, y + 30, x + l, y + 44, fond=c, trait=None)
    dz.texte(x + l / 2, y + 22, titre, BLANC, 18, gras=True, ancre='mm')
    dz.texte(x + l / 2, y + 68, sous_titre, NAVY, 21, gras=True, ancre='mm')
    dz.texte(x + l / 2, y + 112, corps, GRIS_FONCE, 15, ancre='mm')


def s_pouvoirs_etats_unis():
    dz = Dessin(700)
    dz.texte(base.LARGEUR / 2, 20, 'La séparation des pouvoirs dans la Constitution des États-Unis (1787)',
             NAVY, 24, gras=True, ancre='mt')

    l, h, y = 270, 150, 110
    xs = (30, 420, 810)
    boite(dz, xs[0], y, l, h, 'POUVOIR LÉGISLATIF', 'Le Congrès',
          'vote les lois et le budget\nSénat (2 sénateurs par État)\n+ Chambre des représentants', BLEU)
    boite(dz, xs[1], y, l, h, 'POUVOIR EXÉCUTIF', 'Le Président',
          'applique les lois\ncommande l’armée\nélu pour 4 ans', ROUGE)
    boite(dz, xs[2], y, l, h, 'POUVOIR JUDICIAIRE', 'La Cour suprême',
          'juge selon les lois\net la Constitution\njuges nommés à vie', VERT)

    # Liens entre les pouvoirs (chacun limite les autres).
    m = y + 55
    dz.fleche((xs[0] + l, m), (xs[1], m), NAVY, 3, 16)
    dz.texte((xs[0] + l + xs[1]) / 2, m - 10, 'envoie les lois', NAVY, 14, ancre='mb')
    dz.fleche((xs[1], m + 50), (xs[0] + l, m + 50), NAVY, 3, 16)
    dz.texte((xs[0] + l + xs[1]) / 2, m + 60, 'peut les refuser\n(veto)', NAVY, 14, ancre='mt')
    dz.fleche((xs[1] + l, m), (xs[2], m), NAVY, 3, 16)
    dz.texte((xs[1] + l + xs[2]) / 2, m - 10, 'nomme les juges', NAVY, 14, ancre='mb')
    dz.texte((xs[1] + l + xs[2]) / 2, m + 10, '(avec l’accord\ndu Sénat)', NAVY, 14, ancre='mt')

    # Les citoyens, en bas.
    cy = 470
    dz.rect(260, cy, 850, cy + 80, fond=(238, 241, 250), trait=NAVY, e=3, rayon=12)
    dz.texte(555, cy + 26, 'LES CITOYENS', NAVY, 22, gras=True, ancre='mm')
    dz.texte(555, cy + 56, 'votent aux élections', GRIS_FONCE, 16, ancre='mm')
    dz.fleche((330, cy), (xs[0] + l / 2, y + h + 8), NAVY, 4, 20)
    dz.texte(140, cy - 70, 'élisent les\nreprésentants', NAVY, 16, ancre='mm')
    dz.fleche((555, cy), (xs[1] + l / 2, y + h + 8), NAVY, 4, 20)
    dz.texte(675, cy - 70, 'élisent le Président\npar de grands électeurs', NAVY, 16, ancre='mm')

    dz.texte(base.LARGEUR / 2, 590, 'En 1787, les sénateurs sont choisis par les assemblées des États ; '
             'ils sont élus par les citoyens depuis 1913.', GRIS_FONCE, 15, ancre='mt')
    dz.texte(base.LARGEUR / 2, 618, 'Aucun pouvoir ne peut tout décider seul : c’est l’idée de Montesquieu.',
             GRIS_FONCE, 15, ancre='mt')
    return dz


# --- Liste des schémas -----------------------------------------------------------

SCHEMAS = [
    (242, 'lecon242_schema1_commerce_triangulaire.png', s_commerce_triangulaire,
     '*[Schéma : carte simplifiée de l’océan Atlantique avec le commerce triangulaire, flèche de l’Europe vers l’Afrique (pacotille, tissus, armes, alcool), flèche de l’Afrique vers l’Amérique (captifs), flèche de l’Amérique vers l’Europe (sucre, café, coton, tabac)]*',
     'Carte du commerce triangulaire : 1. de l’Europe vers l’Afrique, tissus, armes, alcool et pacotille ; 2. de l’Afrique vers l’Amérique, les captifs africains ; 3. de l’Amérique vers l’Europe, sucre, café, coton et tabac'),
    (252, 'lecon252_schema1_cornes_du_buffle.png', s_cornes_buffle,
     '*[Schéma : la tactique des « cornes du buffle » de l’armée zouloue, vue de dessus ; au centre la « poitrine » qui affronte l’ennemi, sur les côtés les deux « cornes » qui l’encerclent, derrière les « reins » en réserve]*',
     'Tactique zouloue des cornes du buffle vue de dessus : la poitrine attaque l’ennemi de face, les deux cornes l’encerclent par les côtés, les reins restent en réserve derrière'),
    (257, 'lecon257_schema1_pouvoirs_etats_unis.png', s_pouvoirs_etats_unis,
     '*[Schéma : organisation des pouvoirs dans la Constitution des États-Unis de 1787 ; trois cases reliées, le pouvoir exécutif (le Président), le pouvoir législatif (le Congrès : Sénat et Chambre des représentants) et le pouvoir judiciaire (la Cour suprême) ; en bas, les citoyens qui élisent le Président et le Congrès]*',
     'Pouvoirs dans la Constitution des États-Unis de 1787 : le Congrès vote les lois, le Président les applique et peut les refuser, la Cour suprême juge ; les citoyens élisent les représentants et, par de grands électeurs, le Président'),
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
    print(f'{len(manifeste)} schémas et le manifeste dans {DOSSIER}')


if __name__ == '__main__':
    main()
