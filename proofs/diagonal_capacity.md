# Coût diagonal : programmes convexes et certificats rationnels

10 octobre 2026. Preuve analytique, outils classiques de convexité et d'entropie.
La dualité géométrique utilisée n'est pas revendiquée comme nouvelle. La
caractérisation appliquée aux simulateurs de ce labo dépend de la forme normale
de `partition_refresh.md`. Aucune formalisation compilée.

## 1. Coût pour une suite de partitions

Fixons r labels utiles, m états et T>=2. Posons N=T-1. Une suite de partitions
P_1,...,P_N de ces labels en au plus m blocs décrit la forme normale. Dans
chaque bloc B de P_t, une loi b_t(i) est choisie. Le rendement du mot constant i
après sa première émission est `R_i=prod_t b_t(i)`. Son poids diagonal est
`a_i R_i`, où a est la distribution du premier label.

Pour des exigences d_i>0, définissons

`C_P(d)=min_b sum_i d_i/prod_t b_t(i)`.                     (C.1)

C'est la masse initiale minimale d'un générateur à masse initiale non normalisée dont les
diagonales dominent d. Pour une loi normalisée, **dominer** d est possible
exactement lorsque C_P(d)<=1 : attribuer d_i/R_i à chaque première émission,
puis distribuer la masse restante arbitrairement. Cela ne garantit pas de
conserver des égalités q_i=d_i après cette redistribution.

L'objectif de (C.1) est convexe en toutes les probabilités b, conjointement.
Chaque terme est log-convexe, donc convexe ; directement, son Hessien est un
multiple positif de `diag(1/b_t^2)+(1/b_t)(1/b_t)^T`. Pour d strictement
positif, l'objectif est strictement convexe sur les coordonnées utiles. Il
tend vers l'infini dès qu'une de ces probabilités tend vers zéro. Le minimum
existe donc à l'intérieur des simplexes et est unique, sauf coordonnées
trivialement fixées par les blocs singletons.

Cette convexité concerne b à P,d fixés. Le choix des partitions et
l'optimisation TV globale ne deviennent pas convexes pour autant.

## 2. Dual entropique exact et récupération du générateur

Pour une loi w sur les r labels, H(w) est l'entropie en logarithmes naturels.
La loi des blocs de P_t est notée P_t#w. Alors

`log C_P(d)=max_w [sum_i w_i log d_i + T H(w)
                                  - sum_t H(P_t#w)]`.    (C.2)

L'objectif dual est concave : sa partie entropique est
`H(w)+sum_t H(label | P_t(label))`. L'entropie conditionnelle est concave en
la loi jointe, ici une fonction linéaire de w. L'ajout de H(w) donne même une
concavité stricte sur le simplexe, donc un unique maximiseur.

Voici une preuve qui justifie aussi la dualité forte. Pour n'importe quels b,w,
la formule variationnelle du logarithme d'une somme donne

`log sum_i d_i/R_i >= sum_i w_i log d_i + H(w)
                                      - sum_t sum_i w_i log b_t(i)`.

Dans chaque bloc, l'inégalité de Gibbs minore l'entropie croisée par
l'entropie conditionnelle. On obtient donc le membre de droite de (C.2)
comme borne inférieure de log C_P(d).

Au minimum primal, posons `v_i=d_i/R_i`, `A=sum_i v_i`. Les multiplicateurs
des contraintes `sum_(i in B)b_t(i)=1` donnent

`b_t(i)=v_i/sum_(j in B)v_j`.

Prendre w_i=v_i/A rend alors égales les deux inégalités précédentes : la
variation logarithmique utilise w proportionnel à v, et chaque loi de bloc
est la loi conditionnelle de w. Cela prouve (C.2), sans échange minimax
supposé. Réciproquement, le maximiseur dual récupère les noyaux par

`b_t(i)=w_i / sum_(j in B_t(i)) w_j`.

Les exigences nulles se traitent en supprimant les labels correspondants,
ou par limite. On ne demande jamais un logarithme de zéro dans un calcul
annoncé comme strictement positif.

## 3. L'ordre temporel se réduit à un histogramme entier

Soit P(r,m) l'ensemble fini des partitions de r labels en au plus m blocs.
Comme les rendements sont des produits, l'ordre des partitions n'intervient
pas dans C. Une suite équivaut donc à un histogramme entier

`c_P>=0`, `sum_(P in P(r,m)) c_P=N`.

Dans (C.2), remplacer la somme temporelle par `sum_P c_P H(P#w)`.
La meilleure capacité au budget m est exactement

`C_*(d)=min_c C_c(d)`.                                    (C.3)

Pour r,m fixés, il y a `binomial(N+B-1,B-1)` histogrammes, où B=|P(r,m)|,
au lieu des B^N suites ordonnées. Cette réduction n'affirme pas une efficacité
uniforme lorsque r,m croissent : B peut être très grand.

Chaque C_P, puis C_*, est positivement homogène et concave en d, puisque
c'est un infimum de fonctions linéaires `sum_i d_i/R_i`. En particulier,
la condition C_*(d)<=1 n'est pas, en général, une contrainte convexe.

## 4. Caractérisation générale de l'optimum TV uniforme

Considérons n labels cibles équiprobables, dont les mots constants ont masse
1/n. Les conventions de mémoire, horloge et observations sont celles de
`partition_refresh.md`. Soit K le plus grand entier dans {1,...,n} tel que

`C_*(1,...,1 sur K labels)<=n`.

Si K=n, l'erreur optimale vaut zéro. Sinon, définissons

`theta_*=max {theta in [0,1] : C_*(1,...,1,theta)<=n}`,

avec K coordonnées égales à un. Alors

`E_(n,m,T)=1-(K+theta_*)/n`.                              (C.4)

En effet, l'optimisation de l'initialisation peut choisir un sommet du sac
à dos : tous les recouvrements diagonaux sauf au plus un sont nuls ou au
plafond. Un optimum ayant moins de K labels pleins ne peut dépasser K/n,
qui est réalisable. Plus de K labels pleins est exclu par définition. Il
reste exactement la capacité de dominer K plafonds et une fraction du
suivant. Les labels ignorés peuvent être retirés, puis réintroduits avec
probabilité d'émission nulle. La normalisation est traitée par domination,
pas par une hypothèse injustifiée d'égalité après remise à l'échelle.

L'existence du maximum en theta découle de la compacité des modèles
stochastiques normalisés à états et horizon fixés. La faisabilité est monotone
en theta. (C.4) donne une énumération finie de partitions, des programmes
convexes pour chaque exigence testée et une recherche scalaire monotone.
Il s'agit d'une caractérisation exacte, pas d'une formule fermée pour tous
n,m,T ni d'un algorithme polynomial dans ces trois paramètres.

## 5. Certificat rationnel d'une borne inférieure globale

Fixons un histogramme et un vecteur dual rationnel `w_i=a_i/L`, où a_i sont
des entiers non négatifs de somme L>0. Dans un bloc B, posons
`A_B=sum_(i in B)a_i`. Si F_c(w,d) désigne l'objectif de (C.2), alors

`exp(L F_c(w,d)) =`
`  [L^L prod_i d_i^a_i prod_(P,B in P) A_B^(c_P A_B)]`
`  / [prod_i a_i^(T a_i)]`.                               (C.5)

Les facteurs d'exposant nul valent un, y compris 0^0 dans cette notation.
Pour d rationnel, (C.5) se compare à n^L par de simples opérations sur
entiers, après multiplication des dénominateurs. Aucun logarithme flottant
n'intervient dans cette vérification.

Pour prouver C_*(d)>n, un certificat peut fournir un vecteur a pour **chaque**
histogramme, avec le membre de (C.5) strictement supérieur à n^L. Le vérificateur
doit reconstruire la liste complète des histogrammes, rejeter les doublons
et les omissions, puis vérifier toutes ces inégalités exactes.

Si `d=(1^K,theta)`, theta rationnel dans (0,1), cette exclusion implique

`E_(n,m,T) > 1-(K+theta)/n`.                              (C.6)

Tout meilleur optimum normalisé aurait, par la saturation du sac à dos,
au moins K labels pleins et le suivant couvert au moins à theta. S'il avait
davantage de labels pleins, il dominerait encore ces exigences. La symétrie
de la cible permet de les renommer dans l'ordre du certificat.

Cette forme de certificat est complète pour les exclusions **strictes** :
si C_*(d)>n, chaque histogramme a une marge strictement positive ; la densité
des poids rationnels et la continuité de l'objectif entropique permettent
d'en trouver un témoin rationnel. Le nombre d'histogrammes est fini.
À égalité C_*(d)=n, une inégalité stricte de ce type ne peut pas suffire.

Un calcul flottant peut proposer les poids, mais seuls (C.5), la complétude
de l'énumération et les lemmes analytiques précédents justifient la borne.
Le vérificateur `certificates/diagonal_capacity.py` met en œuvre cette couche
finie ; il ne constitue pas une formalisation compilée de ces lemmes.
