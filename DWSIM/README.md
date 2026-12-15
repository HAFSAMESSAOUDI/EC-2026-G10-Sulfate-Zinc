# Simulation DWSIM  

**Projet :** Valorisation de résidus métallurgiques en sulfate de zinc : modélisation d’une unité d'évaporation-cristallisation.  
**Étudiants :** Machhoud Ilham ; Eddahbi Mariem  
**Encadrante :** Mme Hafsa Messaoudi  
**Fichier natif :** `sulfate_zinc.dwxmz`

---

## 1. Environnement et version

- **Logiciel :** DWSIM Patreon Edition gratuite
- **Version :** DWSIM 10.2.16.0  
- **Unités utilisées dans la simulation :**
  - Température : °C
  - Pression : bar
  - Débit massique : kg/h
  - Puissance : kW
  - Taille des cristaux : µm

---

## 2. Composants et modèle thermodynamique

### Composants
- **Eau (Water, H₂O)** — solvant
- **Sulfate de zinc (Zinc Sulfate, ZnSO₄)** — soluté



### Paquet thermodynamique
- **Modèle sélectionné :** NRTL  
- **Paramètres d'interaction :** valeurs par défaut de la base de données DWSIM pour le binaire H₂O / ZnSO₄.

### Justification et limites du modèle
- Le modèle **Electrolyte NRTL** et le modèle **Pitzer** sont bloqués par une licence Premium+ dans la version gratuite de DWSIM (message d'erreur : *You need a Premium+ DWSIM Patreon subscription*).
- Le modèle **NRTL moléculaire** a donc été choisi pour modéliser l'équilibre liquide-vapeur de l'évaporateur.
- **Limite importante :** NRTL moléculaire ne gère ni la spéciation ionique, ni la précipitation des hydrates. Le solide calculé par DWSIM est du **ZnSO₄ anhydre** (pure à 100 % dans le flux cristaux), et non du **ZnSO₄·7H₂O**.
- **Conversion vers le produit commercial :** le débit de ZnSO₄ anhydre est multiplié par le facteur stœchiométrique **1,78** (masse molaire ZnSO₄·7H₂O / masse molaire ZnSO₄ = 287,56 / 161,44) pour obtenir le débit de produit commercial heptahydraté.

---

## 3. Hypothèses et scénario nominal

### Base de calcul
- **Débit massique d'alimentation (`Filtrat frais`) :** 1000 kg/h
- **Température d'entrée :** 28 °C (plage réelle de sortie de l'étape 5 du brevet)
- **Pression d'entrée :** 1,01325 bar

### Composition de l'alimentation
| Constituant | Fraction massique | Débit (kg/h) |
|---|---|---|
| ZnSO₄ | 0,34 (34 %) | 340 |
| H₂O | 0,66 (66 %) | 660 |

*Justification :* le brevet CN 112708777 B indique une teneur en zinc de **120–150 g/L** dans la solution purifiée. En prenant une moyenne de 135 g/L de Zn et en convertissant via les masses molaires (Zn = 65,38 ; ZnSO₄ = 161,44), on obtient une fraction massique d'environ 34 % de ZnSO₄.

### Conditions opératoires (étape 6 du brevet)
- **Évaporation :** 110–130 °C → **130 °C** retenus dans le Heater.
- **Cristallisation :** **28 °C** (301,15 K), mode Cooling.
- **Concentration visée :** 53–55 °Bé (soit environ 48 % massique de ZnSO₄ avant refroidissement).

---

## 4. Spécifications des équipements

| Bloc | Type | Spécification principale | Valeur |
|---|---|---|---|
| `Filtrat frais` | Flux matière | T, P, débit, composition | 28 °C, 1,01325 bar, 1000 kg/h, 34 % ZnSO₄ |
| `MIXER` | Mélangeur | Mélange alimentation + recyclage | — |
| `11` | Flux matière | Sortie du MIXER | 28 °C, 1,01325 bar, 1125,79 kg/h |
| `HEATER` | Réchauffeur | Mode Outlet Temperature | 130 °C, Pressure Drop = 0 bar |
| `liquide chauffé` | Flux matière | Sortie du HEATER | 130 °C, 1,01325 bar, 1000 kg/h, phase V+L |
| `FLASH SEPARATOR` | Séparateur gaz-liquide | Override Sep. Pressure | 2 bar (ou 1,01325 bar selon version) |
| `Vapeur d'eau` | Flux matière | Sortie vapeur du Flash | 130 °C, 2 bar, ~648,5 kg/h |
| `Solution concentrée` | Flux matière | Sortie liquide du Flash | 130 °C, 2 bar, 351,46 kg/h, 25,96 % molaire ZnSO₄ |
| `CRY-1` | Cristalliseur | Mode Cooling, Operating T | 28 °C (301,15 K) |
| `CRY-1` | Cristalliseur | Soluté / Solvant | Zinc Sulfate / Water |
| `CRY-1` | Cristalliseur | Solubilité A, B, C | 0,4 ; 0,01 ; 0 |
| `Cristaux` | Flux matière | Sortie solide du CRY-1 | 28 °C, 2 bar, 262,65 kg/h, phase S, ZnSO₄ = 1 |
| `liquides mères` | Flux matière | Sortie liquide du CRY-1 | 28 °C, 2 bar, 138,607 kg/h, phase L |
| `SPL-1` | Splitter | Division de la liqueur mère | 1 sortie vers recyclage, 1 vers purge |
| `R-1` | Recycle | Boucle de recyclage | Flux `12` vers MIXER |

---

## 5. Méthode de convergence

- **Mode de résolution :** Sequential (Steady-State Solver).
- **Bloc Recycle :** `R-1` avec tolérances par défaut (convergence atteinte).
- **Statut final :** *The flowsheet was calculated successfully* (message de DWSIM).
- **Nombre d'itérations :** convergence rapide (< 1 s).

---

## 6. Résultats du scénario nominal

### Bilan matière global
| Flux | Débit massique (kg/h) | Remarque |
|---|---|---|
| Entrée `Filtrat frais` | 1000,00 | Alimentation neuve |
| Entrée `11` (après MIXER) | 1125,79 | Alimentation + recyclage |
| Sortie `Vapeur d'eau` | ~648,5 | Eau évaporée |
| Sortie `Cristaux` (ZnSO₄) | **262,65** | Phase solide |
| Sortie `liquides mères` | **138,61** | Liqueur mère |
| **Total sorties** | **~1000** | Bilan cohérent (aux arrondis près) |

### Bilan énergétique
| Bloc | Puissance (kW) | Remarque |
|---|---|---|
| `HEATER` (E4) | **109,99** | Chaleur sensible + latente |
| `FLASH SEPARATOR` (E3) | **-46,66** | Refroidissement/flash |
| `CRY-1` | **-88,99** | Chaleur rejetée par cristallisation |

### Conversion en produit commercial
- **Cristaux ZnSO₄ anhydre :** 262,65 kg/h
- **Produit commercial ZnSO₄·7H₂O :** 262,65 × 1,78 = **467,5 kg/h**
- **Rendement de cristallisation (CRY-1) :** 86,3 %
- **Concentration de saturation :** 0,43 g/g

---

## 7. Distinction Flash liquide-vapeur / Cristallisation solide-liquide

Conformément aux consignes, les deux opérations sont **strictement distinctes** dans le modèle :

1. **FLASH SEPARATOR (V-1)** :
   - **Rôle :** séparer la phase vapeur (eau) de la phase liquide (solution concentrée).
   - **Équilibre modélisé :** liquide-vapeur (ELV) via le modèle NRTL.
   - **Ce bloc ne cristallise pas :** il ne produit aucun solide.

2. **CRY-1 (Crystallizer)** :
   - **Rôle :** faire précipiter le ZnSO₄ solide par refroidissement à 28 °C.
   - **Équilibre modélisé :** solide-liquide (ESL) via l'équation de solubilité `C_sat(T) = A + B(T-298) + C(T-298)²`.
   - **Ce bloc n'évapore pas :** il ne produit aucune vapeur (`Vapor Mass = 0 kg/s`).

> **Conclusion :** le flash concentre la solution, le cristalliseur la solidifie. Ces deux opérations ne sont pas assimilées et sont modélisées par deux blocs différents.

---

## 8. Périmètre de la simulation sous DWSIM

La modélisation du procédé d'évaporation-cristallisation est réalisée sous DWSIM à l'aide de plusieurs opérations unitaires permettant de représenter les principales étapes du procédé industriel.

Les équipements utilisés dans le flowsheet sont présentés dans le tableau suivant :

| Opération unitaire | Équipement DWSIM |
|:---|:---|
| Mélange de l'alimentation fraîche et du recyclage | `MIXER` |
| Chauffage de la solution | `HEATER` |
| Séparation des phases vapeur et liquide | `FLASH SEPARATOR` |
| Cristallisation du sulfate de zinc | `CRY-1` |
| Séparation des cristaux et de la liqueur mère | Sorties de `CRY-1` |
| Recyclage de la liqueur mère | `R-1 / SPL-1` |

---

## 9. Limites et perspectives

1. **Modèle NRTL moléculaire :** ne représente pas la spéciation ionique ni l'hydratation. Le solide est du ZnSO₄ anhydre.
2. **Solubilité :** les coefficients A = 0,4 ; B = 0,01 ; C = 0 sont des approximations. Une régression sur des données expérimentales (Linke, Perry's, ou article de Hoffler et al. 2018) améliorerait la précision.
3. **Intégration énergétique :** un échangeur de chaleur entre le liquide chaud (130 °C) et l'alimentation froide (28 °C) permettrait d'économiser ~60–80 kW. Non simulé dans ce scénario nominal (perspective d'optimisation).
4. **Recyclage :** le taux de recyclage est fixé via `SPL-1`. Une étude de sensibilité (50 %, 70 %, 90 %) est recommandée.
5. **Purge :** une purge de la liqueur mère est nécessaire pour éviter l'accumulation d'impuretés (Cu, Cd, Fe résiduels).

---

## 10. Reproductibilité

Pour reproduire la simulation :
1. Ouvrir DWSIM (version précisée ci-dessus).
2. Ouvrir le fichier `sulfate_zinc.dwxmz`.
3. Vérifier le paquet thermodynamique : NRTL.
4. Vérifier les composés : Water, Zinc Sulfate.
5. Lancer `Solve` (Steady-State Solver, mode Sequential).
6. Comparer les résultats avec `Resultats/comparaison.csv`.