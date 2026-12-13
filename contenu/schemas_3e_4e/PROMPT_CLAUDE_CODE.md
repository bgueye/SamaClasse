# Ajouter 41 schémas aux leçons de 3ème et 4ème (SamaClasse)

Tâche pour Claude Code, dans le dépôt SamaClasse.

## Contexte

Les leçons 45 à 175 (3ème, et 4ème pour les maths) ont été rédigées le 7/12/2026 à partir des sources (D45). Elles sont publiées. Leur corps contient 41 repères en italique, comme `*[Schéma : …]*` ou `*[Graphique : …]*`, à la place des figures.

Les 41 figures ont été dessinées le 9/12/2026. Ce sont des PNG de 1110 px de large, de 4 à 22 Ko. Elles sont dans le dossier `contenu/schemas_3e_4e/`, avec le fichier `manifeste_schemas.json`. Chaque entrée du manifeste donne :

- `lecon_id` : l'identifiant de la leçon ;
- `fichier` : le nom du PNG ;
- `repere` : le texte exact du repère dans `lecons.corps` (vérifié en base le 9/12, à l'identique) ;
- `description` : le texte alternatif, sans crochets.

## À lire d'abord

- `CLAUDE.md`
- `docs/CONTENU.md`, section « Insérer un schéma » (D15, D31)
- `docs/BASE_DE_DONNEES.md`, parties sur la table `schemas_lecons`, l'espace de stockage `schemas` et la RLS

## Ce qu'il faut faire, pour chaque entrée du manifeste

1. **Vérifier le repère.** Lire `lecons.corps` de la leçon et vérifier que `repere` y figure exactement une fois. Si ce n'est pas le cas, ne rien faire pour cette entrée et la signaler à la fin.
2. **Déposer l'image.** La mettre dans l'espace de stockage public `schemas`, au chemin `lecons/<lecon_id>/<uuid v4>.png`, en type `image/png`. C'est la même convention que l'application.
3. **Construire la ligne Markdown :**
   `![<description>](https://earcfeorkfeenqprsxpg.supabase.co/storage/v1/object/public/schemas/lecons/<lecon_id>/<uuid>.png)`
   Le motif lu par l'application est `^!\[([^\]]*)\]\([^)]*\)$`. La ligne doit donc rester seule sur sa ligne, dans un paragraphe à part.
4. **Remplacer le repère.** Dans `lecons.corps`, remplacer le repère par cette ligne, au même endroit. Ne rien changer d'autre dans le texte.
5. **Enregistrer le schéma** dans `schemas_lecons` :
   - `lecon_id` ;
   - `champ = 'corps'` ;
   - `chemin = 'lecons/<lecon_id>/<uuid>.png'` ;
   - `description` ;
   - `ligne` (la ligne Markdown) ;
   - `ajoute_par` vide ;
   - `correction_id` vide.

   C'est ce que fait l'application quand on ajoute un schéma directement sur une leçon publiée (exemples : lignes 6, 7 et 9 de la table).

## Contraintes

- **Clé d'accès.** Le dépôt dans l'espace de stockage demande un compte rédacteur ou la clé `service_role`. Bocar fournit cette clé dans une variable d'environnement, par exemple `SUPABASE_SERVICE_ROLE_KEY`. Ne jamais l'écrire dans un fichier du dépôt, ni l'afficher.
- **Script.** Écrire un script ponctuel, en Python ou en Dart. Il doit pouvoir être relancé sans risque : une entrée dont le repère a déjà disparu est ignorée. Il fait les uploads, puis les mises à jour SQL dans une transaction par leçon. Demander à Bocar avant de committer le script.
- **Ne pas toucher au reste.** Pas de changement de statut, ni de `script_audio`, ni d'aucune autre colonne.
- **Ne rien pousser** sur GitHub sans accord.

## Vérification à la fin

- 41 lignes ajoutées dans `schemas_lecons` pour les leçons 45 à 175.
- Plus aucun repère `*[Schéma :` ni `*[Graphique :` dans le corps de ces leçons.
- Les 41 URL répondent 200.
- Ouvrir 2 ou 3 leçons dans l'application (par exemple 45, 76 et 175) pour voir les images.
- Rendre compte : nombre de schémas ajoutés, et entrées ignorées s'il y en a.
