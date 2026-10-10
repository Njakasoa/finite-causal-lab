# Cibles diagonales quelconques : un préfixe des poids suffit

10 octobre 2026. Preuve analytique interne ; nouveauté non établie. Les outils
de majorisation et de concavité employés sont classiques. La contribution
candidate est leur application à la capacité diagonale des transducteurs
finis, après la forme normale de `partition_refresh.md`.

## 1. Coût sur l'orthant fermé

Fixons n labels, m états persistants et T=N+1>=2 tours. Les noyaux sont joints
émission/transition, dépendants du temps, avec horloge externe. Pour d>=0,
C(d) désigne la masse initiale totale minimale d'un modèle dont chaque mot
constant i a masse au moins d_i, les noyaux restant stochastiques. La forme
normale donne

`C(d)=inf_(partitions,b) sum_i d_i/R_i`,
`R_i=prod_(t=1)^N b_t(i)`.

Pour écrire une formule sans 0/0, on peut restreindre cet infimum aux modèles
dont toutes les probabilités utiles b_t(i) sont strictement positives. Cela
ne change pas la valeur : mélanger chaque loi de bloc avec une loi uniforme
approche tout modèle de bord, et les coordonnées d_i=0 contribuent zéro.
Tout label d_i>0 possède déjà R_i>0 dans un modèle de coût fini.

Chaque fonction d↦sum_i d_i/R_i est linéaire. Par conséquent C est concave,
positivement homogène et croissante coordonnée par coordonnée sur tout
l'orthant fermé. Elle est symétrique, puisque toute permutation des labels
préserve la classe de transducteurs et le budget m. Il s'ensuit que C est
**Schur-concave** : si x majorise y, alors C(x)<=C(y).

Rappel du sens utilisé : x et y ont même somme, et toutes les sommes des
j plus grandes coordonnées de x sont au moins celles de y. Un vecteur y
ainsi majorisé est une combinaison convexe de permutations de x ; appliquer
la concavité et la symétrie donne l'inégalité de coût. On peut aussi obtenir
y par une suite de moyennes de deux coordonnées et appliquer la concavité
à chacune. Ce lemme de majorisation n'est pas revendiqué comme nouveau.

La condition C(d)<=1 équivaut à l'existence d'un modèle normalisé dominant d.
La masse initiale restante peut être ajoutée arbitrairement. L'atteinte du
minimum se justifie en utilisant comme variables les masses initiales a_i,
les probabilités des blocs et les contraintes fermées a_i R_i>=d_i : une
borne supérieure finie sur sum a_i rend cet espace compact, et il n'existe
qu'un nombre fini de suites de partitions. Le coût nul d=0 est immédiat.
Cette normalisation garantit une domination, pas toutes les égalités d_i.

## 2. Théorème du préfixe optimal

Soit p une loi triée `p_1>=...>=p_n>=0`, de somme un. Écrivons
`S_j=sum_(i<=j) p_i`, avec S_0=0. Pour un recouvrement O dans [0,1], définir
g(O) en remplissant les plafonds dans cet ordre :

`g(O)=(p_1,...,p_K,O-S_K,0,...,0)`,

où S_K<=O<=S_(K+1), avec le cas O=1 traité par g(1)=p. Les conventions aux
égalités donnent le même vecteur. Ses coordonnées sont décroissantes.

**Théorème.** Pour tout d tel que 0<=d_i<=p_i et sum d_i=O,

`C(g(O)) <= C(d)`.                                      (MP.1)

En effet, pour tout j, la somme des j plus grandes coordonnées de d est
au plus S_j, car les plafonds p sont triés ; elle est aussi au plus O.
Or la somme des j premières coordonnées de g(O) vaut exactement min(O,S_j).
Ainsi g(O) majorise d et (MP.1) découle du §1.

Pour une loi de transcripts Q, poser d_i=min(p_i,Q(i^T)). Le recouvrement
diagonal est O=sum d_i et sa TV à la cible D_p vaut 1-O. Comme C(d)<=1,
(MP.1) montre qu'un modèle dominant g(O) existe avec la même mémoire. Son
recouvrement est au moins O. En appliquant ceci à un optimum, on obtient
un optimum dont le recouvrement est un préfixe de poids pleins et au plus
une coordonnée partielle, dans l'ordre décroissant de p.

L'assertion porte sur **l'existence** d'un tel optimum. Elle ne dit pas que
tous les modèles optimaux, ou toutes les suites de partitions optimales,
doivent avoir cette structure. La permutation des labels doit rester
autorisée dans la classe étudiée ; l'argument ne s'applique pas à une suite
particulière de partitions sans cette symétrie.

## 3. Caractérisation exacte pour toute préparation

Définir K comme le plus grand indice tel que

`C(p_1,...,p_K,0,...,0)<=1`.

Si K=n, l'erreur vaut zéro. Sinon poser

`theta_*=max {theta in [0,p_(K+1)] : C(p_1,...,p_K,theta,0,...)<=1}`.

Alors

`E(p,m,T)=1-S_K-theta_*`.                               (MP.2)

C'est la conséquence directe de (MP.1), de la monotonie du coût et de
l'existence des optima. Elle étend (C.4) de `diagonal_capacity.md` à toute
loi p, sans énumérer des sous-ensembles de labels pleins. Les programmes
convexes à partitions fixées, le dual entropique et les certificats
rationnels de ce document restent applicables aux nouvelles exigences.
Le choix des histogrammes reste combinatoire ; aucune complexité
polynomiale uniforme n'est affirmée.

Pour K<n, il peut exister un autre modèle avec davantage de petites
diagonales entièrement couvertes. K est le nombre de plafonds pleins du
**préfixe optimal**, pas nécessairement le plus grand nombre de plafonds
arbitraires réalisables. Confondre ces deux notions serait incorrect.

## 4. Monotonie de la difficulté sous majorisation

Si p et p' sont triées et p majorise p', alors pour chaque O le vecteur
g_p(O) majorise g_(p')(O), puisque leurs sommes partielles sont min(O,S_j)
et min(O,S'_j). Par conséquent tout recouvrement faisable pour p' l'est
aussi pour p, et

`E(p,m,T)<=E(p',m,T)`.                                  (MP.3)

Une préparation plus concentrée au sens de la majorisation n'est donc pas
plus difficile à simuler pour cette cible et cette classe. Cela n'affirme
pas que l'erreur E est concave en p, ni qu'une application physique quelconque
qui concentre des probabilités préserve l'interface contrôlée.

Les mêmes arguments s'appliquent à une famille de partitions stable sous
permutation des labels, par exemple les mélanges statiques ou un ensemble
fixé de types de calendriers. Le résultat nécessite les émissions libres et
la forme de coût linéaire en d ; il ne porte pas automatiquement sur des
transducteurs stationnaires. Le transfert modulaire de `partition_refresh.md`
conserve l'ordre UN simulateur / TOUTES politiques adaptatives pour chaque
préparation p fixée, sans donner un seul simulateur commun à plusieurs p.
