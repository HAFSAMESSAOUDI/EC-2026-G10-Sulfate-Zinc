"""Interface graphique – Valorisation de résidus en sulfate de zinc.
Unité d'évaporation-cristallisation (Groupe 10, EC-2026).

Lancement :  streamlit run GUI/app.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modele import Entrees, PLAGES, balayage, calculer, controler  # noqa: E402

DWSIM_REF = {"Cristaux (kg/h)": 262.653, "Vapeur d'eau (kg/h)": 724.528,
             "Purge (kg/h)": 12.821, "Recycle (kg/h)": 125.786,
             "Chaleur condenseur (kW)": 525.47}

st.set_page_config(page_title="ZnSO4 – Évaporation-cristallisation", page_icon="⚗️", layout="wide")
st.title("⚗️ Unité d'évaporation-cristallisation du ZnSO₄")
st.caption("Groupe 10 – Évaporation et Cristallisation 2026 · Modèle calé sur la simulation DWSIM "
           "(brevet CN 112708777 B, étape 6)")

# ---------------- Entrées ----------------
d = Entrees()
with st.sidebar:
    st.header("Paramètres d'entrée")
    debit = st.number_input("Débit de filtrat frais (kg/h)", 10.0, 10000.0, d.debit, 50.0)
    titre = st.number_input("Teneur en ZnSO₄ du filtrat (% massique)", 10.0, 35.0, d.titre, 0.5)
    t_alim = st.number_input("Température d'alimentation (°C)", 10.0, 60.0, d.t_alim, 1.0)
    st.subheader("Évaporation (flash)")
    t_flash = st.number_input("Température T (°C)", 100.0, 140.0, d.t_flash, 1.0,
                              help="Brevet : 110–130 °C")
    p_flash = st.number_input("Pression P (kPa)", 100.0, 400.0, d.p_flash, 10.0)
    w_conc = st.number_input("ZnSO₄ dans la solution concentrée (% massique)", 50.0, 85.0,
                             d.w_conc, 0.5, help="Valeur calibrée sur DWSIM : 75,84 %")
    st.subheader("Cristallisation")
    t_cristal = st.number_input("Température de cristallisation (°C)", 15.0, 40.0, d.t_cristal, 1.0,
                                help="Brevet : température finale 28 °C")
    purge = st.number_input("Taux de purge des liqueurs mères (%)", 1.0, 50.0, d.purge, 0.25)
    st.caption("Valeurs par défaut = cas de base de la simulation DWSIM.")

e = Entrees(debit=debit, titre=titre, t_alim=t_alim, t_flash=t_flash, p_flash=p_flash,
            t_cristal=t_cristal, purge=purge, w_conc=w_conc)
erreurs, avert = controler(e)
for m in avert:
    st.warning(m)
if erreurs:
    for m in erreurs:
        st.error(m)
    st.stop()

r = calculer(e)


def schema_dot(r, e):
    """Flowsheet (graphviz) avec les débits calculés."""
    f = {x["Flux"]: x for x in r["flux"]}
    q = lambda n: f"{f[n]['Débit (kg/h)']:.1f} kg/h"
    return f"""
    digraph G {{
      rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#dbe8f7", fontname="Helvetica"];
      edge [fontname="Helvetica", fontsize=10];
      feed [label="Filtrat frais\\n{q('Filtrat frais')}", fillcolor="#eeeeee"];
      mix [label="MIXER"]; heat [label="HEATER\\n{e.t_flash:g} °C", fillcolor="#fdebd0"];
      flash [label="FLASH\\n{e.p_flash:g} kPa"]; cond [label="CL-1 condenseur\\n{r['q_condenseur_kw']:.0f} kW"];
      eau [label="Eau condensée\\n{q('13 – Eau condensée')}", fillcolor="#eeeeee"];
      cry [label="CRY-1 cristalliseur\\n{e.t_cristal:g} °C", fillcolor="#fdebd0"];
      cris [label="Cristaux\\n{q('Cristaux (anhydre)')}", fillcolor="#dff0d8"];
      spl [label="SPL-1\\npurge {e.purge:g} %"]; pur [label="Purge\\n{q('9 – Purge')}", fillcolor="#eeeeee"];
      feed -> mix; mix -> heat [label="{q('11 – Sortie mixer')}"]; heat -> flash [label="{r['q_chauffage_kw']:.0f} kW"];
      flash -> cond [label="{q("Vapeur d'eau")}"]; cond -> eau;
      flash -> cry [label="{q('Solution concentrée')}"]; cry -> cris;
      cry -> spl [label="{q('Liqueurs mères')}"]; spl -> pur;
      spl -> mix [label="recycle {q('12 – Recycle')}", style=dashed];
    }}"""


# ---------------- Résultats ----------------
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cristaux de ZnSO₄ (anhydre)", f"{r['cristaux']:.1f} kg/h")
c2.metric("Récupération globale du Zn", f"{100 * r['recuperation_globale']:.1f} %")
c3.metric("Vapeur évaporée", f"{r['vapeur']:.1f} kg/h")
c4.metric("Chaleur de chauffage", f"{r['q_chauffage_kw']:.0f} kW")

onglets = st.tabs(["Schéma", "Bilans", "Flux", "Sensibilité", "Comparaison DWSIM", "Aide"])

with onglets[0]:
    st.graphviz_chart(schema_dot(r, e), width="stretch")
    st.caption("Schéma recalculé avec les paramètres saisis (flowsheet DWSIM du groupe).")

with onglets[1]:
    a, b = st.columns(2)
    with a:
        st.subheader("Bilan matière")
        st.write(f"- Entrée : **{e.debit:.1f} kg/h** (ZnSO₄ : {e.debit * e.titre / 100:.1f} kg/h)")
        st.write(f"- Sorties : cristaux {r['cristaux']:.1f} + vapeur {r['vapeur']:.1f} "
                 f"+ purge {r['purge']:.1f} kg/h")
        st.write(f"- Écart global : `{r['ecart_bilan_kg_h']:.2e}` kg/h · "
                 f"écart ZnSO₄ : `{r['ecart_bilan_znso4_kg_h']:.2e}` kg/h")
        st.write(f"- Recycle : {r['recycle']:.1f} kg/h ({100 * r['rapport_recycle']:.1f} % du filtrat)")
        st.write(f"- Rendement du cristalliseur : {100 * r['rendement_cristalliseur']:.1f} %")
    with b:
        st.subheader("Bilan énergie (approché)")
        st.write(f"- Chauffage jusqu'à {e.t_flash:g} °C + évaporation : **{r['q_chauffage_kw']:.0f} kW**")
        st.write(f"- Condensation de la vapeur (→ {e.t_cond:g} °C) : **{r['q_condenseur_kw']:.0f} kW**")
        st.write(f"- Température d'ébullition de l'eau à {e.p_flash:g} kPa : {r['t_sat']:.1f} °C")
        st.write(f"- Solubilité à {e.t_cristal:g} °C : {r['csat']:.2f} g ZnSO₄/g eau")
    st.bar_chart(pd.DataFrame({"kg/h": [r["cristaux"], r["purge"], r["vapeur"]]},
                              index=["Cristaux", "Purge", "Vapeur"]))
    st.info(f"Équivalent heptahydraté (information) : {r['cristaux_7h2o_eq']:.1f} kg/h de "
            "ZnSO₄·7H₂O. Le modèle DWSIM travaille sur du ZnSO₄ anhydre.")

with onglets[2]:
    df = pd.DataFrame(r["flux"]).set_index("Flux")
    st.dataframe(df.style.format("{:.2f}"), width="stretch")
    st.download_button("⬇ Télécharger (CSV)", df.to_csv().encode("utf-8"),
                       "flux_znso4.csv", "text/csv")

with onglets[3]:
    var = st.selectbox("Variable à faire varier",
                       ["t_cristal", "purge", "t_flash", "w_conc", "debit"],
                       format_func=lambda v: {"t_cristal": "Température de cristallisation (°C)",
                                              "purge": "Taux de purge (%)",
                                              "t_flash": "Température du flash (°C)",
                                              "w_conc": "% ZnSO₄ en sortie du flash",
                                              "debit": "Débit de filtrat (kg/h)"}[v])
    lo, hi = PLAGES[var]
    x = np.linspace(lo, hi, 25)
    s = pd.DataFrame(balayage(e, var, x)).set_index(var)
    g1, g2 = st.columns(2)
    g1.caption("Cristaux (kg/h)")
    g1.line_chart(s["cristaux"])
    g2.caption("Chaleur de chauffage (kW)")
    g2.line_chart(s["q_chauffage_kw"])
    st.caption("Les points sans valeur correspondent à des conditions où aucun cristal ne se forme.")

with onglets[4]:
    mod = {"Cristaux (kg/h)": r["cristaux"], "Vapeur d'eau (kg/h)": r["vapeur"],
           "Purge (kg/h)": r["purge"], "Recycle (kg/h)": r["recycle"],
           "Chaleur condenseur (kW)": r["q_condenseur_kw"]}
    cmp_ = pd.DataFrame({"DWSIM": DWSIM_REF, "Modèle GUI": mod})
    cmp_["Écart (%)"] = 100 * (cmp_["Modèle GUI"] - cmp_["DWSIM"]) / cmp_["DWSIM"]
    st.dataframe(cmp_.style.format("{:.2f}"), width="stretch")
    st.caption("Référence DWSIM = cas de base (1000 kg/h, 26,7 %, 130 °C, 200 kPa, 28 °C, purge 9,25 %). "
               "L'écart n'a de sens que pour ces valeurs d'entrée.")

with onglets[5]:
    st.markdown("""
**Interprétation des sorties**
- *Cristaux* : ZnSO₄ solide obtenu après centrifugation (base anhydre, comme dans DWSIM).
- *Récupération globale* : ZnSO₄ cristallisé / ZnSO₄ du filtrat frais.
- *Purge / Recycle* : les liqueurs mères sont en partie purgées, le reste retourne au mixer.
- *Chaleurs* : estimation simplifiée (Cp constants), précision de l'ordre de 5–10 %.

**Limites**
- Le % de ZnSO₄ en sortie du flash est une donnée calibrée sur DWSIM, pas un calcul d'équilibre.
- La solubilité est une loi linéaire valable autour de 28 °C.
- Le modèle ne couvre que l'étape 6 du brevet (pas la lixiviation ni les purifications).
""")
