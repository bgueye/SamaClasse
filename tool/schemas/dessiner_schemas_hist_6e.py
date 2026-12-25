"""Dessine les 4 schémas d'histoire de 6ème (leçons 550, 551, 555 et 564).

Usage (depuis la racine du dépôt) :
    python tool/schemas/dessiner_schemas_hist_6e.py

Produit dans contenu/schemas_hist_6e/ :
  - un PNG par schéma, 1110 px de large, fond blanc ;
  - manifeste_schemas.json, lu ensuite par tool/schemas/deposer_schemas.py.

Attention : ces 4 leçons étaient déjà publiées quand les schémas ont été
dessinés. Les repères se remplacent donc dans une correction
(`corrections_lecons`, D33), jamais directement dans `lecons` : ne pas
exécuter les requêtes de `deposer_schemas.py sql` pour ce dossier.

Choix :
  - même toile `Dessin` et même palette que les autres scripts ;
  - frise des périodes : à l'échelle à partir de −3000 ; la Préhistoire, bien
    trop longue, est coupée (double trait) et le schéma le dit ;
  - évolution humaine : chaque espèce a sa propre ligne sur un axe commun,
    et non une file d'hommes qui se redressent : la leçon précise que
    certaines espèces ont vécu à la même époque. Seules les dates de la leçon
    sont écrites ; une fin que la leçon ne donne pas est en tirets ;
  - pyramide égyptienne : les esclaves, « peu nombreux », sont dans un cadre
    étroit sous la pyramide, pour que les paysans restent la partie la plus large ;
  - République romaine : chaque flèche porte son verbe, la couleur ne suffit
    jamais seule.
"""

import json
from pathlib import Path

from PIL import Image

import dessiner_schemas_pc_4e as base
from dessiner_schemas_pc_4e import (BLANC, BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR, GRIS_FONCE, NAVY, ORANGE,
                                    ROUGE, VERT)

DOSSIER = Path(__file__).resolve().parents[2] / 'contenu' / 'schemas_hist_6e'

# Teintes claires : le texte bleu nuit y reste très lisible.
SABLE = (236, 226, 196)
OR_ROI = (240, 205, 90)
MAUVE = (218, 200, 235)
VERT_CLAIR = (205, 225, 170)
PECHE = (250, 214, 180)
PIERRE = (176, 172, 164)
BOIS = (150, 105, 60)


class Dessin(base.Dessin):
    """Même toile que les autres schémas, enregistrée dans le dossier d'histoire de 6ème."""

    def enregistrer(self, nom):
        img = self.img.resize((base.LARGEUR, self.hauteur), Image.LANCZOS)
        img = img.convert('P', palette=Image.ADAPTIVE, colors=128)
        chemin = DOSSIER / nom
        img.save(chemin, optimize=True)
        return chemin


# --- Leçon 550 : frise des grandes périodes ---------------------------------------------------

def s_frise_periodes():
    dz = Dessin(470)
    g, d = 270, 1030               # −3000 et aujourd'hui
    y1, y2 = 190, 270
    ym = (y1 + y2) / 2

    def x(an):
        return g + (d - g) * (an + 3000) / 5026

    dz.texte(555, 34, 'Les grandes périodes de l’histoire', NAVY, 26, gras=True, ancre='mm')
    # Préhistoire, coupée par un double trait : elle n'est pas à l'échelle.
    dz.rect(50, y1, g, y2, fond=SABLE, trait=NAVY, e=2.5)
    dz.poly([(96, y1 - 6), (110, y1 - 6), (98, y2 + 6), (84, y2 + 6)], BLANC)
    dz.ligne((96, y1 - 8), (84, y2 + 8), NAVY, 2.5)
    dz.ligne((110, y1 - 8), (98, y2 + 8), NAVY, 2.5)
    dz.texte(188, ym, 'Préhistoire', NAVY, 22, gras=True, ancre='mm')
    # Époque contemporaine : barre terminée par une flèche.
    dz.poly([(x(1789), y1), (d, y1), (d + 40, ym), (d, y2), (x(1789), y2)], fond=PECHE, trait=NAVY, e=2.5)
    for a, b, c in [(-3000, 476, OR_ROI), (476, 1492, BLEU_CLAIR), (1492, 1789, VERT_CLAIR)]:
        dz.rect(x(a), y1, x(b), y2, fond=c, trait=NAVY, e=2.5)
    dz.texte((x(-3000) + x(476)) / 2, ym, 'Antiquité', NAVY, 22, gras=True, ancre='mm')
    dz.texte((x(476) + x(1492)) / 2, ym, 'Moyen Âge', NAVY, 22, gras=True, ancre='mm')
    # Périodes trop courtes pour leur nom : étiquettes au-dessus.
    xm = (x(1492) + x(1789)) / 2
    dz.ligne((xm, y1), (xm - 40, 140), GRIS_FONCE, 2)
    dz.texte(xm - 40, 122, 'Temps modernes', NAVY, 19, gras=True, ancre='mm')
    xc = (x(1789) + d) / 2 + 8
    dz.ligne((xc, y1), (xc, 98), GRIS_FONCE, 2)
    dz.texte(1090, 82, 'Époque contemporaine', NAVY, 19, gras=True, ancre='rm')
    # Dates charnières et événements, à deux hauteurs pour ne pas se toucher.
    for an, nom, evt, yt in [(-3000, '−3000', 'invention de\nl’écriture', 296),
                             (476, '476', 'chute de l’Empire\nromain d’Occident', 296),
                             (1492, '1492', 'Christophe Colomb\narrive en Amérique', 360),
                             (1789, '1789', 'Révolution\nfrançaise', 296)]:
        dz.ligne((x(an), y2), (x(an), yt), NAVY, 2.5)
        # 1789 est décalé à droite : son texte toucherait le trait de 1492.
        xt = x(an) + (18 if an == 1789 else 0)
        dz.texte(xt, yt + 14, nom, NAVY, 21, gras=True, ancre='mm')
        dz.texte(xt, yt + 32, evt, GRIS_FONCE, 16, ancre='mt')
    # Naissance de Jésus-Christ.
    dz.fleche((x(1), 128), (x(1), y1 - 2), ROUGE, 4, 18)
    dz.texte(x(1), 100, 'naissance de Jésus-Christ\n(an 1)', ROUGE, 18, gras=True, ancre='mm')
    dz.texte(555, 448, 'À partir de −3000, la frise est à l’échelle. La Préhistoire est coupée : '
             'elle dure des millions d’années.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 551 : frise de l'évolution humaine --------------------------------------------------

def silhouette(dz, cx, sol, h, c=GRIS_FONCE):
    """Personnage debout, très simple : même dessin pour tous, seule la taille change."""
    r = h * 0.085
    dz.cercle(cx, sol - h + r, r, fond=c, trait=None)
    ep, bassin = sol - h * 0.77, sol - h * 0.46
    dz.poly([(cx - h * .11, ep), (cx + h * .11, ep), (cx + h * .07, bassin), (cx - h * .07, bassin)], c)
    e = h * 0.065
    for s in (-1, 1):
        # Bras et jambes ; un petit disque arrondit chaque bout.
        for a, b in [((cx + s * h * .10, ep + e / 2), (cx + s * h * .17, sol - h * .43)),
                     ((cx + s * h * .038, bassin - 2), (cx + s * h * .08, sol - e / 2))]:
            dz.ligne(a, b, c, e)
            dz.point(*a, e / 2, c)
            dz.point(*b, e / 2, c)


def galet(dz, x, y):
    """Galet aménagé : arrondi, avec un bord cassé par quelques éclats."""
    dz.poly([(x - 28, y + 4), (x - 22, y - 16), (x - 2, y - 24), (x + 14, y - 18), (x + 18, y - 8), (x + 28, y - 2),
             (x + 20, y + 8), (x + 22, y + 18), (x - 4, y + 23), (x - 22, y + 17)], PIERRE, NAVY, 2.5)
    dz.polyligne([(x + 14, y - 18), (x + 5, y - 6), (x + 10, y + 5), (x + 22, y + 18)], NAVY, 2)
    dz.ligne((x + 5, y - 6), (x + 28, y - 2), NAVY, 2)


def biface(dz, x, y):
    """Biface : forme d'amande, taillée sur ses deux faces."""
    dz.poly([(x, y - 34), (x + 13, y - 14), (x + 21, y + 8), (x + 15, y + 25), (x, y + 31), (x - 15, y + 25),
             (x - 21, y + 8), (x - 13, y - 14)], PIERRE, NAVY, 2.5)
    dz.polyligne([(x, y - 34), (x - 3, y - 10), (x + 4, y + 8), (x, y + 31)], NAVY, 2)
    for a, b in [((x - 3, y - 10), (x - 13, y - 14)), ((x + 4, y + 8), (x + 21, y + 8)),
                 ((x + 4, y + 8), (x - 15, y + 25))]:
        dz.ligne(a, b, NAVY, 2)


def lance(dz, x, y):
    """Lance : pointe de pierre fixée au bout d'un manche en bois."""
    dz.ligne((x - 42, y + 24), (x + 16, y - 9), BOIS, 6)
    dz.poly([(x + 44, y - 25), (x + 24, y - 1), (x + 12, y - 7), (x + 13, y - 20)], PIERRE, NAVY, 2.5)
    for k in (0, 6):
        dz.ligne((x + 8 - k, y - 12 + k * .6), (x + 14 - k, y - 1 + k * .6), NAVY, 2.5)


def s_evolution():
    dz = Dessin(760)
    dz.texte(555, 32, 'Les grandes étapes de l’évolution humaine', NAVY, 26, gras=True, ancre='mm')
    # Axe : de 4 millions d'années à aujourd'hui.
    g, d = 440, 1050
    haut, pas = 82, 140
    bas = haut + 4 * pas

    def x(millions):
        return d - (d - g) * millions / 4

    dz.texte(170, 64, 'espèce', GRIS_FONCE, 16, ancre='mm')
    dz.texte(355, 64, 'outil', GRIS_FONCE, 16, ancre='mm')
    lignes = [
        ('Australopithèque', 'marche debout', 4, 2, SABLE, 78, None, 'de 4 à 2 millions d’années'),
        ('Homo habilis', '« homme habile »', 2.5, None, VERT_CLAIR, 84, galet, 'il y a 2,5 millions d’années'),
        ('Homo erectus', '« homme debout »', 1.8, None, PECHE, 108, biface, 'il y a 1,8 million d’années'),
        ('Homo sapiens', '« homme sage »', 0.3, 0, BLEU_CLAIR, 110, lance, 'il y a 300 000 ans'),
    ]
    for m in range(5):
        dz.ligne((x(m), haut), (x(m), bas), GRIS_CLAIR, 2)
    for i, (nom, detail, debut, fin, c, taille, outil, dates) in enumerate(lignes):
        y = haut + i * pas
        ym = y + pas / 2
        dz.ligne((30, y), (d + 20, y), GRIS_CLAIR, 2)
        silhouette(dz, 68, y + pas - 12, taille)
        dz.texte(112, ym - 14, nom, NAVY, 20, gras=True, ancre='lm')
        dz.texte(112, ym + 14, detail, GRIS_FONCE, 16, ancre='lm')
        if outil:
            outil(dz, 355, ym - 14)
            dz.texte(355, ym + 38, {galet: 'galet aménagé', biface: 'biface', lance: 'lance'}[outil],
                     NAVY, 16, ancre='mm')
        else:
            dz.texte(355, ym, 'pas d’outil\nconnu', GRIS_FONCE, 16, ancre='mm')
        yb = ym + 14
        if fin is None:
            # La leçon ne donne que le début : la suite est en tirets.
            dz.rect(x(debut), yb - 14, x(debut) + 60, yb + 14, fond=c, trait=NAVY, e=2.5)
            dz.ligne((x(debut) + 66, yb), (x(debut) + 140, yb), NAVY, 3, tirets=9)
        else:
            dz.rect(x(debut), yb - 14, x(fin), yb + 14, fond=c, trait=NAVY, e=2.5)
        # Date au-dessus du début ; alignée à droite pour la dernière, au bord.
        if debut < 1:
            dz.texte(d, yb - 34, dates, NAVY, 18, gras=True, ancre='rm')
        else:
            dz.texte(x(debut), yb - 34, dates, NAVY, 18, gras=True, ancre='lm')
    dz.fleche((g - 10, bas), (d + 34, bas), NAVY, 3, 16)
    for m, s in [(4, '4 millions'), (3, '3 millions'), (2, '2 millions'), (1, '1 million'), (0, 'aujourd’hui')]:
        dz.ligne((x(m), bas - 6), (x(m), bas + 7), NAVY, 2.5)
        dz.texte(x(m), bas + 24, s, NAVY, 16, ancre='mm')
    dz.texte((g + d) / 2, bas + 50, 'il y a … années', GRIS_FONCE, 16, ancre='mm')
    dz.texte(555, bas + 84, 'Certaines espèces ont vécu à la même époque. En tirets : l’espèce continue '
             'de vivre après cette date.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 555 : société égyptienne --------------------------------------------------------------

def s_societe_egypte():
    dz = Dessin(760)
    dz.texte(555, 32, 'La société de l’Égypte des pharaons', NAVY, 26, gras=True, ancre='mm')
    cx, sommet, bas, demi = 430, 60, 610, 390
    coupes = [60, 190, 275, 385, 480, 610]
    niveaux = [
        ('Le pharaon', 'roi-dieu : il a\ntous les pouvoirs', OR_ROI),
        ('Le vizir', 'premier ministre :\nil dirige l’administration', PECHE),
        ('Les prêtres, les scribes,\nles nobles', 'ils servent les dieux, tiennent\nles registres, gouvernent\nles provinces',
         MAUVE),
        ('Les artisans', 'maçons, sculpteurs, potiers,\norfèvres', BLEU_CLAIR),
        ('Les paysans', 'la grande majorité : ils cultivent\nla terre, paient l’impôt et font\ndes corvées', VERT_CLAIR),
    ]

    def bord(y):
        return demi * (y - sommet) / (bas - sommet)

    for i, (nom, role, c) in enumerate(niveaux):
        a, b = coupes[i], coupes[i + 1]
        ym = (a + b) / 2
        dz.poly([(cx - bord(a), a), (cx + bord(a), a), (cx + bord(b), b), (cx - bord(b), b)], c, NAVY, 2.5)
        # Le nom du pharaon descend un peu : la pointe est trop étroite.
        yt = b - 26 if i == 0 else ym
        dz.texte(cx, yt, nom, NAVY, 16 if i == 0 else 21, gras=True, ancre='mm')
        # Rôle à droite, relié à son étage.
        xd = cx + bord(yt)
        dz.ligne((xd + 4, yt), (820, yt), GRIS, 2)
        dz.texte(830, yt, role, NAVY, 16, ancre='lm')
    dz.rect(cx - 120, 630, cx + 120, 680, fond=GRIS_CLAIR, trait=NAVY, e=2.5)
    dz.texte(cx, 655, 'Les esclaves', NAVY, 20, gras=True, ancre='mm')
    dz.ligne((cx + 124, 655), (820, 655), GRIS, 2)
    dz.texte(830, 655, 'peu nombreux, souvent\ndes prisonniers de guerre', NAVY, 16, ancre='lm')
    dz.texte(555, 728, 'Plus on monte, plus le pouvoir est grand. Les paysans, à la base, '
             'sont de loin les plus nombreux.', GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Leçon 564 : institutions de la République romaine -------------------------------------------

def s_republique_romaine():
    dz = Dessin(640)
    dz.texte(555, 32, 'Les institutions de la République romaine (−509 à −27)', NAVY, 26, gras=True, ancre='mm')

    def cadre(x1, y1, x2, y2, titre, detail, c):
        dz.rect(x1, y1, x2, y2, fond=c, trait=NAVY, e=2.5, rayon=12)
        dz.texte((x1 + x2) / 2, y1 + 30, titre, NAVY, 22, gras=True, ancre='mm')
        dz.texte((x1 + x2) / 2, (y1 + 48 + y2) / 2, detail, NAVY, 17, ancre='mm')

    cadre(50, 90, 350, 290, 'Le Sénat', 'environ 300 anciens\nmagistrats, membres à vie\n'
          '\nfinances et politique\nétrangère', MAUVE)
    cadre(560, 90, 1060, 290, 'Les magistrats', 'élus pour un an : ils gouvernent\n'
          '2 consuls : l’État et l’armée\npréteurs : la justice\nquesteurs : l’argent public\n'
          'censeurs : le recensement', PECHE)
    cadre(400, 480, 1060, 590, 'Les comices', 'les assemblées des citoyens', BLEU_CLAIR)
    dz.rect(50, 495, 230, 575, fond=VERT_CLAIR, trait=NAVY, e=2.5, rayon=12)
    dz.texte(140, 535, 'Les lois', NAVY, 22, gras=True, ancre='mm')
    # Le Sénat conseille ; les anciens magistrats y entrent.
    dz.fleche((354, 150), (556, 150), BLEU, 4, 18)
    dz.texte(455, 130, 'conseille', BLEU, 19, gras=True, ancre='mm')
    dz.fleche((556, 235), (354, 235), GRIS_FONCE, 4, 18, tirets=10)
    dz.texte(455, 262, 'entrent au Sénat\naprès leur charge', GRIS_FONCE, 16, gras=True, ancre='mt')
    # Les citoyens élisent les magistrats et votent les lois.
    dz.fleche((810, 476), (810, 296), VERT, 5, 20)
    dz.texte(826, 386, 'élisent', VERT, 20, gras=True, ancre='lm')
    dz.fleche((396, 535), (236, 535), ROUGE, 5, 20)
    dz.texte(316, 512, 'votent', ROUGE, 20, gras=True, ancre='mm')
    dz.texte(555, 618, 'Les femmes et les esclaves ne sont pas citoyens : ils ne votent pas.',
             GRIS_FONCE, 16, ancre='mm')
    return dz


# --- Liste des schémas et manifeste -------------------------------------------

SCHEMAS = [
    (550, 'lecon550_schema1_frise_periodes.png', s_frise_periodes,
     '*[Schéma : frise chronologique des grandes périodes, de la Préhistoire à l’époque contemporaine, avec les '
     'dates −3000, 476, 1492, 1789 ; une flèche marque la naissance de Jésus-Christ (an 1).]*',
     'Frise chronologique : Préhistoire jusqu’à −3000 (écriture), Antiquité jusqu’à 476, Moyen Âge jusqu’à 1492, '
     'Temps modernes jusqu’à 1789, puis époque contemporaine ; une flèche marque la naissance de Jésus-Christ, '
     'an 1, pendant l’Antiquité'),
    (551, 'lecon551_schema1_evolution_humaine.png', s_evolution,
     '*[Schéma : frise de l’évolution humaine : Australopithèque (4 à 2 millions d’années), Homo habilis '
     '(2,5 millions), Homo erectus (1,8 million), Homo sapiens (300 000 ans), avec un dessin simple de silhouette '
     'et d’outil pour chacun.]*',
     'Frise de l’évolution humaine : Australopithèque, de 4 à 2 millions d’années, sans outil connu ; Homo habilis, '
     '2,5 millions, galet aménagé ; Homo erectus, 1,8 million, biface ; Homo sapiens, 300 000 ans, lance ; '
     'certaines espèces ont vécu à la même époque'),
    (555, 'lecon555_schema1_societe_egyptienne.png', s_societe_egypte,
     '*[Schéma : pyramide de la société égyptienne : le pharaon au sommet ; puis le vizir ; les prêtres, les '
     'scribes et les nobles ; les artisans ; les paysans à la base, la partie la plus large ; les esclaves tout '
     'en bas.]*',
     'Pyramide de la société égyptienne, de haut en bas : le pharaon, le vizir, les prêtres, les scribes et les '
     'nobles, les artisans, les paysans, partie la plus large ; sous la pyramide, les esclaves, peu nombreux'),
    (564, 'lecon564_schema1_republique_romaine.png', s_republique_romaine,
     '*[Schéma : institutions de la République romaine : en bas, les citoyens réunis en comices ; une flèche '
     '« élisent » vers les magistrats (consuls, préteurs, questeurs, censeurs) ; une flèche « votent les lois » ; '
     'à côté, le Sénat avec une flèche « conseille » vers les magistrats ; les anciens magistrats entrent au '
     'Sénat.]*',
     'Institutions de la République romaine : les citoyens réunis en comices élisent les magistrats (consuls, '
     'préteurs, questeurs, censeurs) et votent les lois ; le Sénat conseille les magistrats, qui y entrent après '
     'leur charge'),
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
