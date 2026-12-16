Conclusion et perspectives
==========================

Bilan des objectifs et principaux résultats chiffrés
----------------------------------------------------

Ce projet a permis de modéliser, simuler et analyser une unité industrielle d'évaporation-cristallisation destinée à valoriser des résidus métallurgiques zincifères en sulfate de zinc heptahydraté (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`).

En réponse aux objectifs initiaux fixés sur la base des conditions industrielles du brevet *CN 112708777 B*, les principaux résultats obtenus sont les suivants :

* **Bilans de matière et productivité :** Pour une alimentation fraîche purifiée de **1000 kg/h** à **28 °C** contenant **34 %** massique de :math:`\text{ZnSO}_4` (soit **340 kg/h** de soluté anhydre), l'étape d'évaporation à **130 °C** élimine **648,5 kg/h** d'eau sous forme vapeur et concentre la solution à **351,46 kg/h**. Le refroidissement à **28 °C** dans le cristalliseur ``CRY-1`` produit **262,65 kg/h** de cristaux anhydres, soit **467,5 kg/h** de sulfate de zinc heptahydraté commercial (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`, facteur stœchiométrique **1,78**), correspondant à un rendement de cristallisation de **86,3 %**.
* **Bilans énergétiques :** Le fonctionnement nominal requiert une puissance de chauffe de **109,99 kW** au niveau du réchauffeur ``HEATER`` et une extraction frigorifique de **-88,99 kW** au cristalliseur ``CRY-1``.
* **Cohérence entre DWSIM et Python :** La comparaison entre la simulation séquentielle sous **DWSIM** (paquet thermodynamique **NRTL**) et le modèle numérique développé en **Python** confirme la conservation des flux et la validité des bilans thermiques et massiques sur l'ensemble de la boucle avec recyclage (``SPL-1`` / ``R-1``).
* **Outil d'aide à la décision :** Le développement d'une interface graphique interactive (**GUI**) permet désormais de tester rapidement l'impact des paramètres opératoires (débit d'alimentation, concentration initiale, température d'évaporation et température finale de cristallisation) sur les performances de l'unité.

Limites identifiées de la modélisation
--------------------------------------

L'analyse critique du modèle met en évidence trois limites principales liées aux contraintes logicielles et aux hypothèses simplificatrices :

1. **Représentation moléculaire anhydre (NRTL) :** Dans l'édition gratuite de DWSIM, les modèles électrolytiques dédiés (*Electrolyte NRTL* et *Pitzer*) ne sont pas accessibles. Le modèle **NRTL moléculaire** retenu ne prend pas en compte la dissociation ionique (:math:`\text{Zn}^{2+}`, :math:`\text{SO}_4^{2-}`) ni l'incorporation directe des sept molécules d'eau de cristallisation, imposant une conversion stœchiométrique *a posteriori* de :math:`\text{ZnSO}_4` vers :math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`.
2. **Loi de solubilité approchée :** La courbe de solubilité utilisée dans le cristalliseur repose sur des coefficients linéaires approchés (:math:`A = 0,4`, :math:`B = 0,01`, :math:`C = 0`), qui ne capturent pas les changements de pente associés aux transitions d'hydrates (:math:`7\text{H}_2\text{O} \leftrightarrow 6\text{H}_2\text{O}` à 39 °C).
3. **Absence d'intégration thermique et d'impuretés traces :** Le scénario nominal fonctionne sans récupération de chaleur interne et assimile la solution purifiée à un mélange binaire pur :math:`\text{ZnSO}_4 - \text{H}_2\text{O}` (impuretés < 1 ppm négligées).

Améliorations réalistes et vérifiables
--------------------------------------

Pour renforcer la précision et l'efficacité énergétique du procédé, trois pistes d'amélioration concrètes et directement vérifiables par simulation sont proposées :

1. **Intégration énergétique par échangeur récupérateur :** Insérer un échangeur liquide-liquide (économiseur) entre la solution concentrée chaude sortant du flash (**130 °C**) et le courant froid issu du mélangeur (**28 °C**) avant l'entrée dans le ``HEATER``. Cette modification permettrait de préchauffer l'alimentation et de réduire la consommation de vapeur vive d'environ **60 à 80 kW** (soit plus de **55 %** d'économie sur le poste de chauffage).
2. **Calibration fine de la courbe de solubilité :** Ajuster par régression polynomiale les paramètres :math:`A, B, C` du bloc ``CRY-1`` sur les données expérimentales de solubilité du système :math:`\text{ZnSO}_4 - \text{H}_2\text{O}` dans le domaine **20–40 °C** (issues de *Perry's Handbook* ou *Mullin*) afin d'améliorer la précision du rendement de cristallisation et du débit de liqueur mère.
3. **Dimensionnement optimal de la purge (``SPL-1``) :** Réaliser une étude de sensibilité sur le ratio de partage du diviseur ``SPL-1`` (entre **5 %** et **20 %** de purge) en intégrant un traceur d'impureté (par exemple :math:`\text{Cd}^{2+}` ou :math:`\text{Fe}^{2+}` à 1 mg/L en entrée) afin de vérifier le seuil d'accumulation en régime permanent.