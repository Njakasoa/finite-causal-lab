# Contre-relecture du checker de constantes root

Avis favorable sur `experiments/round53_precision/check.py`, lu en entier.
Version relue, SHA-256 :
`582ed19be22a9fe7331ca48335e804b1076ca041b59142fa96f28699d028c949`.
Rapport root relu, SHA-256 :
`2dae9a595199fad73785cab686c14402b05a9ea9219d40f86558afe5601648bf`.
Le programme n'a pas été modifié ni relancé par cette contre-relecture.

Le calcul de `M=sum i|p_i|5^(i−1)` depuis le polynôme D6 est correct,
ainsi que `Gamma=2025/524288` et l'écriture `epsilon_N=kappa/N^270`.
La valeur exacte consignée est
`M=34296251507158111038224027132235876`.

Le couplage de référence a les 2880 cellules centrales positives, poids
1/540 en couche 1 et 7/900 en couche 2 ; le dénominateur D=2700 convient.
Ses marges de couche sont contrôlées sommet par sommet. Le bloc projeté
45×45 a diagonale quatre. La suppression des dénominateurs est vérifiée
entrée par entrée avant le déterminant Bareiss. Les divisions exactes et
les changements de signe du déterminant sont correctement traités.

Les charges sont bien les populations canoniques D6 avec dénominateur 45.
La résolution complète donne `F=4238/1065`, strictement au-dessus de
l'intervalle exact de E*. Le checker vérifie la divisibilité du dénominateur
réduit par `2025 det(K)`, Hadamard, la non-annulation du polynôme en F et
`|P_E(F)|≥den(F)^−6`, puis la marge annoncée.

La régression singulière de rang un redonne 7/9 par un bloc principal.
Les exemples non PSD et non symétrique isolent correctement les hypothèses
requises par l'argument générique. Ces exemples sont des contrôles de portée,
pas des objets du polytope P. Le code distingue bien ces contrôles finis de
la preuve universelle de NP53. Aucun obstacle n'a été détecté.
