# Préparations robustes : dual exact et taux de perte de mémoire

10 octobre 2026. Preuve analytique interne ; nouveauté non établie. Ce texte
utilise la forme normale avec encodeur de `preparation_robust_encoding.md`.
Il adapte le calcul de `capacity_asymptotics.md` à un problème différent :
une même paire encodeur/simulateur couvre toutes les préparations.

## 1. Conventions et programme à partitions fixées

La préparation ponctuelle i est envoyée par un canal E(s|i) dans m états
initiaux. Les noyaux du simulateur, dépendants du temps, ne lisent ensuite
ni i ni E ; ils produisent conjointement observation et nouvel état. E et
ces noyaux sont fixés une fois pour toutes les préparations et politiques.
Les aléas frais sont indépendants ; aucune graine commune extérieure ne
persiste. Le temps est externe. La source émet i à chacun des T>=1 tours.

Le succès robuste s(n,m,T) est le maximum de min_i Pr_Q(i^T|E(i)). L'erreur
minimax TV vaut 1-s. Ce sont les mêmes quantificateurs pour toutes les lois
p : l'initialisation de Q est E#p avec un seul canal E, et le supremum TV
sur p est atteint par une préparation ponctuelle. Il ne s'agit pas d'une
initialisation de Q identique et indépendante de p.

La forme normale produit T partitions P_0,...,P_(T-1) en au plus m blocs,
y compris celle du code initial. Dans chaque bloc B, une loi b_t est choisie.
Le succès du label i est R_i=prod_(t=1)^T b_t(i). Il n'y a pas de facteur
initial a_i libre : le code initial est déterministe pour chaque i.

Pour une suite fixée, poser

`ell_P = min_b max_i sum_(t=1)^T -log b_t(i)`.

Toutes les probabilités utiles peuvent être prises strictement positives,
puisqu'une valeur nulle donne un succès minimal nul alors qu'un succès
positif est réalisable. Le programme en b et une variable d'épigraphe z
est convexe : sum_t -log b_t(i)<=z, et les lois de bloc somment à un.

Son dual exact est

`ell_P = max_(w dans simplex_n) sum_t H(label | P_(t-1)(label))`.   (RA.1)

Pour le prouver, les multiplicateurs w_i>=0 des contraintes en z doivent
sommer à un. Minimiser -sum_i w_i log b_t(i) dans chaque bloc donne la
loi conditionnelle de w et l'entropie conditionnelle correspondante. Une
solution strictement positive b, avec z plus grand que tous ses coûts,
satisfait Slater ; la dualité est forte. Les poids w_i nuls sont permis,
en utilisant la convention 0 log0=0 et une limite si un bloc a masse nulle.
Ainsi le succès optimal de cette suite est exp(-ell_P).

Contrairement au coût de masse initiale, (RA.1) ne contient **aucun H(w)
initial supplémentaire**. L'importer de l'autre problème changerait la valeur.
L'ordre des partitions est indifférent aux R_i, donc

`ell_*(n,m,T)=min_(c_P entiers>=0, sum c_P=T) max_w sum_P c_P H(label|P#label)`,
`s(n,m,T)=exp(-ell_*)`.                                      (RA.2)

La minimisation externe reste combinatoire ; la convexité en b ou en c réel
ne signifie pas qu'une relaxation en nombres réels de tours est réalisable.

## 2. Borne universelle avec facteur explicite

Supposer n>m, écrire n=mq+r, 0<=r<m, et définir

`S=(m-r)q log q+r(q+1)log(q+1)`, `h=S/n`.

La borne entropique déjà prouvée donne s<=exp(-Th). Si r=0, elle est atteinte
par une partition fixe et s=q^(-T). Si r>0, poser L=r(q+1),
`TL=nD+j`, 0<=j<n, theta=j/n et a=(q+1)/q.

Le calendrier de fenêtres cycliques, avec émissions uniformes, place chaque
label D ou D+1 fois dans un grand bloc. Son pire succès vaut

`s_cycle=q^(-T)*a^(-ceil(TL/n))`.

En particulier

`exp(-Th)/a <= s_cycle <= s(n,m,T) <= exp(-Th)`.             (RA.3)

Le ratio exact s_cycle/exp(-Th) vaut un quand j=0 et a^{-(1-theta)} sinon. Puisque
a<=2, le cycle a au moins la moitié du succès maximal permis par la borne.
Ce facteur simple est une garantie de construction, pas une constante optimale.
Le théorème exact donne l'égalité s=exp(-Th) si et seulement si n divise TL.
Pour n<=m, on mémorise exactement et s=1, cas exclu des formules avec q au dénominateur.

## 3. Préfacteur asymptotique égal à un

À n,m fixés, en posant h=0 lorsque n<=m,

`ell_*(n,m,T)=Th+O_(n,m)(1/T)`,
`s(n,m,T)=exp(-Th)*(1-O_(n,m)(1/T))`.                       (RA.4)

La seconde expression signifie que le rapport tend vers un par valeurs
inférieures ; sa correction n'est pas annoncée strictement positive à
chaque T, puisqu'elle s'annule aux horizons de divisibilité.

Les cas n<=m et r=0 sont exacts. Sinon, choisir une partition équilibrée P
dont un bloc contient 0 et1. Prendre ses n translations P_j modulo n.
L'union des relations «être dans un même bloc» contient le cycle des labels
consécutifs et est donc connexe. Poser

`G(w)=sum_(j=0)^(n-1) H(label | P_j(label))`.

G est concave, invariant par translation ; la moyenne des translations de w
est uniforme u, donc G(u)>=G(w), avec G(u)=S. Ce maximum est unique.
Pour w positif et v tangent au simplexe,

`-D²G(w)[v,v] = sum_j [sum_i v_i²/w_i - sum_(B in P_j)(sum_(i in B)v_i)²/w(B)]`.

Chaque crochet est positif ou nul par Cauchy–Schwarz. L'égalité requiert
v_i/w_i constant dans chaque bloc, donc globalement par connexité. La
contrainte sum v_i=0 impose v=0. La concavité stricte à l'intérieur exclut
un autre maximiseur, même au bord, par le segment qui le relierait à u.
G est fortement concave dans un voisinage fermé de u, avec constante mu>0.

Écrire T=Jn+s, 0<=s<n. Répéter J fois la période complète, puis s de ses
partitions. Par (RA.1), le coût logarithmique est

`ell_schedule=max_w [J G(w)+R_s(w)]`,
`R_s(w)=sum_(j=0)^(s-1) H(label | P_j(label))`.

En u, cette expression vaut Th. Les R_s sont continues et bornées sur le
simplexe ; leur nombre est fini. L'unicité du maximum de G force tous les
maximiseurs de JG+R_s à entrer dans le voisinage de u quand J grandit.
Dans ce voisinage, leurs gradients ont une borne M uniforme en s. D'où,
avec z=w-u,

`J(G(w)-G(u))+R_s(w)-R_s(u) <= -(J mu/2)||z||²+M||z|| <= M²/(2J mu)`.

Cela donne Th<=ell_*<=ell_schedule<=Th+O(1/T), puis (RA.4). La connexité
est indispensable à cette preuve : une période d'égalité arbitraire peut
être déconnectée et manquer de courbure dans certaines directions.

## 4. Avantage temporel et portée

La mémoire latente fixe a succès s_static=ceil(n/m)^(-T). Si n>m et r>0,

`lim_(T->infinity) (1/T)log(s/s_static)=log(q+1)-h>0`.       (RA.5)

La stricte positivité vient de
`h=[q(m-r)/n]log q+[(q+1)r/n]log(q+1)`, moyenne strictement intermédiaire.
Le résultat spectral de `robust_two_round_spectrum.md` précise ce constat :
un avantage dynamique strict existe à CHAQUE T>=2 lorsque n>m et m ne
divise pas n. À T=1 les valeurs coïncident. Si n<=m ou m divise n, les
classes coïncident exactement à tous les horizons dans ce problème robuste.

Pour n=m+1>=3, s~2^(-2T/n), tandis que s_static=2^(-T). La mémoire mise
à jour répartit les ambiguïtés dans le temps et ralentit leur accumulation.
Les erreurs 1-s tendent néanmoins toutes deux vers un ; le rapport
exponentiel concerne les probabilités de reproduire le transcript entier.
Aucun écart TV asymptotique constant entre ces deux classes n'est annoncé.

Avec une graine commune indépendante de la préparation, disponible pendant
tous les tours et non comptée dans m, le succès est au contraire min(1,m/n)
pour tous T. Cette séparation de ressources est démontrée dans
`preparation_robust_encoding.md` ; elle ne représente pas une compression
physique admissible dans notre modèle sans mémoire extérieure.
