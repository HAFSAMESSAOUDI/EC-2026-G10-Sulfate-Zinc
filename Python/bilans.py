"""
Bilans avec recyclage  
Valorisation de résidus métallurgiques en sulfate de zinc
Base : 1000 kg/h de filtrat frais, 26.7 % ZnSO4, 73.3 % H2O
"""

import csv
import os

# ============================================================
# 1. DONNÉES D'ENTRÉE
# ============================================================
debit_frais = 1000.0
frac_ZnSO4_frais = 0.267
frac_H2O_frais = 0.733
alpha_recyclage = 0.9075  # 90.75 % de la liqueur mère est recyclée

M_ZnSO4 = 161.44
M_ZnSO4_7H2O = 287.56
facteur = M_ZnSO4_7H2O / M_ZnSO4

# Concentration cible du concentré  
frac_concentre = 0.76

# Solubilité à 28 °C
A, B, C = 0.4, 0.01, 0.0
T_K = 28.0 + 273.15
C_sat = A + B * (T_K - 298.0) + C * (T_K - 298.0)**2

# ============================================================
# 2. BILAN MATIÈRE — FILTRAT FRAIS
# ============================================================
m_ZnSO4_frais = debit_frais * frac_ZnSO4_frais
m_H2O_frais = debit_frais * frac_H2O_frais

# ============================================================
# 3. ITÉRATION SUR LE RECYCLAGE
# ============================================================
R = 0.0
for iteration in range(1000):
    if iteration == 0:
        m_ZnSO4_recycl = 0.0
        m_H2O_recycl = 0.0
    else:
        m_ZnSO4_recycl = alpha_recyclage * m_ZnSO4_dissous
        m_H2O_recycl = alpha_recyclage * m_H2O_concentre

    m_ZnSO4_total = m_ZnSO4_frais + m_ZnSO4_recycl
    m_H2O_total = m_H2O_frais + m_H2O_recycl
    debit_total = m_ZnSO4_total + m_H2O_total

    m_concentre = m_ZnSO4_total / frac_concentre
    m_H2O_concentre = m_concentre - m_ZnSO4_total
    m_vapeur = m_H2O_total - m_H2O_concentre

    m_ZnSO4_dissous = C_sat * m_H2O_concentre
    m_ZnSO4_cristallise = max(0.0, m_ZnSO4_total - m_ZnSO4_dissous)
    m_liqueur_mere = m_H2O_concentre + m_ZnSO4_dissous

    R_new = alpha_recyclage * m_liqueur_mere
    if abs(R_new - R) < 1e-6:
        R = R_new
        break
    R = R_new

 
rendement = 100 * m_ZnSO4_cristallise / m_ZnSO4_total


def ligne(char="=", n=62):
    print(char * n)

ligne()
print("  BILANS MATIÈRE — UNITÉ D'ÉVAPORATION-CRISTALLISATION")
print("  Groupe 10 — Valorisation des résidus en sulfate de zinc")
ligne()

print("\n[1] ALIMENTATION (FILTRAT FRAIS)")
ligne("-")
print(f"  Débit total                : {debit_frais:>10.2f} kg/h")
print(f"  ZnSO4 (26.7 % massique)    : {m_ZnSO4_frais:>10.2f} kg/h")
print(f"  H2O   (73.3 % massique)    : {m_H2O_frais:>10.2f} kg/h")

print("\n[2] ÉVAPORATION")
ligne("-")
print(f"  Débit total traité (frais + recyclage) : {debit_total:>10.2f} kg/h")
print(f"  Vapeur évaporée            : {m_vapeur:>10.2f} kg/h")
print(f"  Solution concentrée        : {m_concentre:>10.2f} kg/h")
print(f"  Concentration cible        : {frac_concentre*100:>10.1f} % massique")

print("\n[3] CRISTALLISATION À 28 °C")
ligne("-")
print(f"  Solubilité C_sat           : {C_sat:>10.3f} g ZnSO4 / g H2O")
print(f"  ZnSO4 dissous (liqueur)    : {m_ZnSO4_dissous:>10.2f} kg/h")
print(f"  Cristaux ZnSO4 anhydre     : {m_ZnSO4_cristallise:>10.2f} kg/h")
print(f"  Liqueur mère totale        : {m_liqueur_mere:>10.2f} kg/h")

print("\n[4] SPLITTER / RECYCLAGE")
ligne("-")
print(f"  Taux de recyclage          : {alpha_recyclage*100:>10.1f} %")
print(f"  Débit de recyclage R       : {R:>10.2f} kg/h")
print(f"  Purge (non recyclée)       : {m_liqueur_mere - R:>10.2f} kg/h")

print("\n[5] PRODUIT COMMERCIAL")
ligne("-")
print(f"  Facteur stœchiométrique    : {facteur:>10.2f}")
print(f"  ZnSO4·7H2O produit         : {m_ZnSO4_cristallise*facteur:>10.2f} kg/h")
print(f"  Rendement cristallisation  : {rendement:>10.1f} %")

print("\n[5] BILAN GLOBAL (VÉRIFICATION)")
ligne("-")
total_entrees = debit_frais + R
total_sorties = m_vapeur + m_ZnSO4_cristallise + m_liqueur_mere
print(f"  Entrée filtrat frais       : {debit_frais:>10.2f} kg/h")
print(f"  Recyclage R                : {R:>10.2f} kg/h")
print(f"  Entrée totale              : {total_entrees:>10.2f} kg/h")
print(f"  Sorties (vapeur+cristaux+liqueur) : {total_sorties:>10.2f} kg/h")
print(f"  Écart                      : {total_sorties - total_entrees:>+10.2f} kg/h")
ligne()
if abs(total_sorties - total_entrees) < 1e-6:
    print("  Bilan matière fermé ")
else:
    print("   Bilan non fermé")
ligne()

# ============================================================
# 5. EXPORT CSV (comparaison)
# ============================================================
os.makedirs("Resultats", exist_ok=True)
csv_path = "Resultats/comparaison_python.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Grandeur", "Unite", "Valeur_Python"])
    writer.writerow(["Debit total traite", "kg/h", f"{debit_total:.2f}"])
    writer.writerow(["Debit de recyclage", "kg/h", f"{R:.2f}"])
    writer.writerow(["Vapeur evaporee", "kg/h", f"{m_vapeur:.2f}"])
    writer.writerow(["Solution concentree", "kg/h", f"{m_concentre:.2f}"])
    writer.writerow(["Cristaux ZnSO4 anhydre", "kg/h", f"{m_ZnSO4_cristallise:.2f}"])
    writer.writerow(["Liqueur mere totale", "kg/h", f"{m_liqueur_mere:.2f}"])
    writer.writerow(["Purge", "kg/h", f"{m_liqueur_mere - R:.2f}"])
    writer.writerow(["Produit ZnSO4-7H2O", "kg/h", f"{m_ZnSO4_cristallise*facteur:.2f}"])
    writer.writerow(["Rendement cristallisation", "%", f"{rendement:.1f}"])
print(f"\nRésultats exportés dans : {csv_path}")