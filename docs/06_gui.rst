Interface graphique et utilisation
==================================

Outil retenu et architecture logicielle
---------------------------------------

Pour rendre le modèle d'évaporation-cristallisation du sulfate de zinc accessible
aux utilisateurs sans manipulation directe du code Python, une application web
interactive a été développée avec **Flask**.

L'application est structurée de manière modulaire dans le répertoire ``GUI/`` :

* ``GUI/app.py`` : serveur Flask et routes de l'application (page d'accueil,
  simulation, résultats, historique).
* ``GUI/static/index.html`` : interface utilisateur (HTML/CSS/JavaScript).
* ``GUI/static/docs/`` : documents du brevet CN 112708777 B (versions française et chinoise).
* ``GUI/static/img/`` : flowsheet DWSIM et graphiques de sensibilité.
* ``GUI/requirements.txt`` : dépendances Python (Flask, etc.).

Présentation des écrans et paramètres opératoires
-------------------------------------------------

L'interface s'organise autour de plusieurs pages accessibles depuis la barre de navigation :

1. **Page d'accueil (landing)** :

   - Présentation du procédé et du brevet CN 112708777 B.
   - Bouton **Commencer** pour accéder à la simulation.
   - Bouton **En savoir plus** pour consulter le procédé et le brevet.

2. **Page Simulation** :

   - Formulaire de saisie des paramètres opératoires (débit, composition,
     températures, pression, solubilité, taux de recyclage).
   - Valeurs par défaut : scénario nominal (1000 kg/h, 26,7 % ZnSO₄,
     130 °C, 28 °C, 2 bar, 90,75 %).
   - Bouton **Lancer le calcul**.

3. **Page Résultats** :

   - Indicateurs de performance : produit ZnSO₄·7H₂O (kg/h), rendement (%),
     vapeur évaporée (kg/h), purge (kg/h), charge thermique (kW).
   - Bilan matière détaillé par flux et vérification de fermeture.
   - Comparaison DWSIM / Python.
   - Graphiques interactifs (rendement vs température, vapeur vs concentration).
   - Export des résultats en CSV et PDF.
   - Historique des calculs de la session.

Aperçu de l'interface
---------------------

.. figure:: _static/gui_ecran_principal.png
   :alt: Vue générale de l'interface graphique Flask
   :align: center
   :width: 90%

   Vue d'ensemble de l'application Flask : page d'accueil et formulaire de saisie.

Installation et lancement local
-------------------------------

L'application nécessite un environnement Python (:math:`\ge 3.9`) disposant des
dépendances du projet.

1. **Installation des dépendances** :

   .. code-block:: bash

      pip install -r GUI/requirements.txt

2. **Lancement de l'application depuis la racine du dépôt** :

   .. code-block:: bash

      python GUI/app.py

   L'interface s'ouvre dans le navigateur à l'adresse locale ``http://localhost:5000``.

3. **Hébergement** :

   L'application Flask nécessite un serveur Python actif pour exécuter les calculs.
   Elle est conçue pour une exécution locale ou un déploiement sur une plateforme
   compatible Python, distincte de l'hébergement statique GitHub Pages utilisé pour
   la documentation Sphinx.