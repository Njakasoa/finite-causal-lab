# À horizon suffisamment long, les partitions optimales sont en étoile

10 octobre 2026. Preuve analytique relue en interne ; nouveauté non établie.
Le résultat dépend de la forme normale à partitions de `partition_refresh.md`
et du programme linéaire d'initialisation de `diagonal_capacity.md`. Les outils
utilisés sont AM-GM, Hölder et concavité. Aucune formalisation compilée.

## 1. Énoncé et conventions

Fixons deux entiers 1<=m<n. La source émet T=N+1 copies d'un label uniforme
parmi n labels. Le simulateur possède au plus m états persistants, des noyaux
à émissions sur transitions dépendants du temps, une horloge externe et
aucune graine persistante gratuite. Notons son erreur TV optimale E_(n,m,N+1).
Posons

`b=log(n/m)>0`, `B=m*b`,
`F_N=(1-m/n)-E_(n,m,N+1)`.

**Théorème.** Il existe N_0(n,m) tel que pour tout N>=N_0 :

1. Un optimum possède exactement m diagonales au plafond 1/n, une diagonale
   partielle positive, et aucune autre diagonale utile.
2. Il existe un optimum en forme normale où chaque coupure confond seulement
   le label partiel avec un des m labels pleins. Les autres labels sont des
   singletons. Les nombres de rencontres avec les m labels pleins diffèrent
   d'au plus un.
3. Le gain au-delà de la mémorisation exacte de m labels satisfait

`F_N ~ [b*exp(-1-B/2)/N]*(B/N)^N`.                        (LH.1)

En particulier

`log F_N = -N*log N + N*log B - log N + log b - 1 - B/2 + o(1)`.
                                                                    (LH.2)

L'énoncé 2 porte sur l'existence d'un optimum de cette forme. Il ne dit pas
que tout noyau optimal initial, avant réduction, possède cette structure.
Les seuils dépendent de n,m ; aucun seuil uniforme indépendant de ces
paramètres n'est revendiqué.

## 2. Réduction aux paires et budget des rencontres entre labels pleins

La borne entropique interdit m+1 diagonales pleines dès que

`(m+1)^(m+1)*4^N > n^(m+1)`.                             (LH.3)

Un modèle en étoile réalise toujours un recouvrement strictement supérieur
à m/n à horizon fini : donner aux m labels pleins des rendements assez proches
de un laisse une masse initiale positive au label partiel, dont le rendement
reste positif. Le programme linéaire d'initialisation fournit donc, sous
(LH.3), exactement m diagonales pleines et une partielle positive.

Restreindre les partitions aux m+1 labels utiles. Raffiner chaque partition
jusqu'à obtenir une paire et m-1 singletons ne diminue aucune diagonale :
conditionner chaque loi de bloc sur ses sous-blocs augmente les probabilités
utiles ; un sous-bloc de masse nulle peut recevoir une loi normalisée arbitraire.
Les diagonales utiles sont positives, donc aucun de leurs rendements ne
s'annule. Cette opération reste dans le budget de m états.

Pour le label plein i, soit R_i le rendement après la première émission et
x_i=-log R_i. Sa masse initiale minimale est 1/(n R_i). Par normalisation,

`sum_(i=1)^m 1/R_i <= n`,
`sum_(i=1)^m x_i <= m*log(n/m)=B`.                       (LH.4)

La seconde inégalité découle de AM-GM appliquée aux exp(x_i).

Soit J le nombre de coupures où la paire contient deux labels pleins. À une
telle coupure, leurs probabilités sont p et 1-p : la contribution à la somme
des x_i est au moins log 4. Aux L=N-J autres coupures, la paire contient le
label partiel et un label plein. Écrivons rho_t la probabilité partielle,
et 1-rho_t la probabilité pleine. Puisque -log(1-rho_t)>=rho_t,

`sum_(t=1)^L rho_t <= B-J*log 4`.                        (LH.5)

La diagonale partielle vaut F=a_rare*prod_t rho_t, avec a_rare<=1. Pour L>0,

`F <= [(B-J*log 4)/(N-J)]^(N-J)`.                        (LH.6)

Seuls un nombre fini de J sont possibles à n,m fixés.

## 3. Une borne plus précise et un critère fini certifiable

AM-GM dans (LH.4) donne aussi

`prod_(i=1)^m R_i >= (m/n)^m`.

Lorsque F>0, la masse initiale rare est positive : la première inégalité de
(LH.4) est même stricte. Le produit ci-dessus est alors strictement supérieur
à (m/n)^m. Cela impose c_J<1 même dans le cas L=0 : le produit des facteurs
pleins est au plus 4^(-J). Ainsi J<=J_max avant de supposer L>0 ; la condition
N>J_max ci-dessous garantit ensuite L>0. Le cas limite J=N et c_J=1 ne peut
pas laisser de masse initiale au label rare.

Les J paires de labels pleins contribuent chacune un facteur p(1-p)<=1/4
à ce produit. Les autres coupures contribuent 1-rho_t. Ainsi

`prod_(t=1)^L (1-rho_t) >= 4^J*(m/n)^m = c_J`.

Hölder sous sa forme à deux colonnes donne

`(prod_t rho_t)^(1/L)+(prod_t(1-rho_t))^(1/L)<=1`.

Par conséquent

`F <= U_J := (1-c_J^(1/(N-J)))^(N-J)`.                   (LH.7)

Si L>0 et F>0, il faut c_J<1 strictement. Définir

`J_max=max({0} union {J>=1 entier : 4^J*m^m<n^m})`.

Voici un critère fini suffisant pour l'optimalité globale de la classe étoile :

- (LH.3) est satisfaite ;
- N>J_max ;
- un témoin en étoile possède un gain F_w>U_J pour chaque 1<=J<=J_max.

Si l'ensemble de ces J est vide, la dernière condition est vacante. Tout
optimum réduit ayant J>=1 est alors dominé par le témoin ; un optimum possède
J=0 et appartient à la classe étoile.

Le critère accepte des témoins rationnels. Les bornes U_J contiennent seulement
des racines d'un rationnel positif : une comparaison stricte peut être
certifiée par intervalles rationnels et puissances entières. Ce texte fournit
le lemme mathématique ; il ne prétend pas contenir un tel vérificateur.

## 4. Pourquoi le critère devient vrai à horizon suffisamment grand

Prenons N>=m et des nombres r_i de rencontres équilibrés :
`sum_i r_i=N`, `r_i in {floor(N/m),ceil(N/m)}`. Pour N>1/b, posons

`x=b-1/N`, `p_i=exp(-x/r_i)`.

Aux r_i rencontres avec le plein i, lui donner la probabilité p_i et au rare
la probabilité 1-p_i. Alors R_i=exp(-x), et les m masses initiales pleines
somment à `m*exp(x)/n=exp(-1/N)`. Attribuer toute la masse restante au rare.
Le gain est donc

`F_w=(1-exp(-1/N))*prod_i (1-exp(-x/r_i))^r_i`.

Les inégalités `1-exp(-z)>=z*exp(-z)`, `r_i<=N/m+1` et
`(1-1/(b*N))^N>=exp(-2/b)` pour N>=2/b donnent, par exemple,

`F_w >= c(n,m)/N*(B/N)^N`,
`c(n,m)=exp(-1-B-m-2/b)>0`,                              (LH.8)

pour N>=max(m,1,2/b). La constante est volontairement grossière.

Pour un J>=1 fixé avec B-J log 4>0, diviser (LH.6) par (LH.8) et prendre
le logarithme donne

`log(U_J/F_w) <= N*log(1-J*log(4)/B)+O_(n,m,J)(log N)`.

Le coefficient de N est strictement négatif. Tous ces rapports tendent vers
zéro, uniformément sur l'ensemble fini des J admissibles. Si
B-J log 4<=0, aucun tel modèle ne possède un gain positif. Les J>=1 sont donc
tous exclus pour N assez grand, ce qui prouve l'optimalité éventuelle d'une
étoile. Le cas m=1 ne comporte jamais de paire de labels pleins et satisfait
immédiatement cette partie de l'argument.

## 5. Optimisation exacte de l'étoile et équilibrage des rencontres

Posons d=n-m. Pour un nombre r>0 de rencontres et u>=0, définir

`g_r(u)=(1-(1+u)^(-1/r))^r`.

Le paramètre u_i=1/R_i-1 est le surcoût initial du plein i. Pour r_i=0,
il faut prendre u_i=0 et g_0(0)=1. La valeur optimale d'une étoile est

`F_star=max [ (d-sum_i u_i)/n * prod_i g_(r_i)(u_i) ]`,   (LH.9)

avec r_i entiers non négatifs, somme N, et sum u_i<d. L'utilisation d'une
seule probabilité à chaque rencontre d'un même plein est sans perte :
Hölder ou la moyenne géométrique normalisée améliore son rendement rare à
rendement plein fixé.

La fonction `H(r,u)=log g_r(u)` est conjointement concave pour r>0,u>0.
En effet, `h_0(z)=log(1-exp(-z))` est concave et croissante ; la perspective
`r*h_0(v/r)` est concave et croissante en v ; composer avec v=log(1+u)
préserve la concavité. Prolonger H(0,u)=0 ne procure aucun avantage à dépenser
u sur un compte nul ; à l'optimum cette dépense est zéro.

L'objectif logarithmique de (LH.9) est donc concave conjointement en r,u,
et symétrique dans les m indices. Sa valeur optimisée en u est concave et
symétrique en r. Si deux comptes entiers diffèrent d'au moins deux, leur
rapprochement d'une unité est une combinaison convexe du vecteur initial et
du vecteur permutant ces deux coordonnées. Il ne peut réduire la valeur.
Répéter cet échange donne des comptes équilibrés. Cette preuve fonctionne
pour tout budget d>0, pas seulement d=1 ou d=2.

Pour N>=m, tous les comptes équilibrés sont positifs. L'optimum en u est
intérieur : chaque u_i doit être positif pour un gain positif, et sum u_i<d.
La stricte concavité donne un optimum unique. Il peut être calculé avec
une seule inconnue lambda dans (0,d) : pour chaque i, prendre l'unique
solution t_i dans (0,1) de

`lambda*t_i^(r_i+1)+t_i=1`,
`lambda+sum_i t_i^(-r_i)=n`.                             (LH.10)

Le membre de gauche de la seconde équation augmente strictement avec lambda,
part de m<n et dépasse n en lambda=d ; la solution est unique. Puis

`F_star=lambda/n*prod_i(1-t_i)^r_i`,
`E_(n,m,N+1)=(n-m)/n-F_star`,                            (LH.11)

lorsque l'étoile est globalement optimale. Cette formule n'est pas présentée
comme globalement valide pour tous les petits N et tous n,m.

## 6. Préfacteur asymptotique

Nous dérivons (LH.1) à partir de l'optimum équilibré. Notons alpha la masse
initiale rare, et x_i=log(1+u_i) le logarithme du surcoût plein. Alors

`alpha=1-sum_i exp(x_i)/n`,
`F_star=alpha*prod_i(1-exp(-x_i/r_i))^r_i`.

La stationnarité intérieure en x_i donne

`n*alpha=exp(x_i)*(exp(x_i/r_i)-1)`                       (LH.12)

pour chaque i. Comme 0<x_i<=log n et r_i=N/m+O(1), (LH.12) impose
alpha=O(1/N). Le budget implique alors sum_i exp(x_i)=n+O(1/N).
Au moins un x_i est donc minoré par une constante positive. Comparer
(LH.12) pour les différents i, avec
`exp(x_i/r_i)-1=(x_i/r_i)*(1+O(1/N))`, montre que les quantités
x_i exp(x_i) diffèrent d'un facteur 1+O(1/N). La fonction x exp x est
strictement croissante ; tous les x_i sont donc égaux à O(1/N) près.
Le budget fournit ensuite

`x_i=b+O(1/N)`, `alpha=b/N+O(1/N^2)`.                    (LH.13)

Écrivons x_i=b+delta_i. Un développement du budget donne

`sum_i delta_i=-m*alpha+O(1/N^2)`.

Puisque les r_i sont équilibrés,

`sum_i r_i*delta_i=-N*alpha+O(1/N)`.

Les développements suivants sont donc justifiés, uniformément sur les m
indices fixés :

`sum_i r_i*log x_i=N*log b - N*alpha/b + O(1/N)`
`                     =N*log b-1+o(1)`,
`sum_i r_i*log r_i=N*log(N/m)+O(1/N)`,
`sum_i x_i=B+O(1/N)`.

Enfin `log(1-exp(-z))=log z-z/2+O(z^2)` à z proche de zéro. Ainsi

`log F_star=log alpha+sum_i r_i*(log x_i-log r_i)-sum_i x_i/2+o(1)`
` =-N*log N+N*log B-log N+log b-1-B/2+o(1)`.

L'optimalité globale éventuelle de l'étoile identifie F_N à F_star, et
l'exponentiation prouve (LH.1).

## 7. Contrôles, limites et transfert contrôlé

Pour m=1, l'optimum à N assez grand se lit dans la formule CP :
`F_N=(n^(1/(N+1))-1)^(N+1)/n`. Son développement donne précisément
`[log(n)*exp(-1-log(n)/2)/N]*(log(n)/N)^N`, cohérent avec (LH.1).

Le résultat montre une décroissance plus rapide que toute exponentielle
fixe du gain F_N : à n,m fixés, l'erreur optimale approche 1-m/n. Cela ne
contredit pas les capacités exponentielles à nombre fixe de diagonales
pleines : ici la dernière diagonale utile devient très petite.

Les noyaux et les témoins optimaux peuvent être réels. Les modèles rationnels
sont denses et les probabilités de transcript dépendent continûment des noyaux ;
ils ont donc le même infimum TV, sans assertion d'atteinte rationnelle générale.
Le transfert causal de `partition_refresh.md` applique la même valeur au
modèle contrôlé modulaire, avec un seul simulateur contre toutes les politiques
adaptatives autorisées. Aucune conclusion quantique ou à source générale ne
fait partie de cet énoncé.
