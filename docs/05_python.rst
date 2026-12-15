Développement et simulation avec Python
=======================================

En complément de la simulation sous DWSIM, un modèle numérique autonome a été développé sous **Python 3.13.7** afin de résoudre les bilans de matière avec recyclage, de vérifier la fermeture exacte des bilans et de générer automatiquement les courbes d'analyse paramétrique[cite: 5, 6].

Architecture du code et dépendances
-----------------------------------

Le dossier ``Python/`` est structuré autour de deux scripts principaux et d'un fichier de dépendances (``Python/requirements.txt``)[cite: 5, 6] :

* ``Python/bilans.py`` : Résout de manière itérative les bilans de matière en régime permanent de l'unité complète (alimentation fraîche, évaporateur, cristalliseur à 28 °C, diviseur/recyclage à 90,75 %), vérifie la fermeture du bilan global et exporte les résultats dans ``Resultats/comparaison_python.csv``[cite: 5].
* ``Python/graphiques.py`` : Exploite la fonction ``bilan(T_crist_C)`` et la bibliothèque ``matplotlib`` pour tracer et sauvegarder les courbes de sensibilité du rendement de cristallisation et du débit de vapeur évaporée dans ``Resultats/graphiques/``[cite: 6].

Installation et exécution
-------------------------

Les scripts ont été exécutés dans l'environnement virtuel du projet à l'aide des commandes suivantes :

.. code-block:: bash

   pip install -r Python/requirements.txt
   python Python/bilans.py
   python Python/graphiques.py

Correspondance entre les équations et l'implémentation
------------------------------------------------------

Le code traduit directement les relations établies au chapitre de modélisation :

* **Solubilité à saturation (``C_sat``) :** Calculée via l'équation polynomiale :math:`C_{\text{sat}}(T) = A + B(T - 298) + C(T - 298)^2` avec :math:`A = 0,4`, :math:`B = 0,01` et :math:`C = 0` (lignes 25–27 de ``bilans.py``).
* **Boucle itérative de recyclage (substitution successive) :** La boucle ``for iteration in range(1000)`` actualise à chaque pas les débits recyclés de soluté et d'eau (:math:`\dot{m}_R = \alpha_{\text{recyclage}} \cdot \dot{m}_{\text{liqueur mère}}`, avec :math:`\alpha_{\text{recyclage}} = 0,9075`) jusqu'à ce que l'écart entre deux itérations successives vérifie le critère de convergence :math:`|R_{\text{new}} - R| < 10^{-6}\text{ kg/h}`.
* **Contrôle de fermeture des bilans :** À l'issue de la convergence, le script compare explicitement la somme des débits entrants (``debit_frais + R``) à la somme des débits sortants (``m_vapeur + m_ZnSO4_cristallise + m_liqueur_mere``) et valide la fermeture si l'écart absolu est inférieur à :math:`10^{-6}\text{ kg/h}`.

Code source du solveur de bilans (``Python/bilans.py``)
-------------------------------------------------------

.. literalinclude:: ../Python/bilans.py
   :language: python
   :linenos:
   :lines: 1-72