"""Vérifie que le modèle reproduit la simulation DWSIM (cas de base)."""
from modele import Entrees, calculer, balayage

# Valeurs lues dans DWSIM/sulfate_zinc.dwxmz (kg/h, kW)
DWSIM = {"cristaux": 262.653, "vapeur": 724.528, "purge": 12.821,
         "recycle": 125.786, "q_condenseur_kw": 525.47}


def test_cas_de_base():
    r = calculer(Entrees())
    for k in ("cristaux", "vapeur", "purge", "recycle"):
        assert abs(r[k] - DWSIM[k]) / DWSIM[k] < 0.005, (k, r[k], DWSIM[k])
    assert abs(r["q_condenseur_kw"] - DWSIM["q_condenseur_kw"]) / DWSIM["q_condenseur_kw"] < 0.02
    assert abs(r["ecart_bilan_kg_h"]) < 1e-9
    assert abs(r["ecart_bilan_znso4_kg_h"]) < 1e-9


def test_proportionnalite_au_debit():
    a, b = calculer(Entrees(debit=1000)), calculer(Entrees(debit=2000))
    assert abs(b["cristaux"] / a["cristaux"] - 2) < 1e-9


def test_refroidir_plus_donne_plus_de_cristaux():
    r = balayage(Entrees(), "t_cristal", [20, 28, 36])
    assert r[0]["cristaux"] > r[1]["cristaux"] > r[2]["cristaux"]


if __name__ == "__main__":
    test_cas_de_base(); test_proportionnalite_au_debit(); test_refroidir_plus_donne_plus_de_cristaux()
    print("OK : le modèle reproduit DWSIM.")
