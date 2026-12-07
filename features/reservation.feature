Fonctionnalité: Consultation et réservation de salles sans conflit

  Scénario: Consulter les salles libres sur un créneau
    Soit un utilisateur authentifié avec son compte ISSAM
    Et les salles "A101" et "B204" disponibles de "8h" à "10h"
    Quand il consulte les salles libres pour le créneau "8h-10h"
    Alors "A101" et "B204" sont proposées

  Scénario: Réserver une salle disponible
    Soit la salle "A101" libre de "8h" à "10h"
    Quand l'utilisateur réserve la salle "A101" de "8h" à "10h"
    Alors la réservation est confirmée
    Et la salle "A101" n'apparaît plus comme libre sur ce créneau

  Scénario: Refuser une double réservation sur un créneau occupé
    Soit la salle "A101" déjà réservée de "8h" à "10h"
    Quand un autre utilisateur tente de réserver "A101" de "9h" à "11h"
    Alors la réservation est rejetée pour conflit d'horaire