# Décisions prises

Chaque décision indique qui l'a prise : **Bocar** (choix du propriétaire) ou
**proposition technique** (choix fait pendant la conception, qu'il peut encore
remettre en cause). À compléter à chaque décision nouvelle, en haut de liste.

---

### D50. Espace enseignant fermé aux élèves par un code
*Bocar, 27/12/2026 : « il ne faudra pas qu'un élève puisse y cliquer ».*
- **Aucun bouton chez l'élève** : l'entrée est dans « À propos », « Espace
  enseignant ». Rien du tout sur un téléphone d'enfant lié (D32).
- **Code donné par SamaClasse**, demandé une fois par appareil, avec internet.
  Vérifié par la base (`verifier_code_enseignant`, 10 essais ratés par heure
  et par adresse IP) : il n'est ni dans l'application, ni dans le dépôt.
- **Changer le code** : `select public.changer_code_enseignant();` dans
  l'éditeur SQL de Supabase. Les enseignants déjà inscrits gardent leur accès.
- **Profil créé avant le code** : ignoré, puis retrouvé avec son avancement
  une fois le code saisi. Supprimer le profil retire aussi l'accès.
- **Limite acceptée** : un enseignant peut donner le code à un élève. Des
  comptes validés un par un viendraient avec l'étape 2 (devoirs).

### D49. Profil enseignant, sans compte
*Bocar, 27/12/2026, sur maquette :
https://claude.ai/artifact/Wt72mv87urMMnqKhDkQJX7*
- **« Mes classes »** remplace l'accueil pour un enseignant : la prochaine
  leçon de chaque classe, « Ouvrir » et « Leçon faite ». Sur écran large, le
  programme à cocher est à côté, avec projeter, imprimer et envoyer.
- **Rien n'est envoyé** : matières, classes et leçons cochées restent sur
  l'appareil (`Preferences.enseignant`). Pas de changement dans la base. Limite
  acceptée et écrite à l'écran : rien ne se retrouve sur un autre appareil.
- **Plusieurs classes du même niveau**, nommées librement, chacune avec son
  avancement. On coche un **chapitre**, pas une leçon : les chapitres sans
  leçon dans l'application se font aussi en classe.
- **Vouvoiement**, comme pour les parents.
- **Aller-retour** : « Voir l'application comme un élève » en bas, « Mes
  classes » en haut de l'accueil élève. En mode enseignant, une leçon ouverte
  ne compte ni dans les leçons lues, ni dans le suivi d'un enfant.
- **Classes avant matières** dans les réglages (écart avec la maquette) : les
  matières proposées sont celles des classes choisies, sinon il faudrait
  télécharger tout le cursus.
- Classes d'élèves et devoirs : étape 2, non commencée (D35).

### D48. Site installable et utilisable sans internet (PWA)
*Bocar, 26/12/2026, sur plan.*
- **En plus du Play Store**, pas à sa place : pour l'iPhone et l'ordinateur.
- **Service worker maison** (`tool/pwa/sw.js`), car celui de Flutter ne fait
  plus que se désinstaller. `tool/pwa/preparer_pwa.py`, lancé après chaque
  construction, y écrit la liste des fichiers et leur empreinte. Le site se
  construit avec `--no-web-resources-cdn` : le moteur vient de samaclasse.app.
- **Une version est gardée entière ou pas du tout** ; la nouvelle s'active au
  début d'une ouverture, jamais pendant l'utilisation. Rien de Supabase dans
  ce cache, sauf les 150 derniers schémas vus.
- **Téléchargé pour tous les visiteurs**, après l'affichage, sauf si
  l'économiseur de données est actif.
- **Secours** : dans GitHub Actions, lancer « Site samaclasse.app » à la main
  avec la case « secours ». L'envoi suivant sur `main` remet la version normale.
- **Place limitée sur le web** (environ 5 Mo) : `CopieLocale` y garde la
  classe consultée puis les dernières téléchargées. Android et iOS inchangés.
- **Aide « Installer SamaClasse »** (`/installer`), sur le web seulement :
  bouton si le navigateur le permet, sinon les gestes. Rien ne s'ouvre seul.
- **Voix sur le web** : moteur maison (`moteur_vocal_web.dart`), car la version
  web de `flutter_tts` ne reconnaît pas les voix de Chrome sur Android
  (« fr_FR » au lieu de « fr-FR »). Android et iOS gardent `flutter_tts`.

### D47. Nouvel accueil : une pile de cahiers, une recherche
*Bocar, 25/12/2026, sur maquette :
https://claude.ai/artifact/QxqwESJH8ZhakLFPDjqtid*
- **Matières en cahiers** : couverture à la couleur du protège-cahier, texte
  sur l'étiquette blanche. Ordre fixe, les plus travaillées d'abord
  (`ordonnerMatieres`), au lieu de l'ordre alphabétique.
- **Première ouverture** : « Tu es en quelle classe ? » au lieu d'afficher
  d'office la première classe de la liste.
- **Recherche** (`/recherche?classe=1`) dans les leçons publiées de la
  classe, sur la copie locale : marche sans réseau, rien n'est envoyé.
- **Leçons lues** (« 6 lues sur 17 ») : liste gardée sur le téléphone, une par
  profil enfant, effacée quand le profil est oublié. Elle ne remplace pas le
  suivi des parents (D24) et n'est jamais envoyée ; page de confidentialité
  complétée.
- **Reprise** en deux gestes : « Continuer » et « M’exercer ». **Emploi du
  temps** réduit au prochain cours, qui ouvre son cahier.
- « À propos » passe en bas de page. Pas de barre de navigation du bas : pas
  assez de rubriques pour la justifier.

### D46. Fiche Google Play : public dès 9 ans, boîte d'examen, éditeur « SamaClasse »
*Bocar, 25/12/2026.*
- **Public : 9-12, 13-15, 16-17, 18 ans et plus**, car la 6ème et la 5ème
  sont en ligne. L'application suit donc le règlement Familles de Google.
- **Examen par Google** : une vraie boîte `examen@samaclasse.app`, dont le mot
  de passe est donné dans la Play Console (jamais dans le dépôt), avec un
  enfant fictif et sans rôle de rédacteur.
- **Empreinte d'adresse IP des signalements déclarée** (D38). Elle n'était
  effacée qu'au signalement suivant ; une tâche planifiée (`pg_cron`,
  migration `effacement_empreintes_signalements`) l'efface maintenant en une
  heure au plus, comme le dit la page de confidentialité.
- **Nom d'éditeur : « SamaClasse »**.
Détail et liste de ce qui reste : `PLAY_STORE.md`.

### D45. Leçons rédigées à partir des sources : un complément au cahier
*Bocar, 07/12/2026, après l'essai de trois leçons de 3ème (45, 46, 47).*
**Le cahier fait toujours foi (D3)** : quand un cahier existe pour un
chapitre, la leçon le suit. Pour les chapitres sans cahier (nouvelles
classes, D40), une leçon peut être **rédigée à partir des sources** en
ligne recensées dans `contenu/sources_lecons/` (programmes officiels,
fascicules ADEM, Sunudaara, Nomad…). Règles :
- rédaction originale, jamais de passage recopié (aucune source n'est
  sous licence libre) ; erreurs des sources corrigées et notées ;
- plan calé sur le programme sénégalais, compléments signalés ;
- sources rattachées dans `lecon_sources` (nature `programme`) ;
- statut `a_verifier`, avec des points à vérifier sur ce que les sources ne
  tranchent pas (niveau attendu, notation du BFEM ou du bac) ;
- publication seulement par un validateur, comme toute leçon ; un cahier
  arrivé plus tard l'emporte (correction de la leçon, D33).
Brouillons dans `contenu/lecons_essai/` (ou un dossier par classe).

### D44. Emploi du temps des enfants : grille saisie par le parent
*Bocar, 07/12/2026 (plan `docs/PLAN_EMPLOI_DU_TEMPS.md`).*
Le parent saisit l'emploi du temps de chaque enfant ; le parent et le
téléphone lié de l'enfant (D32) le consultent, même hors connexion.
**Grille saisie seule, pas de photo gardée** : un emploi du temps dit où se
trouve un enfant à chaque heure, on ne garde que le jour, les heures, la
matière (ou un libellé libre : EPS, arabe) et une note courte (salle,
« tous les 15 jours ») ; ni nom d'école ni nom de professeur. Table
`creneaux`, règles RLS (le parent écrit, le téléphone lié lit, une session
anonyme n'écrit jamais), fonction `enregistrer_emploi_du_temps` en
`security invoker` qui remplace toute la grille d'un coup. Les horaires de
l'école ne sont pas une table : ce sont les couples (début, fin) présents.
Saisie en deux étapes (horaires et jours, puis cours), heures de 5 en 5
minutes, « Copier ce jour sur… », chevauchements signalés avant l'envoi.
Consultation : un onglet par jour sur téléphone, la grille sur le web
large ; toucher un cours ouvre sa matière. Carte « Aujourd'hui » à
l'accueil pour l'enfant du téléphone (prochain cours mis en avant).
Écartés pour plus tard : lecture automatique d'une photo (service externe),
rappels par notification, semaines A et B.

### D43. Choix de classe rangé par type d'enseignement, puis par série
*Bocar, 06/12/2026.*
Avec les séries franco-arabes (22 classes), la fenêtre « Choisis ta
classe » rangée par année devenait trop longue et mêlait les types. Deux
colonnes s'ajoutent à `classes` : `filiere` (`generale`, `franco_arabe`,
`technique`, défaut `generale`) et `serie` (« L », « S », texte libre pour
les futures séries techniques, vide au collège). Migration
`classes_filiere_serie`, sans effet sur les règles RLS. Dans la fenêtre,
le collège reste en haut ; le lycée a des onglets « Général |
Franco-arabe » (seulement s'il y a plusieurs types), ouverts sur le type de
la classe actuelle, puis une section par série (« Série L », « Série S »)
et une ligne par année. Rangement choisi parmi trois maquettes (onglets,
liste continue, étapes successives). Une copie hors connexion d'avant la
migration retombe sur « générale, sans série ». Logique pure :
`regrouperClasses` (`lib/features/accueil/choix_classe.dart`).

### D42. Programmes partagés entre séries (option B), transition en deux temps
*Bocar, 06/12/2026.*
Un programme (liste de chapitres d'une matière) est rangé une seule fois
dans `programmes` et relié aux classes qui le suivent par
`classes_programmes` (au plus un programme par matière pour une classe).
Les chapitres, leçons et exercices d'un programme commun à plusieurs séries
ne sont donc écrits, validés et corrigés qu'une fois. Migration
`programmes_partages` : chacun des 18 couples (classe, matière) existants
devient un programme ; `matieres_par_classe` garde ses colonnes. Transition
en deux temps : `chapitres.classe_id` reste (facultatif, obsolète) pour que
l'application déjà installée et le site actuel continuent de marcher ; une
seconde migration le retirera quand la nouvelle application sera partout :
fait le 06/12/2026 (migration `chapitres_sans_classe`, après la mise à
jour du site et du téléphone de Bocar).
Pour une leçon partagée, l'application affiche la classe consultée par
l'élève ; le suivi des parents filtre les leçons par identifiant de classe.
Règles RLS : lecture publique des deux tables, aucune écriture hors SQL.

### D41. Contenu hors connexion téléchargé classe par classe ; choix de classe groupé par cycle
*Proposition technique, validée dans son principe par Bocar le 06/12/2026.*
Prolonge D16. La copie locale garde la liste de **toutes** les classes, mais
le contenu (matières, chapitres, leçons publiées) des seules classes
**ouvertes** sur le téléphone. Une classe est téléchargée la première fois
qu'un écran en a besoin, puis gardée et remise à jour à chaque
synchronisation. Un lien vers une leçon d'une autre classe télécharge cette
classe ; le suivi des parents télécharge les classes des enfants. Raisons :
avec tout le cursus (D40), tout télécharger dépasserait la limite de 1 000
lignes par requête et serait trop lourd en 3G. Pas encore de nettoyage des
classes ouvertes une seule fois. Les anciennes copies restent lisibles (leurs
classes sont considérées comme téléchargées). À l'accueil : sélecteur à
segments jusqu'à 3 classes ; au-delà, bouton « Classe : … / Changer de
classe » et fenêtre « Choisis ta classe » rangée par cycle (Collège, Lycée)
puis par année, les séries d'une même année sur une ligne
(`lib/features/accueil/choix_classe.dart`). Les classes sont triées par
`ordre` puis par libellé. À revoir avec les programmes partagés (option B) :
une leçon pourra alors appartenir à plusieurs classes.

### D40. Toutes les classes et toutes les séries ; les séries d'une même année partagent leur `ordre`
*Bocar, 06/12/2026.*
SamaClasse s'élargit à tout le cursus du moyen et du secondaire : 6ème,
5ème, 4ème, 3ème, puis Seconde, Première et Terminale dans toutes leurs
séries. Les séries d'une même année ont le même `ordre` dans `classes`
(Seconde = 11, Première = 12, Terminale = 13) et se départagent par leur
libellé (décision ouverte n° 9 tranchée). Les programmes (liste des
chapitres) sont tirés des documents officiels du programme scolaire
sénégalais et des documents parascolaires, en citant la source
(`chapitres.source_id`) et en laissant les chapitres `a_valider`. Le mode de
rangement des programmes communs à plusieurs séries reste à décider.

### D39. Un indice par exercice, montré à la demande, sans effet sur le suivi
*Bocar, 21/11/2026.*
Un écran d'exercice regroupe souvent plusieurs questions : l'indice est donc
rangé par exercice (colonne facultative `exercices.indice`, migration
`exercices_indice`), et non par question. Avant la correction, un bouton
« Voir un indice » ouvre un encadré (ampoule, « Indice ») qui reste
affiché avec le corrigé ; « Recommencer » le referme. Sans indice, pas de
bouton. Le suivi des parents ne sait pas qu'un indice a été vu : c'est une
aide, sans pénalité, et rien ne change dans `resultats`. Contenu : indices
rédigés comme brouillons, relus par Bocar, puis écrits en base avec son
accord, par lots (comme les scripts oraux, D37) ; un indice ne donne jamais
la réponse.

### D38. « Signaler une erreur » : ouvert à tous, sans identité, limité
*Bocar, 21/11/2026.*
Tout le monde peut signaler une erreur sur une leçon ou un exercice publié,
y compris un élève sans profil ni compte : c'est la grande majorité des
lecteurs. Un motif parmi quatre (maquette `Signaler`) et une précision
facultative de 500 caractères, avec sous le champ « N’écris pas ton nom ni
ton numéro. » (texte d'un enfant, lu par les rédacteurs seulement). Aucune
identité gardée avec le signalement. Contre l'envoi en masse : 5 envois par
heure par session ou, sans session, par adresse IP (empreinte SHA-256
seulement, effacée après une heure), et 100 par heure en tout. Limite
connue : une classe derrière un même wifi partage les 5 envois. Sans réseau,
l'application ne garde pas le signalement pour plus tard (simplicité) : elle
demande de réessayer. Migration `signalements`, voir `BASE_DE_DONNEES.md`.

### D37. « Écouter l’essentiel » : script oral de « À retenir » en base
*Bocar, 20/11/2026.*
Lu tel quel, « À retenir » sonnerait mal pour environ la moitié des leçons :
langue étudiée mêlée au français dans une même ligne (« have / has + PP : I
have gone »), formules (« a² + 2ab + b² »), barres obliques. Comme pour le
cours (D34), le texte lu est donc rédigé pour l'oral et vérifié en base :
colonne `lecons.script_retenir`, même format que `script_audio` (migration
`lecons_script_retenir`, sans effet sur les règles RLS, vérifiée en rôle
anon). L'application ne fabrique jamais ce texte. Une seule barre de
lecture en bas de la leçon : sur « À retenir », elle lit l'essentiel s'il a
un script, sinon le cours (une lecture du cours continue alors d'un onglet à
l'autre, comme en D34). Passer d'un script à l'autre arrête la lecture.
Contenu : scripts rédigés d'abord comme fichiers à relire par Bocar, puis
écrits en base avec son accord, leçon par leçon.

### D36. Envoi et fiche : share_plus, pdf, printing ; adresses web sans « # »
*Bocar, 20/11/2026.*
Pour « Envoyer cette leçon » et « Fiche à imprimer » (D35), trois paquets
ajoutés : `share_plus` (liste « Envoyer avec… » du téléphone : WhatsApp,
SMS, Bluetooth… ; partage du navigateur sur le web), `pdf` et `printing`
(fiche A4 fabriquée sur l'appareil, hors connexion, avec les polices
embarquées, puis aperçu d'impression du système ou du navigateur). Tous deux
derrière une interface (`Partage`, `Impression`) remplacée par un faux dans
les tests. Adresses web sans « # » (`usePathUrlStrategy`, paquet
`flutter_web_plugins` du SDK) : les liens envoyés sont de la forme
`https://samaclasse.app/lecon/4` ; Cloudflare Pages renvoie ces adresses vers
`index.html`. Avant, l'application utilisait des adresses avec « # » et un
lien `/lecon/4` menait à l'accueil. Prochaine étape possible : les App Links
Android (ouvrir ces liens directement dans l'application), une fois la clé
de signature définitive.

### D35. Idées pour les élèves, les parents et les enseignants : maquettes validées
*Bocar, 20/11/2026.*
Maquettes validées (canvas « SamaClasse — Idées à tester », lien et liste
dans `DESIGN.md`) : cartes « Interroge-moi » et mode parent « Fais réciter
ton enfant », envoi d'une leçon par lien, fiche A4 à imprimer avec corrigé
séparé ; puis indice avant le corrigé, « Écouter l’essentiel », révision du
BFEM, résumé simple pour le parent avec « Que lui demander ce soir ? »,
signaler une erreur, mode projection et programme d'une matière pour
l'enseignant. Écartés pour l'instant : mode sombre (contraire à la charte
papier, beaucoup de travail) et espace enseignant avec devoirs et classes.
Ordre : d'abord « Interroge-moi » et le mode parent (ni changement de base,
ni dépendance, ni contenu nouveau, D16 : tout est déjà sur le téléphone).
Les cartes viennent de `lecons.a_retenir`. Analyse d'origine :
`ANALYSE_FEUILLE_DE_ROUTE.md`.

### D34. « Écouter la leçon » : script oral en base, voix du téléphone
*Bocar, 19/11/2026 (suite de D20).*
Première étape d'un futur « prof » qui explique le cours. Chaque leçon peut
avoir un **script rédigé pour l'oral** (`lecons.script_audio`, migration
`lecons_script_audio`) : une liste de passages `{lang, texte}`, sans
Markdown, tableaux et symboles déjà mis en phrases. L'application ne
fabrique jamais ce texte à partir du corps de la leçon : il est écrit et
vérifié en base, comme le reste du contenu. Lecture par `flutter_tts`
(voix du téléphone, gratuite, hors connexion), chaque passage dans sa
langue ; vitesse 0,45 (un peu plus lent que la normale). Une voix absente
est remplacée par une variante de la même langue (en-GB → en-US), jamais
par une autre langue : sinon le passage est **sauté** et la barre invite à
installer la voix. Barre en bas de l'écran de leçon, absente sans script ;
pause quand un autre écran passe par-dessus (exercices : l'élève reprend au
même passage), arrêt en quittant la leçon. Proposition technique : le
moteur vocal est derrière une interface (`MoteurVocal`) pour tester le
lecteur sans téléphone. Première leçon avec un script : la leçon 28
(« The present simple », 4ème, anglais, 47 passages). Point ouvert : une
correction de leçon publiée (D33) ne porte pas sur `script_audio`.
Spécification d'origine : `docs/IMPLEMENTATION_LECTEUR_VOCAL.md`.

### D33. Corrections des leçons publiées, versions, rôle validateur
*Bocar, 16/11/2026.*
La rédaction reste dans les artefacts : création et correction du texte
passent par Claude Code, à la demande de Bocar (circuit actuel). Une leçon
publiée **reste en ligne pendant sa correction** : un rédacteur demande une
correction (raison, points à vérifier) depuis la leçon (menu « Outils du
rédacteur ») ; une copie de travail est créée (`corrections_lecons`) ;
Claude Code y écrit le texte corrigé, jamais dans la leçon en ligne ; les
rédacteurs relisent l'aperçu et lèvent les points dans « Leçons à
vérifier » ; un **validateur** publie la correction (elle remplace le texte
en ligne) ou l'abandonne. Chaque mise en ligne est archivée
(`versions_lecons`, version 1 créée pour les 13 leçons publiées) ; un
validateur peut revenir à une version précédente (le retour est lui-même
archivé). Rôles : tout rédacteur lève les points, demande une correction,
ajoute des schémas (dans la copie de travail pendant une correction) ; le
validateur (`redacteurs.validateur`, Bocar) publie leçons et corrections,
abandonne, revient à une version, ajoute ou retire un schéma en ligne. Le
texte seul est concerné : les exercices se corrigent sur place (les
résultats des enfants y sont rattachés). Migration `corrections_versions`
(28 vérifications).

### D32. Téléphones des enfants liés à leur profil par un code du parent
*Bocar, 16/11/2026.*
Chaque enfant a son téléphone ; il ne doit pas avoir le compte de son
parent (sinon il pourrait changer de profil, voir le suivi de ses frères et
sœurs, supprimer des profils ou le compte). Le parent, dans « Mes
enfants », touche « Lier un téléphone » : un code de 6 chiffres, valable
10 minutes, à usage unique. Sur le téléphone de l'enfant, « J'ai un code de
mon parent » (Espace parents) ouvre une **session Supabase anonyme** (aucune
donnée personnelle) liée à ce seul profil (table `appareils`) : elle envoie
les leçons lues et résultats de cet enfant, et rien d'autre. Le parent voit
les téléphones liés et les délie (la session est supprimée). Au lancement,
un téléphone délié ou dont le profil a disparu revient en mode normal.
5 essais de code par heure, 3 téléphones par enfant. Les sessions anonymes
sont activées dans le tableau de bord (Authentication › Sign In /
Providers). Une session anonyme n'est jamais rédactrice
(`est_redacteur`). Migrations `liaison_appareils` (32 vérifications) et
`redacteur_jamais_anonyme`, 16/11/2026. « Utiliser sur ce téléphone »
reste pour le téléphone familial du parent.

### D31. Schémas ajoutés depuis l'application par les rédacteurs
*Bocar, 16/11/2026.*
Complète D15 : plus besoin du tableau de bord. Depuis la leçon (bouton
réservé aux rédacteurs) ou « Leçons à vérifier », « Ajouter un schéma » :
photo du cahier ou image de la galerie (`image_picker`), réduite sur le
téléphone sous 150 Ko en JPEG (paquet `image` : redressée, fond blanc,
métadonnées effacées), description obligatoire, endroit choisi entre deux
paragraphes de l'introduction ou du corps. La base insère la ligne
(`ajouter_schema`, refus si le texte a changé entre-temps) et garde une
trace (`schemas_lecons`) ; « Retirer » l'enlève (`retirer_schema`) et
supprime le fichier. Permis aussi sur une leçon publiée (les élèves le
voient à leur mise à jour). Pas de recadrage dans l'application (une
troisième dépendance) : recadrer dans la galerie avant. Migration
`schemas_redacteurs`, testée le 16/11/2026 (31 vérifications).

### D30. Contact du site : `contact@samaclasse.app`
*Bocar, 15/11/2026.*
Adresse affichée sur la politique de confidentialité et la page de
suppression du compte, toutes deux exigées par Google Play (la seconde doit
permettre une demande sans l'application). Redirigée vers la boîte Gmail de
Bocar par le routage des e-mails de Cloudflare : l'adresse personnelle n'est
jamais affichée. La décision D18 (« pas de contact ») vaut pour la page « À
propos » de l'application. Le domaine, acheté ailleurs, est confié au DNS de
Cloudflare. En service le 15/11/2026 (essai de réception réussi) : MX, SPF
et DKIM de Cloudflare sur `samaclasse.app`.

### D29. Version web hébergée sur Cloudflare Pages
*Bocar, 15/11/2026.*
Gratuit, rapide en Afrique de l'Ouest (point de présence à Dakar), HTTPS et
domaine personnalisé inclus. Les adresses de l'application (`/lecon/12`)
sont renvoyées vers `index.html` par Cloudflare lui-même (pas de fichier de
redirection). Écartés : Firebase Hosting (un projet Firebase en plus de
Supabase).
En ligne le 15/11/2026 sur https://samaclasse.app (et `www`,
`samaclasse.pages.dev`) : projet Pages `samaclasse` en envoi direct, publié
par `.github/workflows/site.yml` après les tests à chaque envoi sur `main`
(secrets GitHub `CLOUDFLARE_API_TOKEN` et `CLOUDFLARE_ACCOUNT_ID`). L'adresse
du site (« Site URL ») de l'authentification Supabase est
`https://samaclasse.app`.

### D28. Identifiant de l'application : `sn.samaclasse.app`
*Bocar, 15/11/2026.*
Remplace `sn.samaclasse.samaclasse` (généré par défaut) sur Android et iOS.
Définitif une fois l'application publiée sur Google Play. Il n'a pas besoin
de correspondre au nom de domaine (convention seulement). Conséquence : le
téléphone voit une nouvelle application ; l'ancienne version installée pour
les essais est à désinstaller.

### D27. Nom de domaine : `samaclasse.app`
*Bocar, 15/11/2026.*
Pour l'adresse du site web (Cloudflare Pages, D29) et l'envoi des e-mails de
connexion (service dédié à la place de Gmail, D22). L'extension `.app`
impose le HTTPS partout, ce que Cloudflare fournit. Bocar a déjà un compte
développeur Google Play.

### D26. `url_launcher` pour ouvrir l'artefact d'une leçon
*Bocar, 15/11/2026.*
Nouvelle dépendance de l'application, acceptée par Bocar : le lien « Ouvrir la
leçon pour la corriger » de l'écran « Validation » ouvre l'artefact dans le
navigateur. Paquet officiel de l'équipe Flutter. Écarté : copier le lien
dans le presse-papiers (sans dépendance, mais moins pratique).

### D25. Points levés : gardés dans une table d'historique
*Bocar, 15/11/2026.*
Chaque point à vérifier levé par un rédacteur est enregistré : le texte du
point, qui l'a levé, quand, et un commentaire facultatif. La publication note
aussi qui a publié et quand (D23). Un point coché par erreur peut être annulé
tant que la leçon n'est pas publiée ; ensuite, l'historique est figé.
Précision du 15/11/2026 (Bocar, après essai) : beaucoup de points sont des
questions. Lever un point se fait avec une réponse (champ `commentaire`),
obligatoire si le point se termine par « ? », facultative pour un simple
constat. Si la réponse montre qu'il faut corriger la leçon, on corrige
d'abord l'artefact, puis on lève le point (« Corrigé : … »).

### D24. Résultats hors connexion : gardés et envoyés au retour du réseau
*Bocar, 15/11/2026.*
Un exercice fait sans réseau n'est pas perdu : le résultat est gardé sur le
téléphone et envoyé dès que la connexion revient. Seuls les enfants qui ont
un profil, avec le parent connecté sur ce téléphone, envoient des résultats.
Rien que « réussi ou non », le score et la date : jamais le texte saisi.

### D23. Rôle rédacteur : plusieurs rédacteurs, attribués à la main
*Bocar, 14/11/2026.*
D'autres rédacteurs que Bocar sont prévus. Le rôle se donne à la main, par le
tableau de bord (table `redacteurs`), jamais depuis l'application. Un
rédacteur peut aussi être parent. La phase 4 gardera la trace de qui a publié
quoi.

### D22. Connexion : code chiffré reçu par e-mail
*Bocar, 14/11/2026.*
Pas de mot de passe : le parent saisit son e-mail, reçoit un code et le tape
dans l'application. Gratuit, et fonctionne même si l'e-mail est lu sur un
autre appareil (contrairement au lien magique). SMS écarté (coût).
Précisions du 14-15/11/2026 :
- Un service d'envoi d'e-mails (SMTP) est nécessaire **dès les essais** :
  sans lui, Supabase interdit de modifier les modèles d'e-mail, et ceux par
  défaut envoient un lien, pas de code. Essais : Gmail avec un mot de passe
  d'application (`smtp.gmail.com`, port 465). Avant la diffusion : un service
  dédié avec un domaine (Resend ou Brevo), pour ne pas exposer une adresse
  personnelle et dépasser la limite de Gmail (environ 500 par jour).
- **Depuis le 15/11/2026 : Resend** (région Irlande, offre gratuite : 3 000
  e-mails par mois, 100 par jour). Expéditeur `SamaClasse
  <noreply@samaclasse.app>`, SMTP `smtp.resend.com`, port 465, utilisateur
  `resend`, mot de passe = clé d'API Resend limitée à l'envoi sur
  `samaclasse.app` (saisie par Bocar dans Supabase, jamais dans le dépôt).
  DNS : DKIM `resend._domainkey` et alias `send` (CNAME vers Resend). Gmail
  n'est plus utilisé.
- **Les deux modèles doivent contenir `{{ .Token }}`** : « Confirm signup »
  sert à la toute première connexion d'une adresse, « Magic Link » à toutes
  les suivantes. Oublier le second envoie un lien au lieu du code (piège
  rencontré le 15/11/2026) ; et Gmail ouvre lui-même les liens pour les
  inspecter, ce qui les consomme.
- Longueur du code : réglage « Email OTP Length » de Supabase (8 au
  15/11/2026). L'application accepte de 6 à 10 chiffres.

### D21. Élèves : compte parent et profils enfants sans identifiants
*Bocar, 14/11/2026.*
Seul le parent a un compte. Il crée des profils enfants : prénom et classe,
rien d'autre. Le moins de données possible sur des mineurs, et adapté au
téléphone familial. Sans compte, l'application reste entièrement utilisable
en lecture.

### D20. Lecture à voix haute reportée
*Bocar, 13/11/2026.*
Le bouton « Écouter la leçon » des maquettes n'est pas pour la phase 1. Piste
retenue pour plus tard : `flutter_tts` (voix du téléphone, gratuite, suit les
corrections du texte), à rediscuter le moment venu.

### D19. Icône et écran de lancement : maquette proposée, puis validée
*Bocar, 13/11/2026.*
Claude propose une icône dans la charte (protège-cahier bleu encre, marge
rouge, « S » cursif) ; rien n'est intégré avant la validation de Bocar.
Génération par `flutter_launcher_icons` et `flutter_native_splash`, en
dépendances de développement seulement (rien de plus dans l'application).
Choisi le 13/11/2026 : variante A « Couverture » (fond bleu encre, lignes
Seyès, marge rouge, monogramme « Sc » blanc ; le S seul de Playwrite ne se
lisait pas comme une écriture de cahier). Images sources dans `assets/icone/`,
fabriquées par `tool/icone/icone_test.dart` ; écran de lancement bleu encre
avec « Sc » blanc.

### D18. Page « À propos » : texte rédigé par Claude, relu par Bocar
*Bocar, 13/11/2026.*
Mise à jour du 15/11/2026 (phase 2) : « Tes données » ne dit plus « Pas de
compte à créer » ; nouvelle partie « Pour les parents » (vouvoiement) sur le
compte facultatif et les seules données enregistrées. Version B choisie par
Bocar. Mise à jour du 15/11/2026 (phase 3), texte validé par Bocar : le
texte saisi n'est jamais envoyé ; avec un profil choisi sur le téléphone,
leçons ouvertes et résultats partent vers le compte parent, seul à les voir ;
supprimer un profil efface son suivi.
Présentation, version, licences des polices, contact. La version est écrite
dans le code à chaque publication (pas de `package_info_plus`). Aucune adresse
de contact affichée sans l'accord explicite de Bocar.
Validé le 13/11/2026 : texte accepté tel quel, **pas d'adresse de contact**,
crédit « Conçue par Bocar Gueye ». Page ouverte par le bouton ⓘ de l'accueil.

### D17. Police de secours pour les symboles
*Bocar, 13/11/2026.*
Un sous-ensemble de Noto Sans Math (licence OFL), limité aux symboles utiles
(flèches, ensembles, opérateurs), est embarqué comme police de secours
d'Atkinson et de Playwrite. Raison : → et ℝ, présents dans les exercices,
manquent à ces polices ; sur le web, ils dépendraient d'un téléchargement.
Le contenu des leçons n'est pas modifié.
Mise en œuvre du 13/11/2026 (proposition technique) : le relevé du contenu a
montré un manque bien plus large que → et ℝ (exposants 10⁻³ et 10ⁿ⁺ᵐ, grec,
phonétique, ¹ ² ³ en cursive, ŋ du wolof). Deux sous-ensembles sont donc
embarqués : Noto Sans (texte : latin-1 et latin étendu A, exposants, grec,
phonétique, flèches) et Noto Sans Math (ℝ, opérateurs), en regular seulement,
153 Ko au total. Fabriqués par `tool/polices/sous_ensembles.py`.

### D16. Hors connexion : tout le contenu publié gardé sur l'appareil
*Bocar, 13/11/2026.*
Le programme et les leçons publiées (moins de 100 Ko au total) sont gardés
sur l'appareil avec `shared_preferences`, sans nouvelle dépendance. L'écran
s'affiche tout de suite avec la copie locale, puis se met à jour en arrière-
plan quand le réseau répond. Un texte signale quand on lit une copie hors
connexion. Rien n'est envoyé : c'est une copie en lecture du contenu public.

### D15. Schémas des leçons : stockage Supabase public
*Bocar, 13/11/2026.*
Images dans un espace de stockage public `schemas`, insérées dans le Markdown
(`![description](url)`). Description obligatoire (lecteurs d'écran), images
de moins de 150 Ko (3G). Bocar dépose les images par le tableau de bord. La
création de l'espace et de sa règle de lecture est une migration à lui
soumettre avant de l'appliquer.

### D14. Libellés des catégories : champ `donnees.categories`
*Bocar, 13/11/2026.*
Champ facultatif `donnees.categories` des tableaux de classement :
`{"homogene": "Homogène", "heterogene": "Hétérogène"}`. Ses clés sont celles
de `reponse`. Sans ce champ, l'application garde le libellé tiré de la clé
(« Homogene »). Bocar complète les tableaux en base.
Correction du 13/11/2026 (proposition technique) : l'ordre des clés ne peut
pas servir d'ordre d'affichage, car PostgreSQL range les clés d'un objet
`jsonb` par longueur puis par ordre alphabétique. Les puces sont donc triées
par ordre alphabétique de leur libellé (prévisible, ne trahit pas la réponse).
Si un ordre choisi devient nécessaire, ajouter un format en liste.

### D13. Exercices : un exercice par écran, toutes ses questions ensemble
*Proposition technique, 13/11/2026.*
La maquette montrait une affirmation de vrai ou faux par écran. Ce format ne
convient pas aux exercices « relier », tableau ou calcul. Un écran par exercice,
correction de toutes ses questions d'un coup, retour par question.
À revoir si : les tests avec les enfants montrent que c'est trop long sur petit écran.

### D12. Brouillons libres non envoyés
*Proposition technique, 13/11/2026.*
Les réponses libres (questions de cours, rédactions) restent sur l'appareil ;
l'élève compare avec le corrigé et s'auto-évalue. Évite de stocker des textes
d'enfants. L'interface le dit à l'élève : la phase 3 doit respecter cette promesse.

### D11. Correction dans l'application
*Proposition technique, 12/11/2026.*
Les réponses attendues sont lues par l'application et la correction se fait
sur le téléphone : rapide, possible hors connexion. Contrepartie : un élève
curieux peut lire les réponses dans les échanges réseau.
À revoir si : les exercices servent un jour à une évaluation notée (correction
côté serveur par une fonction).

### D10. Polices embarquées, en instances statiques
*Proposition technique, 13/11/2026.*
Atkinson Hyperlegible Next (400/600/700) et Playwrite FR Moderne (400)
embarquées plutôt que téléchargées : l'application doit marcher avec une
connexion faible. Instances statiques pour un rendu fiable des graisses.

### D9. Pas de gestionnaire d'état, `InheritedWidget` + `FutureBuilder`
*Proposition technique, 13/11/2026, dans l'esprit de Bocar : ne pas complexifier trop tôt.*
Trois écrans de lecture n'en ont pas besoin. À revoir à la phase 2 (session
connectée) : d'abord un `ChangeNotifier` dans `AppScope`, une bibliothèque
seulement si nécessaire et après discussion.

### D8. go_router et adresses lisibles
*Proposition technique, 13/11/2026.*
L'application vise aussi le web : chaque écran a une adresse partageable
(`/lecon/12`) et sait recharger ses données sans état préalable.

### D7. Clé publishable passée au lancement
*Proposition technique, 12/11/2026.*
`--dart-define-from-file=config/supabase.json`, rien d'écrit dans le code.
`supabase_flutter` ^2.17.1 avec le paramètre `publishableKey`, qui facilitera
le passage à la v3 (encore en préversion `3.0.0-dev` au 13/11/2026).

### D6. Textes des leçons en Markdown, maths en Unicode
*Proposition technique, appliquée à toutes les leçons en base, 12/11/2026.*
Corps, introduction, énoncés et corrigés en Markdown. Exposants Unicode
(10⁻³), fractions en ligne (7/3), pas de LaTeX.

### D5. Formats JSON des exercices
*Proposition technique, 12/11/2026.* Voir `EXERCICES.md`.

### D4. Leçons visibles seulement une fois publiées
*Bocar, 12/11/2026.*
Une leçon reste `a_verifier` tant que ses points à vérifier ne sont pas levés
avec les cahiers. Les RLS l'imposent. Bocar seul publie.

### D3. Le cahier fait foi
*Bocar.*
Les leçons suivent les cahiers des élèves : plan conservé, compléments signalés,
rien d'inventé. Les erreurs de fond de l'élève sont corrigées et listées.
Complété par D45 (07/12/2026) : sans cahier, une leçon peut être rédigée à
partir des sources, toujours vérifiée avant publication.

### D2. Base Supabase dédiée
*Bocar.*
Projet `samaclasse` séparé de celui d'At-Tijaniya.

### D1. Commencer par la 4ème et la Seconde L
*Bocar.*
Les classes de ses enfants, dont les cahiers alimentent les leçons. Le schéma
prévoit tout le cursus (primaire, collège, lycée).
