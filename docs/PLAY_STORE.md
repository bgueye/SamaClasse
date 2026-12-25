# Fiche Google Play (phase 5)

Textes et réponses à recopier dans la Play Console pour `sn.samaclasse.app`.
Préparé le 21/11/2026, **mis à jour le 25/12/2026** d'après le code et la base
(version `0.2.0+2`), avec les décisions de Bocar (D46). Les longueurs
indiquées sont vérifiées (limites de Google entre parenthèses).

## Décisions prises (Bocar, 25/12/2026, D46)

1. **Tranches d'âge : 9-12, 13-15, 16-17 et 18 ans et plus.** La 6ème et la
   5ème sont en ligne et leurs élèves ont souvent 11 ou 12 ans : le public
   déclaré doit être exact. L'application entre dans le **programme Familles**
   (exigences et état : « Public cible et contenu »).
2. **Accès pour l'examen de Google : une boîte réservée**,
   `examen@samaclasse.app`, dont l'identifiant et le mot de passe sont donnés
   dans la Play Console. Google doit obtenir le code de connexion **sans nous
   contacter**. Pas de rôle de rédacteur pour ce compte : il permet de publier.
3. **Empreinte d'adresse IP des signalements : déclarée**, car elle est
   enregistrée dans la base (D38). Elle est effacée automatiquement en une
   heure au plus depuis le 25/12/2026 (migration
   `effacement_empreintes_signalements`).
4. **Nom d'éditeur : « SamaClasse »**. Il se règle dans le compte développeur
   et peut différer du nom légal. Le nom légal et le pays peuvent quand même
   être affichés : regarder l'aperçu dans la Play Console.

## À faire avant l'envoi

- [x] Effacement automatique des empreintes des signalements (migration
      appliquée le 25/12/2026).
- [ ] Bocar : créer une boîte Proton Mail réservée à l'examen, sans double
      authentification, et y rediriger `examen@samaclasse.app` par le routage
      des e-mails de Cloudflare (comme `contact@`, D30). Se connecter ensuite
      une fois dans l'application avec `examen@samaclasse.app` et créer un
      enfant fictif. L'adresse Proton et son mot de passe vont dans la Play
      Console seulement, **jamais dans le dépôt, qui est public**.
- [ ] Avant chaque envoi à Google : ouvrir la boîte Proton et vérifier qu'un
      code y arrive (un compte gratuit inactif peut être supprimé).
- [ ] Bocar : vérifier le type et la date du compte développeur. Un compte
      **personnel** créé après le 13/11/2023 doit faire un test fermé avec au
      moins 12 testeurs inscrits 14 jours de suite avant la production.
- [ ] Bocar : régler le nom d'éditeur sur « SamaClasse ».
- [x] Captures refaites le 25/12/2026 avec le nouvel accueil (D47). Pour les
  refaire : d'abord `python tool/captures/relever_donnees.py` (nombres de
  leçons à jour), puis la commande plus bas.
- [ ] Augmenter le numéro de version si un `.aab` numéro 2 a déjà été envoyé.

## Fiche principale

### Nom de l'application (30 caractères au plus)

`SamaClasse` (10)

Variante si Bocar veut expliquer dans le titre :
`SamaClasse – Leçons, exercices` (30)

### Description courte (80 caractères au plus)

`Le programme scolaire du Sénégal : leçons et exercices corrigés, même hors ligne` (80)

### Description complète (4 000 caractères au plus)

```text
SamaClasse, c'est le programme scolaire du Sénégal dans ta poche : pour chaque classe et chaque matière, les chapitres du programme, les leçons et leurs exercices corrigés.

POUR LES ÉLÈVES
• Des leçons claires, présentées comme une page de cahier, avec l'essentiel « À retenir ».
• Des exercices corrigés tout de suite : QCM, vrai ou faux, relier, tableaux, calculs et questions de cours.
• Un indice quand tu bloques, avant de voir le corrigé.
• « Interroge-moi » : des cartes de révision pour vérifier ce que tu as retenu.
• « Écouter la leçon » : une partie des leçons se lit à voix haute, avec la voix du téléphone.
• Hors connexion : une fois ta classe téléchargée, ses leçons et ses exercices se lisent sans internet.
• Aucun compte nécessaire pour lire et s'exercer.

POUR LES PARENTS
• Un espace parents facultatif : connexion par un code reçu par e-mail, sans mot de passe.
• Un profil pour chaque enfant, avec son prénom et sa classe seulement. Son téléphone se lie à son profil avec un code.
• Le suivi de la semaine : leçons lues, exercices réussis, jours travaillés, et « Que lui demander ce soir ? ».
• L'emploi du temps de chaque enfant, saisi une fois par le parent : l'enfant voit sur son téléphone ses cours du jour et le prochain cours.
• Jamais ce que l'enfant écrit dans les exercices : seulement le résultat.

POUR LES ENSEIGNANTS
• Une fiche à imprimer pour chaque leçon : résumé, exercices, et corrigé sur une page à part.
• Le mode projection, pour montrer la leçon en classe sur grand écran.
• « Envoyer cette leçon » par WhatsApp, SMS ou toute autre application.

DES LEÇONS VÉRIFIÉES
Chaque leçon suit le programme sénégalais et est relue avant d'être publiée. Une erreur ? Le bouton « Signaler une erreur » prévient l'équipe, qui corrige la leçon pour tout le monde.

CLASSES ET MATIÈRES
Disponibles : 6ème, 5ème, 4ème, 3ème et Seconde (L et S, et leurs séries franco-arabes). D'autres classes arrivent.
Matières, selon la classe : français, anglais, espagnol, mathématiques, sciences physiques, SVT, histoire, géographie, éducation civique et économie.

Sans publicité. Données hébergées dans l'Union européenne.
Politique de confidentialité : https://samaclasse.app/confidentialite/
Contact : contact@samaclasse.app
```

(2 247 caractères.)

Points vérifiés dans la base le 25/12/2026 : 559 leçons publiées, toutes avec
des exercices ; 2 814 exercices sur 2 872 ont un indice. « Écouter la leçon »
existe pour 216 leçons (toutes celles de 4ème et de Seconde L, une partie de la
Seconde S), « Écouter l'essentiel » pour 24 seulement : il n'est donc plus
annoncé. Aucun script en 6ème, 5ème et 3ème. Le hors connexion se télécharge
classe par classe (D41). Les Secondes STEG et STIDD n'ont que l'anglais et le
français : elles ne sont pas annoncées. « Suit le cahier des élèves » a été
retiré : beaucoup de leçons viennent des sources (D45).

### Catégorie et coordonnées

- Type : application ; catégorie : **Enseignement**.
- Tags proposés : Éducation, Révisions scolaires, Devoirs.
- E-mail : `contact@samaclasse.app` ; site : `https://samaclasse.app`.
- Téléphone : facultatif (laisser vide).

### Éléments graphiques

| Élément | Format exigé | État |
| --- | --- | --- |
| Icône | PNG 512 × 512, 32 bits | **prête** : `build/play/icone_512.png` (dessin D19, carré plein) |
| Image de présentation | PNG ou JPEG 1024 × 500 | **prête** : `build/play/presentation_1024x500.png` |
| Captures téléphone | 2 à 8, rapport 9:16 ou 16:9, côté long ≤ 2 × côté court | **prêtes** : 8 en 1080 × 1920 |

L'icône et l'image de présentation se fabriquent avec
`flutter test tool/play/play_store_test.dart` (formats vérifiés par le test).
L'image de présentation reprend le protège-cahier de l'icône (bleu encre,
lignes Seyès, marge rouge) : à gauche « SamaClasse » en écriture de cahier,
« Leçons et exercices corrigés du programme sénégalais », puis « Indices,
révisions, suivi des parents / Même sans internet » ; à droite, une page de
cahier « À retenir » inclinée (texte réel de la leçon 1). Le texte reste
dans la moitié gauche, loin des bords que Google peut recadrer.

Les 8 captures se fabriquent avec
`flutter test tool/captures/captures_test.dart --plain-name play_store` et
arrivent dans `build/captures/play/` (le test vérifie le format 1080 × 1920) :

1. `1_accueil` : les matières de 4ème et leurs leçons prêtes ;
2. `2_matiere` : sciences physiques, chapitres et leçons prêtes ;
3. `3_lecon` : la leçon sur sa page de cahier ;
4. `4_a_retenir` : « À retenir » et la barre « Écouter l'essentiel » ;
5. `5_exercice_indice` : un exercice avec l'indice ouvert ;
6. `6_exercice_corrige` : le corrigé et « Avais-tu juste ? » ;
7. `7_interroge_moi` : une carte de révision ;
8. `8_suivi` : « Suivi de mes enfants » (profils fictifs Awa et Moussa).

Données : le jeu enregistré des tests, complété avec l'état réel de la base au
21/11/2026 (nombre de leçons par matière, leçon 29, script « À retenir » et
indices de la leçon 1). Limite connue : l'anglais de 4ème, ajouté après le
relevé, manque à la liste de l'accueil (hors de l'écran capturé).
**À refaire avant l'envoi** : le nombre de leçons et de classes a beaucoup
augmenté depuis.

La fiche à imprimer (PDF) n'est pas un écran : elle peut être montrée dans
l'image de présentation plutôt qu'en capture.

## Contenu de l'application (Play Console › Règles › Contenu)

### Règles de confidentialité

`https://samaclasse.app/confidentialite/`

### Publicités

**Non**, l'application ne contient pas de publicité.

### Accès à l'application

Cocher « Tout ou partie des fonctionnalités sont soumises à des restrictions »,
puis donner l'adresse Proton et le mot de passe de la boîte d'examen. Il y a
**deux adresses** : `examen@samaclasse.app` se saisit dans l'application,
l'adresse Proton sert à ouvrir la boîte qui reçoit le code. Remplacer
`[Proton address]` dans la Play Console, pas ici. Google demande des
instructions **en anglais** :

```text
Reading lessons and doing exercises requires no account.
The optional parent area signs in with a one-time code sent by email (there is no app password).
1. In the app, open "Espace parents" and enter: examen@samaclasse.app
2. The code is forwarded to our review mailbox. Open https://mail.proton.me and sign in with [Proton address] and the password given here. If needed, check the Spam folder.
3. Type the code received in the app. You do not need to contact us.
This account contains a fictitious child profile.
A third area, "Leçons à vérifier", is an internal tool for our own editors. It is only visible to accounts we assign by hand and is not available to the public.
```

Risque connu : Google peut demander un accès pour chaque rôle, donc aussi pour
les rédacteurs. Ne pas donner ce rôle à la boîte d'examen sans en reparler.

### Classification du contenu (questionnaire IARC)

- Catégorie : **Référence, actualités ou éducation**.
- Violence, peur, sexualité, langage grossier, drogues, jeux d'argent :
  **non** partout. Les leçons d'histoire évoquent la traite négrière et la
  colonisation, et d'autres des guerres, de façon éducative, sans images
  violentes.
- Les utilisateurs peuvent-ils interagir ou échanger des contenus ? **Non** :
  aucun échange entre utilisateurs. Le texte d'un signalement n'est lu que
  par les rédacteurs ; rien n'est publié.
- Partage de la position : **non**. Achats numériques : **non**.
- Résultat attendu : PEGI 3 / Tout public.

### Public cible et contenu

Cocher **9-12, 13-15, 16-17 et 18 ans et plus** (décision 1). Avec une tranche
de moins de 13 ans, le règlement Familles de Google s'applique :

| Exigence | État dans SamaClasse |
| --- | --- |
| Contenu adapté aux enfants | Leçons du programme, relues avant publication |
| Publicité | Aucune ; l'écran de vérification d'âge lié aux publicités n'est donc pas demandé |
| Identifiants interdits (identifiant publicitaire, IMEI, IMSI, adresse MAC, SSID, BSSID, numéros de série) | Aucun demandé par le code ; seule la permission Internet figure dans le manifeste du dépôt. **À contrôler dans le manifeste final du `.aab`** (pas de `AD_ID`) |
| Téléphone d'enfant lié | Identifiant anonyme créé par notre serveur, posé avec un code du parent ; ce n'est pas un identifiant du téléphone |
| Informations personnelles d'un enfant | Prénom et classe, saisis par le parent dans son compte |
| Texte libre | Précision d'un signalement, avec l'avertissement « N'écris pas ton nom ni ton numéro » ; lue par les rédacteurs seulement |
| Échanges entre utilisateurs | Aucun |
| Lois sur les données des enfants (COPPA, RGPD, loi sénégalaise) | **À vérifier par Bocar**, responsable des données |

### Application d'actualités, application gouvernementale, santé, finances

**Non** pour chacune.

### Suppression des données

- URL de demande de suppression : `https://samaclasse.app/suppression-compte/`
- Dans l'application : « Espace parents » › « Supprimer mon compte ».
- Le compte, les profils des enfants, les leçons lues et les résultats sont
  supprimés ; les téléphones liés sont déliés.

## Sécurité des données

### Vue d'ensemble

| Question | Réponse |
| --- | --- |
| L'application collecte-t-elle ou partage-t-elle des données ? | **Oui** (collecte) |
| Les données sont-elles chiffrées en transit ? | **Oui** (HTTPS) |
| Les utilisateurs peuvent-ils demander la suppression ? | **Oui** (dans l'application et par l'URL ci-dessus) |
| Données partagées avec des tiers ? | **Non**. Supabase (hébergement, Paris) et Resend (envoi des codes par e-mail) agissent pour notre compte : ce ne sont pas des partages au sens de Google. |

### Données collectées

Toutes sont **facultatives** : l'application se lit et s'utilise sans compte.
Aucune n'est vendue ni utilisée pour de la publicité.

| Catégorie Google | Donnée réelle | Finalités | Facultatif |
| --- | --- | --- | --- |
| Infos personnelles › Adresse e-mail | e-mail du parent (connexion par code) | Fonctionnalités de l'appli ; Gestion du compte | Oui |
| Infos personnelles › Nom | prénom de chaque enfant | Fonctionnalités de l'appli | Oui |
| Activité dans l'appli › Interactions avec l'appli | leçons lues (date) ; résultats aux exercices (réussi ou non, score, date) ; jamais le texte saisi | Fonctionnalités de l'appli (suivi du parent) | Oui |
| Activité dans l'appli › Autre contenu généré par l'utilisateur | précision facultative d'un signalement d'erreur (500 caractères au plus) | Fonctionnalités de l'appli (correction des leçons) | Oui |
| Activité dans l'appli › Autre contenu généré par l'utilisateur | emploi du temps d'un enfant saisi par le parent : jour, heures, matière, note courte (D44) ; ni photo, ni école, ni professeur | Fonctionnalités de l'appli | Oui |
| Photos et vidéos › Photos | schémas photographiés par les rédacteurs (comptes attribués à la main) | Fonctionnalités de l'appli | Oui |
| Identifiants de l'appareil ou autres › Autres ID | identifiant technique anonyme d'un téléphone d'enfant lié ; type d'appareil (« Android ») | Fonctionnalités de l'appli | Oui |
| Identifiants de l'appareil ou autres › Autres ID | empreinte de l'adresse IP d'un signalement, effacée après une heure (décision 3) | Prévention de la fraude, sécurité et conformité | Oui |

**Non collectées** : position, contacts, messages, agenda, fichiers,
audio (la lecture vocale se fait sur le téléphone), santé, finances,
historique de navigation, identifiant publicitaire.

## Version et notes de version

- Version envoyée : nom `0.2.0`, numéro `2` (`pubspec.yaml`). Le numéro doit
  augmenter à chaque envoi ; passer à `0.2.0+3` si un `.aab` numéro 2 a
  déjà été envoyé.
- Paquet : `build/app/outputs/bundle/release/app-release.aab`, signé avec la
  clé d'envoi (voir `ARCHITECTURE.md`, « Signature Android »).
- Notes de version (500 caractères au plus) :

```text
Première version de SamaClasse : leçons et exercices corrigés de la 6ème à la Seconde, un indice avant le corrigé, les cartes « Interroge-moi », la fiche à imprimer, l'espace parents avec le suivi de la semaine et l'emploi du temps, et « Signaler une erreur ».
```

## Après l'envoi

- Signature : activer la signature d'application par Google Play (proposée
  au premier envoi), puis relever l'empreinte SHA-256 de la clé de Google
  (« Intégrité de l'application ») pour les App Links (`assetlinks.json`).
- Test fermé : liste de testeurs par e-mail (12 au moins si exigé), lien
  d'adhésion à leur envoyer ; 14 jours sans interruption. Prévoir quelques
  testeurs de plus : le nombre ne doit pas descendre sous 12.
