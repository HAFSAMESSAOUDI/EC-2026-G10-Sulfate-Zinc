"""Modèle simplifié de l'unité d'évaporation-cristallisation du ZnSO4.

Ce modèle reproduit le flowsheet DWSIM du groupe 10 (DWSIM/sulfate_zinc.dwxmz,
DWSIM 10.2.16.0) sous forme de bilans analytiques, afin que la GUI calcule
instantanément et sans DWSIM.

Flowsheet : Filtrat frais + recycle -> MIXER -> HEATER -> FLASH (vapeur d'eau
vers condenseur CL-1) -> solution concentrée -> CRYSTALLISEUR CRY-1 ->
cristaux + liqueurs mères -> SPLITTER SPL-1 (purge / recycle) -> MIXER.

Hypothèses (déduites du fichier DWSIM) :
- cristaux de ZnSO4 anhydre (base DWSIM), toute l'eau reste dans les liqueurs mères ;
- solubilité Csat = A + B*(T - 25 °C) en g ZnSO4 / g eau (A=0,4 ; B=0,01 ;
  donne 0,43 à 28 °C, valeur de DWSIM) ;
- la composition de la solution concentrée en sortie du flash est une donnée
  d'entrée, calibrée sur DWSIM (75,84 % massique) ;
- perte de ZnSO4 dans la vapeur : entraînement de 0,1614 % du ZnSO4 (valeur DWSIM).
"""
from dataclasses import dataclass, asdict

import math

M_ZNSO4 = 161.443      # g/mol
M_ZNSO4_7H2O = 287.55  # g/mol
CP_W = 4.18            # kJ/kg/K, eau liquide
CP_VAP = 1.9           # kJ/kg/K, vapeur d'eau
LAMBDA_100 = 2257.0    # kJ/kg, chaleur latente à 100 °C
CP_SOL = 3.5           # kJ/kg/K, solution (Cp DWSIM du filtrat : 3,498)

# Plages de validité conseillées (affichées et contrôlées dans la GUI)
PLAGES = {
    "debit": (10.0, 10000.0),         # kg/h
    "titre": (10.0, 35.0),            # % massique ZnSO4 dans le filtrat
    "t_alim": (10.0, 60.0),           # °C
    "t_flash": (100.0, 140.0),        # °C (brevet : 110-130 °C)
    "p_flash": (100.0, 400.0),        # kPa
    "t_cristal": (15.0, 40.0),        # °C (brevet : 28 °C final)
    "purge": (1.0, 50.0),             # % des liqueurs mères
    "w_conc": (50.0, 85.0),           # % massique ZnSO4 en sortie du flash
}


@dataclass
class Entrees:
    debit: float = 1000.0     # kg/h, filtrat frais
    titre: float = 26.7       # % massique ZnSO4
    t_alim: float = 28.0      # °C
    t_flash: float = 130.0    # °C
    p_flash: float = 200.0    # kPa
    t_cristal: float = 28.0   # °C
    purge: float = 9.25       # % des liqueurs mères
    w_conc: float = 75.844    # % massique ZnSO4 sortie flash (calibré DWSIM)
    entrainement: float = 0.1614  # % du ZnSO4 perdu dans la vapeur (DWSIM)
    t_cond: float = 30.0      # °C, sortie du condenseur CL-1


def t_sat_eau(p_kpa):
    """Température de saturation de l'eau pure (°C), Antoine (1-100 °C étendu)."""
    p_mmhg = p_kpa * 7.50062
    return 1730.63 / (8.07131 - math.log10(p_mmhg)) - 233.426


def solubilite(t_c, a=0.4, b=0.01):
    """g ZnSO4 / g eau à la température t_c (forme linéaire déduite de DWSIM)."""
    return a + b * (t_c - 25.0)


def h_vapeur(t_c):
    """Enthalpie de la vapeur d'eau (kJ/kg, référence liquide à 25 °C)."""
    return CP_W * (100.0 - 25.0) + LAMBDA_100 + CP_VAP * (t_c - 100.0)


def controler(e: Entrees):
    """Retourne (erreurs, avertissements) sur les entrées."""
    erreurs, avert = [], []
    noms = {"debit": e.debit, "titre": e.titre, "t_alim": e.t_alim,
            "t_flash": e.t_flash, "p_flash": e.p_flash,
            "t_cristal": e.t_cristal, "purge": e.purge, "w_conc": e.w_conc}
    for k, v in noms.items():
        lo, hi = PLAGES[k]
        if not lo <= v <= hi:
            avert.append(f"{k} = {v:g} hors de la plage conseillée [{lo:g} ; {hi:g}].")
    ts = t_sat_eau(e.p_flash)
    if e.t_flash < ts:
        erreurs.append(f"T flash ({e.t_flash:g} °C) < température d'ébullition de l'eau "
                       f"à {e.p_flash:g} kPa ({ts:.1f} °C) : pas d'évaporation possible.")
    if e.w_conc / (100 - e.w_conc) <= solubilite(e.t_cristal):
        erreurs.append("La solution concentrée est plus diluée que la solubilité à la "
                       "température de cristallisation : aucun cristal ne se forme.")
    return erreurs, avert


def calculer(e: Entrees):
    """Résout les bilans avec recycle (forme analytique) et retourne un dict."""
    erreurs, _ = controler(e)
    if erreurs:
        raise ValueError(" ".join(erreurs))

    s = e.purge / 100.0
    w = e.w_conc / 100.0
    eps = e.entrainement / 100.0
    c = solubilite(e.t_cristal)
    k = c * (1 - w) / w                      # ZnSO4 dissous / ZnSO4 au cristalliseur
    f_sol = e.debit * e.titre / 100.0        # ZnSO4 dans le filtrat frais
    f_eau = e.debit - f_sol

    s_mix = f_sol / (1 - (1 - s) * k * (1 - eps))   # ZnSO4 à l'entrée du mixer
    s_c = s_mix * (1 - eps)                          # ZnSO4 au cristalliseur
    w_c = s_c * (1 - w) / w                          # eau au cristalliseur
    l_sol = k * s_c                                  # ZnSO4 dans les liqueurs mères
    cristaux = s_c - l_sol
    ml_eau = w_c
    rec_sol, rec_eau = (1 - s) * l_sol, (1 - s) * ml_eau
    purge_sol, purge_eau = s * l_sol, s * ml_eau
    vap_sol = s_mix * eps
    mix_eau = f_eau + rec_eau
    vap_eau = mix_eau - w_c
    m_mix = s_mix + mix_eau
    m_vap = vap_eau + vap_sol

    t_mix = (e.debit * e.t_alim + (rec_sol + rec_eau) * e.t_cristal) / (e.debit + rec_sol + rec_eau)
    q_chauf = (m_mix * CP_SOL * (e.t_flash - t_mix)
               + m_vap * (h_vapeur(e.t_flash) - CP_W * (e.t_flash - 25.0))) / 3600.0
    q_cond = m_vap * (h_vapeur(e.t_flash) - CP_W * (e.t_cond - 25.0)) / 3600.0

    def flux(nom, sol, eau, t, p):
        m = sol + eau
        return {"Flux": nom, "Débit (kg/h)": m, "ZnSO4 (kg/h)": sol, "Eau (kg/h)": eau,
                "% ZnSO4": 100 * sol / m if m else 0.0, "T (°C)": t, "P (kPa)": p}

    flux_tab = [
        flux("Filtrat frais", f_sol, f_eau, e.t_alim, 101.3),
        flux("12 – Recycle", rec_sol, rec_eau, e.t_cristal, 200.0),
        flux("11 – Sortie mixer", s_mix, mix_eau, t_mix, 101.3),
        flux("Vapeur d'eau", vap_sol, vap_eau, e.t_flash, e.p_flash),
        flux("Solution concentrée", s_c, w_c, e.t_flash, e.p_flash),
        flux("Cristaux (anhydre)", cristaux, 0.0, e.t_cristal, e.p_flash),
        flux("Liqueurs mères", l_sol, ml_eau, e.t_cristal, e.p_flash),
        flux("9 – Purge", purge_sol, purge_eau, e.t_cristal, e.p_flash),
        flux("13 – Eau condensée", vap_sol, vap_eau, e.t_cond, e.p_flash),
    ]
    entree_tot = e.debit
    sortie_tot = m_vap + cristaux + purge_sol + purge_eau
    return {
        "entrees": asdict(e),
        "cristaux": cristaux,
        "cristaux_7h2o_eq": cristaux * M_ZNSO4_7H2O / M_ZNSO4,
        "vapeur": m_vap,
        "purge": purge_sol + purge_eau,
        "recycle": rec_sol + rec_eau,
        "rendement_cristalliseur": cristaux / s_c,
        "recuperation_globale": cristaux / f_sol,
        "rapport_recycle": (rec_sol + rec_eau) / e.debit,
        "csat": c,
        "t_sat": t_sat_eau(e.p_flash),
        "t_mix": t_mix,
        "q_chauffage_kw": q_chauf,
        "q_condenseur_kw": q_cond,
        "ecart_bilan_kg_h": entree_tot - sortie_tot,
        "ecart_bilan_znso4_kg_h": f_sol - (cristaux + purge_sol + vap_sol),
        "flux": flux_tab,
    }


def balayage(e: Entrees, variable: str, valeurs):
    """Fait varier une entrée et retourne la liste des résultats (sensibilité)."""
    res = []
    for v in valeurs:
        d = asdict(e)
        d[variable] = float(v)
        try:
            r = calculer(Entrees(**d))
            res.append({variable: float(v), "cristaux": r["cristaux"],
                        "recuperation": 100 * r["recuperation_globale"],
                        "vapeur": r["vapeur"], "q_chauffage_kw": r["q_chauffage_kw"]})
        except ValueError:
            res.append({variable: float(v), "cristaux": float("nan"),
                        "recuperation": float("nan"), "vapeur": float("nan"),
                        "q_chauffage_kw": float("nan")})
    return res
