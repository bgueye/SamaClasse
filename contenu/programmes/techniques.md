# Séries techniques : brouillon (phase 6)

Brouillon préparé le 06/12/2026, **validé tel quel par Bocar le
06/12/2026** (niveaux, anglais de la voie S, noms STIDD1 et STIDD2, sans S4
ni S5).

Décision de Bocar (06/12/2026) : **toutes les séries techniques, avec
seulement les matières communes** ; leurs matières propres (gestion,
économie, génie mécanique et électrique, chimie…) viendront avec une
source.

## Ce que disent les sources

- Séries techniques au bac : **STEG** (ex-G), **STIDD1** et **STIDD2**
  (ex-T1 et T2, réforme de 2022 ; les anciens noms restent aux examens 2025
  et 2026), **F6** (chimie), **S3** (sciences et techniques). S4 et S5
  (agriculture, agroalimentaire) sont classées à part, non retenues ici.
- **Aucun programme publié en ligne** pour leurs matières propres.
- STEG : mathématiques, gestion comptable et financière, sciences
  économiques et sociales dominantes ; aussi management, droit, philosophie
  (fiche d'un établissement privé, illisible en ligne, et CNOSP).
- STIDD : mathématiques, physique-chimie, enseignements technologiques
  (génie mécanique ou génie électrique).
- S3 : Sunumaths regroupe ses maths avec la S1 (« Première S1-S3 »,
  « Terminale S1-S3 »).

## Proposition : 12 classes, onglet « Technique », aucun chapitre nouveau

`filiere = 'technique'`, cycle `secondaire`, même `ordre` que les autres
séries de l'année. Chaque classe partage des programmes déjà en base.

| Code | Libellé | Ordre | Série (`serie`) |
| --- | --- | --- | --- |
| `2nde-STEG` | Seconde STEG | 11 | STEG |
| `1ere-STEG` | Première STEG | 12 | STEG |
| `tle-STEG` | Terminale STEG | 13 | STEG |
| `2nde-STIDD` | Seconde STIDD | 11 | STIDD |
| `1ere-STIDD1` | Première STIDD1 | 12 | STIDD |
| `1ere-STIDD2` | Première STIDD2 | 12 | STIDD |
| `tle-STIDD1` | Terminale STIDD1 | 13 | STIDD |
| `tle-STIDD2` | Terminale STIDD2 | 13 | STIDD |
| `1ere-F6` | Première F6 | 12 | F6 |
| `tle-F6` | Terminale F6 | 13 | F6 |
| `1ere-S3` | Première S3 | 12 | S3 |
| `tle-S3` | Terminale S3 | 13 | S3 |

### Matières partagées

**STEG, STIDD, F6** (matières communes seulement) :

| Année | Français | Anglais | Philosophie |
| --- | --- | --- | --- |
| Seconde | Seconde L et S | Seconde L et S | — |
| Première | Première L1, L2, S1 et S2 | Première S1 et S2 | — |
| Terminale | Terminale L1, L2, S1 et S2 | Terminale S1 et S2 | Terminale S1 et S2 |

Les mathématiques ne sont pas partagées : celles des séries techniques
n'ont pas le même programme que les séries générales.

**S3** : tous les programmes de la S1 de la même année, **sauf la SVT**
(la S3 a de la technologie à la place) : maths S1-S3, sciences physiques,
français, anglais, histoire, géographie, philosophie en Terminale.

## Points à trancher

1. **Niveaux** : une Seconde STEG et une Seconde STIDD (commune aux deux
   spécialités, comme la Seconde S) ; F6 et S3 seulement en Première et
   Terminale (leur Seconde n'est pas documentée).
2. **Anglais des séries techniques** : le programme officiel ne prévoit que
   deux voies (L et S) ; proposé : la voie S.
3. **STIDD1 / STIDD2** : nouveaux noms seulement, comme l'Office du Bac
   depuis la réforme (T1 / T2 en commentaire du libellé ? non proposé).

## Effet

- 12 lignes dans `classes`, 37 liens dans `classes_programmes`,
  aucun chapitre, aucune leçon, aucun changement de schéma ni de RLS.
- L'onglet « Technique » apparaît dans la fenêtre « Choisis ta classe »
  (D43), avec « Série STEG », « Série STIDD », « Série F6 », « Série S3 ».
- Une classe STEG, STIDD ou F6 n'affiche que 2 ou 3 matières tant que ses
  matières propres n'ont pas de programme.

Sources : [Sencampus, bac technique](https://www.sencampus.com/bac-t),
[Sencampus, voie technique après le BFEM](https://www.sencampus.com/dossiers/le-bfem-et-apres/la-voie-technique-apres-le-bfem),
[CNOSP, études après la 3ème](https://cnosp.sec.gouv.sn/content/etudes-après-la-3ème),
[Sunumaths, Terminale S1-S3](https://sunumaths.com/terminale-s1-s3/).
