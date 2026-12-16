Résultats et comparaison DWSIM/Python
=====================================

Définition des indicateurs de performance
-----------------------------------------

Pour évaluer et comparer les performances du procédé d'évaporation-cristallisation du sulfate de zinc entre la simulation **DWSIM** et le modèle **Python** sur le scénario nominal (:math:`1\,000{,}00\ \text{kg/h}` de filtrat frais alimenté), les indicateurs suivants sont retenus :

* **Débits caractéristiques des courants** (:math:`\text{kg/h}`) : débit total traité après recyclage, débit de recyclage :math:`R` (taux de recyclage de :math:`90{,}75\ \%`), débit de vapeur d'eau évaporée, débit de liqueur mère totale et débit de purge.
* **Productivité en cristaux anhydres et hydratés** (:math:`\text{kg/h}`) : débit de cristaux anhydres :math:`\text{ZnSO}_4` formés au cristalliseur (``CRY-1``) et débit équivalent de produit commercial heptahydraté :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` (obtenu par un facteur de conversion stœchiométrique de :math:`1{,}78`).
* **Rendement global de cristallisation** (:math:`\eta_{\text{crist}}`, en :math:`\%`) : taux de récupération du sulfate de zinc sous forme cristalline par rapport au flux traité.
* **Puissances thermiques des équipements** (:math:`\text{kW}`) : puissance calorifique requise au réchauffeur/évaporateur (``Heater``) et puissance thermique extraite au cristalliseur (``CRY-1``).

Tableau comparatif du scénario nominal
--------------------------------------

Les résultats numériques issus de la simulation DWSIM et du script Python (``GUI/modele.py``) sont directement importés depuis le fichier ``Resultats/comparaison.csv`` :

.. csv-table:: Comparaison des scénarios DWSIM et Python
   :file: ../Resultats/comparaison.csv
   :header-rows: 1
   :widths: 10 24 8 11 11 10 10 16

Quantification et analyse des écarts
------------------------------------

L'analyse des valeurs du tableau met en évidence un excellent accord sur les bilans matière entre DWSIM et le modèle Python :

* **Conservation de la masse et débits principaux** : sur le débit total traité (:math:`1\,125{,}79\ \text{kg/h}` sous DWSIM contre :math:`1\,124{,}99\ \text{kg/h}` sous Python) et la vapeur évaporée (:math:`724{,}54\ \text{kg/h}` contre :math:`724{,}10\ \text{kg/h}`), les écarts relatifs restent inférieurs à :math:`0{,}07\ \%`.
* **Boucle de recyclage et purge** : le débit de recyclage présente un écart de :math:`0{,}80\ \text{kg/h}` (:math:`0{,}64\ \%`), tandis que le débit de purge est identique dans les deux modèles (:math:`12{,}74\ \text{kg/h}`).
* **Production de cristaux et rendement** : la production de :math:`\text{ZnSO}_4` anhydre diffère de :math:`0{,}51\ \text{kg/h}` (:math:`262{,}65\ \text{kg/h}` sous DWSIM contre :math:`263{,}16\ \text{kg/h}` sous Python, soit :math:`0{,}19\ \%`), ce qui conduit à un écart de :math:`1{,}25\ \text{kg/h}` (:math:`0{,}27\ \%`) sur le produit commercial :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` (:math:`467{,}50\ \text{kg/h}` contre :math:`468{,}75\ \text{kg/h}`) et de :math:`0{,}10` point sur le rendement de cristallisation (:math:`86{,}30\ \%` contre :math:`86{,}40\ \%`).
* **Bilans énergétiques** : les puissances thermiques du réchauffeur (:math:`+109{,}99\ \text{kW}`) et du cristalliseur (:math:`-88{,}99\ \text{kW}`) sont évaluées directement par les bilans enthalpiques de DWSIM et ne sont pas incluses dans le périmètre actuel du script Python.

Causes des écarts et portée de la validation
--------------------------------------------

Les légers écarts résiduels (:math:`\le 0{,}64\ \%` sur l'ensemble des grandeurs matière) proviennent de trois facteurs :

1. **Loi de solubilité et propriétés thermodynamiques** : DWSIM résout l'équilibre solide-liquide à l'aide de sa base de données thermodynamique interne, alors que le script Python utilise une corrélation de solubilité dédiée couplée à un facteur fixe de conversion anhydre/heptahydraté (:math:`1{,}78`).
2. **Solveurs numériques et convergence de boucle** : DWSIM résout la boucle de recyclage (flux 11 et 12) par approximations successives selon un critère de tolérance itératif, tandis que Python applique un partage algébrique direct au splitter (:math:`90{,}75\ \%`).
3. **Précision et arrondis intermédiaires** : propagation des arrondis sur la fraction de recyclage et la composition de la liqueur mère en sortie de ``CRY-1`` (:math:`138{,}61\ \text{kg/h}` contre :math:`137{,}73\ \text{kg/h}`).

**Limite méthodologique :** l'accord numérique inférieur à :math:`1\ \%` entre DWSIM et Python démontre la cohérence mathématique des bilans matière implantés, mais ne constitue pas à lui seul une validation physique expérimentale du procédé en installation réelle.