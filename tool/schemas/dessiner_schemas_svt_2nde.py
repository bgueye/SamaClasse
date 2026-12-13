"""Dessine les 3 schémas des leçons de SVT de Seconde L (276, 278 et 279).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_svt_2nde.py

Produit dans contenu/schemas_svt_2nde/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py
    (dépôt des images, puis requêtes qui remplacent les repères).

Choix :
  - on réutilise la toile `Dessin` et la palette du script des sciences
    physiques de 4ème ; seul le dossier d'enregistrement change ;
  - la pyramide des biomasses n'est pas à l'échelle : avec des étages
    proportionnels (10 000, 1 000, 100, 10 kg), le dernier ne mesurerait
    qu'un millième du premier et serait invisible. On le dit sous la figure,
    et le rapport d'environ 10 % est écrit entre chaque étage ;
  - dans l'éprouvette, les couches sont rangées de la plus grosse particule
    (en bas) à la plus fine (en haut), comme dans la leçon ; une flèche
    rappelle cet ordre ;
  - le cycle de l'eau est un schéma de principe, sans échelle ; chaque
    flèche porte le nom de l'étape, la couleur n'est jamais le seul repère ;
  - le texte des repères est recopié à l'identique des brouillons ; le script
    vérifie qu'il s'y trouve, car le dépôt refuse un repère introuvable.
"""

import json
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, CARTON, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY,
                                    ORANGE, SOLEIL, VERT)

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / 'contenu' / 'schemas_svt_2nde'
BROUILLONS = RACINE / 'contenu' / 'lecons' / 'seconde_l' / 'svt'

# Couleurs propres à ces schémas (toujours doublées d'un texte).
VERT_CLAIR = (205, 232, 196)
BRUN = (139, 94, 52)
BRUN_CLAIR = (214, 190, 160)
EAU_TROUBLE = (222, 214, 196)
NAPPE = (186, 210, 245)


class Dessin(base.Dessin):
    """Même toile que pour la 4ème, enregistrée dans le dossier de la SVT de Seconde."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Leçon 276 : pyramide des biomasses ------------------------------------------

def s_pyramide():
    dz = Dessin(520)
    cx = 400          # axe de la pyramide
    h = 78            # hauteur d'un étage
    bas = 430         # bas de l'étage des producteurs
    # Du bas vers le haut : (nom, exemple, masse, demi-largeur, fond).
    etages = [
        ('Producteurs', 'herbes, arbres', '10 000 kg', 330, VERT_CLAIR),
        ('Herbivores', 'antilopes, criquets', '1 000 kg', 230, BLEU_CLAIR),
        ('Carnivores', 'chacals, serpents', '100 kg', 140, (250, 224, 196)),
        ('Superprédateurs', 'lions', '10 kg', 70, (240, 205, 210)),
    ]
    for i, (nom, exemple, masse, demi, fond) in enumerate(etages):
        y2 = bas - i * h
        y1 = y2 - h + 4   # 4 px de blanc entre deux étages
        dz.rect(cx - demi, y1, cx + demi, y2, fond=fond, trait=NAVY, e=2.5)
        if demi >= 140:
            dz.texte(cx, (y1 + y2) / 2 - 12, nom, NAVY, 22, gras=True, ancre='mm')
            dz.texte(cx, (y1 + y2) / 2 + 16, exemple, GRIS_FONCE, 18, ancre='mm')
        else:
            # Étage trop étroit : nom et exemple à gauche, reliés par un trait.
            dz.legende((cx - demi + 6, (y1 + y2) / 2), (cx - demi - 40, (y1 + y2) / 2),
                       f'{nom} ({exemple})', NAVY, 20, ancre='rm')
        # Masse à droite de l'étage, alignée sur une colonne.
        dz.ligne((cx + demi, (y1 + y2) / 2), (770, (y1 + y2) / 2), GRIS_CLAIR, 2, tirets=6)
        dz.texte(780, (y1 + y2) / 2, masse, NAVY, 22, gras=True, ancre='lm')
    # Entre deux étages : environ 10 % passent au niveau suivant.
    for i in range(3):
        y = bas - (i + 1) * h + 2
        dz.fleche((940, y + 30), (940, y - 30), ORANGE, 3, 14)
        dz.texte(958, y, '≈ 10 %', ORANGE, 20, gras=True, ancre='lm')
    dz.texte(940, 128, 'passe au niveau\nsuivant', GRIS_FONCE, 18, ancre='mm')
    dz.texte(cx, 475, 'Pour 1 hectare de savane et par an ; chaque étage ne reçoit qu’environ 10 % du précédent.',
             GRIS_FONCE, 18, ancre='mm')
    dz.texte(cx, 500, 'Largeurs non proportionnelles : à l’échelle, l’étage du haut serait invisible.',
             GRIS, 16, ancre='mm')
    return dz


# --- Leçon 278 : éprouvette de terre après décantation -----------------------------

def s_eprouvette():
    dz = Dessin(620)
    g, d = 420, 560          # bords intérieurs du tube
    haut, fond_y = 50, 560   # haut du tube, fond intérieur
    surface = 120            # niveau de l'eau
    # Couches, du fond vers la surface : (haut de la couche, nom, couleur, rayon des grains).
    couches = [
        (500, 'graviers', GRIS_CLAIR, 11),
        (430, 'sables', CARTON, 4),
        (385, 'limons', BRUN_CLAIR, 0),
    ]
    # Eau trouble chargée d'argile, de la surface jusqu'aux limons.
    dz.rect(g, surface, d, 385, fond=EAU_TROUBLE, trait=None)
    bas_couche = fond_y
    for y_haut, nom, couleur, r in couches:
        dz.rect(g, y_haut, d, bas_couche, fond=couleur, trait=None)
        if r:
            # Grains disposés en quinconce : gros pour les graviers, fins pour les sables.
            pas = r * 2.6
            ligne = 0
            y = bas_couche - r - 2
            while y - r > y_haut:
                x = g + r + 3 + (pas / 2 if ligne % 2 else 0)
                while x + r < d - 2:
                    dz.cercle(x, y, r, fond=GRIS if r > 6 else BRUN, trait=None)
                    x += pas
                y -= pas * 0.85
                ligne += 1
        bas_couche = y_haut
    # Débris organiques qui flottent à la surface.
    for x, inc in [(440, -6), (470, 5), (505, -4), (535, 6)]:
        dz.ligne((x - 10, surface - 3 + inc / 3), (x + 10, surface - 3 - inc / 3), BRUN, 5)
    dz.ligne((g, surface), (d, surface), BLEU, 2)
    # Le tube et son pied.
    dz.ligne((g, haut), (g, fond_y), NAVY, 4)
    dz.ligne((d, haut), (d, fond_y), NAVY, 4)
    dz.ligne((g - 2, fond_y), (d + 2, fond_y), NAVY, 4)
    dz.ligne((g - 14, haut), (g, haut), NAVY, 4)
    dz.ligne((d, haut), (d + 14, haut), NAVY, 4)
    dz.rect(g - 70, fond_y + 2, d + 70, fond_y + 22, fond=GRIS_CLAIR, trait=NAVY, e=2.5)
    # Étiquettes à droite.
    dz.legende((d - 30, surface - 4), (640, 95), 'débris organiques (ils flottent)', NAVY, 20)
    dz.legende((d - 20, 250), (640, 250), 'eau trouble : argiles en suspension', NAVY, 20)
    dz.legende((d - 20, 408), (640, 395), 'limons', NAVY, 20)
    dz.legende((d - 20, 465), (640, 465), 'sables', NAVY, 20)
    dz.legende((d - 20, 530), (640, 535), 'graviers', NAVY, 20)
    # Rappel de l'ordre : les grosses particules tombent les premières.
    dz.fleche((300, 540), (300, 140), ORANGE, 3, 16)
    dz.texte(285, 340, 'particules\nde plus en plus\nfines', ORANGE, 19, gras=True, ancre='rm')
    dz.texte(285, 540, 'les plus grosses,\ndéposées en premier', GRIS_FONCE, 17, ancre='rm')
    dz.texte(490, 30, 'Terre agitée dans l’eau, après repos', NAVY, 20, gras=True, ancre='mm')
    return dz


# --- Leçon 279 : cycle de l'eau -------------------------------------------------------

def nuage(dz, cx, cy, l=1.0):
    """Nuage fait de quelques disques superposés."""
    for dx, dy, r in [(-60, 8, 34), (-20, -14, 44), (28, -6, 40), (66, 10, 30), (0, 16, 36)]:
        dz.cercle(cx + dx * l, cy + dy * l, r * l, fond=GRIS_CLAIR, trait=None)


def s_cycle_eau():
    dz = Dessin(660)
    cote = 760          # début de l'océan
    mer = 450           # niveau de la mer
    imper = 545         # toit de la couche imperméable
    nappe = 480         # toit de la nappe
    bas = 610
    # Relief du continent, de la colline à la côte.
    relief = [(0, 300), (110, 230), (230, 290), (400, 370), (580, 420), (cote, mer)]
    # Roches perméables (au-dessus de la nappe).
    dz.poly(relief + [(cote, nappe), (0, nappe)], fond=CARTON)
    # Nappe dans l'aquifère, puis couche imperméable.
    dz.rect(0, nappe, cote, imper, fond=NAPPE, trait=None)
    for x in range(14, cote, 30):
        for y in (nappe + 18, nappe + 44):
            dz.cercle(x + (15 if y > nappe + 30 else 0), y, 3.5, fond=BRUN, trait=None)
    dz.rect(0, imper, cote, bas, fond=GRIS_CLAIR, trait=None)
    dz.hachures((0, imper), (cote, imper), 1, GRIS, 26, 18)
    dz.ligne((0, imper), (cote, imper), GRIS_FONCE, 2)
    # Océan.
    dz.rect(cote, mer, base.LARGEUR, bas, fond=BLEU_CLAIR, trait=None)
    dz.ligne((cote, mer), (base.LARGEUR, mer), BLEU, 3)
    dz.polyligne(relief, NAVY, 3)
    # Fleuve qui descend la pente jusqu'à la mer.
    dz.polyligne([(232, 291), (400, 370), (580, 420), (cote, mer)], BLEU, 7)
    # Arbre (transpiration).
    dz.rect(626, 370, 636, 433, fond=BRUN, trait=None)
    dz.cercle(631, 352, 30, fond=VERT, trait=None)
    # Soleil.
    dz.cercle(1050, 62, 32, fond=SOLEIL, trait=None)
    # Nuages.
    nuage(dz, 900, 165)
    nuage(dz, 330, 110, 0.95)

    # Évaporation au-dessus de l'océan.
    for x in (850, 910, 970):
        dz.fleche((x, mer - 15), (x, 240), BLEU, 3, 14, tirets=8)
    dz.texte(835, 340, 'évaporation', BLEU, 21, gras=True, ancre='rm')
    # Transpiration des plantes.
    dz.fleche((631, 315), (631, 225), BLEU, 3, 14, tirets=8)
    dz.texte(645, 255, 'transpiration', BLEU, 19, gras=True, ancre='lm')
    # Condensation : le nuage.
    dz.texte(900, 92, 'condensation', NAVY, 21, gras=True, ancre='mm')
    # Les nuages sont poussés vers le continent.
    dz.fleche((805, 140), (450, 120), GRIS_FONCE, 3, 16)
    dz.texte(630, 112, 'vent', GRIS_FONCE, 18, ancre='mb')
    # Précipitations sous le nuage du continent.
    for x in range(268, 400, 22):
        dz.ligne((x, 165), (x - 12, 205), BLEU, 2.5)
        dz.ligne((x - 16, 222), (x - 26, 255), BLEU, 2.5)
    dz.texte(250, 145, 'précipitations', BLEU, 21, gras=True, ancre='rm')
    # Ruissellement le long de la pente.
    dz.fleche((420, 345), (560, 384), NAVY, 3, 16)
    dz.texte(480, 330, 'ruissellement', NAVY, 20, gras=True, ancre='rb')
    # Infiltration jusqu'à la nappe.
    for x in (150, 300, 470):
        y_sol = next(y0 + (y1 - y0) * (x - x0) / (x1 - x0)
                     for (x0, y0), (x1, y1) in zip(relief, relief[1:]) if x0 <= x <= x1)
        dz.fleche((x, y_sol + 18), (x, nappe - 6), NAVY, 3, 14, tirets=7)
    dz.texte(168, 400, 'infiltration', NAVY, 20, gras=True, ancre='lm')
    # Écoulement de la nappe vers la mer.
    dz.fleche((520, 512), (745, 512), BLEU, 4, 16)
    # Étiquettes du sous-sol et de la mer.
    dz.texte(20, 512, 'nappe d’eau souterraine', NAVY, 19, gras=True, ancre='lm')
    dz.texte(20, 580, 'couche imperméable (argile)', GRIS_FONCE, 19, ancre='lm')
    dz.texte(388, 455, 'roches perméables', GRIS_FONCE, 17, ancre='mm')
    dz.texte(935, 530, 'océan', NAVY, 22, gras=True, ancre='mm')
    dz.texte(748, 428, 'fleuve', BLEU, 19, gras=True, ancre='rb')
    dz.texte(555, 640, 'Schéma de principe, sans échelle.', GRIS, 16, ancre='mm')
    return dz


SCHEMAS = [
    (276, '02_fonctionnement_ecosysteme.md', 'lecon276_schema1_pyramide_biomasses.png', s_pyramide,
     '*[Schéma : pyramide des biomasses à quatre niveaux, de bas en haut : producteurs 10 000 kg, herbivores 1 000 kg, carnivores 100 kg, superprédateurs 10 kg, chaque niveau ne recevant qu’environ 10 % du niveau inférieur]*',
     'Pyramide des biomasses d’une savane : producteurs 10 000 kg, herbivores 1 000 kg, carnivores 100 kg, superprédateurs 10 kg ; chaque étage reçoit environ 10 % du précédent ; largeurs non proportionnelles'),
    (278, '04_sols.md', 'lecon278_schema1_eprouvette_terre.png', s_eprouvette,
     '*[Schéma : éprouvette d’eau dans laquelle on a agité de la terre, après repos ; de bas en haut : graviers, sables, limons, eau trouble chargée d’argile, débris organiques flottant en surface]*',
     'Terre agitée dans une éprouvette d’eau, après repos : de bas en haut, graviers, sables, limons, eau trouble où les argiles restent en suspension, et débris organiques qui flottent en surface'),
    (279, '05_eau.md', 'lecon279_schema1_cycle_eau.png', s_cycle_eau,
     '*[Schéma : cycle de l’eau entre l’océan, les nuages et un continent ; flèches de l’évaporation, de la condensation, des précipitations, du ruissellement vers le fleuve et la mer, et de l’infiltration jusqu’à une nappe souterraine posée sur une couche imperméable]*',
     'Cycle de l’eau : évaporation de l’océan et transpiration des plantes, condensation en nuages poussés par le vent, précipitations, ruissellement vers le fleuve et la mer, infiltration jusqu’à une nappe posée sur une couche imperméable'),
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
