Simulation sous DWSIM
=====================

Cette section présente la configuration complète du modèle de simulation réalisé sous **DWSIM**, les choix thermodynamiques effectués, la méthode de convergence ainsi que les résultats du scénario nominal.

Environnement logiciel et configuration générale
------------------------------------------------

* **Logiciel et version :** DWSIM Patreon Edition gratuite, version **10.2.16.0**.
* **Fichier de simulation natif :** ``DWSIM/sulfate_zinc.dwxmz``.
* **Système d'unités retenu :** Température en :math:`^\circ\mathrm{C}`, pression en :math:`\mathrm{bar}`, débits massiques en :math:`\mathrm{kg\,h^{-1}}`, puissances thermiques en :math:`\mathrm{kW}` et granulométrie en :math:`\mu\mathrm{m}`.

Composants et choix du paquet thermodynamique
---------------------------------------------

Composants définis
~~~~~~~~~~~~~~~~~~

* **Eau (:math:`\text{H}_2\text{O}`, Water) :** Solvant.
* **Sulfate de zinc (:math:`\text{ZnSO}_4`, Zinc Sulfate) :** Soluté anhydre.

Modèle thermodynamique et limites
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Paquet thermodynamique sélectionné :** **NRTL** (*Non-Random Two-Liquid*), utilisant les paramètres d'interaction binaire par défaut de la base de données DWSIM pour le couple :math:`\text{H}_2\text{O} / \text{ZnSO}_4`.
* **Justification du choix :** Les modèles électrolytiques avancés (**Electrolyte NRTL** et **Pitzer**) nécessitent une licence payante (*Premium+ DWSIM Patreon subscription*) et sont inaccessibles dans la version gratuite utilisée. Le modèle **NRTL moléculaire** a donc été retenu pour représenter fidèlement la non-idéalité de la phase liquide et l'équilibre liquide-vapeur dans l'évaporateur.
* **Limite et conversion stœchiométrique :** Le modèle NRTL moléculaire ne gère ni la spéciation ionique (:math:`\text{Zn}^{2+}`, :math:`\text{SO}_4^{2-}`) ni la formation directe d'hydrates cristallins. Le solide précipité dans DWSIM est donc du :math:`\text{ZnSO}_4` anhydre (100 % pur). Le débit de produit commercial heptahydraté (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`) est calculé par multiplication par le rapport des masses molaires :

.. math::

   \text{Facteur stœchiométrique} = \frac{M_{\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}}}{M_{\text{ZnSO}_4}} = \frac{287,56}{161,44} \approx 1,78

Paramétrage des opérations unitaires et distinction ELV / ESL
-------------------------------------------------------------

Le flowsheet sépare explicitement l'équilibre liquide-vapeur (évaporation) de l'équilibre solide-liquide (cristallisation) :

.. csv-table:: Spécifications des blocs opératoires dans DWSIM
   :header: "Bloc DWSIM", "Type d'opération", "Spécifications et paramètres opératoires"
   :widths: 22, 25, 53

   "``Filtrat frais``", "Flux d'entrée", ":math:`T = 28\text{ }^\circ\mathrm{C}`, :math:`P = 1,01325\text{ bar}`, :math:`\dot{m} = 1000\text{ kg/h}` (34 % :math:`\text{ZnSO}_4`, 66 % :math:`\text{H}_2\text{O}`)"
   "``MIXER``", "Mélangeur", "Mélange ``Filtrat frais`` + courant recyclé ``12`` vers flux ``11`` (:math:`1125,79\text{ kg/h}`)"
   "``HEATER``", "Réchauffeur", "Mode *Outlet Temperature* : :math:`130\text{ }^\circ\mathrm{C}`, perte de charge :math:`\Delta P = 0\text{ bar}`"
   "``FLASH SEPARATOR``", "Séparateur gaz-liquide", "Équilibre liquide-vapeur (ELV) uniquement ; aucun solide formé"
   "``CRY-1``", "Cristalliseur", "Mode *Cooling* à :math:`28\text{ }^\circ\mathrm{C}` (:math:`301,15\text{ K}`) ; coefficients :math:`A=0,4`, :math:`B=0,01`, :math:`C=0` ; aucune vapeur produite"
   "``SPL-1`` / ``R-1``", "Diviseur et Recyclage", "Séparation de la liqueur mère entre purge et boucle de recyclage (courant ``12``)"

Convergence et résultats du scénario nominal
--------------------------------------------

* **Méthode de résolution :** Solveur séquentiel en régime permanent (*Sequential Steady-State Solver*). La boucle de recyclage ``R-1`` converge en moins d'une seconde avec les tolérances par défaut (*The flowsheet was calculated successfully*).
* **Synthèse des bilans matière et énergie DWSIM :**

.. csv-table:: Résultats du scénario nominal sous DWSIM
   :header: "Grandeur", "Valeur", "Unité", "Observation"
   :widths: 35, 15, 15, 35

   "Débit ``Vapeur d'eau``", "648,50", ":math:`\mathrm{kg\,h^{-1}}`", "Eau évaporée en tête du flash"
   "Débit ``Cristaux`` (:math:`\text{ZnSO}_4` anhydre)", "262,65", ":math:`\mathrm{kg\,h^{-1}}`", "Phase solide pure en sortie de ``CRY-1``"
   "Débit commercial :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`", "467,50", ":math:`\mathrm{kg\,h^{-1}}`", "Après conversion stœchiométrique (:math:`\times 1,78`)"
   "Débit ``liquides mères``", "138,61", ":math:`\mathrm{kg\,h^{-1}}`", "Solution saturée (:math:`C_{\text{sat}} = 0,43\text{ g/g}`)"
   "Rendement de cristallisation ``CRY-1``", "86,3", ":math:`\%`", "Rapport soluté cristallisé / entrée ``CRY-1``"
   "Puissance thermique ``HEATER`` (E4)", "+109,99", ":math:`\mathrm{kW}`", "Apport de chaleur sensible et latente"
   "Puissance thermique ``CRY-1``", "-88,99", ":math:`\mathrm{kW}`", "Chaleur extraite lors du refroidissement"