# Compte rendu de Sprint Retrospective — Sprint 1

## Contexte
Simulation de sprint sur le cas **ReservISSAM** réalisée en solo (avec cumul explicite des rôles de Product Owner, Scrum Master et Développeur pour les besoins de l'exercice).

## Start / Stop / Continue
- **Start (à commencer)** : automatiser l'exécution de `pytest` via un workflow GitHub Actions à chaque *Pull Request* et ajouter une persistance légère (ex. SQLite) plutôt que de garder les données uniquement en mémoire.
- **Stop (à arrêter)** : multiplier les outils ou installations lourdes quand un environnement léger (Python + `pytest` + Git) suffit pour valider le cœur métier.
- **Continue (à continuer)** : découper les fonctionnalités en petits incréments testables et rédiger des critères d'acceptation clairs (format Gherkin) avant ou pendant l'implémentation.

## Action d'amélioration SMART (pour le prochain sprint)
- **Action** : ajouter un test automatisé couvrant les cas limites (créneau invalide `debut >= fin`, salle inconnue) et un fichier `.github/workflows/tests.yml` exécutant `pytest` automatiquement sur chaque *Pull Request* vers `main`, **avant la prochaine séance de cours**.