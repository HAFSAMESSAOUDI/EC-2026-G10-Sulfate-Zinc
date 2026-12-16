Analyse critique et optimisation
================================

Formulation du problème d'optimisation
--------------------------------------

Pour améliorer les performances globales du procédé d'évaporation-cristallisation du sulfate de zinc tout en maîtrisant la dépense énergétique et l'accumulation d'impuretés, l'optimisation s'appuie sur les grandeurs caractéristiques validées dans le modèle :

* **Variables de décision** :
  * Température d'évaporation :math:`T_{\text{evap}}` (en :math:`^\circ\text{C}`) et débit d'eau évaporée :math:`\dot{m}_{\text{vap}}` (en :math:`\text{kg/h}`).
  * Température de cristallisation :math:`T_{\text{crist}}` (en :math:`^\circ\text{C}`).
  * Taux de recyclage de la liqueur mère :math:`\tau_{\text{rec}}` (en :math:`\%`, fixé à :math:`90{,}75\ \%` au point nominal), qui gouverne directement le débit de purge.
* **Contraintes opératoires et thermodynamiques** :
  * Maintien de la température de cristallisation au-dessus du point de congélation de la solution et dans le domaine de stabilité de la phase heptahydratée (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`, soit :math:`T_{\text{crist}} < 39\ ^\circ\text{C}` afin d'éviter la formation de l'hexahydrate :math:`\text{ZnSO}_4 \cdot 6\text{H}_2\text{O}`).
  * Limitation de la concentration en sortie d'évaporateur pour prévenir la cristallisation prématurée et l'encrassement des surfaces d'échange thermique.
  * Conservation d'un débit de purge minimal (:math:`\ge 5\ \%` de la liqueur mère) pour éviter l'accumulation d'impuretés solubles (fer, manganèse, magnésium) dans la boucle fermée.
* **Critères d'évaluation (fonctions objectif)** :
  * Maximisation du rendement global de récupération en :math:`\text{ZnSO}_4` (:math:`\eta_{\text{crist}}`, en :math:`\%`) et de la productivité en produit commercial :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` (en :math:`\text{kg/h}`).
  * Minimisation de la puissance thermique spécifique consommée au réchauffeur/évaporateur (``Heater``, en :math:`\text{kW}`) rapportée à la tonne de cristaux produits.

Méthode et comparaison des scénarios
------------------------------------

L'optimisation est conduite par **analyse paramétrique multivariée** (balayage systématique des paramètres opératoires sous Python / interface ``GUI/app.py`` et vérification sous DWSIM) autour du point nominal (:math:`1\,000{,}00\ \text{kg/h}` de filtrat frais, :math:`\tau_{\text{rec}} = 90{,}75\ \%`, rendement nominal de :math:`86{,}30\ \%` à :math:`86{,}40\ \%`).

.. list-table:: Comparaison qualitative et tendance des scénarios opératoires
   :header-rows: 1
   :widths: 22 26 26 26

   * - Scénario
     - Paramètres modifiés
     - Effet sur la production et le rendement
     - Effet sur l'énergie et la pureté
   * - **Scénario nominal**
     - Débit frais :math:`1\,000\ \text{kg/h}`, :math:`\tau_{\text{rec}} = 90{,}75\ \%`, purge :math:`12{,}74\ \text{kg/h}`
     - :math:`467{,}50` à :math:`468{,}75\ \text{kg/h}` de :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`, :math:`\eta_{\text{crist}} \approx 86{,}35\ \%`
     - Équilibre stable (:math:`+109{,}99\ \text{kW}` au réchauffeur, :math:`-88{,}99\ \text{kW}` au cristalliseur)
   * - **Scénario A : Refroidissement poussé**
     - Diminution de :math:`T_{\text{crist}}` (abaissement de la solubilité résiduelle)
     - Augmentation du rendement de cristallisation (:math:`> 90\ \%`) et baisse de la liqueur mère recyclée
     - Hausse de la charge frigorifique au cristalliseur et risque d'augmentation de la viscosité
   * - **Scénario B : Recyclage élevé**
     - Augmentation de :math:`\tau_{\text{rec}}` vers :math:`95\ \%` (réduction de la purge)
     - Récupération quasi totale du :math:`\text{ZnSO}_4` dissous résiduel
     - Risque d'accumulation des impuretés dissoutes et baisse de pureté des cristaux
   * - **Scénario C : Compromis optimal**
     - Ajustement modéré de :math:`T_{\text{crist}}` combiné à :math:`\tau_{\text{rec}} \in [90\ \%, 92\ \%]`
     - Gain de rendement sans surcharge de la boucle de recyclage
     - Maîtrise de la consommation spécifique et préservation de la pureté commerciale

Compromis énergie / rendement / pureté et sensibilité
-----------------------------------------------------

L'exploitation du procédé repose sur un arbitrage permanent entre trois objectifs antagonistes :

1. **Compromis rendement / énergie** : accroître l'évaporation ou abaisser fortement :math:`T_{\text{crist}}` augmente la fraction cristallisée, mais entraîne une hausse quasi linéaire de la puissance thermique de chauffe (``Heater``) et de refroidissement (``CRY-1``).
2. **Compromis rendement / pureté** : un taux de recyclage très élevé réduit les pertes en zinc à la purge, mais concentre les sels étrangers dans la liqueur mère, favorisant leur co-précipitation ou leur inclusion dans les cristaux de :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`.
3. **Sensibilité paramétrique** : la productivité est particulièrement sensible à la température de cristallisation (via la pente de la courbe de solubilité) et au débit d'eau évaporée, alors que le taux de recyclage agit principalement sur le rendement global du cycle fermé et la taille de la boucle interne.

Limites du modèle, incertitudes et extrapolation industrielle
-------------------------------------------------------------

Plusieurs limites inhérentes à la modélisation actuelle doivent être prises en compte avant toute transposition à l'échelle industrielle :

* **Hypothèses thermodynamiques et cinétiques** : le modèle suppose l'atteinte instantanée de l'équilibre solide-liquide sans prendre en compte la cinétique de nucléation et de croissance cristalline, ni la distribution granulométrique des cristaux (CSD).
* **Incertitudes sur les données** : les corrélations de solubilité et le facteur de conversion stœchiométrique (:math:`1{,}78`) négligent l'effet des ions étrangers présents dans un filtrat industriel réel (lixiviat de blende grillée) sur l'activité chimique et la solubilité effective du sulfate de zinc.
* **Difficultés d'extrapolation industrielle** :
  * **Encrassement (scaling)** : le dépôt de cristaux sur les parois de l'évaporateur et des échangeurs dégrade le coefficient global de transfert thermique au cours du temps.
  * **Séparation solide-liquide** : l'humidité résiduelle retenue dans le gâteau de filtration ou de centrifugation entraîne une fraction de liqueur mère impures, nécessitant une étape de lavage et de séchage contrôlé pour éviter la déshydratation partielle de l'heptahydrate.
  * **Intégration énergétique** : à l'échelle industrielle, la consommation thermique du réchauffeur (:math:`\approx 110\ \text{kW}` pour :math:`1\ \text{t/h}` d'alimentation) doit être réduite par recompression mécanique de vapeur (RMV) ou évaporation multi-effet.