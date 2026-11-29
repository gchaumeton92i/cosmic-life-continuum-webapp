# CLC Webapp — procédure de livraison

## Accès au site

URL publique : https://gchaumeton92i.github.io/cosmic-life-continuum-webapp/

## 1. Périmètre et architecture

Ce dépôt public contient la présentation du projet CLC et les seules données explicitement approuvées pour publication.

| Espace | Visibilité | Rôle présenté au public |
|---|---|---|
| Memory | Privé | Conserver les mémoires, sources, documents et référentiels |
| Builder | Privé | Préparer et vérifier les livrables |
| Artifacts | Privé | Conserver les livrables produits |
| Webapp | Public | Expliquer le projet, ses valeurs, ses possibilités et son avancement |

Aucun corpus, document personnel, ticket interne, secret ou fichier de travail privé ne doit être copié dans ce dépôt public.

## 2. Pages et illustrations publiées

- `index.html` : accueil et avancement du projet.
- `vision.html` : vision, continuité et perspectives.
- `memoire.html` : principes de mémoire fidèle et documentée.
- `parcours.html` : scénario utilisateur, livrable, agent, Artifacts, exploration et forks.
- `fonctionnement.html` : rôles des espaces du projet.
- `ethique.html` : principes éthiques et rencontre éventuelle avec une autre forme de vie.
- `assets/site.css` : identité visuelle et responsive.
- `assets/hero-cosmos.svg`, `assets/workflow.svg`, `assets/branching.svg`, `assets/encounter.svg` : illustrations vectorielles locales.
- `progress.json` : métadonnées publiques minimales du suivi.

## 3. Outils et livraison

Git et GitHub assurent le versionnement. GitHub Actions valide les pages et ressources, puis publie le site statique avec GitHub Pages. Le site n'a pas besoin de serveur applicatif, de base de données ni de ressources distantes.

Workflow : `.github/workflows/pages.yml`.

Déclencheurs : push sur `main` et lancement manuel depuis Actions. Configuration initiale : Settings → Pages → Build and deployment → GitHub Actions.

Après chaque livraison, vérifier le workflow Deploy CLC website et parcourir le site sur ordinateur et mobile.

## 4. Synchronisation de l'avancement

Workflows concernés :
- Memory et Builder : `.github/workflows/notify-public-progress.yml` ;
- Webapp : `.github/workflows/sync-progress.yml`.

La synchronisation publie uniquement des métadonnées de progression approuvées. Le site distingue le score technique du socle Memory / Builder et l'avancement global CLC. Ce dernier reste non calculé tant que ses axes, pondérations et critères n'ont pas été validés. « Non calculé » ne signifie pas 0 %.

## 5. Secret GitHub requis

Le secret `CLC_SYNC_TOKEN` est configuré dans Memory, Builder et Webapp. Ne jamais publier ni transmettre sa valeur. Pour la synchronisation publique, le jeton doit lire Memory et Builder ; pour la publication de livrables, le même jeton utilisé par le workflow Builder doit aussi disposer d'un accès au dépôt privé `cosmic-life-continuum-artifacts` avec `Contents: Read and write`. La première tentative de publication Artifacts a échoué en HTTP 404 : le périmètre du PAT doit être complété avant une nouvelle validation. Si le PAT est régénéré, mettre à jour le secret dans les trois dépôts.

## 6. Contrôles et retour arrière

- Le workflow exécute `scripts/validate_site.py` : pages, langue, titre, repères de navigation, liens locaux, images avec textes alternatifs et syntaxe XML des SVG.
- Vérifier les liens de navigation et les liens internes.
- Vérifier les images SVG locales et l'affichage mobile.
- Vérifier les deux indicateurs publics et le contenu de `progress.json`.
- Vérifier les exécutions Actions.
- En cas de régression, créer un commit de revert ou un correctif sur `main`, puis attendre un nouveau déploiement réussi.

Le contrôle automatique vérifie les fichiers requis et la présence de documents HTML. Il ne remplace pas un audit complet d'accessibilité ni une revue visuelle humaine.


## Progress sync and Pages deployment
The private-repository synchronization workflow only calculates and commits the sanitized `progress.json` aggregate. The Pages workflow deploys on every push to `main`, including the `progress.json` commit. The sync workflow ignores `progress.json` pushes, preventing a feedback loop. This separation ensures a single Pages deployment path and avoids duplicate `github-pages` artifacts from two workflows.
