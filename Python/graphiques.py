import matplotlib.pyplot as plt
import os

# Paramètres de base
debit_frais = 1000.0
frac_ZnSO4 = 0.267
frac_H2O = 0.733
alpha = 0.9075
M_ZnSO4 = 161.44
M_ZnSO4_7H2O = 287.56
facteur = M_ZnSO4_7H2O / M_ZnSO4
frac_concentre = 0.76

def bilan(T_crist_C):
    A, B, C = 0.4, 0.01, 0.0
    T_K = T_crist_C + 273.15
    C_sat = A + B * (T_K - 298.0) + C * (T_K - 298.0)**2

    m_ZnSO4_frais = debit_frais * frac_ZnSO4
    m_H2O_frais = debit_frais * frac_H2O

    R = 0.0
    for _ in range(1000):
        m_ZnSO4_recycl = alpha * m_ZnSO4_dissous if _ > 0 else 0.0
        m_H2O_recycl = alpha * m_H2O_concentre if _ > 0 else 0.0

        m_ZnSO4_total = m_ZnSO4_frais + m_ZnSO4_recycl
        m_H2O_total = m_H2O_frais + m_H2O_recycl

        m_concentre = m_ZnSO4_total / frac_concentre
        m_H2O_concentre = m_concentre - m_ZnSO4_total
        m_vapeur = m_H2O_total - m_H2O_concentre

        m_ZnSO4_dissous = C_sat * m_H2O_concentre
        m_ZnSO4_cristallise = max(0.0, m_ZnSO4_total - m_ZnSO4_dissous)
        m_liqueur_mere = m_H2O_concentre + m_ZnSO4_dissous

        R_new = alpha * m_liqueur_mere
        if abs(R_new - R) < 1e-6:
            R = R_new
            break
        R = R_new

    rendement = 100 * m_ZnSO4_cristallise / m_ZnSO4_total
    return m_vapeur, m_ZnSO4_cristallise, rendement

# Graphique 1 : rendement vs température
T_range = list(range(20, 36))
rendements = [bilan(T)[2] for T in T_range]

plt.figure(figsize=(8, 5))
plt.plot(T_range, rendements, marker="o")
plt.xlabel("Température de cristallisation (°C)")
plt.ylabel("Rendement de cristallisation (%)")
plt.title("Sensibilité du rendement à la température de cristallisation")
plt.grid(True)
plt.tight_layout()
os.makedirs("Resultats/graphiques", exist_ok=True)
plt.savefig("Resultats/graphiques/rendement_vs_temperature.png", dpi=150)
plt.close()

# Graphique 2 : vapeur vs concentration cible
concentrations = [0.50, 0.55, 0.60, 0.65, 0.70, 0.76]
vapeurs = []
for fc in concentrations:
    frac_concentre = fc
    vapeurs.append(bilan(28.0)[0])

plt.figure(figsize=(8, 5))
plt.plot([c*100 for c in concentrations], vapeurs, marker="s", color="orange")
plt.xlabel("Concentration cible du concentré (% massique ZnSO4)")
plt.ylabel("Débit de vapeur évaporée (kg/h)")
plt.title("Sensibilité de la vapeur à la concentration cible")
plt.grid(True)
plt.tight_layout()
plt.savefig("Resultats/graphiques/vapeur_vs_concentration.png", dpi=150)
plt.close()

print("Graphiques générés dans Resultats/graphiques/")