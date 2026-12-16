Reproduction du travail
=======================

Environnement et versions logicielles
-------------------------------------

Pour reproduire intégralement les simulations, les calculs et la documentation du projet **EC-2026-G10-Sulfate-Zinc**, les outils et fichiers suivants sont requis :

* **Système et langage** : Python 3.10 ou supérieur (environnement virtuel ``.venv``).
* **Simulateur de procédés** : DWSIM (v8.x ou supérieure) pour l'exécution du schéma de procédé dans ``DWSIM/``.
* **Bibliothèques Python** :
  * Interface graphique et calcul scientifique : ``streamlit``, ``numpy``, ``pandas``, ``matplotlib`` (listés dans ``GUI/requirements.txt``).
  * Documentation technique : ``sphinx``, ``sphinx-rtd-theme`` (listés dans ``docs/requirements.txt``).
* **Fichiers d'entrée et paramètres de référence** :
  * Modèle de simulation : fichiers du répertoire ``DWSIM/``.
  * Moteur de calcul et tests : ``GUI/modele.py``, ``GUI/app.py`` et ``GUI/test_modele.py``.
  * Données de comparaison : ``Resultats/comparaison.csv`` (base nominale : débit d'alimentation frais de :math:`1\,000{,}00\ \text{kg/h}`, taux de recyclage de :math:`90{,}75\ \%`).

Installation des dépendances
----------------------------

Après avoir cloné le dépôt et ouvert un terminal à la racine du projet :

.. code-block:: powershell

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r GUI/requirements.txt
   pip install -r docs/requirements.txt

Ordre séquentiel des étapes de reproduction
-------------------------------------------

L'étude complète se reproduit en suivant strictement les cinq étapes ci-dessous :

1. **Ouverture et résolution du fichier DWSIM** :
   Ouvrir le logiciel **DWSIM**, charger le fichier de simulation situé dans ``DWSIM/`` et lancer le calcul (*Solve Flowsheet*) pour obtenir les débits des courants et puissances thermiques de référence (``Heater`` : :math:`109{,}99\ \text{kW}`, ``CRY-1`` : :math:`-88{,}99\ \text{kW}`).

2. **Exécution du modèle Python et des tests unitaires** :
   Vérifier la validité des bilans matière et de la loi de solubilité implantés dans ``GUI/modele.py`` :

   .. code-block:: powershell

      pytest GUI/test_modele.py

3. **Génération et vérification des résultats comparatifs** :
   Exécuter le scénario nominal (:math:`1\,000{,}00\ \text{kg/h}` d'alimentation) et vérifier les valeurs consolidées dans ``Resultats/comparaison.csv`` (production de :math:`467{,}50\ \text{kg/h}` de :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` sous DWSIM contre :math:`468{,}75\ \text{kg/h}` sous Python, soit un écart relatif de :math:`0{,}27\ \%`).

4. **Lancement de l'interface graphique (GUI)** :
   Démarrer l'application interactive Streamlit pour explorer les scénarios paramétriques et exporter les bilans :

   .. code-block:: powershell

      streamlit run GUI/app.py

5. **Construction de la documentation Sphinx** :
   Générer le site HTML complet dans ``docs/_build/`` à partir des 11 chapitres ``.rst`` :

   .. code-block:: powershell

      sphinx-build -b html docs docs/_build

Auteurs, répartition du travail et traçabilité Git
--------------------------------------------------

Le projet a été réalisé par le groupe **G10** sur le dépôt GitHub ``HAFSAMESSAOUDI/EC-2026-G10-Sulfate-Zinc`` :

* **Hafsa Messaoudi (``HAFSAMESSAOUDI``)** : coordination du dépôt principal, modélisation et simulation sous DWSIM, consolidation des résultats comparatifs dans ``Resultats/comparaison.csv``.
* **Mariem Eddahbi (``mariemeddahbi``)** : développement du modèle Python et de l'application interactive Streamlit (``GUI/``), rédaction et structuration des chapitres de la documentation Sphinx (``docs/01_contexte.rst`` à ``docs/11_reproductibilite.rst``).
* **Membres du groupe G10** : modélisation thermodynamique, analyse critique et préparation du support de soutenance (``Presentation/``).

**Traçabilité des versions :** les résultats présentés dans la documentation correspondent à l'état du dépôt sur la branche ``main`` et la branche de développement ``mar-eddahbi`` (Pull Request ``#3``, commit de référence ``4f54149`` et suivants).