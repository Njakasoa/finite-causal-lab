# Écart d'intégralité spectral : construction uniforme et ordre optimal

10 octobre 2026. Preuve analytique relue dans cette session. Les bornes spectrales de la
relaxation sont connues : Ben-Shimon–Eisner–Hoory2026, théorèmes1.4–1.5,
voir `dimension_general_extrema.md` et `literature/round8.md`. Les outils
de perturbation par résidu sont également classiques. La cible de cette
note est l'écart quantitatif laissé par la contrainte d'entrées entières,
avec multiplicité autorisée et m fixé ou variable. Nouveauté non établie.

## 1. Énoncé et conventions

Écrire n=mq+r, 0<r<m, q>=1. Poser

`M(n,m)=min{||A||_2 : A entière non négative m×m, somme A=n}`.

Les deux groupes de marges équilibrées ont tailles r,m−r et degrés q+1,q.
Les renommer (g,D) et (l,F), de sorte que

`g+l=m`, `{D,F}={q,q+1}`, `gD+lF=n`, `gD<=lF`.

En cas d'égalité des masses pondérées, choisir D=q+1. Poser

`t=gD/l`, `eta=gD mod l`,
`lambda=(F−t+sqrt((F−t)^2+4Dt))/2`.

La borne globale connue est `M(n,m)>=lambda`. Si q>2m, alors

`0 <= M(n,m)−lambda <= 1/[4q²(q−2m)]`.                    (IG.1)

Cette borne possède une construction entière symétrique explicite. Elle
ne suppose pas que tout minimiseur entier ait ses marges équilibrées.
Pour les cas r=0, M=q exactement ; n<=m est déjà trivialement résolu.

Dans le contrat opérationnel à deux émissions, le succès robuste est
`s=M(n,m)^(-2)`. Si `s_rel=lambda^(-2)`, la même preuve donne

`1−1/[2q³(q−2m)] <= s/s_rel <= 1`.                        (IG.2)

En particulier, si q>=4m,

`1−q^(-4) <= s/s_rel <=1`,
`0 <= s_rel−s <= q^(-6)`.                                (IG.3)

Ce sont des bornes sur le succès résiduel. L'erreur TV reste 1−s et tend
vers un lorsque q grandit. Aucun écart TV constant n'est annoncé.

## 2. Arrondi symétrique explicite à marges exactes

La matrice réelle optimale de référence est

```text
       [ 0                 (D/l) J_(g,l) ]
A_* =  [                                 ],
       [ (D/l) J_(l,g)     u J_(l,l)     ]
```

où `u=(F−t)/l>=0`. Ses marges sont D sur le premier groupe, F sur le
second. Sa norme est lambda. Elle est symétrique de rang au plus deux ;
ses deux valeurs propres non nulles sont de signes opposés. Son vecteur
de Perron positif est constant sur chacun des groupes.

Pour arrondir le bloc croisé, écrire D=kl+b avec 0<=b<l. Définir X de
taille g×l, indices i=0,...,g−1 et j=0,...,l−1, par

`X_ij = k + nombre des a dans {ib,...,(i+1)b−1} avec a=j mod l`.

Si b=0, l'ensemble ajouté est vide. Puisque b<l, chaque entrée vaut k
ou k+1. Chaque ligne somme à D. La concaténation des intervalles parcourt
0,...,gb−1 ; les sommes de colonnes c_j valent donc floor(t) ou ceil(t).
Il y a eta colonnes de la seconde taille, et

`sum_j(c_j−t)=0`,
`sum_j(c_j−t)^2=eta(l−eta)/l`.                            (IG.4)

Poser f=floor(u) et

`Y=f J_(l,l)+diag(F−c_j−lf)`.

Les corrections diagonales sont entières non négatives :
`lf<=floor(F−t)=F−ceil(t)<=F−c_j`. La matrice

`C=[[0,X],[X^t,Y]]`

est donc entière, non négative et **symétrique**. Ses marges sont D sur
le premier groupe et F sur le second. Sa somme est n. Cette symétrie
est essentielle au gap spectral utilisé plus bas : un arrondi quelconque
non symétrique ne donne pas automatiquement le même dénominateur.

## 3. Taille de la perturbation et annulation au premier ordre

Noter E=C−A_*. Toutes les marges de E sont nulles et la somme de chaque
bloc est nulle. Les entrées du bloc croisé ont une valeur absolue <=1.
Pour une ligne du premier groupe, la somme des valeurs absolues est <=l.

Écrire theta=u−floor(u), 0<=theta<1. Dans le bloc inférieur, les écarts
hors diagonale sont −theta ; l'écart diagonal à la ligne j vaut

`(l−1)theta+(t−c_j)`.

Ainsi sa somme de valeurs absolues est au plus 2(l−1)+1, puisque
`|t−c_j|<=1`. En ajoutant le bloc croisé, toute ligne du second groupe
a somme absolue au plus g+2l−1<=2m. Par symétrie,

`||E||_2<=||E||_infinity<=2m`.                            (IG.5)

Soit v=(a 1_g,beta 1_l)>0 le vecteur propre de A_* pour lambda,
normalisé par `g a²+l beta²=1`. Ses équations donnent

`lambda a=D beta`,
`lambda beta=t a+(F−t)beta`,
`(lambda+t)(a−beta)=(D−F)beta`.

Comme |D−F|=1 et beta²<=1/l,

`(a−beta)²<=1/[l(lambda+t)²]`.

Le fait que E1=0 donne exactement

`Ev=(0,(a−beta)(c−t1_l))`,
`v^tEv=0`.

En particulier, le quotient de Rayleigh de C au vecteur v vaut lambda.
Son résidu R=Ev satisfait

`||R||²=(a−beta)² eta(l−eta)/l`
`       <=eta(l−eta)/[l²(lambda+t)²]`
`       <=1/(4q²)`,                                     (IG.6)

car lambda>=n/m>=q et eta(l−eta)<=l²/4. Quand eta=0, le résidu est nul
et Cv=lambda v avec v>0 ; la norme de C est exactement lambda. Ceci
retrouve les réalisations équitables, sans invoquer l'estimation grossière.

## 4. Perturbation quadratique par complément de Schur

Sur v orthogonal, A_* a sa plus grande valeur propre <=0 : sa seule
valeur propre positive est lambda. La compression K de C sur cet espace
a donc `lambda_max(K)<=||E||<=2m`. Dans la décomposition selon v,

`C=[[lambda,R^t],[R,K]]`.

Soit mu=lambda_max(C)=||C||, la dernière égalité provenant de la
symétrie et de la non-négativité. Le quotient de Rayleigh donne mu>=lambda.
Lorsque q>2m, lambda>2m>=lambda_max(K). Si R=0, mu=lambda. Sinon,
le complément de Schur de l'équation propre donne

`mu−lambda=R^t(mu I−K)^(-1)R`
`          <=||R||²/(mu−2m)`
`          <=||R||²/(lambda−2m)`.

Les inégalités (IG.5)–(IG.6) et M<=||C|| donnent (IG.1). Cette estimation
par résidu est une forme classique du principe de Kato–Temple ; la preuve
élémentaire ci-dessus précise le gap réellement disponible ici.

Pour (IG.2), utiliser

`s/s_rel=(lambda/M)² = (1+[M−lambda]/lambda)^(-2)`
`                      >=1−2[M−lambda]/lambda`.

Puis lambda>=q et (IG.1) suffisent. Si q>=4m, q−2m>=q/2 donne (IG.3).
Toutes les constantes sont explicites ; la condition q>=4m autorise m
à varier. Pour m fixé, l'écart absolu de normes est O(q^(-3)).

## 5. L'ordre ne peut être amélioré uniformément

La classification à trois états de `integer_matrix_extrema.md` fournit
des familles où l'écart a précisément cet ordre. Prendre m=3 et l'une
des deux suites suivantes :

- n=3q+1 avec q pair, q→infini ;
- n=3q+2 avec q impair, q→infini.

Alors

`q³[M(n,3)−lambda] -> 4/81`,
`q⁴[1−lambda²/M(n,3)²] -> 8/81`,
`q⁶[lambda^(-2)−M(n,3)^(-2)] -> 8/81`.                  (IG.7)

Voici un calcul exact de ces limites. Poser delta=lambda−q. Dans la
première suite, la relaxation vérifie

`q(3delta−1)+2delta²+delta−1=0`.

Ainsi delta→1/3 et `q(delta−1/3)->4/27`. Dans la seconde suite,

`q(3delta−2)+2delta²−2delta=0`,

donc delta→2/3 et `q(delta−2/3)->4/27`. Ces convergences suivent aussi
directement des formules quadratiques de lambda.

Soit p_q le polynôme cubique de la matrice entière optimale, défini dans
la preuve à trois états. La réduction par l'équation quadratique de
lambda donne respectivement

`p_q(lambda)=(3q+1−3lambda)/4`,
`p_q(lambda)=(3q+2−3lambda)/4`.

Dans les deux cas, `q p_q(lambda)->−1/9`. La borne (IG.1) donne
M−lambda=O(q^(-3)). Sur l'intervalle [lambda,M], les expressions explicites
des cubiques impliquent uniformément `p_q'(z)/q² ->9/4`.
Le théorème des accroissements finis, avec p_q(M)=0, donne donc

`q³(M−lambda) -> (1/9)/(9/4)=4/81`.

Enfin lambda/q→1 et M/q→1 donnent les deux autres limites de (IG.7).
La puissance q^(-3) pour les normes, q^(-4) pour le succès relatif et
q^(-6) pour son écart absolu est donc optimale pour une borne uniforme
sur toutes les dimensions et tous les restes. Cela n'affirme pas que
chaque famille non divisible ait une constante strictement positive
de cet ordre, ni que la constante 1 dans (IG.3) soit optimale.

## 6. Portée de vérification et ressources

Les cinq exemples de la huitième boucle contrôlent séparément la
construction entière, les marges, le résidu et les bornes rationnelles.
Ils ne remplacent pas la preuve universelle. Le passage de la matrice
aux noyaux utilise la forme normale à deux tours déjà prouvée : même
encodeur et mêmes noyaux pour toutes les préparations et politiques
modulaires, aucune graine persistante offerte. Les probabilités optimales
peuvent être irrationnelles ; des noyaux rationnels approchent le même
supremum. Aucun coût de calcul ou de paramétrage n'est assimilé à la
mémoire persistante comptée.


**Complément ultérieur (même session).** `eventual_integer_balance.md`
prouve l’équilibre de tous les minimiseurs entiers pour
q>=64m(4m)^(2m), puis l’ordre Theta(q^(-3)) dans chaque classe où la
relaxation n’est pas atteinte. Ce résultat distinct utilise la construction
supérieure et une stabilité quantitative ; il ne découle pas du seul cas
d’égalité de la relaxation.


## Complément ultérieur : constante exacte

La dixième boucle renforce ces bornes dans
[sharp_integer_gap_asymptotics.md](sharp_integer_gap_asymptotics.md) : pour
chaque classe eta>0, l’écart multiplié par q³ converge vers la constante
explicite C_eta. Une autre construction, à deux arrondis, atteint cette
constante ; son ratio à l’écart optimal tend vers un. Les bornes et la
construction du présent texte restent valides. L’équilibre éventuel des
sous-degrés croisés est également démontré, avec seuil existentiel.
