import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from app import app, RESERVATIONS


def setup_function():
    RESERVATIONS.clear()


def test_lister_salles_libres():
    client = app.test_client()
    res = client.get("/salles/libres?debut=8&fin=10")
    assert res.status_code == 200
    data = res.get_json()
    assert len(data["salles_libres"]) == 2


def test_reserver_et_bloquer_double_reservation():
    client = app.test_client()

    res_ok = client.post(
        "/reservations",
        json={"salle": "A101", "debut": 8, "fin": 10, "utilisateur": "Amine"},
    )
    assert res_ok.status_code == 201

    res_conflit = client.post(
        "/reservations",
        json={"salle": "A101", "debut": 9, "fin": 11, "utilisateur": "Sara"},
    )
    assert res_conflit.status_code == 409

    res_libres = client.get("/salles/libres?debut=8&fin=10")
    salles = [s["salle"] for s in res_libres.get_json()["salles_libres"]]
    assert salles == ["B204"]