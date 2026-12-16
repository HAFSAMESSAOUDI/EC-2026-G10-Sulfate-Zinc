Étapes de production et PFD
===========================

Cette section décrit l'architecture de l'unité d'évaporation-cristallisation modélisée sous **DWSIM**, les opérations unitaires mises en œuvre, la boucle de recyclage de la liqueur mère ainsi que les utilités thermiques associées.

Description des opérations unitaires et des utilités
----------------------------------------------------

L'unité de concentration et de cristallisation du sulfate de zinc comprend les opérations suivantes :

1. **Mélange initial (``MIXER``) :**
   Assure le mélange entre l'alimentation neuve purifiée (courant ``Filtrat frais``, **1000 kg/h** à **28 °C**, 34 % massique en :math:`\text{ZnSO}_4`) et le courant de liqueur mère recyclée (courant ``12``) pour former le flux d'alimentation de la section thermique (courant ``11``, **1125,79 kg/h**).

2. **Chauffage et vaporisation partielle (``HEATER``) :**
   Élève la température du mélange liquide jusqu'à **130 °C** à pression constante (**1,01325 bar**, perte de charge nulle), générant un mélange diphasique vapeur-liquide (courant ``liquide chauffé``).
   
   * *Utilité chaude :* Vapeur de chauffe apportant une puissance thermique nominale de **109,99 kW** (chaleur sensible et chaleur latente de vaporisation).

3. **Séparation liquide-vapeur (``FLASH SEPARATOR`` / ``V-1``) :**
   Sépare adiabatiquement ou avec ajustement de pression la phase vapeur d'eau (courant ``Vapeur d'eau``, **~648,5 kg/h**) de la solution saline concentrée (courant ``Solution concentrée``, **351,46 kg/h** à 25,96 % molaire de :math:`\text{ZnSO}_4`). Cette étape assure exclusivement l'équilibre liquide-vapeur (ELV) sans formation de phase solide.

4. **Cristallisation par refroidissement (``CRY-1``) :**
   Refroidit la solution concentrée jusqu'à la température de consigne de **28 °C** (301,15 K), provoquant la précipitation sélective des cristaux de sulfate de zinc (courant ``Cristaux``, **262,65 kg/h** de :math:`\text{ZnSO}_4` anhydre dans le modèle DWSIM, correspondant à **467,5 kg/h** de produit commercial heptahydraté :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` après conversion stœchiométrique par le facteur 1,78).
   
   * *Utilité froide :* Eau de refroidissement extrayant une puissance thermique de **-88,99 kW** (chaleur sensible de refroidissement et enthalpie de cristallisation).

5. **Séparation solide-liquide et boucle de recyclage (``SPL-1`` et ``R-1``) :**
   À la sortie du cristalliseur, la suspension est séparée en un flux de cristaux (``Cristaux``) et une liqueur mère saturée (courant ``liquides mères``, **138,61 kg/h**). Le diviseur ``SPL-1`` dirige une fraction vers la purge (afin d'éviter l'accumulation d'impuretés résiduelles) et renvoie le flux principal via le bloc de recyclage ``R-1`` (courant ``12``) en tête du mélangeur ``MIXER``.

Schéma de procédé (PFD)
-----------------------

.. note::
   **Action requise avant publication finale :** Exporter la capture du flowsheet depuis DWSIM (ou un schéma vectoriel éditable) au format ``pfd.png`` ou ``pfd.svg`` dans le dossier ``docs/_static/``, puis décommenter la directive ``figure`` ci-dessous.

.. .. figure:: _static/pfd.png
..    :alt: Schéma du procédé DWSIM et repères des courants
..    :width: 100%
..
..    PFD du scénario nominal étudié sous DWSIM (fichier ``sulfate_zinc.dwxmz``).

Tableau récapitulatif des courants (Scénario nominal DWSIM)
-----------------------------------------------------------

Le tableau suivant synthétise les propriétés thermodynamiques et les débits des principaux courants du flowsheet DWSIM :

.. csv-table:: Bilan des courants du procédé d'évaporation-cristallisation
   :header: "Courant", "Rôle", "Débit (kg/h)", "T (°C)", "P (bar)", "État physique", "Composition principale"
   :widths: 16, 20, 12, 10, 10, 14, 18

   "``Filtrat frais``", "Alimentation neuve", "1000,00", "28,0", "1,013", "Liquide", "34 % ZnSO₄ / 66 % H₂O (mass.)"
   "``11``", "Sortie mélangeur MIXER", "1125,79", "28,0", "1,013", "Liquide", "Solution mélangée"
   "``liquide chauffé``", "Sortie réchauffeur HEATER", "1125,79", "130,0", "1,013", "Diphasique (V+L)", "Mélange vapeur-liquide"
   "``Vapeur d'eau``", "Vapeur tête Flash", "648,50", "130,0", "2,000", "Vapeur", "100 % H₂O"
   "``Solution concentrée``", "Liquide fond Flash", "351,46", "130,0", "2,000", "Liquide", "25,96 % mol. ZnSO₄"
   "``Cristaux``", "Produit solide CRY-1", "262,65", "28,0", "2,000", "Solide (S)", "100 % ZnSO₄ (467,5 kg/h heptahydrate)"
   "``liquides mères``", "Liqueur mère CRY-1", "138,61", "28,0", "2,000", "Liquide (L)", "Solution saturée à 28 °C"
   "``12``", "Recyclage vers MIXER", "125,79", "28,0", "1,013", "Liquide (L)", "Liqueur mère recyclée"