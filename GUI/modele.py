"""Modele analytique de l'unite d'evaporation-cristallisation.

Ce module est independant de Streamlit et expose une API simple pour
l'application et les tests.
"""

from dataclasses import dataclass


M_ZNSO4 = 161.44
M_ZNSO4_7H2O = 287.56
FACTEUR = M_ZNSO4_7H2O / M_ZNSO4


@dataclass
class Entrees:
    debit: float = 1000.0
    fraction_zns04: float = 0.267
    fraction_concentre: float = 0.76
    t_cristal: float = 28.0
    alpha_recyclage: float = 0.9075
    A: float = 0.4
    B: float = 0.01
    C: float = 0.0
    t_evap: float = 130.0
    p_bar: float = 2.0


def calculer(entrees: Entrees | dict = None) -> dict:
    """Calcule les bilans du cas donne et ferme la boucle de recyclage."""
    if entrees is None:
        entrees = Entrees()
    elif isinstance(entrees, dict):
        entrees = Entrees(**{
            "debit": entrees.get("debit", entrees.get("debit_frais", 1000.0)),
            "fraction_zns04": entrees.get("fraction_zns04", entrees.get("frac_ZnSO4", 0.267)),
            "fraction_concentre": entrees.get("fraction_concentre", entrees.get("frac_concentre", 0.76)),
            "t_cristal": entrees.get("t_cristal", entrees.get("T_crist", 28.0)),
            "alpha_recyclage": entrees.get("alpha_recyclage", 0.9075),
            "A": entrees.get("A", 0.4),
            "B": entrees.get("B", 0.01),
            "C": entrees.get("C", 0.0),
            "t_evap": entrees.get("t_evap", entrees.get("T_evap", 130.0)),
            "p_bar": entrees.get("p_bar", entrees.get("P_bar", 2.0)),
        })

    debit_frais = max(0.0, float(entrees.debit))
    frac_zns04 = min(1.0, max(0.0, float(entrees.fraction_zns04)))
    fraction_concentre = min(1.0, max(frac_zns04, float(entrees.fraction_concentre)))
    alpha = min(1.0, max(0.0, float(entrees.alpha_recyclage)))
    temperature = float(entrees.t_cristal)

    c_sat = (
        float(entrees.A)
        + float(entrees.B) * (temperature + 273.15 - 298.0)
        + float(entrees.C) * (temperature + 273.15 - 298.0) ** 2
    )

    m_zns04_frais = debit_frais * frac_zns04
    m_eau_frais = debit_frais - m_zns04_frais

    recycle_zns04 = 0.0
    recycle_eau = 0.0

    for _ in range(1000):
        m_zns04_total = m_zns04_frais + recycle_zns04
        m_eau_total = m_eau_frais + recycle_eau

        if fraction_concentre <= 0.0:
            raise ValueError("fraction_concentre doit etre positive")
        m_concentre = m_zns04_total / fraction_concentre
        m_eau_concentre = max(0.0, m_concentre - m_zns04_total)
        m_vapeur = max(0.0, m_eau_total - m_eau_concentre)

        m_zns04_dissous = max(0.0, c_sat * m_eau_concentre)
        m_zns04_cristallise = max(0.0, m_zns04_total - m_zns04_dissous)
        m_liqueur_mere = m_eau_concentre + m_zns04_dissous

        nouveau_recycle_zns04 = alpha * m_zns04_dissous
        nouveau_recycle_eau = alpha * m_eau_concentre

        if (
            abs(nouveau_recycle_zns04 - recycle_zns04) < 1e-9
            and abs(nouveau_recycle_eau - recycle_eau) < 1e-9
        ):
            recycle_zns04 = nouveau_recycle_zns04
            recycle_eau = nouveau_recycle_eau
            break

        recycle_zns04 = nouveau_recycle_zns04
        recycle_eau = nouveau_recycle_eau

    recycle = recycle_zns04 + recycle_eau
    purge = m_liqueur_mere - recycle
    debit_total = m_zns04_total + m_eau_total
    m_produit = m_zns04_cristallise * FACTEUR
    rendement = (
        100.0 * m_zns04_cristallise / m_zns04_total
        if m_zns04_total > 0.0
        else 0.0
    )

    ecart_matiere = (
        debit_frais + recycle
        - (m_vapeur + m_zns04_cristallise + m_liqueur_mere)
    )
    ecart_zn = (
        m_zns04_frais
        - (m_zns04_cristallise + m_zns04_dissous + (purge * m_zns04_dissous / m_liqueur_mere if m_liqueur_mere else 0.0))
    )

    debit_charge = m_eau_total
    delta_t = max(0.0, float(entrees.t_evap) - 25.0)
    q_heater = 3.5 * debit_charge * delta_t / 3600.0
    q_cry = -0.3387 * m_zns04_cristallise
    q_condenseur_kw = m_vapeur * (525.47 / 724.528)

    return {
        "cristaux": m_zns04_cristallise,
        "vapeur": m_vapeur,
        "purge": purge,
        "recycle": recycle,
        "q_condenseur_kw": q_condenseur_kw,
        "ecart_bilan_kg_h": ecart_matiere,
        "ecart_bilan_znso4_kg_h": ecart_zn,
        "debit_frais": debit_frais,
        "R": recycle,
        "debit_total": debit_total,
        "m_vapeur": m_vapeur,
        "m_concentre": m_concentre,
        "m_ZnSO4_cristallise": m_zns04_cristallise,
        "m_ZnSO4_dissous": m_zns04_dissous,
        "m_liqueur_mere": m_liqueur_mere,
        "m_eau_concentre": m_eau_concentre,
        "m_produit": m_produit,
        "rendement": rendement,
        "purge": purge,
        "C_sat": c_sat,
        "Q_heater": q_heater,
        "Q_cry": q_cry,
    }


def bilan_complet(
    debit_frais=1000.0,
    frac_ZnSO4=0.267,
    frac_concentre=0.76,
    T_crist=28.0,
    alpha_recyclage=0.9075,
    A=0.4,
    B=0.01,
    C=0.0,
    T_evap=130.0,
    P_bar=2.0,
):
    """API historique utilisee par l'interface Streamlit."""
    return calculer(Entrees(
        debit=debit_frais,
        fraction_zns04=frac_ZnSO4,
        fraction_concentre=frac_concentre,
        t_cristal=T_crist,
        alpha_recyclage=alpha_recyclage,
        A=A,
        B=B,
        C=C,
        t_evap=T_evap,
        p_bar=P_bar,
    ))


def balayage(entrees: Entrees, nom_variable: str, valeurs) -> list:
    """Execute une serie de calculs en modifiant une entree."""
    resultats = []
    for valeur in valeurs:
        donnee = dataclass_from_entrees(entrees)
        setattr(donnee, nom_variable, valeur)
        resultats.append(calculer(donnee))
    return resultats


def dataclass_from_entrees(entrees: Entrees) -> Entrees:
    return Entrees(**{
        field: getattr(entrees, field)
        for field in Entrees.__dataclass_fields__
    })