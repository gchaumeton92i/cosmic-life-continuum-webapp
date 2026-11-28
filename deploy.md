# CLC Webapp — procédure de livraison

## Accès au site

**URL publique du site :** https://gchaumeton92i.github.io/cosmic-life-continuum-webapp/

Conserver cette adresse comme point d'accès direct au site CLC. Si le site ne répond pas encore, vérifier l'activation de GitHub Pages et le dernier déploiement dans **Actions** (voir section 4).

## 1. Objet et périmètre

Ce dépôt contient uniquement la version publique du site de présentation de **Cosmic Life Continuum (CLC)**.

- Dépôt de publication : `gchaumeton92i/cosmic-life-continuum-webapp` (public).
- Dépôt de travail et de référence : `gchaumeton92i/cosmic-life-continuum-memory` (privé).
- Page publiée : `index.html`.
- Hébergement cible : GitHub Pages.
- URL publique : https://gchaumeton92i.github.io/cosmic-life-continuum-webapp/.

Le dépôt privé reste la source de référence. Ne jamais copier dans ce dépôt public des notes internes, données personnelles, secrets, tickets privés ou documents de travail non destinés à la publication.

## 2. Outils et technologies utilisés

| Outil | Rôle |
|---|---|
| Git / GitHub | Versionnement, historique et livraison des fichiers |
| GitHub Actions | Exécution automatisée du pipeline à chaque push sur `main` |
| GitHub Pages | Hébergement statique du site |
| GitHub-hosted runner `ubuntu-latest` | Environnement d'exécution du pipeline |
| `actions/checkout@v4` | Récupération du dépôt |
| `actions/upload-pages-artifact@v3` | Préparation de l'artefact du site |
| `actions/deploy-pages@v4` | Publication sur GitHub Pages |

Aucun framework, compilation applicative, serveur, base de données ou secret applicatif n'est requis actuellement. La page est livrée comme site statique ; les médias déjà intégrés dans le HTML restent embarqués dans le fichier.

## 3. Pipeline de livraison

Le workflow est défini dans :

`.github/workflows/pages.yml`

Il est déclenché :
- automatiquement après chaque `push` sur la branche `main` ;
- manuellement depuis l'onglet **Actions** avec **Run workflow** (`workflow_dispatch`).

Le pipeline comporte deux jobs :

1. **build**
   - récupère le dépôt ;
   - vérifie que `index.html` existe et n'est pas vide ;
   - vérifie la présence d'une balise HTML ;
   - téléverse le contenu du dépôt comme artefact GitHub Pages.
2. **deploy**
   - attend la réussite du job `build` ;
   - publie l'artefact sur GitHub Pages.

Les permissions du workflow sont limitées à `contents: read`, `pages: write` et `id-token: write`. La concurrence est gérée dans le groupe `github-pages` afin d'éviter plusieurs déploiements simultanés.

## 4. Configuration initiale GitHub Pages

À vérifier dans les paramètres du dépôt :

1. Ouvrir **Settings → Pages**.
2. Dans **Build and deployment**, sélectionner **GitHub Actions** comme source. Cette configuration a été confirmée par le propriétaire le 28 novembre 2026.
3. Vérifier que les GitHub Actions sont autorisées pour le dépôt.
4. Attendre la réussite du workflow puis ouvrir l'URL publique : https://gchaumeton92i.github.io/cosmic-life-continuum-webapp/.

Si GitHub Pages n'est pas encore activé ou si le premier déploiement échoue pour une raison de configuration, corriger ce paramètre puis relancer le workflow depuis **Actions**.

## 5. Procédure de livraison d'une mise à jour

### A. Préparer le contenu

1. Modifier et valider le contenu dans le dépôt privé CLC.
2. Identifier explicitement les fichiers destinés à la communication publique.
3. Vérifier qu'aucune donnée interne, personnelle ou confidentielle n'est incluse.
4. Reporter les changements approuvés dans `index.html` de ce dépôt public.

**Important :** la synchronisation entre le dépôt privé et ce dépôt public est actuellement une étape manuelle. Le workflow automatise la publication après le push dans ce dépôt, mais ne copie pas automatiquement les changements depuis le dépôt privé.

### B. Contrôler et publier

1. Vérifier le rendu de `index.html` localement ou dans un aperçu.
2. Vérifier les liens, images, textes et l'affichage mobile.
3. Commiter les modifications sur `main` avec un message explicite.
4. Pousser le commit sur GitHub.
5. Ouvrir **Actions → Deploy CLC website**.
6. Attendre la réussite des jobs `build` et `deploy`.
7. Contrôler le site publié à l'URL officielle, idéalement sur ordinateur et mobile.

Ne considérer une livraison comme terminée qu'après vérification du déploiement et du rendu public.

## 6. Retour arrière (rollback)

En cas de régression :

1. Identifier le commit qui a introduit le problème dans l'historique GitHub.
2. Utiliser **Revert** sur ce commit, ou créer un commit correctif restaurant la version précédente de `index.html`.
3. Pousser le commit de retour arrière sur `main`.
4. Vérifier la réussite du nouveau workflow et contrôler le site en ligne.

Le retour arrière doit être réalisé par un nouveau commit ; ne pas réécrire l'historique partagé sans nécessité.

## 7. Contrôles et limites actuels

- Le contrôle automatique est volontairement minimal : présence et non-vacuité de `index.html), puis détection d'une balise HTML.
- Il ne remplace pas une validation complète HTML, des tests de liens, des tests visuels ou un audit d'accessibilité.
- Le workflow publie le contenu du dépôt (`path: .`) : seuls des fichiers publics et nécessaires au site doivent donc être ajoutés à sa racine.
- Le déploiement est déclenché par un push sur `main` ; il n'existe pas encore d'environnement de préproduction.
- La synchronisation du contenu depuis le dépôt privé n'est pas automatisée.

## 8. Évolutions possibles

Aucun dépôt de configuration séparé n'est nécessaire à ce stade. Le workflow et cette procédure sont versionnés avec le site, ce qui garde la configuration proche de l'application.

À envisager uniquement si le besoin apparaît :
- automatiser une synchronisation contrôlée depuis le dépôt privé vers le dépôt public, avec validation explicite des contenus publiables ;
- ajouter un validateur HTML, des contrôles de liens et des tests d'accessibilité ;
- introduire un environnement de préproduction ;
- externaliser les paramètres communs si plusieurs applications CLC doivent partager la même configuration.

Toute automatisation entre dépôts devra préserver le principe de publication sélective : aucun contenu privé ne doit être publié automatiquement sans contrôle.


## Synchronisation automatique de l'avancement

- Le pourcentage public est calculé exclusivement depuis `cosmic-life-continuum-memory/10_BUILD/PROJECT_PROGRESS.md`.
- La formule officielle est la somme des points acquis par lot (poids × réalisation / 100). Le workflow vérifie les poids, les calculs par lot et refuse de publier un score incohérent.
- Le Builder est suivi séparément par sa branche principale, son dernier commit et sa date ; il ne contribue pas au pourcentage CLC.
- Les dépôts privés Memory et Builder notifient la webapp à chaque push. Le workflow public peut également être lancé manuellement depuis l'onglet Actions.
- Le workflow public ne publie que `progress.json` et les fichiers du site. Les copies temporaires des dépôts privés sont supprimées avant la création de l'artefact Pages.

### Secret requis

Créer un **fine-grained personal access token** GitHub nommé `CLC_SYNC_TOKEN`, limité aux trois dépôts suivants :
- `cosmic-life-continuum-memory` : Contents **Read-only** ;
- `cosmic-life-continuum-builder` : Contents **Read-only** ;
- `cosmic-life-continuum-webapp` : Contents **Read and write**.

Ajouter le secret `CLC_SYNC_TOKEN` dans **Settings → Secrets and variables → Actions** de chacun des trois dépôts (Memory, Builder et webapp). Le token n'est jamais stocké dans les fichiers du dépôt.

Sans ce secret, les workflows privés ne peuvent pas notifier la webapp et le workflow public ne peut pas lire les dépôts privés. La synchronisation automatique ne sera pleinement active qu'après cette configuration.
