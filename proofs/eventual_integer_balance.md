# Équilibre éventuel et dichotomie de l’écart entier

10 octobre 2026. Preuve analytique relue par root et literature, après
rédaction par counterexamples. Le seuil explicite de la section 6 est
un complément de root, également relu par counterexamples et literature. Aucune
formalisation compilée ni priorité scientifique n’est affirmée. La relaxation spectrale
est connue ; voir `dimension_general_extrema.md` et l'audit primaire de
Ben-Shimon–Eisner–Hoory2026. L'argument ci-dessous utilise la majoration
déjà démontrée dans `integer_gap_asymptotics.md`, et non une supposition
d'équilibre des minimiseurs entiers.

## 1. Énoncé

Fixer m>=2 et 0<r<m, puis faire tendre q entier vers l'infini avec
`n=mq+r`. Définir M(n,m) et lambda comme dans `integer_gap_asymptotics.md`.
Les groupes sont notés (g,D),(l,F), avec

`g+l=m`, `{D,F}={q,q+1}`, `gD<=lF`, `t=gD/l`.

Pour q suffisamment grand, g,l et les différences D-q,F-q sont fixes,
et g<=l. Plus précisément, si r<m-r, (g,D)=(r,q+1) ; si r>m-r,
(g,D)=(m-r,q). Si r=m-r, choisir D=q et F=q+1.

**Théorème.** Pour tout m,r fixés, il existe Q tel que pour
q>=Q, TOUS les minimiseurs entiers ont les deux marges équilibrées. Après
permutations indépendantes, leur bloc g×g est nul.

Sur toute progression de q pour laquelle

`eta=gD mod l` est fixé et non nul,

on a

`liminf q^3 [M(mq+r,m)-lambda] >= l eta(l-eta)/(2m^3)>0`.    (LB.1)

Avec la majoration IG.1, cela donne un écart de norme `Theta(q^(-3))`
sur CHAQUE classe non réalisable, à m,r fixés. Par exemple, pour q assez
grand dans cette classe,

`M-lambda >= l eta(l-eta)/(4m^3 q^3)`.

Si eta=0, la relaxation est exactement atteinte et l'écart est nul.
La section 6 rend le seuil explicite : on peut prendre
`Q(m)=64m(4m)^(2m)`, simultanément pour tous les restes r.
Ce seuil très grossier n’est pas présenté comme optimal ou pratique.

Le résultat concerne la matrice d'intersection des deux partitions du
contrat à un encodeur commun et deux émissions. Il n'ajoute aucune graine
persistante, aucun accès au label après l'encodage et aucune mémoire
gratuite. Le succès robuste est M^(-2), avec les mêmes noyaux pour toutes
les préparations et toutes les politiques modulaires déjà définies.

## 2. Les écarts de degrés et tous les lissages possibles forment un ensemble fini

Fixer, pour chaque q, un minimiseur A_q. La borne connue et IG.1 donnent

`M=lambda+O_(m,r)(q^(-3))`,
`lambda=q+r/m+O_(m,r)(q^(-1))`.                            (LB.2)

La seconde relation suit directement de la formule quadratique du quotient.
Elle peut aussi se vérifier en posant lambda=q+delta dans son équation.

Soient rho_i les sommes des lignes. Elles sont entières et leur somme
est mq+r. La borne sur A_q appliqué au vecteur constant donne

`sum_i rho_i^2 <= m M^2`.

Écrire rho_i=q+k_i, où les k_i sont entiers de somme r. Alors

`sum_i k_i^2 <= m M^2-mq^2-2rq = O_(m,r)(1)`.              (LB.3)

Le même argument vaut pour les sommes des colonnes. Les deux vecteurs
entiers d'écarts k appartiennent donc à des ensembles FINIS indépendants
de q, dès que q est assez grand.

Choisir une règle canonique pour les mélanges élémentaires de la section 1
de `dimension_general_extrema.md` : à chaque étape, choisir une paire de
sommes différant d'au moins deux et transférer une unité par mélange
bistochastique, puis permuter vers l'ordre (D répété g,F répété l).
Les coefficients de mélange sont `1/(k_i-k_j)` ; ils ne dépendent pas de q.
Une étape diminue la somme des carrés des offsets de
`2(k_i-k_j−1)>=2`. Elle termine donc en un nombre fini d’étapes,
uniformément borné lorsque les offsets initiaux le sont.

Il existe donc un ensemble FINI de paires de matrices bistochastiques
rationnelles (L,R), indépendant de q, tel que l'on puisse toujours écrire

`A'=L A_q R`,

avec les deux marges de A' égales à `(D 1_g,F 1_l)`. Chaque multiplication
est contractante en norme euclidienne. Les entrées de A' peuvent être
réelles : seule l'intégralité de A_q est utilisée dans la suite.

## 3. Un test à deux niveaux élimine deux sources de perte

Soit v=(a 1_g,b 1_l)>0 le vecteur normalisé du quotient optimal :

`g a^2+l b^2=1`, `lambda a=D b`,
`lambda b=t a+(F-t)b`.

Poser h=a-b et e=(1_g,0_l). Alors

`h=(D-F)b/(lambda+t)`,
`b->1/sqrt(m)`, `q^2 h^2 -> l^2/m^3>0`.                  (LB.4)

### 3.1. Une masse positive dans le bloc interdit coûte trop cher

Poser `H=e^t A'e>=0`. Les seules contraintes de marges de A' donnent
l'identité exacte

`v^t A'v = lambda+h^2 H`.                                 (LB.5)

En effet, la masse du bloc g×g vaut H, les deux masses croisées valent
chacune gD-H, et celle du dernier bloc vaut lF-gD+H.

Comme L,R sont contractants, (LB.5) implique

`M-lambda>=h^2 H`.

Or H est une combinaison linéaire d'entrées entières non négatives de A_q,
avec coefficients non négatifs appartenant à un ensemble rationnel fini :

`H=(L^t e)^t A_q (R e)`.

Il existe donc omega>0, indépendant de q et du minimiseur, tel que
H=0 ou H>=omega. Par (LB.4), la seconde possibilité donnerait un écart
Omega(q^(-2)), incompatible avec (LB.2). Pour q assez grand, H=0.

### 3.2. Une contraction stricte du vecteur coûte aussi trop cher

Écrire `u=L^t v` et `w=R v`. Puisque L,R sont bistochastiques,

`||u||^2 = 1-h^2 gamma_L`,
`gamma_L=g-||L^t e||^2>=0`,

et de même `||w||^2=1-h^2 gamma_R`, avec
`gamma_R=g-||R e||^2>=0`.

Les nombres gamma_L,gamma_R appartiennent à un ensemble fini. Si l'un
est strictement positif, il est minoré par une constante gamma_0>0.
Comme H=0, on a

`lambda=u^t A_q w <= M ||u|| ||w||`.

Une contraction stricte donne alors, en utilisant
`(1-x)^(-1/2)>=1+x/2` pour 0<=x<1,

`M-lambda >= lambda h^2 gamma_0/2 = Omega(q^(-1))`.

C'est encore incompatible avec (LB.2). Ainsi, pour q assez grand,
`gamma_L=gamma_R=0`.

Les entrées de L^t e et R e appartiennent à [0,1], et leurs sommes valent g.
La somme des carrés égale g seulement si toutes les entrées valent 0 ou 1.
Ces deux vecteurs sont donc les indicatrices de groupes I,J de taille g.
Par conséquent,

`u=a 1_I+b 1_(I^c)`, `w=a 1_J+b 1_(J^c)`,
`||u||=||w||=1`, `A_q[I,J]=0`.                            (LB.6)

La dernière égalité vient de H=0 et de la non-négativité de A_q.
Cette étape n'a PAS encore supposé les marges individuelles équilibrées.

## 4. Un degré non équilibré produit un résidu d'ordre constant

Former la dilation symétrique

`B=[[0,A_q],[A_q^t,0]]`, `z=(u,w)/sqrt(2)`.

Par (LB.5)–(LB.6), z est unitaire et `z^t B z=lambda`. Si
`R_z=(B-lambda I)z`, alors

`||R_z||^2=z^t B^2 z-lambda^2 <= M^2-lambda^2`.             (LB.7)

Les deux moitiés du résidu sont
`(A_q w-lambda u)/sqrt(2)` et `(A_q^t u-lambda w)/sqrt(2)`.

Pour une ligne i dans I, le bloc interdit nul donne exactement

`(A_q w-lambda u)_i=b(rho_i-D)`.

Si rho_i n'est pas D, cette coordonnée a valeur absolue au moins b.

Pour une ligne i hors I, noter c_i sa somme vers les colonnes J. Alors
`0<=c_i<=rho_i`, et

`(A_q w-lambda u)_i/b`
` = (rho_i-F)+(D-F)(c_i-t)/(lambda+t)`.                    (LB.8)

Les offsets rho_i-q sont uniformément bornés par (LB.3). Avec
`alpha=g/l>0`, on a uniformément sur toutes les valeurs possibles de c_i,

`|c_i-t|/(lambda+t)`
` <= max(t,rho_i-t)/(lambda+t)`
` <= kappa+o(1)`,

où

`kappa=max(alpha,1-alpha)/(1+alpha)<1`.

L'inégalité utilise seulement `0<=c_i<=rho_i`, jamais une hypothèse
préalable de régularité des sous-degrés. Si rho_i-F est un entier non nul,
(LB.8) a donc valeur absolue au moins `(1-kappa)/2` pour q assez grand.

Le même raisonnement vaut pour chaque colonne, avec les groupes J,I.
Tout degré non égal au degré D ou F assigné par ces groupes produit ainsi
un résidu dont la norme est minorée par une constante strictement positive.
Par (LB.7) et M+lambda=O(q), cela imposerait

`M-lambda = Omega(q^(-1))`,

contrairement à (LB.2). Tous les degrés ont donc les valeurs assignées :
les deux marges sont équilibrées, et le bloc g×g est nul. Ceci prouve
la première assertion de la proposition, pour TOUS les minimiseurs.

## 5. L'obstruction entière restante force l'ordre q^(-3)

On conserve I,J et les marges désormais équilibrées. Pour les l lignes
hors I, leurs degrés croisés c_i sont des entiers de somme gD=lt.
La somme des carrés autour de leur moyenne t est minimale lorsqu'ils
valent floor(t) ou ceil(t). Ainsi, si eta=gD mod l,

`sum_(i hors I)(c_i-t)^2 >= eta(l-eta)/l`.

La même borne vaut pour les l colonnes hors J. Les premières coordonnées
du résidu sont nulles et les dernières valent h(c_i-t). En tenant compte
des deux moitiés de z, on obtient

`||R_z||^2 >= h^2 eta(l-eta)/l`.

L'inégalité (LB.7) donne donc la minoration exacte, dès que la réduction
éventuelle des sections précédentes s'applique,

`M-lambda >= h^2 eta(l-eta)/[l(M+lambda)]`.                 (LB.9)

Enfin (LB.2) et (LB.4) donnent (LB.1). La constante est positive lorsque
eta est non nul. Pour m=3,g=1,l=2,eta=1, elle vaut 1/27 ; la constante
exacte 4/81 déjà calculée dans IG.7 est plus grande. Aucune optimalité
de la constante de (LB.1) n'est affirmée.

### 5.1. Formulation périodique et conséquence opérationnelle

Fixer m,r. Pour q assez grand, poser `g=min(r,m−r)`, `l=max(r,m−r)`
et `d=1` si r<m−r, `d=0` sinon. On a D=q+d. Écrire

`P=l/gcd(g,l)`.

Le critère connu l | gD équivaut exactement à `q=−d mod P`.
Il y a donc une classe d’égalité parmi P classes (toutes si P=1).
Sur chacune des autres classes, eta est fixé et non nul, et

`M−lambda=Theta(q^(-3))`.

Il s’agit d’un encadrement par constantes positives, pas d’une affirmation
que q³(M−lambda) converge dans chaque classe. Le cas r=0, déjà séparé,
donne M=q exactement.

Pour `s=M^(-2)` et `s_rel=lambda^(-2)`, les identités

`1−s/s_rel=(M−lambda)(M+lambda)/M²`,
`s_rel−s=(M−lambda)(M+lambda)/(lambda² M²)`

et M/q,lambda/q→1 donnent, dans chaque classe obstructive,

`1−s/s_rel=Theta(q^(-4))`,
`s_rel−s=Theta(q^(-6))`.

Les constantes asymptotiques inférieures correspondantes sont au moins
`l eta(l−eta)/m³`. Elles ne sont pas annoncées optimales. Le succès
résiduel diminue comme q^(-2) ; l’erreur TV 1−s tend vers un, comme dans
le théorème supérieur. Aucun gain TV constant n’est conclu.

### 5.2. La construction approche aussi l’écart entier à un facteur deux

Soit C la construction symétrique de `integer_gap_asymptotics.md`, avec
le même vecteur v normalisé en dimension m et le même h=a−b. Son résidu
vaut exactement

`R_C²=h² eta(l−eta)/l`.

La borne supérieure par complément de Schur est donc

`||C||−lambda<=h² eta(l−eta)/[l(lambda−2m)]`.

Comparer avec (LB.9). Pour q>=Q(m) et eta!=0, le facteur commun est
strictement positif et peut être simplifié. Il vient

`1 <= (||C||−lambda)/(M−lambda)`
`  <= (M+lambda)/(lambda−2m)`
`  <= (2q+2)/(q−2m)`.                                  (LB.11)

À m fixé, le dernier majorant tend vers 2. La construction est donc une
approximation asymptotique de l’écart entier avec facteur au plus deux,
et pas seulement une approximation de la norme totale.

Sur une classe eta fixée, poser `c_eta=l eta(l−eta)/(2m³)`. Le résidu
exact et (LB.4) donnent aussi

`c_eta <= liminf q³(M−lambda)`
`      <= limsup q³(M−lambda)`
`      <= limsup q³(||C||−lambda) <=2 c_eta`.             (LB.12)

Ni une convergence ni l’optimalité du facteur deux n’en résultent.
Quand eta=0, les deux écarts sont nuls et aucun quotient 0/0 n’est formé.
Ce complément et ses constantes ont été relus par counterexamples.

## 6. Un seuil explicite, volontairement grossier

Poser `K=(4m)^m` et `Q(m)=64m K²`. Nous allons vérifier que les exclusions
précédentes sont toutes valables pour q>=Q(m). Pour q>=4m, l’orientation
des groupes est déjà stable et g<=l.

### 6.1. Une borne uniforme sur le nombre et les dénominateurs des mélanges

Écrire dbar=q+r/m et V=gl/m²<=1/4. Dans la base orthonormale du quotient
formée par le vecteur constant et son contraste, la matrice a la forme

`[[dbar, ±sqrt(V)], [±sqrt(V), k]]`,
`k=F−t−dbar=g(F−D)/m−gD/l<0`.

La valeur propre lambda vérifie donc
`(lambda−dbar)(lambda−k)=V`, d’où

`0<=lambda−dbar<=1/(4q)`.

IG.1 donne `M−lambda<=1/(2q³)` pour q>=4m. Comme q>=2,

`M<=dbar+1/(2q)`,
`sum_i(rho_i−dbar)²<=m(M²−dbar²)`
`                     <=m(dbar/q+1/(4q²))<2m`.

La même inégalité vaut pour les colonnes. Chaque étape de lissage diminue
cette variance d’au moins 2. Il y a donc au plus m étapes par côté. Chaque
différence de deux degrés est au plus 4m : les degrés restent entre les
extrêmes initiaux, eux-mêmes à distance inférieure à sqrt(2m) de dbar.

Le dénominateur commun d’un produit de matrices de mélange est au plus
le produit des dénominateurs élémentaires, donc au plus K. Une permutation
finale ne change pas ce fait. Les nombres positifs parmi les coordonnées
de Lᵀe ou Re sont ainsi >=1/K. Par conséquent,

`H>0 => H>=1/K²`.

Si gamma_L>0, écrire les coordonnées x_i de Lᵀe sous un dénominateur
commun N<=K. Alors `gamma_L=sum_i x_i(1−x_i)` est un rationnel positif
à dénominateur divisant N², donc >=1/K². Même chose pour gamma_R.

### 6.2. Exclusions quantitatives de H et des contractions

Les bornes q<=lambda<=q+1, q<=D<=q+1 et g<=l donnent

`b²=1/[l+gD²/lambda²]>=1/(4m)`,
`lambda+t<=2(q+1)<=4q`,
`h²=b²/(lambda+t)²>=1/(64m q²)`.

Si H>0, (LB.5) impose `M−lambda>=1/(64m K²q²)`. Cela contredit
`M−lambda<=1/(2q³)` dès que q>32m K², donc pour q>=Q(m).

Si une contraction est stricte, la section 3.2 impose
`M−lambda>=1/(128m K²q)`. La contradiction suit de `q²>64m K²`,
également vérifiée pour q>=Q(m). On a donc H=gamma_L=gamma_R=0.

### 6.3. Exclusion quantitative des degrés erronés

La variance de la section 6.1 implique `rho_i<=q+2m`. Par ailleurs,
`t>=q/m` et `t<=q+1`. Dès que q>=2m², on a t>=2m et

`t/(lambda+t)<=t/(q+t)<=2/3`,
`(rho_i−t)/(lambda+t)<=1−(2t−2m)/(q+t)`
`                         <=1−t/(q+t)<=1−1/(3m)`.

La seconde inégalité est automatique si rho_i−t<0 ; sinon on peut
remplacer le dénominateur par q+t. La borne finale utilise
`t>=q/m` et `q+t<=2q+1<=3q`.

Ainsi le rapport absolu dans (LB.8) vaut au plus `1−1/(3m)`. Un degré
erroné donne une coordonnée résiduelle de valeur absolue >=b/(3m), et
le facteur 1/sqrt(2) dans z donne

`||R_z||²>=1/(72m³)`.

Une matrice entière à marges équilibrées existe et a norme <=q+1
(par exemple une diagonale de degrés q/q+1). Donc M<=q+1 ; lambda<=q+1.
La majoration de IG.1 donne alors

`M²−lambda²<=(1/(2q³))(2q+2)<=2/q²`.

Les deux bornes sont incompatibles si q²>144m³. Le seuil Q(m), pour
m>=2, satisfait strictement cette condition et q>=2m². Ceci achève la
preuve quantitative de l’équilibre et du bloc nul.

Enfin (LB.9) fournit une minoration finie plus grossière mais explicite :

`M−lambda >= eta(l−eta)/(256 m l q³)`, pour q>=Q(m).       (LB.10)

La constante asymptotique de (LB.1) reste meilleure. Si eta>0, les deux
bornes prouvent la dichotomie quantitative ; si eta=0, la réalisation
équitable connue donne exactement M=lambda pour tous q admissibles.

## 7. Limites et portée

Les limites sont prises à m,r fixés. Le seuil explicite Q(m) autorise
également m à varier sous la condition q>=Q(m), beaucoup plus restrictive
que q>=4m dans la construction supérieure. La finitude du lissage vient
d’une borne sur les offsets et d’une décroissance stricte ; aucune
énumération non effectuée de toutes les matrices n’est invoquée.

La preuve n'utilise pas une conjecture globale d'équilibre des marges.
Elle démontre cet équilibre seulement pour q assez grand, grâce à la
majoration IG.1 qui était prouvée indépendamment. L'obstruction eta=0
reste une classe d'égalité exacte, pas un contre-exemple à la minoration
strictement positive réservée aux classes non réalisables.

Aucun calcul flottant ni expérience exhaustive n’intervient dans cet
argument. Les étapes centrales — finitude du lissage, identité bilinéaire
(LB.5), absence d’annulation du résidu (LB.8) — ont fait l’objet d’une
relecture interne indépendante. La relaxation est attribuée à sa source ;
l’antériorité de cette stabilité entière reste non établie dans l’audit
borné. Le résultat ne résout pas les dimensions et degrés sous le seuil,
ne détermine pas les minimiseurs ni la constante exacte dans chaque
classe, et ne s’étend pas ici aux horizons T>=3.


## Complément ultérieur : constante exacte

La dixième boucle renforce ces bornes dans
[sharp_integer_gap_asymptotics.md](sharp_integer_gap_asymptotics.md) : pour
chaque classe eta>0, l’écart multiplié par q³ converge vers la constante
explicite C_eta. Une autre construction, à deux arrondis, atteint cette
constante ; son ratio à l’écart optimal tend vers un. Les bornes et la
construction du présent texte restent valides. L’équilibre éventuel des
sous-degrés croisés est également démontré, avec seuil existentiel.
