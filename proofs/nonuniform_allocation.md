# Allocation non uniforme : relaxation exacte et préfacteur global

10 octobre 2026. Preuve analytique interne ; nouveauté non établie. Le niveau
commun d'allocation est une méthode classique d'optimisation sous contrainte.
Les limites ci-dessous concernent les mêmes noyaux joints non stationnaires,
horloge externe et préparation unique que `partition_refresh.md`.

## 1. Étoiles à plafonds inégaux

Fixons m poids pleins w_i>0 de somme S<1. Un label supplémentaire est partiel.
Avec N coupures, le plein i rencontre ce label r_i fois, sum r_i=N. Posons
x_i=-log R_i, où R_i est son rendement diagonal après la première émission.
Pour r_i>0, un biais plein constant exp(-x_i/r_i) est suffisant par Hölder.
Un compte r_i=0 utilise x_i=0. La masse initiale pleine vaut w_i exp(x_i),
et la masse restante du label partiel est

`alpha=1-sum_i w_i exp(x_i)`.

Son gain diagonal, avant son éventuel plafond cible, est

`F=alpha*prod_(r_i>0) (1-exp(-x_i/r_i))^r_i`.              (NA.1)

Nous étudions d'abord ce gain sans plafonner la coordonnée rare. Les comptes
r_i sont entiers pour un simulateur, puis seront relâchés en nombres réels.
Cette relaxation n'est pas présentée comme un protocole à nombre réel de tours.

## 2. Niveau commun pour un budget initial donné

Pour alpha dans (0,1-S), maximiser X=sum x_i sous x_i>=0 et
sum w_i exp(x_i)<=1-alpha donne

`x_i(alpha)=log(v(alpha)/w_i)_+`,
`sum_i max(w_i,v(alpha))=1-alpha`,                        (NA.2)

où log(z)_+=max(0,log z). Le niveau v(alpha) est unique dans
(min_i w_i,c), avec c défini par sum_i max(w_i,c)=1.

Pour le vérifier, poser y_i=w_i exp(x_i). L'objectif est sum log(y_i/w_i),
strictement concave en y, avec y_i>=w_i et sum y_i<=1-alpha. Les conditions
de premier ordre imposent y_i=v sur les coordonnées libres et y_i=w_i
sur les autres ; les contraintes sont saturées. Cela donne l'unique maximum.
Notons B(alpha)=sum_i log(v(alpha)/w_i)_+ et B=B(0)>0.

Dans un intervalle où k coordonnées sont actives, dv/dalpha=-1/k et

`dB(alpha)/dalpha=-1/v(alpha)`.

Cette dérivée est continue lorsque le niveau franchit un poids w_i.

## 3. Relaxation exacte des nombres de rencontres

La concavité de h(z)=log(1-exp(-z)) donne

`sum_i r_i h(x_i/r_i)<=N h((sum_i x_i)/N)`.

Elle est stricte sauf si les rapports x_i/r_i actifs sont égaux. Pour tout
alpha, la borne est atteinte dans la relaxation en prenant
`r_i=N*x_i(alpha)/B(alpha)`, avec r_i=0 lorsque x_i=0. Ainsi l'optimum relaxé
est exactement

`F_cont=max_(0<alpha<1-S) alpha*[1-exp(-B(alpha)/N)]^N`.   (NA.3)

Cet objectif est positif à l'intérieur et s'annule aux deux extrémités.
Sa stationnarité s'écrit

`alpha=v*(exp(B(alpha)/N)-1)`.

Autrement dit, v_N est l'unique solution de

`sum_i log(v_N/w_i)_+ = N*log(1+alpha(v_N)/v_N)`,
`alpha(v)=1-sum_i max(w_i,v)`.                           (NA.4)

Le membre gauche augmente strictement entre min w et c ; le membre droit
diminue strictement, part d'une valeur positive et finit à zéro. Les fonctions
sont continues aux changements d'ensemble actif. Il existe donc un unique
maximum, récupéré par

`z_N=B(alpha_N)/N`, `r_i^*=log(v_N/w_i)_+/z_N`,
`F_cont=alpha_N*(1-exp(-z_N))^N`.                         (NA.5)

Cette formule est exacte pour la relaxation à tout N>0. Elle ne supprime pas
la contrainte entière des comptes d'un simulateur réel.

## 4. Arrondi et équivalent précis

Fixons les w_i et faisons tendre l'entier N vers l'infini. Posons

`A={i:w_i<c}`, `k=|A|`, `b_i=log(c/w_i)` pour i dans A,
`B=sum_(i in A) b_i`.

Le niveau v_N tend vers c par (NA.4), avec v_N<c. Pour N assez grand, les
indices actifs sont donc exactement A, même si certains poids inactifs
valent c. Leurs b_i sont strictement positifs et k>=1.

Écrivons W=sum_(i not in A)w_i, donc kc=1-W. Les équations précédentes donnent

`v_N*(k-1+exp(z_N))=kc`,
`N*z_N=B+k*log(v_N/c)`.

En développant à z_N=0, on obtient

`z_N=B/(N+1)+O(1/N^3)`,
`alpha_N=cB/N+O(1/N^2)`,
`r_i^*/N -> b_i/B`.

Par conséquent

`F_cont ~ [cB*exp(-1-B/2)/N]*(B/N)^N`.                   (NA.6)

La contrainte entière conserve le même équivalent. Choisir des r_i entiers
à distance au plus un des r_i^*, de somme N, et r_i=0 sur les indices inactifs.
Conserver les x_i=log(v_N/w_i) actifs et alpha_N du modèle relaxé. Tous les
r_i actifs sont d'ordre N, puisque b_i>0 est fixé.

Pour f_i(r)=r h(x_i/r), le second dérivé vaut

`f_i''(r)=(x_i/r)^2 h''(x_i/r)/r=O(1/N)`

uniformément entre r_i et r_i^*. Les premiers dérivés aux r_i^* sont égaux,
et sum(r_i-r_i^*)=0 ; les corrections linéaires s'annulent. La perte dans
sum f_i, donc dans log F, est O(1/N). Le gain réalisable arrondi est ainsi
F_cont exp(-O(1/N)), tandis que la relaxation est une borne supérieure.

Il en résulte le même équivalent (NA.6) pour le meilleur gain en étoile
à comptes entiers. Les constantes des O dépendent des poids fixés. Si un
poids approche le niveau c en même temps que N varie, ces estimations ne
fournissent pas une garantie uniforme.

## 5. Conséquence pour toute préparation diagonale fixée

Soit p_1>=...>=p_n>0, de somme un, et 1<=m<n. Le théorème de préfixe de
`majorization_prefix.md` sélectionne les poids pleins dans cet ordre.
Le théorème `nonuniform_long_horizon.md` prouve qu'à horizon assez long
il reste exactement m poids pleins et un partiel, et qu'une étoile est
globalement optimale. Prendre donc w_i=p_i pour i<=m.

Le gain (NA.6) tend vers zéro ; le plafond p_(m+1)>0 est finalement inactif.
Avec S_m=sum_(i<=m)p_i, l'optimum global vérifie

`1-S_m-E(p,m,N+1)`
` ~ [cB*exp(-1-B/2)/N]*(B/N)^N`,                         (NA.7)

où sum_(i<=m)max(p_i,c)=1 et B=sum_(i<=m)log(c/p_i)_+.

Pour p_i=1/n, c=1/m et B=m log(n/m) : on retrouve exactement le préfacteur
uniforme de `long_horizon_star.md`. Pour m=1, c=1 et B=log(1/p_1), ce qui
concorde avec l'approximation par un produit de la plus grosse diagonale.

Les poids pleins supérieurs ou égaux à c ont une fréquence limite de rencontres
nulle. Cela ne prouve pas qu'un optimum entier finit par ne jamais rencontrer
les poids exactement au seuil. Les poids strictement sous c ont des fréquences
limites proportionnelles à log(c/p_i), pas nécessairement égales. La preuve
indépendante de cette convergence pour les optima entiers figure dans
`nonuniform_long_horizon.md`.

Il s'agit d'une enveloppe réoptimisée pour chaque horizon, avec des paramètres
pouvant dépendre de N. Le gain superexponentiel n'est pas l'asymptotique d'un
unique noyau stationnaire fixé. Le transfert contrôlé modulaire et l'égalité
des infima réel/rationnel restent ceux de `partition_refresh.md`.
