# Un état manquant, préparation quelconque : étoiles et critère de gain dynamique

10 octobre 2026. Preuve analytique interne ; nouveauté non établie. Même
interface, préparation unique, noyaux joints dépendants du temps, horloge
externe et mémoire persistante comptée que dans `partition_refresh.md`.
Le transfert modulaire conserve un simulateur unique pour toutes les politiques.

## 1. Théorème pour tous les horizons

Soit p_1>=...>=p_(m+1)>0 une loi, m>=1 et T=N+1>=2. La source répète
son label initial pendant T tours. Parmi tous les transducteurs à m états,
un optimum est une étoile : les m plus gros poids sont entièrement couverts,
le dernier est partiel, et à chaque coupure une seule paire rare–plein est
confondue. Ses nombres de rencontres r_i sont entiers et somment à N.

Contrairement à la loi uniforme, ces comptes ne sont généralement pas égaux.
La formule exacte est

`E(p,m,T)=p_(m+1)-max_(r_1+...+r_m=N) F_r`,               (NM.1)

où chaque F_r est calculé par une unique équation scalaire. Pour alpha dans
(0,p_(m+1)), prendre pour r_i>0 la racine t_i dans (0,1) de

`t_i+(alpha/p_i)*t_i^(r_i+1)=1`.

Pour r_i=0, poser t_i=1. L'unique alpha satisfaisant

`alpha+sum_i p_i*t_i^(-r_i)=1`                            (NM.2)

donne `F_r=alpha*prod_(r_i>0)(1-t_i)^r_i`.

Cette caractérisation est finie et exacte pour tous les poids et tous les
horizons indiqués. Elle conserve en général une optimisation entière des
comptes ; on n'affirme pas une formule fermée pour chaque m.

### Preuve de la structure

Par `majorization_prefix.md`, on peut remplir les plafonds dans l'ordre de p.
Les m premiers plafonds peuvent être couverts par des singletons. Une étoile
les couvre tout en ajoutant un gain strictement positif au dernier, en prenant
les rendements pleins assez proches de un. Le recouvrement optimal dépasse
donc 1-p_(m+1).

Une simulation exacte de tous les m+1 labels est impossible dès qu'il existe
une coupure : en forme normale, deux labels partagent un état. Leurs masses
diagonales positives nécessitent des émissions positives des deux labels
depuis cet état ; un mot non constant possède alors une masse positive, alors
que la source lui donne zéro. Pour justifier ce dernier point, prendre le
préfixe constant positif d'un label puis la sortie positive de l'autre ; les
noyaux futurs normalisés lui donnent au moins une continuation positive.
Ainsi le préfixe optimal contient exactement m pleins et un partiel positif.

Raffiner chaque partition sur ces m+1 labels donne une paire et m-1 singletons.
Si deux pleins i,j formaient cette paire, avec probabilités a,1-a, leurs seules
masses initiales coûteraient au moins

`p_i/a+p_j/(1-a) >= (sqrt(p_i)+sqrt(p_j))^2`.

Les autres pleins coûtent au moins leur poids cible. La somme serait donc

`1-p_(m+1)+2*sqrt(p_i*p_j) > 1`,

car p_i,p_j>=p_(m+1)>0. Cela contredit la normalisation. Toutes les paires
relient donc le rare à un plein. La symétrisation par Hölder remplace les
biais d'un même plein par une valeur constante, comme dans la preuve uniforme.

### Preuve de l'équation scalaire

Poser u_i=t_i^(-r_i)-1 et alpha=p_(m+1)-sum_i p_i u_i. Le logarithme du gain
est `log alpha+sum_i log g_(r_i)(u_i)`, avec
`g_r(u)=(1-(1+u)^(-1/r))^r`. Il est strictement concave sur les coordonnées
actives ; sa valeur positive maximale se trouve à l'intérieur. Les dérivées
donnent `t_i^(r_i+1)/(1-t_i)=p_i/alpha`, donc (NM.2).

Les t_i diminuent avec alpha. Le membre gauche de la contrainte budgétaire
croît strictement, commence à 1-p_(m+1)<1 et dépasse 1 à alpha=p_(m+1).
Il possède une unique racine. La construction initiale a_i=p_i/t_i^r_i,
a_rare=alpha est normalisée et donne les masses diagonales annoncées.

## 2. Trois labels : deux allocations entières seulement

Supposons m=2. Le logarithme de F optimisé en u est une fonction concave
de r_1 dans [0,N], avec r_2=N-r_1. En effet l'objectif logarithmique est
conjointement concave en (r,u), par la perspective utilisée dans
`nonuniform_allocation.md`, et son domaine en u est convexe.

La relaxation exacte de ce document donne un maximiseur réel

`r_1^*=N*log(v_N/p_1)_+ / sum_(i=1)^2 log(v_N/p_i)_+`.

Une fonction concave est non décroissante avant un maximiseur et non
croissante après. L'optimum entier est donc obtenu en testant uniquement
`r_1=floor(r_1^*)` et `r_1=ceil(r_1^*)`, en omettant le doublon éventuel.
Pour chacun, (NM.2) calcule F_r. Cela résout l'optimum pour trois labels de
poids quelconques à tout horizon, à l'aide de racines scalaires monotones.

C'est log F qui est concave, pas nécessairement F. En dimension supérieure,
on ne déduit pas de cette preuve que des arrondis coordonnée par coordonnée
suffisent pour trouver l'optimum entier exact.

## 3. Optimum de toute mémoire latente fixe

La classe statique conserve un seul état latent et émet conditionnellement
des produits. Son coût diagonal est également un infimum symétrique de
fonctions linéaires en les exigences ; le théorème du préfixe s'y applique.
La partition statique peut être raffinée jusqu'à une paire et des singletons.
Deux pleins dans cette paire sont exclus par l'argument précédent.

Si le plein j est confondu avec le rare de poids v=p_(m+1), le composant
produit a masse c_j=p_j+v. Le meilleur gain rare, après saturation de p_j,
est

`G_j=c_j*[1-(p_j/c_j)^(1/T)]^T`.

Ce gain diminue strictement lorsque p_j augmente à v fixé. Pour le voir,
poser t=(p_j/(p_j+v))^(1/T). Alors t augmente avec p_j et

`G_j/v=(1-t)^(T-1)/(1+t+...+t^(T-1))`,

fonction strictement décroissante pour T>=2. Le meilleur choix est donc
j=m, le plus petit poids plein. En notant c_0=p_m+p_(m+1),

`E_static=p_(m+1)-c_0*[1-(p_m/c_0)^(1/T)]^T`.            (NM.3)

Ce résultat compare le simulateur dynamique à l'optimum de toute la classe
des m mélanges de produits, pas seulement à une partition choisie par hasard.

## 4. Quand la mise à jour peut-elle aider ?

Pour m>=2, la réponse à l'existence d'un horizon avec gain strict est exacte :

`il existe T>=2 avec E_dynamic<E_static`
`si et seulement si p_(m-1)<p_m+p_(m+1)`.                (NM.4)

Pour m=1, les classes statique et dynamique coïncident à tous les horizons.

### Si p_(m-1)>=p_m+p_(m+1), aucun gain à aucun horizon

Le niveau asymptotique c de `nonuniform_allocation.md` vaut ici c_0. Tous
les poids pleins sauf p_m sont au moins c_0. Pour chaque N fini, le niveau
optimal v_N est strictement inférieur à c_0 : un seul indice est actif
dans la relaxation, celui du plus petit poids plein. Ses comptes optimaux
sont r_m=N et r_i=0 pour i<m ; ils sont déjà entiers.

La relaxation est donc réalisable par le modèle statique de (NM.3), qui
est globalement optimal parmi les simulateurs dynamiques à tous les horizons.
L'égalité au seuil p_(m-1)=c_0 est incluse. Pour trois labels, cette condition
équivaut à p_1>=1/2.

### Si p_(m-1)<p_m+p_(m+1), un gain apparaît à grand horizon

Le vecteur de coûts associé à la seule paire finale donne
`B_0=log(c_0/p_m)`. Il n'est pas optimal pour maximiser sum_i x_i sous
sum_i p_i exp(x_i)<=1 : déplacer une petite masse du terme p_m exp(x_m)=c_0
vers le voisin p_(m-1)<c_0 augmente strictement la somme des logarithmes,
car 1/p_(m-1)>1/c_0. Ainsi le budget optimal B est strictement supérieur à B_0.

La formule (NA.6) donne le gain dynamique asymptotique, et la formule exacte
(NM.3) donne le gain statique avec B_0. En particulier,

`lim_(N->infinity) (1/N)*log(G_dynamic/G_static)=log(B/B_0)>0`.

Pour tout N assez grand, le gain dynamique dépasse donc strictement le gain
statique, ce qui prouve l'autre direction de (NM.4). L'écart des erreurs TV
peut tendre vers zéro ; le résultat compare les gains résiduels et ne prétend
pas produire un écart TV constant.

## 5. Seuils finis et contrôles

Pour trois labels, la relaxation a encore un seul indice actif lorsque

`v_N=((1-p_1)^N*p_2)^(1/(N+1))<=p_1`.

Dans ce régime, son compte r_1^*=0 est entier et la mémoire statique est
déjà globalement optimale. Si p_1<1/2, la condition s'écrit

`N*log((1-p_1)/p_1)<=log(p_1/p_2)`.

L'échec de cette condition ne prouve pas immédiatement un gain dynamique
entier : il faut encore comparer les deux comptes voisins du §2. On ne
confond donc pas activation continue, optimum entier et premier horizon
de séparation.

Pour p=(1/2,1/4,1/4), la mémoire fixe est optimale à tous les horizons. À
T=3, le témoin rationnel de TV393/1600 améliore strictement toute la classe
des calendriers équilibrés, d'après les neuf exclusions entropiques dans
`experiments/round5/certificate.json`. Ce certificat distingue
la qualité d'une allocation de rencontres de la capacité expressive du
modèle dynamique : avoir le droit de changer d'état n'oblige pas à changer
de partition à chaque pas.

Toutes les formules optimales ci-dessus portent sur les réels ; les noyaux
rationnels ont le même infimum par densité. Aucune atteinte rationnelle
générale ni formalisation compilée n'est annoncée.
