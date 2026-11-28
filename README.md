# Cosmic Life Continuum — Webapp publique

Site statique multipage de présentation du projet CLC, publié avec GitHub Pages.

## Pages

- index.html — accueil et tableau de bord d'avancement.
- vision.html — vision et questions de continuité.
- memoire.html — principes de mémoire documentée.
- fonctionnement.html — séparation Memory / Builder / Webapp.
- ethique.html — principes éthiques.
- assets/ — feuille de style et illustration publique.

## Architecture

- Memory (privé) conserve les données, sources, documents et référentiels internes.
- Builder (privé) fournit les outils techniques de validation et de construction.
- Webapp (ce dépôt public) ne contient que les contenus approuvés pour publication et un fichier progress.json expurgé.

Le site n'expose pas les données internes. Il présente deux indicateurs séparés : le score technique du socle Memory / Builder, calculé depuis la feuille de route Memory, et l'avancement global CLC, actuellement non calculé en attente de validation de son périmètre et de ses critères. Le dernier commit Builder est affiché comme métadonnée technique.

Consulter deploy.md pour la procédure de livraison et de synchronisation.
