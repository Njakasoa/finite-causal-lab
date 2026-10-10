# Capacité diagonale hors divisibilité : approximation uniforme et taux exact

10 octobre 2026. Preuve analytique interne, sans revendication de nouveauté.
Ce texte utilise la forme normale de `partition_refresh.md`, le coût et sa
borne dans `entropy_capacity.md`, et le dual de `diagonal_capacity.md`.
Les logarithmes sont naturels. Aucun résultat numérique ne remplace les preuves.

## 1. Conventions et énoncé uniforme

Il y a K labels utiles, m>=1 états persistants et N>=1 coupures (T=N+1 tours).
Les noyaux sont dépendants du temps, avec émissions sur transitions et horloge
externe. C_dyn(K,m,N) est la masse initiale minimale, non normalisée, nécessaire
pour donner une masse au moins un à chacun des K mots constants. Les noyaux
restent normalisés ; les graines persistantes ne sont pas gratuites.

Écrivons K=m*q+r, 0<=r<m, et posons

`S=(m-r)*q*log(q)+r*(q+1)*log(q+1)`,
`h=S/K`, `A=K*exp(N*h)`.

Le terme 0 log 0 vaut zéro. Pour K<=m, C_dyn=A=K. Pour K>m et r=0,
C_dyn=A=K*q^N. Dans les autres cas q>=1, 0<r<m. Posons

`L=r*(q+1)`, `N*L=K*D+j`, `0<=j<K`,
`theta=j/K`, `a=(q+1)/q`.

**Théorème.** Une construction rationnelle explicite donne

`A <= C_dyn(K,m,N) <= B`,
`B=q^N*a^D*((K-j)+j*a)`,                                  (CA.1)

et donc

`1 <= C_dyn/A <= (1+theta*(a-1))/a^theta <= 2/(e*log(2))`.
                                                                    (CA.2)

La dernière constante vaut environ 1,0614757. Elle est un facteur garanti
pour la construction ; elle n'est pas annoncée comme la meilleure constante
possible pour le coût optimal. Si K divise N*L, theta=0 et toutes les bornes
sont des égalités. Sinon C_dyn>A, par la condition d'égalité déjà établie.

### Construction et preuve

À la coupure t=0,...,N-1, les L labels consécutifs tL,...,(t+1)L-1 modulo K
forment les grands blocs : les partager en r blocs de taille q+1. Partager
le complément en m-r blocs de taille q. Dans chaque bloc, émettre uniformément.

La concaténation des grands ensembles parcourt les entiers 0,...,NL-1 modulo K.
Par conséquent j labels appartiennent à un grand bloc D+1 fois, et K-j labels
D fois. Le rendement après la première émission vaut

`R_i=q^(-N)*a^(-d_i)`.

Attribuer la masse initiale 1/R_i à chaque label donne exactement une unité
sur chaque diagonale. La somme de ces masses est B. Comme
`A=K*q^N*a^(D+theta)`, la première comparaison de (CA.2) suit. La borne
inférieure A est le théorème entropique.

Pour `f_a(theta)=(1+theta*(a-1))/a^theta`, on a, à theta fixé,

`d/da log f_a(theta)`
` = theta*(a-1)*(1-theta)/(a*(1+theta*(a-1))) >= 0`.

Puisque 1<a<=2, f_a(theta)<=f_2(theta)=(1+theta)/2^theta. Le maximum sur
[0,1] se trouve en theta=1/log(2)-1, et vaut 2/(e*log(2)). Cette preuve ne
requiert pas que cette valeur de theta soit accessible pour un K donné.

## 2. Taux exponentiel exact, puis rapport asymptotique égal à un

Pour tous K,m,N, la borne explicite fournit

`log C_dyn = log K + N*h + delta_(K,m,N)`,
`0 <= delta_(K,m,N) <= log(2/(e*log(2))) < 0.060`.         (CA.3)

Ainsi, à K,m fixés,

`lim_(N->infinity) (log C_dyn)/N = h`.

On peut préciser ce résultat :

`log(C_dyn/A)=O_(K,m)(1/N)`, donc `C_dyn/A -> 1`.          (CA.4)

La constante de (CA.4) dépend de K,m. Contrairement à (CA.2), cette affirmation
n'est pas une borne numérique uniforme explicite. La construction uniforme du
§1 ne suffit pas à prouver (CA.4) : son rapport B/A peut osciller selon le reste
NL modulo K. Il faut permettre de petits biais dans les émissions.

### Preuve de (CA.4)

Les cas K<=m ou r=0 sont déjà exacts. Supposons donc K>m. Choisir une partition
équilibrée P de Z/KZ contenant 0 et 1 dans un même bloc ; il existe un bloc de
taille au moins deux. Prendre ses K translations P_0,...,P_(K-1). L'union des
relations «appartenir au même bloc» contient le cycle des paires consécutives,
donc est connexe. Définir, pour une loi w sur les K labels,

`G(w)=sum_(t=0)^(K-1) H(label | P_t(label))`.

G est concave et invariante sous translation cyclique. La moyenne des
translations de toute loi w est la loi uniforme u. Ainsi G(u)>=G(w), et
`G(u)=S`. Le maximum est unique. Pour le vérifier, à w strictement positif,
le Hessien d'un terme conditionnel satisfait, pour un vecteur v,

`-D^2 H(label | P_t(label))[v,v]`
` = sum_i v_i^2/w_i - sum_(B in P_t) (sum_(i in B)v_i)^2/w(B) >= 0`.

L'égalité exige que v_i/w_i soit constant dans chaque bloc. Pour la somme G,
la connexité impose qu'il soit constant globalement. Sur l'espace tangent
sum_i v_i=0, cela impose v=0. G est donc strictement concave dans toute
direction tangente intérieure. Un second maximiseur, même au bord, donnerait
avec u un segment intérieur de valeurs maximales et contredirait ce fait.
En particulier, G est uniformément fortement concave dans un voisinage fermé
suffisamment petit de u, avec une constante mu>0.

Écrivons N=J*K+s, 0<=s<K. Choisir J fois toutes les translations de P,
puis s translations supplémentaires. Le dual exact du coût de cette suite est

`log C_schedule = max_w [J*G(w)+R_s(w)]`,
`R_s(w)=H(w)+sum_(t=0)^(s-1) H(label | P_t(label))`.

En u, cette expression vaut log K+N*h=log A. Chaque R_s est continue sur
le simplexe compact et bornée entre zéro et K log K. L'unicité du maximum
de G implique que les maximiseurs de JG+R_s entrent, pour J assez grand,
dans le voisinage fixé de u : hors de ce voisinage, G perd une quantité
strictement positive, que les reliquats bornés ne peuvent compenser.
Ce raisonnement est uniforme sur les s, qui sont en nombre fini.

Dans ce voisinage, les gradients de R_s sont bornés par une constante M,
uniformément sur s. En notant z=w-u, la concavité forte donne

`J*(G(w)-G(u))+R_s(w)-R_s(u)`
` <= -(J*mu/2)*||z||^2 + M*||z|| <= M^2/(2*J*mu)`.

Il en résulte log C_schedule-log A=O(1/J)=O(1/N). Comme
A<=C_dyn<=C_schedule, cela prouve (CA.4). Cette preuve utilise bien des
partitions dont l'union est connexe ; un calendrier d'égalité arbitraire
peut avoir plusieurs composantes et ne fournirait pas la même courbure.

## 3. Avantage exponentiel sur la mémoire latente fixe

Pour K>m et 0<r<m, le coût de la classe statique (mélanges d'au plus m
produits, sans réactualisation de l'état latent) est

`C_static=(m-r)*q^(N+1)+r*(q+1)^(N+1)`.

Son taux exponentiel vaut log(q+1), alors que

`h=[q*(m-r)/K]*log(q)+[(q+1)*r/K]*log(q+1) < log(q+1)`.

Les deux coefficients sont strictement positifs et somment à un. Donc

`lim_(N->infinity) (1/N)*log(C_static/C_dyn)=log(q+1)-h>0`. (CA.5)

Cette séparation vaut à tous les horizons asymptotiques, indépendamment de
la divisibilité. Si K<=m, ou si m divise K, les deux coûts sont égaux ; la
condition K>m avec r>0 est essentielle.

Une conséquence TV concrète est obtenue en choisissant
`h<gamma<log(q+1)` et un alphabet cible entier
`n_N=ceil(exp(gamma*N))`. Pour tout N assez grand,

`C_dyn(K,m,N)<=n_N<C_static(K,m,N)`.

La cible est uniforme sur ses n_N mots constants. Le modèle dynamique peut
couvrir K diagonales au plafond 1/n_N et satisfait donc
`E_dyn<=1-K/n_N`. La forme de l'optimum statique, avec des diagonales pleines
et au plus une diagonale partielle, implique `E_static>1-K/n_N` : sinon il
faudrait au moins K diagonales pleines, exclues par leur coût. Ceci donne
une séparation stricte des erreurs TV pour tout horizon assez grand.
L'erreur des deux classes peut rester proche de un lorsque n_N est grand ;
ce résultat ne prétend pas fournir une approximation de faible erreur.

## 4. Seuil de couverture et limite TV à alphabet fixé

Pour une cible uniforme à n labels, couvrir K diagonales au plafond 1/n
est possible exactement si C_dyn(K,m,N)<=n. Pour K>m, h>0. Les bornes donnent

`N <= log(n/K)/h` nécessaire,
`N <= (log(n/K)-log(2/(e*log(2))))/h` suffisant.           (CA.6)

Ce sont des conditions sur des horizons entiers ; une borne suffisante
négative ne garantit aucun horizon positif. Le seuil reste donc encadré
par un écart additif au plus log(2/(e*log(2)))/h dans cette échelle réelle,
avec l'arrondi entier à prendre en compte. La formule B affine cet encadrement
selon le reste arithmétique.

Fixons maintenant 1<=m<n et faisons croître N. Dès que

`A(m+1,m,N)=(m+1)*2^(2*N/(m+1)) > n`,                    (CA.7)

il est impossible de couvrir m+1 diagonales pleines ; m diagonales sont
toujours couvertes par une mémorisation exacte de m labels. Le théorème
TV de `diagonal_capacity.md` donne alors

`E_(n,m,N+1)=1-(m+theta_*)/n`, `0<=theta_*<1`.

Le dual uniforme sur m+1 labels, appliqué à l'exigence `(1,...,1,theta)`
avec theta>0, fournit pour toute suite de partitions

`C_*(1^m,theta) >= theta^(1/(m+1))*A(m+1,m,N)`.

En effet, la contribution de la cible au dual est log(theta)/(m+1), et la
somme des entropies conditionnelles est minorée par la borne équilibrée.
Si cette exigence est réalisable au budget initial n, il faut donc

`theta <= [n/(m+1)]^(m+1)*4^(-N)`.

Le cas theta=0 est immédiat. Ainsi, sous (CA.7),

`0 <= (1-m/n)-E_(n,m,N+1)`
`   <= n^m/(m+1)^(m+1)*4^(-N)`.                          (CA.8)

En particulier l'erreur optimale tend vers 1-m/n à alphabet et mémoire
fixés. (CA.8) est une borne uniforme suffisante, pas un taux précis annoncé :
les familles à un état déjà résolues peuvent converger plus vite. Pour m>=n,
l'erreur est au contraire identiquement nulle, cas exclu de (CA.7)-(CA.8).

## 5. Portée et limites

Le coût C_dyn concerne une masse initiale analytique non normalisée ; il ne
compte pas un générateur physique de probabilité supérieure à un. Les
conséquences TV normalisent explicitement par n. Elles concernent les sources
diagonales et les conventions de mémoire de la forme normale. Le transfert
causal de `partition_refresh.md` les étend à l'interface modulaire contrôlée,
avec un seul simulateur face à toutes les politiques adaptatives admissibles.

La borne (CA.2) ne résout pas exactement le coût aux horizons non divisibles.
La limite (CA.4) est à K,m fixés ; elle ne donne pas une constante O(1/N)
uniforme si ces paramètres croissent. L'écart de taux statique/dynamique est
un écart de ressources de couverture et ne se transforme pas automatiquement
en un écart TV constant lorsque la taille de l'alphabet croît. Enfin, rien
ici ne concerne la mémoire quantique, les sources arbitraires ni un testeur
dont l'archive finale serait limitée.
