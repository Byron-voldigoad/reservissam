from flask import Flask, request, jsonify

app = Flask(__name__)

ROOMS = {
    "A101": {"capacite": 30, "equipements": ["projecteur", "tableau"]},
    "B204": {"capacite": 50, "equipements": ["tableau"]},
}
RESERVATIONS = []


def chevauche(debut_a, fin_a, debut_b, fin_b):
    return debut_a < fin_b and fin_a > debut_b


@app.get("/salles/libres")
def salles_libres():
    debut = int(request.args.get("debut", 8))
    fin = int(request.args.get("fin", 10))
    libres = [
        {"salle": salle, **infos}
        for salle, infos in ROOMS.items()
        if not any(
            r["salle"] == salle and chevauche(debut, fin, r["debut"], r["fin"])
            for r in RESERVATIONS
        )
    ]
    return jsonify({"salles_libres": libres})


@app.post("/reservations")
def creer_reservation():
    data = request.get_json(force=True)
    salle = data.get("salle")
    debut = int(data.get("debut", 0))
    fin = int(data.get("fin", 0))

    if salle not in ROOMS:
        return jsonify({"erreur": "Salle inconnue"}), 404
    if debut >= fin:
        return jsonify({"erreur": "Créneau invalide"}), 400
    if any(
        r["salle"] == salle and chevauche(debut, fin, r["debut"], r["fin"])
        for r in RESERVATIONS
    ):
        return jsonify({"erreur": "Conflit d'horaire"}), 409

    resa = {
        "salle": salle,
        "debut": debut,
        "fin": fin,
        "utilisateur": data.get("utilisateur", "Amine"),
    }
    RESERVATIONS.append(resa)
    return jsonify({"reservation": resa}), 201