"""Dessine les 4 schémas d'histoire-géographie de 5ème (leçons 445, 446, 462 et 468).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_hg_5e.py

Produit dans contenu/schemas_hg_5e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - même toile `Dessin` et même palette que les autres scripts
    (dessiner_schemas_pc_4e.py) ; la pyramide des âges reprend la fonction
    `pyramide` de la géographie de 4ème, pour garder le même dessin ;
  - frise chronologique : les dates suivent celles du repère et des leçons
    6 à 16 (siècles plutôt qu'années quand les sources divergent) ; un début
    incertain est tracé en dégradé de tirets, un État qui dure après 1600
    se termine par une flèche ; le nom de chaque État est écrit sur sa barre,
    la couleur ne sert qu'à séparer Sahel, Sénégambie et forêt ;
  - diagramme ombrothermique de Ziguinchor : normales arrondies, ajustées pour
    totaliser 1 300 mm comme le dit la leçon ; P = 2T, précipitations à droite
    (point à vérifier noté dans la leçon) ;
  - pyramide des âges du Sénégal : ordres de grandeur arrondis (ANSD, RGPH-5
    de 2023, et ONU), cohérents avec le texte de la leçon : environ 40 % de
    moins de 15 ans, la moitié de moins de 20 ans, 3 à 4 % de 65 ans et plus ;
  - pyramide féodale : les liens (fief et protection vers le bas, fidélité et
    services vers le haut) sont écrits en toutes lettres.

Le texte des repères doit être recopié à l'identique de lecons.corps :
le script de dépôt refuse une entrée dont le repère n'est pas trouvé une fois.
"""

import json
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)
from dessiner_schemas_geo_4e import pyramide

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_hg_5e'

# Couleurs propres à ces schémas.
SAHEL = (214, 160, 60)          # États du Sahel
SENEGAMBIE = (70, 140, 110)     # États de Sénégambie
FORET = (120, 100, 180)         # États de la savane et de la forêt du sud
OR_ROI = (240, 205, 90)
NOBLESSE = (200, 170, 220)
CHEVALIERS = (180, 200, 235)
PAYSANS = (205, 225, 170)
CLERGE = (236, 226, 196)


class Dessin(base.Dessin):
    """Même toile que pour les sciences physiques, enregistrée dans le dossier de l'histoire-géographie de 5ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Leçon 445 : frise chronologique des États d'Afrique de l'Ouest ------------------------

# (nom, début, fin, début incertain ?, dure après 1600 ?, couleur, dates écrites)
ETATS = [
    ('Ghana', 700, 1240, False, False, SAHEL, 'VIIe – XIIIe s.'),
    ('Tékrour', 800, 1600, False, True, SENEGAMBIE, 'IXe – XVIe s.'),
    ('Royaumes mossis', 1050, 1600, True, True, FORET, 'XIe-XVe s. → 1896'),
    ('Royaume du Bénin', 1150, 1600, True, True, FORET, 'XIIe-XIIIe s. → 1897'),
    ('Mali', 1235, 1600, False, False, SAHEL, 'XIIIe – XVIe s.'),
    ('Jolof', 1350, 1549, False, False, SENEGAMBIE, 'XIVe s. – 1549'),
    ('Songhaï', 1460, 1591, False, False, SAHEL, 'XVe s. – 1591'),
    ('Gaabu', 1500, 1600, False, True, SENEGAMBIE, 'XVIe s. → 1867'),
]


def s_frise():
    dz = Dessin(720)
    g, d = 60, 1000                # an 600 et an 1600
    def x(an):
        return g + (d - g) * (an - 600) / 1000
    haut, pas, h = 110, 52, 34
    bas = haut + len(ETATS) * pas
    # Siècles : bandes alternées légères et numéros.
    siecles = ['VIIe', 'VIIIe', 'IXe', 'Xe', 'XIe', 'XIIe', 'XIIIe', 'XIVe', 'XVe', 'XVIe']
    for i, s in enumerate(siecles):
        x1, x2 = x(600 + 100 * i), x(700 + 100 * i)
        if i % 2 == 0:
            dz.rect(x1, haut - 14, x2, bas, fond=(244, 246, 250), trait=None)
        dz.texte((x1 + x2) / 2, haut - 44, s, NAVY, 18, gras=True, ancre='mm')
    for an in range(600, 1601, 100):
        dz.ligne((x(an), haut - 14), (x(an), bas + 8), GRIS_CLAIR, 1.5)
        dz.texte(x(an), bas + 14, str(an), GRIS_FONCE, 14, ancre='mt')
    dz.texte(555, 30, 'Les principaux États d’Afrique de l’Ouest du VIIe au XVIe siècle', NAVY, 24, gras=True,
             ancre='mm')
    for i, (nom, debut, fin, incertain, apres, c, dates) in enumerate(ETATS):
        y1 = haut + i * pas
        y2 = y1 + h
        x1, x2 = x(debut), x(fin)
        if incertain:
            # Début incertain : quelques pavés espacés avant la barre pleine.
            plein = x1 + 70
            for k in range(3):
                dz.rect(x1 + k * 22, y1 + 8, x1 + k * 22 + 12, y2 - 8, fond=c, trait=None)
            x1 = plein
        if apres:
            dz.rect(x1, y1, x2 - 4, y2, fond=c, trait=None)
            dz.poly([(x2 - 6, y1 - 6), (x2 + 22, (y1 + y2) / 2), (x2 - 6, y2 + 6)], c)
        else:
            dz.rect(x1, y1, x2, y2, fond=c, trait=None, rayon=4)
        # Nom sur la barre si elle est assez longue, sinon à gauche.
        largeur = x2 - x1
        if largeur > 190:
            dz.texte(x1 + 10, (y1 + y2) / 2, nom, BLANC, 18, gras=True, ancre='lm')
            dz.texte(x2 - 10 - (22 if apres else 0), (y1 + y2) / 2, dates, BLANC, 14, ancre='rm')
        else:
            dz.texte(x1 - 10, (y1 + y2) / 2 - 9, nom, NAVY, 18, gras=True, ancre='rm')
            dz.texte(x1 - 10, (y1 + y2) / 2 + 11, dates, GRIS_FONCE, 14, ancre='rm')
    # Légende.
    yl = bas + 62
    for k, (c, s) in enumerate([(SAHEL, 'Sahel (commerce transsaharien)'),
                                (SENEGAMBIE, 'Sénégambie'),
                                (FORET, 'savane et forêt du sud')]):
        x0 = 70 + k * 330
        dz.rect(x0, yl - 10, x0 + 30, yl + 10, fond=c, trait=None, rayon=3)
        dz.texte(x0 + 40, yl, s, NAVY, 16, ancre='lm')
    dz.poly([(70, yl + 32), (96, yl + 42), (70, yl + 52)], GRIS_FONCE)
    dz.texte(110, yl + 42, 'l’État existe encore après 1600 : la date de sa fin est écrite après « → »',
             NAVY, 15, ancre='lm')
    for k in range(3):
        dz.rect(70 + k * 14, yl + 66, 78 + k * 14, yl + 82, fond=GRIS_FONCE, trait=None)
    dz.texte(122, yl + 74, 'début mal connu (les traditions varient)', NAVY, 15, ancre='lm')
    return dz


# --- Leçon 446 : pyramide féodale ------------------------------------------------------------

def s_pyramide_feodale():
    dz = Dessin(620)
    sommet, base_y = (430, 70), 540
    g0, d0 = 90, 770               # coins de la base
    niveaux = [
        ('Le roi', 'suzerain de tous, vassal de personne', OR_ROI),
        ('Les grands seigneurs', 'ducs, comtes : vassaux du roi', NOBLESSE),
        ('Les petits seigneurs et les chevaliers', 'vassaux des grands seigneurs', CHEVALIERS),
        ('Les paysans', 'serfs et vilains : l’immense majorité', PAYSANS),
    ]
    coupes = [70, 170, 290, 410, 540]

    def bords(y):
        t = (y - sommet[1]) / (base_y - sommet[1])
        return sommet[0] + (g0 - sommet[0]) * t, sommet[0] + (d0 - sommet[0]) * t

    for i, (titre, detail, c) in enumerate(niveaux):
        ya, yb = coupes[i], coupes[i + 1]
        (ga, da), (gb, db) = bords(ya), bords(yb)
        dz.poly([(ga, ya), (da, ya), (db, yb), (gb, yb)], fond=c, trait=NAVY, e=2.5)
        ym = (ya + yb) / 2
        if i == 0:
            dz.texte(sommet[0], ym + 22, titre, NAVY, 20, gras=True, ancre='mm')
            dz.texte(sommet[0] + 90, ym - 10, detail, GRIS_FONCE, 15, ancre='lm')
        else:
            dz.texte(sommet[0], ym - 12, titre, NAVY, 20, gras=True, ancre='mm')
            dz.texte(sommet[0], ym + 14, detail, GRIS_FONCE, 15, ancre='mm')
    # Liens entre les niveaux : à gauche vers le bas, à droite vers le haut.
    dz.fleche((150, 150), (150, 440), ORANGE, 4, 18)
    dz.texte(140, 300, 'donne un fief\net sa protection', ORANGE, 15, gras=True, ancre='rm')
    dz.fleche((715, 440), (715, 150), VERT, 4, 18)
    dz.texte(725, 300, 'doit fidélité,\naide et conseil', VERT, 15, gras=True, ancre='lm')
    # Les trois ordres.
    dz.texte(430, 575, 'Ceux qui combattent : la noblesse (roi, seigneurs, chevaliers).   '
             'Ceux qui travaillent : les paysans.', NAVY, 15, ancre='mm')
    # Le clergé, à côté de la pyramide.
    dz.rect(860, 200, 1080, 420, fond=CLERGE, trait=NAVY, e=2.5, rayon=10)
    dz.texte(970, 232, 'Le clergé', NAVY, 20, gras=True, ancre='mm')
    dz.texte(970, 262, 'ceux qui prient', GRIS_FONCE, 16, ancre='mm')
    dz.texte(970, 340, 'évêques, prêtres,\nmoines\n\nil possède aussi\ndes seigneuries', NAVY, 15, ancre='mm')
    dz.texte(555, 30, 'La société féodale (Xe – XIIIe siècle)', NAVY, 24, gras=True, ancre='mm')
    dz.texte(555, 605, 'Schéma simplifié : un même seigneur peut être vassal d’un plus grand et suzerain de plus petits.',
             GRIS, 14, ancre='mm')
    return dz


# --- Leçon 462 : diagramme ombrothermique de Ziguinchor ---------------------------------------

def s_ombrothermique():
    dz = Dessin(660)
    T = [24.5, 26, 27, 27.5, 28, 28.5, 27, 26.5, 27, 27.5, 26.5, 25]
    P = [0, 0, 0, 0, 8, 110, 310, 430, 310, 125, 7, 0]      # 1 300 mm en tout
    assert sum(P) == 1300
    mois = 'JFMAMJJASOND'
    g, d = 170, 950
    bas, haut = 540, 100           # 0 et 480 mm (0 et 240 °C : seuls 0 à 40 °C sont gradués)
    mm_max = 480

    def y(mm):
        return bas - (bas - haut) * mm / mm_max

    pas = (d - g) / 12
    for mm in range(0, mm_max + 1, 80):
        dz.ligne((g, y(mm)), (d, y(mm)), GRIS_CLAIR, 1.5)
    for i, p in enumerate(P):
        x0 = g + i * pas + 12
        if p:
            dz.rect(x0, y(p), x0 + pas - 24, bas, fond=BLEU, trait=None)
    # Mois humides : la barre dépasse la courbe (P > 2T), de juin à octobre.
    dz.rect(g + 5 * pas + 4, haut - 40, g + 10 * pas - 4, haut - 14, fond=BLEU_CLAIR, trait=None)
    dz.texte(g + 7.5 * pas, haut - 27, 'mois humides (P > 2T) : de juin à octobre', NAVY, 16, gras=True,
             ancre='mm')
    # Courbe des températures (1 °C = 2 mm).
    pts = [(g + (i + 0.5) * pas, y(2 * t)) for i, t in enumerate(T)]
    dz.polyligne(pts, ROUGE, 4)
    for q in pts:
        dz.point(q[0], q[1], 6, ROUGE)
    # Axes : températures à gauche (0 à 40 °C), précipitations à droite.
    dz.ligne((g, bas), (d, bas), NAVY, 2.5)
    dz.ligne((g, bas), (g, y(80) - 30), ROUGE, 2.5)
    dz.ligne((d, bas), (d, haut - 4), BLEU, 2.5)
    for t in range(0, 41, 10):
        dz.ligne((g - 8, y(2 * t)), (g, y(2 * t)), ROUGE, 2)
        dz.texte(g - 12, y(2 * t), f'{t}', ROUGE, 16, ancre='rm')
    for mm in range(0, mm_max + 1, 80):
        dz.ligne((d, y(mm)), (d + 8, y(mm)), BLEU, 2)
        dz.texte(d + 12, y(mm), f'{mm}', BLEU, 16, ancre='lm')
    for i, m in enumerate(mois):
        dz.texte(g + (i + 0.5) * pas, bas + 12, m, NAVY, 17, gras=True, ancre='mt')
    dz.texte(g - 12, y(80) - 60, 'températures\n(°C)', ROUGE, 16, gras=True, ancre='rm')
    dz.texte(d + 12, haut - 60, 'précipitations\n(mm)', BLEU, 16, gras=True, ancre='lm')
    dz.texte(g + 40, haut + 20, 'Ziguinchor', NAVY, 24, gras=True, ancre='lm')
    dz.texte(g + 40, haut + 52, 'climat subguinéen', GRIS_FONCE, 17, ancre='lm')
    # Légende.
    dz.rect(200, 600, 230, 618, fond=BLEU, trait=None)
    dz.texte(240, 609, 'barres : précipitations du mois', NAVY, 16, ancre='lm')
    dz.ligne((560, 609), (600, 609), ROUGE, 4)
    dz.point(580, 609, 6, ROUGE)
    dz.texte(610, 609, 'courbe : température moyenne', NAVY, 16, ancre='lm')
    dz.texte(555, 640, 'Valeurs arrondies : environ 1 300 mm par an, températures de 24 à 29 °C ; '
             'échelle P = 2T (10 °C pour 20 mm).', GRIS_FONCE, 15, ancre='mm')
    return dz


# --- Leçon 468 : pyramide des âges du Sénégal -----------------------------------------------

# Part de chaque tranche d'âge dans la population totale (en %), de 0-4 ans à
# 80 ans et plus. Ordres de grandeur arrondis (recensement de 2023 et ONU).
SENEGAL = [14.5, 13.3, 12.2, 10.9, 9.4, 8.0, 6.8, 5.7, 4.7, 3.8, 3.0, 2.4, 1.8, 1.3, 0.9, 0.6, 0.5]
# Un peu moins de filles que de garçons chez les plus jeunes, plus de femmes chez les plus âgés.
PART_FEMMES = [0.495] * 4 + [0.505] * 6 + [0.51, 0.52, 0.53, 0.54, 0.55, 0.56, 0.58]


def s_pyramide_ages():
    dz = Dessin(700)
    pyramide(dz, 400, 120, SENEGAL, PART_FEMMES, 'Pyramide des âges du Sénégal',
             'base très large, sommet très étroit : forme de triangle',
             'Beaucoup d’enfants et de jeunes, peu de personnes âgées')
    # Lecture de la pyramide, à droite.
    x0 = 790
    dz.texte(x0, 200, 'Ce qu’elle montre', NAVY, 19, gras=True, ancre='lm')
    lignes = [
        ('environ 4 habitants sur 10', 'ont moins de 15 ans'),
        ('environ la moitié', 'a moins de 20 ans'),
        ('3 à 4 % seulement', 'ont 65 ans ou plus'),
    ]
    for k, (a, b) in enumerate(lignes):
        y = 250 + k * 80
        dz.point(x0 + 6, y, 6, NAVY)
        dz.texte(x0 + 22, y, a, NAVY, 17, gras=True, ancre='lm')
        dz.texte(x0 + 22, y + 26, b, GRIS_FONCE, 16, ancre='lm')
    dz.texte(x0, 500, 'Cause : une natalité\nencore forte.', NAVY, 16, ancre='lm')
    dz.texte(555, 680, 'Valeurs arrondies (ordres de grandeur, recensement de 2023 et ONU).', GRIS, 14, ancre='mm')
    return dz


# --- Liste des schémas et manifeste -------------------------------------------

SCHEMAS = [
    (445, 'lecon445_schema1_frise_etats_afrique_ouest.png', s_frise,
     '*[Schéma : frise chronologique du VIIe au XVIe siècle avec les périodes des principaux États : '
     'Ghana (VIIe-XIIIe), Tékrour (IXe-XVIe), Mali (XIIIe-XVIe), Jolof (XIVe-XVIe), Songhaï (XVe-1591), '
     'Gaabu (XVIe), royaumes mossis et royaume du Bénin.]*',
     'Frise chronologique de 600 à 1600 : une barre par État, Ghana, Tékrour, royaumes mossis, royaume du Bénin, '
     'Mali, Jolof, Songhaï et Gaabu ; une flèche quand l’État dure après 1600 ; couleurs pour le Sahel, '
     'la Sénégambie et le sud'),
    (446, 'lecon446_schema1_pyramide_feodale.png', s_pyramide_feodale,
     '*[Schéma : pyramide féodale : le roi au sommet, puis les grands seigneurs (ducs, comtes), '
     'les petits seigneurs et les chevaliers, et les paysans à la base ; à côté, le clergé.]*',
     'Pyramide féodale : le roi au sommet, les grands seigneurs (ducs, comtes), les petits seigneurs et '
     'les chevaliers, les paysans à la base ; flèches : le suzerain donne un fief et sa protection, le vassal '
     'doit fidélité, aide et conseil ; à côté, le clergé, ceux qui prient'),
    (462, 'lecon462_schema1_ombrothermique_ziguinchor.png', s_ombrothermique,
     '*[Schéma : diagramme ombrothermique de Ziguinchor : histogrammes bleus des précipitations mensuelles '
     '(presque nulles de novembre à mai, maximum en août), courbe rouge des températures moyennes '
     '(entre 24 et 29 °C), axe des précipitations gradué deux fois plus que celui des températures (P = 2T).]*',
     'Diagramme ombrothermique de Ziguinchor : barres bleues des précipitations, presque nulles de novembre à '
     'mai et maximales en août (environ 430 mm) ; courbe rouge des températures, entre 24 et 29 °C ; '
     'P = 2T ; mois humides de juin à octobre'),
    (468, 'lecon468_schema1_pyramide_ages_senegal.png', s_pyramide_ages,
     '*[Schéma : pyramide des âges du Sénégal, par tranches de 5 ans : hommes à gauche, femmes à droite ; '
     'base très large (0-4 ans), côtés qui se resserrent régulièrement, sommet très étroit (80 ans et plus).]*',
     'Pyramide des âges du Sénégal par tranches de 5 ans, hommes à gauche et femmes à droite : base très large, '
     'côtés qui se resserrent, sommet très étroit ; environ la moitié de la population a moins de 20 ans'),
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
