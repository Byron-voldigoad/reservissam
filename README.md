# ReservISSAM — Atelier Scrum (GLO932) S1

Prototype et simulation de sprint autour du cas **ReservISSAM** (réservation de salles et d'équipements sans conflit d'horaire, objectif > 80 % d'utilisation des salles d'ici la fin du semestre).

## Structure prévue du dépôt
- `features/` : scénarios d'acceptation au format Gherkin (`*.feature`)
- `src/` : code minimal de l'incrément (ex. API / page web légère)
- `tests/` : tests automatisés (`pytest`)
- `docs/` : backlog estimé, sprint backlog, burndown, vélocité et compte rendu de rétrospective

## Lancement rapide en local (léger)
1. Cloner le dépôt et créer une branche de travail :
   ```bash
   git checkout -b feat/rs-02-consultation-salles