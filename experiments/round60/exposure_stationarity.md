# Exclusion stationnaire du témoin CT29 redimensionné

Il s'agit d'un contrôle supplémentaire d'un exemple historique, pas d'un
théorème de couverture des optima. Contrat IG/CP de CT29 conservé :
m9,T3,r4,q6mod10 ; les deux couches conservent leurs propres marges.

Prendre le potentiel projeté CT29 divisé par8. Les contrastes
(x,z,u,w)=(1/2,1/8,1/4,3/8) respectent les bornes CO, mais
(y,Y)=(−1/16,−9/16). Le minorant de couche1 est divisé par64.
Ses sept colonnes serrées portent toutes les solutions de transport
optimales pour ce potentiel : toutes les autres colonnes ont un slack
strictement positif. Leurs marges ont rang6 ; l'ensemble des masses est
le segment beta+tD, −1/5≤t≤1/5, extrémités comprises.

Pour une catégorie ALb, définir R_b,j comme la moyenne conditionnelle
de la somme des DEUX autres potentiels, dans la couche j et conditionnellement
à la marque b. Dans la représentation par orbites, elle se calcule par

    R_b,1 = [Σ_c beta_c c_ALb ((c·h)−h_ALb)] / marge_ALb,1.

Le vérificateur Fraction recalcule rang, intervalle et moyennes. Aux deux
extrémités, R_1,1−R_0,1 vaut respectivement−151/512et−157/512.
Cette différence dépend affinement de t : sur toute la face elle est
au plus−151/512.

À un optimum énergétique, le couplage minimise le transport au potentiel
fixé. Puisque x>0, l'échange d'une marque et d'une non-marque AL entre
cellules de la même couche donne R_1,j−R_0,j≤0, comme dans CO/EE57§2.
Les équations de stationnarité de ces deux catégories donnent

    2x = 1 + (4/5)(R_1,1−R_0,1) + (1/5)(R_1,2−R_0,2).

Ici 2x=1, tandis que le membre de droite est au plus1−151/640.
Contradiction, quelle que soit la complétion de couche2 compatible avec
l'optimalité du transport. Aucune masse de la face exposée, même à ses
extrémités, ne permet donc un optimum énergétique à CE potentiel.
Le nombre151/640 borne le défaut de CETTE équation de différence ; ce
n'est pas une borne de distance à tous les potentiels énergétiques.

Cette exclusion explique pourquoi le contre-exemple d'exposition ne
réfute pas la conjecture H0∪H1. Elle ne prouve ni cette conjecture ni
l'exclusion d'autres potentiels hors des deux plans.

Rejeu : python3 -B -m experiments.round60_rectangles.check_scaled_exposure
Preuve analytique et arithmétique exacte distinctes ; aucune formalisation
compilée, aucune nouveauté historique annoncée.
