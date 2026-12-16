# Interface graphique

**Outil retenu : Streamlit** (Python). Choix justifié : le modèle de calcul est en Python, Streamlit
n'exige pas de code web, et l'interface se lance en une commande.

## Contenu

| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit (entrées, résultats, graphiques, export CSV) |
| `modele.py` | Modèle de calcul (bilans matière/énergie avec recycle), indépendant de l'interface |
| `test_modele.py` | Tests : le modèle reproduit la simulation DWSIM du cas de base |
| `requirements.txt` | Dépendances |

## Installation et lancement

Depuis la racine du dépôt (Windows, PowerShell) :

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r GUI/requirements.txt
.\.venv\Scripts\python -m streamlit run GUI/app.py
```

L'application s'ouvre sur http://localhost:8501. Tests : `.\.venv\Scripts\python -m pytest GUI`.

## Entrées (unités et plages de validité)

| Entrée | Unité | Plage | Valeur de base |
|---|---|---|---|
| Débit de filtrat frais | kg/h | 10 – 10 000 | 1000 |
| Teneur en ZnSO₄ du filtrat | % massique | 10 – 35 | 26,7 |
| Température d'alimentation | °C | 10 – 60 | 28 |
| Température du flash T | °C | 100 – 140 (brevet : 110–130) | 130 |
| Pression du flash P | kPa | 100 – 400 | 200 |
| ZnSO₄ dans la solution concentrée | % massique | 50 – 85 | 75,84 |
| Température de cristallisation | °C | 15 – 40 (brevet : 28) | 28 |
| Taux de purge des liqueurs mères | % | 1 – 50 | 9,25 |

Contrôles automatiques : T du flash supérieure à la température d'ébullition de l'eau à la pression
choisie ; solution concentrée plus riche que la solubilité (sinon aucun cristal).

## Sorties et interprétation

- **Cristaux** (kg/h) : ZnSO₄ solide, base anhydre (comme DWSIM) ; équivalent heptahydraté indiqué à titre d'information.
- **Récupération globale** : ZnSO₄ cristallisé / ZnSO₄ du filtrat frais (98,4 % au cas de base).
- **Vapeur, purge, recycle** (kg/h) et **tableau complet des flux** (exportable en CSV).
- **Bilans** : écart matière (≈ 0 à la précision machine) ; chaleurs de chauffage et de condensation (kW).
- **Sensibilité** : courbes en faisant varier une entrée sur toute sa plage.
- **Comparaison DWSIM** : écarts du modèle par rapport à la simulation (valable au cas de base).

## Validation (cas de base)

| Grandeur | DWSIM | Modèle | Écart |
|---|---|---|---|
| Cristaux (kg/h) | 262,65 | 262,65 | < 0,01 % |
| Vapeur (kg/h) | 724,53 | 724,53 | < 0,01 % |
| Purge (kg/h) | 12,82 | 12,82 | < 0,01 % |
| Recycle (kg/h) | 125,79 | 125,79 | < 0,01 % |
| Chaleur du condenseur (kW) | 525,47 | 524,6 | 0,2 % |

## Limites à connaître

- Le % de ZnSO₄ en sortie du flash est **calibré sur DWSIM**, pas calculé par un équilibre thermodynamique.
- Solubilité linéaire `Csat = 0,4 + 0,01·(T − 25)` g/g, déduite de DWSIM : valable autour de 28 °C seulement.
- Les cristaux sont de ZnSO₄ anhydre, alors que le brevet produit du ZnSO₄·7H₂O.
- Seule l'étape 6 du brevet est modélisée ; la liqueur mère est recyclée avant le chauffage (dans le brevet : vers la lixiviation).
- Chaleur de chauffage : estimation à Cp constants (≈ 552 kW) ; DWSIM donne ≈ 597 kW d'après les enthalpies de ses flux (écart ≈ 8 %).

## À compléter

Captures d'écran dans `docs/_static/` et scénario de démonstration reproductible : lancer l'application
avec les valeurs par défaut puis varier la température de cristallisation (onglet *Sensibilité*).
Ajouter ici et dans le README principal un lien d'application uniquement si un déploiement fonctionnel existe.
