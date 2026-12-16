Présentation et contexte industriel
===================================

Le présent projet s'inscrit dans le cadre de la valorisation hydrométallurgique de sous-produits industriels riches en zinc en vue de produire un sel métallique à haute valeur ajoutée : le sulfate de zinc heptahydraté (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`).

Sujet attribué
--------------

**Valorisation de résidus métallurgiques en sulfate de zinc : modélisation d’une unité d’évaporation-cristallisation.**

Produit visé et principaux usages
---------------------------------

Le produit final visé est le **sulfate de zinc heptahydraté cristallisé** (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`, masse molaire :math:`287,58\text{ g/mol}`), caractérisé par une teneur théorique en zinc métal de **22,74 %** massique et une solubilité élevée dans l'eau. Ses principaux débouchés industriels couvrent :

* **Agriculture et alimentation animale :** Engrais oligo-élémentaire (correction des carences en zinc des sols) et additif nutritionnel pour le bétail.
* **Industrie chimique et textile :** Coagulant dans la fabrication de la rayonne (viscose), précurseur pour la synthèse du lithopone (pigment blanc) et d'autres sels de zinc.
* **Traitement des eaux et métallurgie :** Agent de flottation sélective dans le traitement des minerais, électrolyte pour la galvanisation (zingage électrolytique) et conservateur du bois.

Matières premières et enjeux industriels
----------------------------------------

Face à l'épuisement progressif des minerais primaires de zinc (blende), le recyclage des déchets zincifères secondaires constitue un enjeu stratégique majeur :

* **Nature des matières premières :** Poussières zincifères issues de la métallurgie du cuivre, du plomb et du zinc, poussières d'aciéries électriques (EAF), cendres de galvanisation à chaud et mattes de zinc, dont la teneur en zinc est ajustée par mélange entre **35 % et 40 %** (valeur nominale de référence : **38,6 %**).
* **Réactifs et co-valorisation d'effluents :** Utilisation d'acide sulfurique (:math:`\text{H}_2\text{SO}_4`) complété par des acides usés industriels (acides de nettoyage d'usines LCD/LED ou solutions de gravure PCB), permettant d'abaisser les coûts d'exploitation tout en traitant simultanément deux flux de déchets.
* **Enjeux environnementaux et économiques :** La récupération sélective des métaux lourds associés (cuivre, plomb, cadmium, fer) évite toute pollution secondaire des sols et des nappes phréatiques, tandis que le recyclage interne des liqueurs mères permet d'atteindre un taux global de réutilisation de l'eau de procédé de **96,3 %** sans rejet d'effluent liquide.

Objectifs quantifiés et périmètre du procédé
--------------------------------------------

Périmètre de l'étude
~~~~~~~~~~~~~~~~~~~~

Bien que la chaîne hydrométallurgique complète comprenne six étapes (préparation des matières, lixiviation neutre, cémentation du cuivre, déferrisation oxydante, cémentation du cadmium et cristallisation), **le périmètre de modélisation de cette étude se concentre spécifiquement sur l'unité terminale d'évaporation-cristallisation** alimentée par la solution de sulfate de zinc purifiée.

Objectifs quantifiés
~~~~~~~~~~~~~~~~~~~~

1. **Spécifications de l'alimentation purifiée :** Concentration en zinc comprise entre **120 et 150 g/L**, avec des teneurs en impuretés (:math:`\text{Cu}`, :math:`\text{Cd}`, :math:`\text{Fe}`, :math:`\text{Pb}`) strictement inférieures à **0,001 g/L** (1 ppm).
2. **Concentration par évaporation :** Porter la solution purifiée à une température de **110 à 130 °C** jusqu'à atteindre une densité comprise entre **53 et 55 °Bé** (degrés Baumé).
3. **Cristallisation sélective :** Refroidir la solution concentrée jusqu'à **28 °C** afin de précipiter sélectivement la phase heptahydratée (:math:`\text{ZnSO}_4 \cdot 7\text{H}_2\text{O}`, stable en dessous de 39 °C) et maximiser le rendement de récupération par essorage centrifuge.
4. **Validation croisée et outils :** Vérifier la cohérence des bilans de matière et d'énergie entre le simulateur de procédés (**DWSIM**) et un modèle numérique autonome (**Python**), puis développer une interface graphique (**GUI**) permettant d'analyser la sensibilité opératoire.

Sources des données et statut des paramètres
--------------------------------------------

Afin de garantir la rigueur scientifique de la modélisation, les paramètres utilisés dans ce rapport sont classés en trois catégories distinctes :

* **Données industrielles réelles (Brevet de référence) :** Les plages opératoires industrielles (teneur initiale en zinc de 38,6 %, composition de la solution purifiée à 120–150 g/L de Zn, température d'évaporation de 110–130 °C, concentration cible de 53–55 °Bé, température finale de cristallisation de 28 °C et taux de recyclage d'eau de 96,3 %) sont issues directement du brevet industriel **CN 112708777 B** (*Jiangxi Ruifeng Environmental Protection Co., Ltd.*, 2022)[cite: 5].
* **Données thermodynamiques et bibliographiques :** Les courbes de solubilité du système binaire :math:`\text{ZnSO}_4 - \text{H}_2\text{O}`, les enthalpies de changement d'état et de cristallisation, les capacités calorifiques ainsi que les paramètres d'interaction du modèle d'activité (NRTL) proviennent de la littérature scientifique de référence (*Perry's Chemical Engineers' Handbook*, *Mullin — Crystallization*) et des bases de données thermodynamiques intégrées à **DWSIM**.
* **Hypothèses pédagogiques de modélisation :** Pour permettre la simulation en régime permanent et la comparaison directe entre DWSIM et Python, les hypothèses simplificatrices suivantes ont été adoptées : alimentation assimilée à un mélange binaire pur :math:`\text{ZnSO}_4 / \text{H}_2\text{O}` (impuretés < 1 ppm négligées), fonctionnement adiabatique des appareils (pertes thermiques vers l'ambiant négligées), atteinte de l'équilibre thermodynamique solide-liquide en sortie du cristalliseur, et efficacité de séparation mécanique fixée sur l'essoreuse centrifuge (taux d'humidité résiduelle des cristaux fixé).