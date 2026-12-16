Interface graphique et utilisation
==================================

Outil retenu et architecture logicielle
---------------------------------------

Pour rendre le modèle d'évaporation-cristallisation du sulfate de zinc accessible aux utilisateurs sans manipulation directe du code Python, une interface graphique interactive a été développée avec **Streamlit**.

L'application est structurée de manière modulaire dans le répertoire ``GUI/`` :

* ``GUI/app.py`` : gère l'interface utilisateur (barre latérale de saisie, onglets d'affichage, tableaux de bilans, graphiques interactifs et exportation des résultats).
* ``GUI/modele.py`` : regroupe les équations thermodynamiques, les bilans matière et énergie, le calcul de solubilité du :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` ainsi que le dimensionnement des équipements.
* ``GUI/test_modele.py`` : contient les tests unitaires vérifiant la cohérence des bilans et le respect des contraintes physiques.
* ``GUI/requirements.txt`` : liste les bibliothèques Python nécessaires à l'exécution de l'application.

Présentation des écrans et paramètres opératoires
-------------------------------------------------

L'interface s'organise autour d'un panneau latéral de configuration et d'une zone principale dédiée à l'analyse des résultats :

1. **Paramètres d'entrée (barre latérale)** :

   .. list-table:: Paramètres opératoires configurables dans l'interface
      :header-rows: 1
      :widths: 35 15 25 25

      * - Paramètre
        - Unité
        - Plage de validité
        - Valeur nominale
      * - Débit massique d'alimentation (:math:`F`)
        - :math:`\text{kg/h}`
        - :math:`100 - 10\,000`
        - :math:`1\,000`
      * - Fraction massique initiale en :math:`\text{ZnSO}_4` (:math:`w_F`)
        - :math:`\%`
        - :math:`5 - 40`
        - :math:`20`
      * - Température d'alimentation (:math:`T_F`)
        - :math:`^\circ\text{C}`
        - :math:`15 - 60`
        - :math:`25`
      * - Température d'évaporation (:math:`T_{\text{evap}}`)
        - :math:`^\circ\text{C}`
        - :math:`60 - 105`
        - :math:`85`
      * - Température de cristallisation (:math:`T_{\text{crist}}`)
        - :math:`^\circ\text{C}`
        - :math:`10 - 40`
        - :math:`20`
      * - Taux de purge (:math:`\alpha_{\text{purge}}`)
        - :math:`\%`
        - :math:`0 - 20`
        - :math:`5`

2. **Sorties et indicateurs clés** :

   * **Indicateurs de performance** : débit de cristaux produits (:math:`\text{kg/h}`), rendement global de cristallisation (:math:`\%`), débit d'eau évaporée (:math:`\text{kg/h}`) et consommation thermique spécifique (:math:`\text{kWh/t}_{\text{cristaux}}`).
   * **Bilans détaillés par courant** : tableau récapitulatif des débits massiques totaux, concentrations et températures pour chaque flux (alimentation, concentré, vapeur, cristaux, eaux mères recyclées et purge).
   * **Visualisations graphiques** : courbe de solubilité du sulfate de zinc en fonction de la température avec positionnement du point de fonctionnement, et analyse de sensibilité.

3. **Gestion des erreurs et alertes** :

   * **Sous-saturation** : si la concentration en sortie d'évaporateur reste inférieure à la solubilité à :math:`T_{\text{crist}}`, un message d'avertissement signale l'absence de cristallisation et invite à augmenter le taux d'évaporation ou à abaisser :math:`T_{\text{crist}}`.
   * **Cohérence thermique** : une erreur bloquante est affichée si :math:`T_{\text{crist}} \ge T_{\text{evap}}` ou si les bornes physiques des paramètres sont dépassées.

Aperçu de l'interface
---------------------

.. figure:: _static/gui_ecran_principal.png
   :alt: Vue générale de l'interface graphique Streamlit
   :align: center
   :width: 90%

   Vue d'ensemble de l'application Streamlit : panneau de saisie des paramètres et affichage des bilans matière et énergie.

.. note::
   Pensez à placer la capture d'écran nommée ``gui_ecran_principal.png`` dans le dossier ``docs/_static/`` afin qu'elle s'affiche correctement lors de la génération Sphinx.

Installation et lancement local
-------------------------------

L'application nécessite un environnement Python (:math:`\ge 3.9`) disposant des dépendances du projet.

1. **Installation des dépendances** :

   .. code-block:: bash

      pip install -r GUI/requirements.txt

2. **Lancement de l'application depuis la racine du dépôt** :

   .. code-block:: bash

      streamlit run GUI/app.py

   L'interface s'ouvre automatiquement dans le navigateur par défaut à l'adresse locale ``http://localhost:8501``.

3. **Hébergement et déploiement** :

   Streamlit reposant sur un serveur Python actif pour exécuter les calculs à la volée, l'application est conçue pour une exécution locale ou un déploiement sur une plateforme compatible Python (telle que *Streamlit Community Cloud*), distincte de l'hébergement statique GitHub Pages utilisé pour la présente documentation Sphinx.