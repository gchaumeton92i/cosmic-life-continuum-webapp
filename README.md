# Cosmic Life Continuum — site public

Site multipage de présentation de CLC, destiné aux personnes qui découvrent le projet et à celles qui souhaitent comprendre ses services, ses valeurs et ses perspectives.

## Parcours du site

- **Accueil** : pourquoi CLC existe, ce qu'il apporte et où en est le projet.
- **Vision** : continuité, transmission, exploration et limites scientifiques.
- **Mémoire** : comment conserver une expérience ou une connaissance avec ses sources et son contexte.
- **Parcours** : cas pratique de bout en bout — enregistrement, livrable, agent, espace Artifacts, exploration et forks.
- **Le projet** : rôles des espaces Memory, Builder, Artifacts et Webapp, expliqués sans prérequis technique.
- **Valeurs** : respect de la vie, consentement, non-domination, non-interférence et possibilité de renoncer.

## Illustrations

Les illustrations vectorielles originales sont dans `assets/` : cosmos, workflow, forks et rencontre. Elles sont locales au site et ne chargent aucune ressource externe.

## Séparation des espaces

- Memory (privé) conserve les données, sources et documents internes.
- Builder (privé) prépare et vérifie les livrables.
- Artifacts (privé) est destiné à conserver les livrables produits.
- Webapp (public) présente uniquement les contenus approuvés et les métadonnées publiques de progression.

L'export réel Memory → snapshot → BagIt est validé en CI. Le workflow de publication privée vers Artifacts est codé, mais sa première exécution n'a pas pu accéder au dépôt de destination ; aucune release n'a encore été créée. La récupération et l'intégration opérationnelle d'agents restent à valider. Le site distingue explicitement les capacités actuelles des perspectives de recherche. Il ne prétend pas que la conscience numérique ou le transfert de conscience sont démontrés.

Le script `scripts/validate_site.py` contrôle les pages, les liens locaux, les images et les SVG avant publication. Consulter `deploy.md` pour la procédure de livraison et de synchronisation.
