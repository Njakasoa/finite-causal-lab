# Égalités de la sécante et structure de chaque minimiseur

13 octobre 2026. Lot distinct de G030 ; aucun ancien module modifié.

`GeneralTensorStrictChord.lean` prouve, pour z>1 et tous indices naturels,
que la sécante entière entre k et k+1 touche z^j exactement en ces deux
indices. Une somme de défauts nuls, pondérés par des cellules réelles
non négatives, force donc chaque cellule hors des deux couches à être
nulle. Ni k>0, ni masse de la couche supérieure positive ne sont requis.

`GeneralTensorGHMinimizerEquality.lean` applique cette propriété à un
minimiseur arbitraire du vrai domaine à marges naturelles. Les ensembles
hauts de cardinal r sont choisis indépendamment dans chaque mode à
partir des marges, dont la somme est mq+r. Leur masse est initialement
minorée par H=r(q+1). La valeur du minimum et la racine z>1 viennent de
G030. L'égalité de la borne scalaire impose successivement la somme
totale des incidences TH, chacune des T sommes hautes H, le support k/k+1
et l'égalité entre le test positif construit et la vraie norme.

Le théorème `all_relaxed_minimizers_scalar_structure` suppose uniquement
m,T>=2, q>=1, 0<r<m, la faisabilité de A et norm(A)=relaxedMinimum.
Il ne suppose pas équilibre des marges, support central, symétrie,
connexité, existence d'un maximiseur positif ou stationnarité. Le test
positif est construit par les poids 1,z et sa normalisation lT est
prouvée. Les cellules de A peuvent être nulles. Il ne s'agit pas d'une
stationnarité revendiquée pour un maximiseur arbitraire situé au bord.

Les sources finales et leurs compilations sont archivées par le helper
local ; l'audit du nouveau lot contrôle toutes leurs signatures publiques
et leurs axiomes. Les échecs de développement sont conservés.
