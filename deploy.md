# CLC Webapp — procédure de livraison

## Accès au site

URL publique : https://gchaumeton92i.github.io/cosmic-life-continuum-webapp/

## 1. Périmètre et architecture

Ce dépôt public contient le site statique multipage et les seules données explicitement approuvées pour publication.

| Dépôt | Visibilité | Responsabilité |
|---|---|---|
| cosmic-life-continuum-memory | Privé | Données, sources, documents de référence et suivi interne |
| cosmic-life-continuum-builder | Privé | Outils techniques, validation et construction |
| cosmic-life-continuum-webapp | Public | Présentation CLC et indicateur public d'avancement |

Aucun corpus, document personnel, ticket interne, secret ou fichier de travail privé ne doit être copié dans ce dépôt public.

## 2. Pages et ressources publiées

- index.html : accueil et tableau de bord d'avancement.
- vision.html : vision du projet et limites scientifiques.
- memoire.html : principes de mémoire documentée.
- fonctionnement.html : architecture Memory / Builder / Webapp.
- ethique.html : principes éthiques.
- assets/site.css et assets/vision.jpg : ressources visuelles publiques.
- progress.json : métadonnées publiques minimales du suivi.

Les liens internes sont relatifs pour fonctionner sous le chemin GitHub Pages du projet.

## 3. Outils utilisés

| Outil | Rôle |
|---|---|
| Git / GitHub | Versionnement et historique |
| GitHub Actions | Validation, synchronisation et livraison |
| GitHub Pages | Hébergement statique |
| actions/checkout@v4 | Récupération du dépôt |
| actions/upload-pages-artifact@v3 | Préparation de l'artefact Pages |
| actions/deploy-pages@v4 | Publication |
| GitHub REST API | Notification inter-dépôts et récupération contrôlée des métadonnées |

Aucun framework, serveur applicatif, base de données ou ressource tierce n'est nécessaire au site.

## 4. Déploiement du site

Workflow : .github/workflows/pages.yml.

Déclencheurs : push sur main et lancement manuel depuis Actions (workflow_dispatch).

Le job de build vérifie la présence de toutes les pages et ressources obligatoires, puis téléverse le dépôt comme artefact Pages. Le job deploy publie cet artefact sur GitHub Pages. Les commits qui ne modifient que `progress.json` sont volontairement exclus du déclencheur `pages.yml` : leur publication est assurée directement par le workflow `sync-progress.yml`, qui recalcule les métadonnées privées puis déploie le site.

Configuration initiale : Settings → Pages → Build and deployment → GitHub Actions.

Après chaque push, vérifier la réussite du workflow Deploy CLC website et ouvrir le site public, notamment sur mobile.

## 5. Synchronisation de l'avancement

Workflows concernés :
- Memory et Builder : .github/workflows/notify-public-progress.yml ;
- Webapp : .github/workflows/sync-progress.yml.

À chaque push sur Memory ou Builder, le dépôt privé envoie un événement repository_dispatch (clc_progress_sync) à Webapp. Le workflow public :

1. récupère les dépôts privés avec le token configuré ;
2. lit la feuille de route 10_BUILD/PROJECT_PROGRESS.md dans Memory ;
3. vérifie les neuf lots, la somme des poids et le calcul des points ;
4. lit l'état de la feuille de route globale CLC ;
5. génère un progress.json avec deux indicateurs distincts : score du socle Memory / Builder, et statut global CLC (actuellement non calculé), ainsi que les seules références de commit et dates nécessaires ;
6. supprime les copies temporaires des dépôts privés ;
7. publie la mise à jour sur GitHub Pages.

Le score du socle Memory / Builder provient de la feuille de route technique de Memory. Le Builder est également référencé par son dernier commit. L'avancement global CLC est un indicateur séparé, actuellement non calculé tant que ses axes, pondérations et critères n'ont pas été validés. Le statut « non calculé » ne signifie pas 0 %.

Le workflow de synchronisation peut aussi être lancé manuellement depuis l'onglet Actions du dépôt Webapp.

## 6. Secret GitHub requis

Le secret CLC_SYNC_TOKEN doit être présent dans les paramètres Actions des trois dépôts.

Le Fine-grained Personal Access Token est limité aux trois dépôts :
- cosmic-life-continuum-memory ;
- cosmic-life-continuum-builder ;
- cosmic-life-continuum-webapp.

Permission requise : Repository permissions → Contents → Read and write.

Note de portée : avec un seul Fine-grained PAT, GitHub applique le niveau de permission Contents choisi à tous les dépôts sélectionnés. Les workflows n'utilisent le token que pour lire les deux dépôts privés et mettre à jour/notifier le dépôt public, mais le jeton dispose techniquement de la permission Read and write sur les trois dépôts. Ne jamais publier ni transmettre la valeur du token.

Chemin pour ajouter le secret dans chaque dépôt : Settings → Secrets and variables → Actions → New repository secret.
- Name : CLC_SYNC_TOKEN
- Secret : valeur du PAT

## 7. Contrôles et retour arrière

- Vérifier les pages, les liens relatifs, l'illustration et l'affichage mobile.
- Vérifier les exécutions Actions après chaque livraison.
- Vérifier que progress.json ne contient que des métadonnées publiques autorisées.
- En cas de régression, créer un commit de revert ou un correctif sur main, puis attendre un nouveau déploiement réussi.

Le contrôle automatique vérifie les fichiers requis et la structure HTML de base ; il ne remplace pas un audit complet d'accessibilité ni une revue visuelle.
