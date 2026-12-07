# Product Backlog & Sprint Backlog — ReservISSAM

## Product Goal
Offrir aux étudiants, enseignants et à l'administration de l'ISSAM une application web simple pour réserver salles et équipements sans conflit d'horaire, avec un taux d'utilisation des salles supérieur à 80 % d'ici la fin du semestre.

## Sprint Goal
Permettre de consulter les salles libres sur un créneau donné et d'enregistrer une réservation sans double réservation.

## Product Backlog estimé (ancrage : RS-02 = 3 points)
| ID | User Story | Valeur | Estimation (pts) | Statut Sprint 1 |
| :--- | :--- | :--- | :---: | :---: |
| RS-02 | Consulter les salles libres à un créneau afin de choisir où travailler (référence) | Haute | 3 | Terminée |
| RS-03 | Réserver une salle sur un créneau afin de garantir sa place | Haute | 5 | Terminée |
| RS-11 | Empêcher toute double réservation afin de garantir la cohérence des créneaux | Haute | 5 | Terminée |
| RS-01 | Se connecter avec son compte ISSAM afin d'accéder au service | Haute | 3 | Backlog |
| RS-07 | Gérer le catalogue des salles (CRUD) afin de maintenir l'offre à jour | Haute | 5 | Backlog |
| RS-04 | Annuler sa réservation afin de libérer la salle | Moyenne | 3 | Backlog |
| RS-05 | Réserver du matériel (projecteur) afin de préparer son cours | Moyenne | 5 | Backlog |
| RS-08 | Filtrer les salles par capacité et équipement afin de cibler son besoin | Moyenne | 3 | Backlog |
| RS-06 | Recevoir une confirmation par e-mail afin d'avoir une preuve | Moyenne | 3 | Backlog |
| RS-15 | Mettre en place une chaîne d'intégration continue afin de sécuriser les livraisons | Moyenne | 5 | Backlog |
| RS-09 | Réservations récurrentes sur le semestre | Basse | 8 | Backlog |
| RS-10 | Tableau de bord d'occupation des salles | Basse | 8 | Backlog |
| RS-12 | Inscription sur liste d'attente | Basse | 5 | Backlog |
| RS-13 | Export des réservations en CSV | Basse | 3 | Backlog |
| RS-14 | Rappel 30 minutes avant la réservation | Basse | 2 | Backlog |

## Sprint Backlog (Sprint 1 — Total engagé : 13 points)
- **RS-02 (3 pts)** : endpoint `/salles/libres`, vérification des créneaux, test unitaire.
- **RS-03 (5 pts)** : endpoint `POST /reservations`, validation de la salle et du créneau, test de création.
- **RS-11 (5 pts)** : fonction de détection de chevauchement d'horaire (`chevauche`), retour `409` en cas de conflit, test de non-régression.