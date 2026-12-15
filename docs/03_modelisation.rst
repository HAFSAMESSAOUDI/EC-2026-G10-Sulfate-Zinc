Modélisation mathématique et thermodynamique
============================================

Hypothèses, régime de fonctionnement et conditions aux limites
--------------------------------------------------------------

Régime et hypothèses de modélisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La modélisation de l'unité d'évaporation-cristallisation repose sur les hypothèses suivantes :

* **Régime permanent (stationnaire) :** Aucune accumulation de matière ni d'énergie n'a lieu dans les équipements (:math:`\frac{dM}{dt} = 0` et :math:`\frac{dU}{dt} = 0`).
* **Système binaire purifié :** L'alimentation purifiée issue de l'étape de cémentation au zinc (impuretés :math:`\text{Cu}`, :math:`\text{Cd}`, :math:`\text{Fe}`, :math:`\text{Pb} < 0,001\text{ g/L}`) est assimilée à un mélange binaire eau (:math:`\text{H}_2\text{O}`) / sulfate de zinc (:math:`\text{ZnSO}_4`).
* **Pertes thermiques négligées :** Les équipements (mélangeur, flash, cristalliseur) sont supposés parfaitement calorifugés vis-à-vis du milieu extérieur.
* **Atteinte de l'équilibre thermodynamique :** L'équilibre liquide-vapeur (ELV) est atteint dans le séparateur flash à :math:`130\text{ }^\circ\text{C}`, et l'équilibre solide-liquide (ESL) est atteint en sortie du cristalliseur à :math:`28\text{ }^\circ\text{C}`.
* **Séparation mécanique parfaite :** La vapeur sortant du flash est exempte de gouttelettes entraînées (100 % :math:`\text{H}_2\text{O}`), et les cristaux recueillis sont exempts de liqueur mère adhérente.

Variables et conditions aux limites (Scénario nominal)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les principales variables du modèle et leurs conditions aux limites sont définies ci-dessous :

.. csv-table:: Variables et conditions aux limites du système
   :header: "Symbole", "Signification", "Unité", "Valeur nominale"
   :widths: 15, 45, 15, 25

   ":math:`\dot{m}_F`", "Débit massique d'alimentation fraîche (``Filtrat frais``)", ":math:`\mathrm{kg\,h^{-1}}`", "1000,00"
   ":math:`w_F`", "Fraction massique de :math:`\text{ZnSO}_4` dans l'alimentation", ":math:`-`", "0,34 (34 %)"
   ":math:`T_F, P_F`", "Température et pression de l'alimentation", ":math:`^\circ\mathrm{C} / \mathrm{bar}`", "28,0 / 1,01325"
   ":math:`T_{\text{évap}}`", "Température de consigne du réchauffeur ``HEATER``", ":math:`^\circ\mathrm{C}`", "130,0"
   ":math:`T_{\text{crist}}`", "Température de consigne du cristalliseur ``CRY-1``", ":math:`^\circ\mathrm{C}`", "28,0 (301,15 K)"
   ":math:`\dot{m}_V`", "Débit massique de vapeur d'eau évaporée", ":math:`\mathrm{kg\,h^{-1}}`", "648,50"
   ":math:`\dot{m}_C`", "Débit massique de cristaux anhydres :math:`\text{ZnSO}_4`", ":math:`\mathrm{kg\,h^{-1}}`", "262,65"
   ":math:`\dot{m}_{C,\text{hyd}}`", "Débit massique de produit commercial :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`", ":math:`\mathrm{kg\,h^{-1}}`", "467,50"

Bilans de matière et d'énergie
------------------------------

Bilans de matière
~~~~~~~~~~~~~~~~~

En régime stationnaire, le bilan global de matière autour de l'unité complète (alimentation fraîche :math:`F`, vapeur évaporée :math:`V`, cristaux produits :math:`C` et purge de liqueur mère :math:`P_{\text{purge}}`) s'écrit :

.. math::
   :label: bilan_global

   \dot{m}_F - \left(\dot{m}_V + \dot{m}_C + \dot{m}_{\text{purge}}\right) = 0

Au niveau du mélangeur ``MIXER``, l'alimentation fraîche se combine avec le courant de recyclage :math:`\dot{m}_R` (courant ``12``) :

.. math::
   :label: bilan_melangeur

   \dot{m}_{11} = \dot{m}_F + \dot{m}_R

.. math::
   :label: bilan_solute_melangeur

   \dot{m}_{11} \cdot w_{11} = \dot{m}_F \cdot w_F + \dot{m}_R \cdot w_L(T_{\text{crist}})

Dans la section d'évaporation (``HEATER`` + ``FLASH SEPARATOR``), l'eau pure est partiellement vaporisée (:math:`\dot{m}_V`), concentrant la phase liquide (:math:`\dot{m}_{\text{conc}}`) :

.. math::
   :label: bilan_flash

   \dot{m}_{11} = \dot{m}_V + \dot{m}_{\text{conc}} \quad \text{et} \quad \dot{m}_{11} \cdot w_{11} = \dot{m}_{\text{conc}} \cdot w_{\text{conc}}

Au sein du cristalliseur ``CRY-1``, la solution concentrée se partage entre les cristaux précipités (:math:`\dot{m}_C`) et la liqueur mère saturée (:math:`\dot{m}_{LM}`) :

.. math::
   :label: bilan_crist

   \dot{m}_{\text{conc}} = \dot{m}_C + \dot{m}_{LM}

Le rendement de cristallisation :math:`\eta_{\text{crist}}` est défini par le rapport entre la masse de soluté cristallisé et la masse de soluté entrant dans le cristalliseur :

.. math::
   :label: rendement_crist

   \eta_{\text{crist}} = \frac{\dot{m}_C}{\dot{m}_{\text{conc}} \cdot w_{\text{conc}}} \times 100

Bilans énergétiques
~~~~~~~~~~~~~~~~~~~

* **Puissance thermique apportée au réchauffeur (``HEATER``) :**

.. math::
   :label: bilan_energie_heater

   \dot{Q}_{\text{heater}} = \dot{m}_V \cdot H_V(T_{\text{évap}}) + \dot{m}_{\text{conc}} \cdot h_{\text{conc}}(T_{\text{évap}}) - \dot{m}_{11} \cdot h_{11}(T_{11})

* **Puissance thermique rejetée au cristalliseur (``CRY-1``) :**

.. math::
   :label: bilan_energie_cry

   \dot{Q}_{\text{cry}} = \dot{m}_C \cdot h_C(T_{\text{crist}}) + \dot{m}_{LM} \cdot h_{LM}(T_{\text{crist}}) - \dot{m}_{\text{conc}} \cdot h_{\text{conc}}(T_{\text{évap}})

L'équation :eq:`bilan_global` traduit la conservation globale de la masse, tandis que les relations :eq:`bilan_energie_heater` et :eq:`bilan_energie_cry` permettent de dimensionner respectivement les utilités chaude et froide.

Thermodynamique et cristallisation
----------------------------------

Équilibre liquide-vapeur (Modèle d'activité NRTL)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Dans l'évaporateur, la forte concentration en sulfate de zinc élève la température d'ébullition de la solution (ébullioscopie). L'équilibre liquide-vapeur de l'eau est régi par l'égalité des fugacités :

.. math::
   :label: elv_nrtl

   y_{\text{H}_2\text{O}} \cdot P = x_{\text{H}_2\text{O}} \cdot \gamma_{\text{H}_2\text{O}}(x, T) \cdot P_{\text{H}_2\text{O}}^{\text{sat}}(T)

Le coefficient d'activité :math:`\gamma_i` est calculé par le modèle **NRTL** (*Non-Random Two-Liquid*, Renon & Prausnitz, 1968), disponible nativement dans DWSIM :

.. math::
   :label: equation_nrtl

   \ln \gamma_i = \frac{\sum_j \tau_{ji} G_{ji} x_j}{\sum_k G_{ki} x_k} + \sum_j \frac{x_j G_{ij}}{\sum_k G_{kj} x_k} \left( \tau_{ij} - \frac{\sum_m x_m \tau_{mj} G_{mj}}{\sum_k G_{kj} x_k} \right)

avec :math:`G_{ij} = \exp(-\alpha_{ij} \tau_{ij})`.

Solubilité, sursaturation et hydrates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Loi de solubilité :** Dans le bloc ``CRY-1`` de DWSIM, la concentration massique à saturation :math:`C_{\text{sat}}(T)` (en :math:`\mathrm{g\text{ ZnSO}_4 / g\text{ solvant}}`) est modélisée par la corrélation polynomiale en fonction de la température :math:`T` (en :math:`\mathrm{K}`) :

.. math::
   :label: solubilite_cry

   C_{\text{sat}}(T) = A + B \cdot (T - 298) + C \cdot (T - 298)^2

avec les paramètres retenus dans la simulation : :math:`A = 0,4`, :math:`B = 0,01\text{ K}^{-1}` et :math:`C = 0\text{ K}^{-2}`, donnant à :math:`T = 301,15\text{ K}` (:math:`28\text{ }^\circ\text{C}`) une solubilité :math:`C_{\text{sat}} \approx 0,43\text{ g/g}`.

* **Sursaturation motrice :** La cristallisation par refroidissement est pilotée par la sursaturation relative :math:`\sigma` :

.. math::
   :label: sursaturation

   \sigma = \frac{C - C_{\text{sat}}(T)}{C_{\text{sat}}(T)}

Lorsque :math:`\sigma > 0` lors du refroidissement de :math:`130\text{ }^\circ\text{C}` à :math:`28\text{ }^\circ\text{C}`, la nucléation et la croissance cristalline consomment l'excès de soluté jusqu'au retour à la courbe d'équilibre (:math:`\sigma \to 0`). Dans cette étude thermodynamique d'équilibre, la cinétique de croissance et la distribution granulométrique (taille moyenne en :math:`\mu\mathrm{m}`) ne modifient pas le bilan massique stationnaire.

* **Stabilité des hydrates et facteur stœchiométrique :** Selon le diagramme de phases :math:`\text{ZnSO}_4 - \text{H}_2\text{O}` (Perry & Green, 2019), la phase cristalline thermodynamiquement stable en dessous de :math:`39\text{ }^\circ\text{C}` est l'heptahydrate :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}` (au-delà de :math:`39\text{ }^\circ\text{C}` apparaît l'hexahydrate, puis le monohydrate au-dessus de :math:`70\text{ }^\circ\text{C}`). Le modèle NRTL moléculaire précipitant du :math:`\text{ZnSO}_4` anhydre, le débit de cristaux commerciaux hydratés est obtenu par conversion stœchiométrique :

.. math::
   :label: conversion_hydrate

   \dot{m}_{C,\text{hyd}} = \dot{m}_C \times \frac{M_{\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}}}{M_{\text{ZnSO}_4}} = \dot{m}_C \times \frac{287,56}{161,44} \approx 1,781 \cdot \dot{m}_C