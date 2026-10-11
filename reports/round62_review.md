# Revue62 — exclusion uniforme79 et contrôle fini distinct

## Conclusion scientifique

PC62.79 exclut les deux signes de la carte79 sous les hypothèses précisées
dans card79_obstruction.md. Les masses nulles et matrices singulières sont
incluses. Les cartes78,218,219 ne sont pas exclues uniformément. Il n'y a
ni preuve d'alignement général, ni nouvelle borne de degré, ni revendication
de nouveauté historique ou de percée majeure.

## Contrôles croisés

Sol6.1Max construit les moments symboliques génériques depuis les comptes
des huit catégories, les marges résolues par élimination rationnelle et
les deux corrections de projection. Huit identités de moments et seize
annulations de directions de masses relient la construction aux formules
utilisées pour les quatre cartes.

Pour79, les marges réduisent s+1 à trois familles entières, avec frontières.
Les256coefficients Bernstein sont non négatifs,248strictement positifs.
Chaque bloc de paramètres contient une ancre strictement positive en
indices de contraste0,0. Cela garantit le signe strict même aux frontières
des paramètres de profil, pour les contrastes stricts du théorème.

Root reconstruit indépendamment ces coefficients depuis la matrice PC52.
L'interpolation exacte utilise des bornes de degré justifiées avant calcul :
864évaluations rationnelles identifient le polynôme entier, ce n'est pas
un test de signe sur grille. Tous les coefficients coïncident et les trois
minima d'ancre sont243/512,163/324 et569/2187. Contre-lecture analytique
favorable : combinaisons de marges, cas entiers d2/d3, facteurs d'échelle
et absence d'inversion contrôlés.

Le résultat fini FCL235 est séparé :120profils CP,480cartes,450marges
impossibles et30exclusions stationnaires. Le second contrôleur reconstruit
les polynômes sans importer les modules historiques ou root, puis vérifie
les35intervalles et cinq points rationnels de couverture. Il vérifie les
congruences CP, les marges et la positivité du déterminant des30cas.

## Erreurs et limites conservées

- Une borne douce manquait dans le premier domaine78. Quatre faux positifs
  exacts sont archivés ; l'élimination symbolique donne la borne corrigée.
- La combinaison G envisagée n'a pas un signe uniforme sur la relaxation.
  Un point rationnel a G=−77/1728, sans être un point-selle admissible.
- Une mauvaise lecture root du coefficient de la borne ST a été corrigée
  avant tout calcul ; elle n'entre dans aucun certificat.
- L'exclusion d'une frontière au seul motif d'une masse nulle n'a pas été
  retenue : les deux familles d3 sont effectivement traitées dans la preuve.

Aucune formalisation compilée. L'audit de textes primaires antérieur reste
limité à son périmètre ; aucune priorité extérieure nouvelle n'est déduite.
La validation du raccord global est consignée séparément dans
reports/round62_validation.json après le gel des livrables.
