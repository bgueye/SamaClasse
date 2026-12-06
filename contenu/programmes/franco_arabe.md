# Séries franco-arabes : brouillon (phase 6)

Brouillon préparé le 06/12/2026, **validé tel quel par Bocar le
06/12/2026** (L-AR sur L1, une seule Seconde SA, libellés de l'Office du
Bac).

Décisions de Bocar (06/12/2026) : séries franco-arabes avant les séries
techniques ; **pas d'arabe ni d'éducation islamique pour l'instant** (aucune
source sénégalaise en ligne).

## Ce que disent les sources

- Les séries franco-arabes du lycée sont **L-AR** (littéraire, aussi notée
  LA), **S1A** et **S2A** (scientifiques). Elles apparaissent dans les
  sujets de l'Office du Bac (« FR L-AR », « FR S1A S2A », « ANGLAIS L-AR »,
  « Civ-LA », « Ism »…), mais **aucun programme propre n'est publié**.
- Elles suivent les matières générales des séries L, S1 et S2, avec en plus
  l'arabe, l'éducation islamique et (en L-AR) l'éducation civique.
- L'orientation en Seconde se fait déjà dans une série franco-arabe
  (Sencampus, « L'orientation en seconde »).

## Proposition : 8 classes, aucun chapitre nouveau

Chaque classe franco-arabe **partage les programmes** de la série générale
correspondante (option B, D42) : mêmes chapitres, mêmes leçons. Seule
différence : **pas d'espagnol**, l'arabe tenant lieu de seconde langue.

| Code | Libellé | Ordre | Partage les programmes de | Sauf |
| --- | --- | --- | --- | --- |
| `2nde-LAR` | Seconde L-AR | 11 | Seconde L | espagnol |
| `2nde-SA` | Seconde SA | 11 | Seconde S | espagnol |
| `1ere-LAR` | Première L-AR | 12 | Première L1 | — |
| `1ere-S1A` | Première S1A | 12 | Première S1 | — |
| `1ere-S2A` | Première S2A | 12 | Première S2 | — |
| `tle-LAR` | Terminale L-AR | 13 | Terminale L1 | — |
| `tle-S1A` | Terminale S1A | 13 | Terminale S1 | — |
| `tle-S2A` | Terminale S2A | 13 | Terminale S2 | — |

Cycle `secondaire` pour toutes. Dans le choix de classe, elles se rangent
avec les autres séries de la même année (tri par libellé : « Première
L-AR » avant « Première L1 », « Première S1A » entre S1 et S2).

## Points à trancher

1. **L-AR sur L1 ou sur L2 ?** Proposé : L1 (série « langues », sans SVT ni
   sciences physiques), l'arabe étant la langue de spécialité. L2 ajouterait
   SVT et sciences physiques.
2. **Seconde scientifique franco-arabe** : une seule « Seconde SA » (comme
   la Seconde S, qui précède S1 et S2) ? Les sources ne disent pas si
   l'orientation S1A / S2A se fait dès la Seconde.
3. **Libellés** : « Seconde L-AR », « Première S1A »… comme dans les sujets
   de l'Office du Bac.

## Effet

- 8 lignes dans `classes`, 56 liens dans `classes_programmes`, aucun
  chapitre, aucune leçon, aucun changement de schéma ni de règle RLS.
- Les libellés internes des programmes (« Français, Première L1, L2, S1 et
  S2 ») ne nomment pas les classes franco-arabes ; ils ne s'affichent pas
  aux élèves (l'écran des rédacteurs lit la classe par `classes_programmes`).
- Quand l'arabe et l'éducation islamique auront une source, on ajoutera
  leurs programmes aux seules classes franco-arabes.

Sources : [Sencampus, orientation en seconde](https://www.sencampus.com/dossiers/le-bfem-et-apres/l-orientation-en-seconde),
[sujet de français L-AR 2026](https://officedubac.sn/wp-content/uploads/2026/07/FR-L-AR-1er-gr-26.pdf),
[sujet de français S1A-S2A 2026](https://officedubac.sn/wp-content/uploads/2026/07/FR-S1A-S2A-1ER-GR-26.pdf).
