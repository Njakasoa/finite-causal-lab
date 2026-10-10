# Cible diagonale non uniforme : labels conservés et étoile éventuelle

10 octobre 2026. Preuve analytique interne, nouveauté non établie. Dépendances :
`partition_refresh.md`, `diagonal_capacity.md` et `entropy_capacity.md`.
Ce fichier établit la réduction structurelle et le taux logarithmique ;
`nonuniform_allocation.md` traite séparément la relaxation des comptes et
le préfacteur asymptotique. Aucune formalisation compilée.

## 1. Cadre et résultat

La cible D_p émet N+1 copies d'un label i, de probabilité p_i>0. Les n poids
sont fixés, de somme un, et ordonnés p_1>=...>=p_n. Le simulateur possède
m états persistants, avec 1<=m<n, des émissions sur transitions et une
horloge externe. Aucune graine persistante gratuite n'est autorisée.

Posons `s_m=sum_(i=1)^m p_i` et notons E_p(m,N+1) l'erreur TV optimale.
Pour les m poids supérieurs, il existe un unique c>0 tel que

`sum_(i=1)^m max(p_i,c)=1`.

Définir

`b_i=max(log(c/p_i),0)`, `B=sum_(i=1)^m b_i>0`.            (NU.1)

**Théorème.** À p et m fixés, il existe un horizon fini à partir duquel :

1. Un optimum en forme normale possède exactement m diagonales pleines,
   correspondant aux m poids supérieurs, à permutation des ex aequo près,
   et une seule diagonale partielle positive.
2. La diagonale partielle est strictement inférieure à tous les p_i. Son
   plafond n'intervient donc plus ; tout label non conservé peut tenir ce rôle.
3. Il existe un optimum où chaque partition contient une paire formée du
   label partiel et d'un label plein, les autres labels étant des singletons.
4. Pour `F_N=(1-s_m)-E_p(m,N+1)>0`,

`log F_N=-N*log N+N*log B+O_(p,m)(log N)`.               (NU.2)

Dans toute suite d'optima en étoile ainsi réduits, si r_i désigne le nombre
rencontres entre le label plein i et le partiel, alors

`r_i/N -> b_i/B`.                                        (NU.3)

Les comptes ne sont généralement pas équilibrés. Si p_i>=c, (NU.3) dit
seulement r_i=o(N) ; elle ne garantit pas ici r_i=0 à tout horizon assez
grand. Cette précaution importe notamment aux égalités p_i=c.

## 2. Nombre de diagonales pleines à grand horizon

Soit p_min=min_i p_i>0. Couvrir m+1 diagonales au plafond demande un coût
initial au moins p_min*C_dyn(m+1,m,N). La borne entropique exclut donc cette
possibilité dès que

`p_min*(m+1)*2^(2*N/(m+1))>1`.                           (NU.4)

Cette assertion reste valable si les m+1 poids concernés sont différents :
chacun est au moins p_min et le coût est monotone dans les exigences.

La forme normale et le programme linéaire d'initialisation permettent de
choisir un optimum dont les recouvrements sont pleins, nuls, ou partiels pour
au plus un label. Un tel optimum avec au plus m-1 diagonales pleines a au
plus m labels utiles et son recouvrement est au plus s_m.

Or une étoile dépasse strictement s_m à tout horizon fini. Conserver les m
labels supérieurs, donner au moins une rencontre au label partiel, et prendre
les probabilités des labels pleins suffisamment proches de un. Comme
s_m<1, leurs masses initiales saturantes laissent une masse initiale positive
au partiel ; son rendement est strictement positif. Choisir les paramètres
assez proches de la limite permet de rester sous le plafond du partiel.

Sous (NU.4), un optimum réduit doit donc avoir exactement m labels pleins
et une diagonale partielle strictement positive. Aucun post-tri des seules
réalisations réussies n'est utilisé : ce sont des probabilités de la loi
normalisée entière.

## 3. Gain partiel uniformément petit et sélection des m poids supérieurs

Fixons provisoirement un ensemble I de m labels pleins. À leur rendement R_i
correspond la masse initiale nécessaire p_i/R_i. En posant x_i=-log R_i,

`sum_(i in I) p_i*exp(x_i)<=1`,
`sum_(i in I) x_i <= B_0:=m*log(1/(m*p_min))`.            (NU.5)

La seconde borne suit de `p_min*sum exp(x_i)<=1` puis AM-GM. Puisque n>m et
tous les poids sont positifs, B_0>0.

Restreindre chaque partition aux m+1 labels utiles, puis la raffiner jusqu'à
une paire et m-1 singletons. Conditionner les lois d'émission sur les
sous-blocs ne diminue aucune diagonale. Le budget reste m états. Après toute
amélioration, réoptimiser l'initialisation si nécessaire ; (NU.4) et le gain
strictement supérieur à s_m imposent toujours m diagonales pleines et une
partielle. Pour un modèle déjà optimal, la domination conserve l'optimum.

Notons J le nombre de paires entre deux labels pleins. Chaque telle paire
contribue au moins log 4 à la somme des x_i. Aux L=N-J autres coupures, soit
rho_t la probabilité du partiel et 1-rho_t celle du plein. Alors

`J*log 4+sum_(t=1)^L rho_t <= sum_(i in I) x_i <= B_0`.

Le gain F, masse de la diagonale partielle, vérifie pour L>0

`F <= prod_t rho_t <= [B_0/(N-J)]^(N-J)`.                (NU.6)

Ici l'initiale partielle a été majorée par un. Comme J<=B_0/log 4 est borné
indépendamment de N, le maximum du membre de droite sur tous ces entiers J
tend vers zéro. La convergence est uniforme sur les ensembles I et les
labels partiels ; ils sont en nombre fini.

S'il existe des ensembles de m poids dont la somme est strictement inférieure
à s_m, leurs écarts à s_m ont un minimum delta>0. Pour N assez grand, (NU.6)
est inférieur à delta. Aucun de ces ensembles ne peut alors atteindre le
recouvrement s_m, encore moins le dépasser. L'ensemble plein a nécessairement
somme s_m. Il contient tous les poids strictement supérieurs à p_m et autant
de poids égaux à p_m que nécessaire. S'il n'existe aucun ensemble de somme
inférieure, cette sélection est automatique.

De même, le gain est finalement inférieur à p_min. Le plafond du label
partiel est donc inactif. Changer son identité parmi les labels non pleins
ne modifie ni la faisabilité des noyaux ni la valeur de son recouvrement.
Les ex aequo dans l'ensemble plein donnent le même multiensemble de poids.
Ainsi seule la liste des m poids supérieurs intervient dans l'optimisation
restante ; la répartition de la masse entre labels non conservés ne joue
plus de rôle, tant que ces poids restent positifs et fixés.

## 4. Le budget exact de logarithmes est un remplissage par niveau

Pour les m poids pleins, considérons

`B_I=max {sum_i x_i : x_i>=0, sum_i p_i*exp(x_i)<=1}`.

La fonction c->sum_i max(p_i,c) part de s_m<1 et augmente strictement dès
qu'elle dépasse son plateau initial ; elle atteint une fois la valeur un.
Soit c cette solution. Le vecteur b_i=log(c/p_i)_+ est admissible, avec
`p_i*exp(b_i)=max(p_i,c)` et somme des coûts égale à un.

Pour n'importe quel x admissible, la convexité de l'exponentielle donne

`sum_i p_i*exp(x_i)`
` >= 1 + sum_i max(p_i,c)*(x_i-b_i)`
` = 1 + c*(sum_i x_i-B) + sum_(p_i>=c) (p_i-c)*x_i`
` >= 1 + c*(sum_i x_i-B)`.

Il faut donc sum x_i<=B. Cette borne est atteinte au vecteur b, et lui seul
l'atteint : l'égalité dans la tangente de chaque exponentielle impose x=b.
Cela prouve (NU.1) comme formule du budget optimal. Elle traite aussi les
égalités p_i=c sans choix arbitraire d'un ensemble actif.

## 5. Exclusion éventuelle des paires entre labels pleins

Remplacer B_0 par le budget exact B dans l'argument de (NU.6) donne, si J>=1,

`F <= [(B-J*log 4)/(N-J)]^(N-J)`.                        (NU.7)

Un budget B-J log4 non positif interdit un gain positif. Il ne reste qu'un
ensemble fini d'entiers J avec J log 4<B, dès N assez grand pour N>J.

Construisons une étoile approchant le budget B. Soit A={i:b_i>0},
ell=|A|>=1, b_min=min_(i in A)b_i>0 et M=ell*c. Pour N grand, poser

`x_i=b_i-1/N` pour i dans A, et `x_i=0` sinon.

Choisir des comptes entiers r_i équilibrés autour de N*b_i/B : chaque compte
actif diffère de cette valeur de moins d'une unité, leur somme est N, et
les comptes inactifs sont nuls. Tous les comptes actifs sont positifs pour
N assez grand. À chaque rencontre avec i, émettre le plein avec probabilité
exp(-x_i/r_i), et le partiel avec la probabilité complémentaire.

Le coût initial plein vaut `1-M*(1-exp(-1/N))`. Attribuer la masse restante

`alpha=M*(1-exp(-1/N))`

au partiel. Elle est strictement positive. Son rendement est le produit des
probabilités complémentaires. Pour `C=(1+B)/b_min` et N>=2C,

`x_i/r_i >= (B/N)*(1-C/N)`.

L'inégalité `1-exp(-z)>=z*exp(-z)` donne donc

`F_star >= c_*/N*(B/N)^N`,
`c_*=M*exp(-1-B-2*C)>0`,                                (NU.8)

pour N assez grand. Le témoin respecte le plafond partiel à grand N puisque
son gain tend vers zéro. Les indices inactifs sont stockés sans ambiguïté.

Pour chaque J>=1 admissible, le logarithme du rapport entre (NU.7) et
(NU.8) est

`N*log(1-J*log(4)/B)+O_(p,m,J)(log N)`,

qui tend vers moins l'infini. Tous les modèles ayant une paire entre deux
labels pleins sont donc dominés à partir d'un horizon fini. Un optimum
réduit a J=0, ce qui établit la structure étoile éventuelle. Pour m=1, J=0
est automatique.

Pour une étoile, (NU.5) avec B et l'inégalité rho<=-log(1-rho) donnent
`F<= (B/N)^N`. Avec (NU.8), on obtient immédiatement (NU.2).

## 6. Les fractions asymptotiques des rencontres

Considérons des optima réduits en étoile. Leur initiale partielle alpha est
au plus un. Notons x_i=-log R_i et X=sum_i x_i<=B. À rendement plein fixé,
Hölder donne pour les r_i rencontres du label i

`prod_(rencontres i) rho_t <= (1-exp(-x_i/r_i))^r_i`.

En particulier, `1-exp(-z)<=z` implique

`F <= prod_i (x_i/r_i)^r_i`.

Les coordonnées r_i=0 ont x_i=0 et contribuent un. Comme F>0, les autres
x_i sont positifs. Posons w_i=r_i/N et v_i=x_i/X. L'identité algébrique

`prod_i (x_i/r_i)^r_i=(X/N)^N*exp(-N*D(w||v))`,
`D(w||v)=sum_(w_i>0) w_i*log(w_i/v_i)>=0`

combinée à (NU.8) donne

`N*log(B/X)+N*D(w||v) <= log N-log c_*`.

Ainsi X->B et D(w||v)->0. L'ensemble des x admissibles est compact ;
l'unicité du maximiseur du §4 implique x_i->b_i. Enfin la propriété
d'égalité et la compacité du simplexe, ou l'inégalité de Pinsker, donnent
w-v->0 lorsque D->0. Il suit r_i/N->b_i/B, soit (NU.3).

Cette convergence autorise des comptes sous-linéaires sur les indices b_i=0.
Elle ne justifie pas à elle seule leur disparition entière à horizon fini.

## 7. Exemples qui empêchent de supposer des comptes égaux

Pour p=(4/5,1/10,1/10), m=2, les poids pleins sont 4/5 et 1/10.
Le niveau vaut c=1/5 ; donc b_1=0, b_2=log 2 et B=log 2. Toute suite
optimale en étoile vérifie r_1/N->0 et r_2/N->1, ce qui réfute l'équilibrage
uniforme des rencontres. Une construction conserve le label lourd exactement
et concentre toutes les rencontres sur les deux labels de poids 1/10.

Pour p=(9/20,3/10,3/20,1/10), m=2, on a c=1/2 et

`b_1=log(10/9)`, `b_2=log(5/3)`.

Les deux comptes ont une fraction limite positive, mais différente : ils
sont proportionnels à ces logarithmes, pas égaux ni proportionnels aux p_i.

Pour p=(1/2,1/4,1/4), m=2, le premier poids est exactement au niveau c=1/2.
Le théorème garantit seulement r_1=o(N). Il faut une analyse distincte pour
une éventuelle assertion r_1=0 à tout grand horizon entier.

Si les m poids pleins sont tous 1/n, le niveau est c=1/m et
B=m log(n/m). Les fractions b_i/B sont toutes 1/m, ce qui retrouve le
cas uniforme. Si certains poids cibles sont nuls ou dépendent de N, les
arguments utilisant p_min>0 et un écart delta fixé ne s'appliquent plus.
Ce sont des limites des hypothèses, pas des cas couverts implicitement.
