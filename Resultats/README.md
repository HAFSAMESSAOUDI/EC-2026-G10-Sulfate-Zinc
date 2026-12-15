# Résultats et comparaison  

## Base commune DWSIM / Python
- Alimentation : 1000 kg/h, 26,7 % massique ZnSO4, 73,3 % H2O
- Température d'alimentation : 28 °C
- Pression : 1,01325 bar
- Évaporation : 130 °C et 2 bar dans DWSIM ; concentration cible 76 % massique reprise dans Python comme paramètre d'alignement
- Cristallisation : 28 °C
- Solubilité : A = 0,4 ; B = 0,01 ; C = 0
- Taux de recyclage : 90,75 % de la liqueur mère

## Fichiers
- `comparaison.csv` : tableau comparatif DWSIM vs Python
- `graphiques/rendement_vs_temperature.png` : sensibilité du rendement à la température
- `graphiques/vapeur_vs_concentration.png` : sensibilité de la vapeur à la concentration

## Définition de l'écart relatif
`ecart_relatif_pct = |valeur_DWSIM - valeur_Python| / |valeur_DWSIM| × 100`
Lorsque la valeur DWSIM est nulle, l'écart absolu est utilisé.

## Interprétation
- Tous les débits massiques sont alignés à moins de 1 % entre DWSIM et Python.
- Le débit total traité (1125,79 vs 1124,99 kg/h), la vapeur (724,54 vs 724,10 kg/h), les cristaux (262,65 vs 263,16 kg/h) et la liqueur mère (138,61 vs 137,73 kg/h) sont cohérents.
- L'écart résiduel (< 1 %) provient des tolérances de convergence de la boucle de recyclage et de l'arrondi des coefficients de solubilité.
- Le bilan énergétique (chaleur Heater et CRY-1) n'est pas modélisé en Python : c'est une limite du modèle de bilan simplifié.

## Graphiques

![Rendement vs température](graphiques/rendement_vs_temperature.png)

![Vapeur vs concentration](graphiques/vapeur_vs_concentration.png)