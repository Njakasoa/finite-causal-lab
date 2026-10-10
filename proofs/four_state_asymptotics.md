# Constante exacte de l’écart entier à quatre états

10 octobre 2026. Dérivation analytique indépendante par counterexamples,
relue par root. La formule est aussi une spécialisation du théorème
général relu dans `sharp_integer_gap_asymptotics.md`.
Aucun calcul flottant, aucune énumération exhaustive et aucune formalisation
compilée ne sont utilisés. Les outils spectraux et la relaxation sont connus ;
l'antériorité de cette optimisation entière asymptotique reste à auditer.

## 1. Énoncé

Écrire n=4q+r et

`M(n,4)=min{||A||_2 : A entière non négative 4×4, somme A=n}`.

Considérer r=1 ou r=3. La relaxation globale connue vaut respectivement

`lambda_1(q)=(2q-1+sqrt(16q^2+20q+13))/6`,
`lambda_3(q)=(2q+3+sqrt(16q^2+12q+9))/6`.

Alors, dans chacune des classes obstructives du tableau,

`lim q^3 [M(4q+r,4)-lambda_r(q)] = 9/128`.                 (FS.1)

| Reste r | Degré singleton D | Autre degré F | Classes obstructives |
|---:|---:|---:|---|
| 1 | q+1 | q | q=0 ou 1 modulo 3 |
| 3 | q | q+1 | q=1 ou 2 modulo 3 |

Dans la classe restante, 3 divise D et le minimum est exactement lambda.
Le reste r=2 est déjà exactement réalisable à tous q. Aucun résultat
exact à q fini dans les classes obstructives n'est affirmé ici.

Les constantes correspondantes pour s=M^(-2) et s_rel=lambda^(-2) sont

`q^4(1-s/s_rel)->9/64`,
`q^6(s_rel-s)->9/64`.

Il s'agit du contrat à un encodeur commun compté dans les quatre états,
deux émissions et aucun aléa extérieur persistant. Le même encodeur et
les mêmes noyaux garantissent toutes les préparations et les politiques
modulaires déjà définies dans `preparation_robust_encoding.md`.

## 2. Structure déjà démontrée et exclusion des sous-degrés dispersés

On utilise `eventual_integer_balance.md`, sans supposer la symétrie d'un
minimiseur. Pour q suffisamment grand, tout minimiseur se met, par
permutations indépendantes, sous la forme

```text
A = [ 0   x^t ]
    [ y    Z  ],
```

où x,y sont trois entiers non négatifs de somme D, la ligne et la colonne
singleton ont degré D, et les trois autres lignes et colonnes ont degré F.
Poser `t=D/3` et `eta=D mod 3`, donc eta=1 ou 2 dans les classes étudiées.

Soit v=(a,b,b,b)>0 le vecteur unitaire du quotient optimal, et h=a-b.
Les identités déjà prouvées donnent

`q^2 h^2 ->9/64`,
`v^t A v=lambda`,
`A v-lambda v=(0,h(y-t1))`,
`A^t v-lambda v=(0,h(x-t1))`.

Dans la dilation symétrique de A, tester z=(v,v)/sqrt(2) donne donc

`M^2-lambda^2 >= (h^2/2)(||x-t1||^2+||y-t1||^2)`.         (FS.2)

Une distribution entière de trois nombres de somme D a variance minimale
`eta(3-eta)/3=2/3` autour de t, atteinte par floor(t),ceil(t). Si elle
n'a pas cette forme, sa variance est au moins 8/3 : la somme des carrés
entiers augmente d'au moins deux, par parité et stricte minimalité.

Ainsi, si x OU y n'est pas équilibré, (FS.2) impose, le long de toute
suite de tels minimiseurs,

`liminf q^3(M-lambda) >= (9/64)(5/3)/2=15/128`.

Mais la construction de `integer_gap_asymptotics.md`, avec son résidu
exact, donne

`limsup q^3(M-lambda)<=3/32=12/128` ;

c'est aussi (LB.12) de `eventual_integer_balance.md` à g=1,l=3.
La contradiction montre que, pour q assez grand, x et y sont TOUS DEUX
équilibrés, pour tous les minimiseurs.

Poser

`e=(2,-1,-1)/3`.

Des permutations indépendantes des trois lignes et des trois colonnes
non singleton placent la coordonnée exceptionnelle en premier. On a alors

`x=y=t1+epsilon e`,

avec epsilon=1 pour eta=1, epsilon=-1 pour eta=2. Cette égalité des deux
vecteurs ne suppose aucune symétrie du bloc Z ni de la matrice A.

## 3. Programme limite couvrant les matrices non symétriques

Prendre une suite quelconque de minimiseurs dans une classe obstructive,
alignés comme ci-dessus. Les entrées de Z/q sont bornées. Après extraction,

`Z/q -> B`,

où B est une matrice réelle non négative 3×3 dont TOUTES les sommes de
lignes et de colonnes valent 2/3. En particulier `||B||_2<=2/3`.
La matrice normalisée A/q tend vers

```text
A_0(B) = [ 0       (1/3)1^t ]
         [ (1/3)1     B     ].
```

Elle préserve, ainsi que sa transposée, la décomposition orthogonale en
vecteurs constants sur chacun des deux groupes et en

`W={ (0,w) : w dans R^3, somme w=0 }`.

Sur le premier espace, son quotient symétrique a valeurs propres 1 et
-1/3. Sur W, elle agit par B, de norme au plus 2/3. La valeur singulière
maximale 1 est donc simple et uniformément séparée des autres par au
moins 1/3. Dans la dilation symétrique, la valeur propre maximale 1
possède le même écart positif ; la valeur propre -1 ne gêne pas cet écart.

### 3.1. Formule précise du coefficient par complément de Schur

Dans la dilation `G=[[0,A],[A^t,0]]`, le vecteur unitaire z=(v,v)/sqrt(2)
a quotient de Rayleigh lambda et résidu

`R=epsilon h (0,e,0,e)/sqrt(2)`.

Comprimer G sur z orthogonal, et appeler K la compression. Le gap
normalisé établi ci-dessus assure, pour q grand,

`lambda_max(K)/q <=2/3+o(1)`,

tandis que M/q et lambda/q tendent vers 1. Le complément de Schur donne
exactement

`M-lambda=R^t(M I-K)^(-1)R`.

Les compressions, leurs projections et leurs résolvantes normalisées
convergent le long de la sous-suite choisie. Le résidu est dans les
deux copies de W ; sur cet espace la dilation limite agit par
`[[0,B],[B^t,0]]`. On obtient donc

`q^3(M-lambda) -> (9/128) F(B)`,                           (FS.3)

où, en écrivant e deux fois comme un vecteur de dimension six,

```text
H(B) = [ I_3    -B  ],
       [ -B^t   I_3 ]

F(B) = [e;e]^t H(B)^(-1) [e;e].
```

La matrice H(B) est positive définie, avec plus petite valeur propre
au moins 1/3. Cette formule est donc continue sur TOUT le compact des
matrices B admissibles. Elle couvre les concurrents non symétriques.

La même formule vaut pour une suite de témoins à marges équilibrées,
x=y=t1+epsilon e, dont Z/q converge vers B : le gap uniforme donne
alors directement M_témoin-lambda=O(q^(-3)) et la même limite.

## 4. Résolution du programme limite par convexité

La fonction F est convexe en B. En effet,

`F(B)=max_z [2[e;e]^t z-z^t H(B)z]`,

et chaque expression maximisée est affine en B. Elle vérifie aussi

`F(B^t)=F(B)`,
`F(PBP^t)=F(B)`

si P échange les deux dernières coordonnées, puisque Pe=e.

Moyenner B avec sa transposée et leurs conjuguées par P ne fait donc
pas augmenter F. La matrice obtenue est de la forme

```text
Bbar = [ a   b   b ]
       [ b   c   d ]
       [ b   d   c ],
```

avec a,b,c,d>=0, `a+2b=2/3`, `b+c+d=2/3`. On calcule

`Bbar e=(a-b)e=(3a/2-1/3)e`.

Ainsi

`F(B)>=F(Bbar)`
`       =(4/3)/(1-(3a/2-1/3)) >=1`,                       (FS.4)

car a>=0 et le dénominateur est positif. L'égalité est réalisable,
par exemple avec

`B_*=(J_3-I_3)/3`.

Le minimum du programme limite vaut donc EXACTEMENT un. Le raisonnement
ne remplace jamais un concurrent entier par une matrice symétrique
entière : le moyennage n'intervient qu'au niveau du programme limite
réel, après avoir conservé tous les concurrents dans (FS.3).

## 5. Témoins entiers explicites réalisant la limite

Écrire D=3k+eta, avec eta=1 ou 2. Choisir

`x=(k+1,k,k)` si eta=1,
`x=(k,k+1,k+1)` si eta=2.

Ainsi x=(x_1,x_2,x_2)=t1+epsilon e. Poser

`s_1=F-x_1`, `s_2=F-x_2`,
`u=floor(s_1/2)`, `w=ceil(s_1/2)`, `zeta=s_2-w`,

et construire

```text
Z_q = [ 0   u       w    ],
      [ u   w-u     zeta ]
      [ w   zeta    0    ]

C_q = [ 0    x^t ]
      [ x    Z_q ].
```

Pour q>=2, les s_i sont des entiers positifs et `|s_1-s_2|=1`.
Donc `s_2>=ceil(s_1/2)` et zeta>=0. Toutes les entrées sont entières
non négatives. Les marges de Z_q sont exactement `(s_1,s_2,s_2)`,
donc celles de C_q sont `(D,F,F,F)`. Sa somme vaut 4q+r.

Enfin `Z_q/q -> (J_3-I_3)/3`. La formule de la section 3 donne

`q^3(||C_q||_2-lambda)->9/128`.

Toute suite de minimiseurs possède une sous-suite à limite B ; (FS.3)
et (FS.4) en minorent le coefficient par 9/128. La construction C_q
fournit la majoration correspondante. Ceci prouve (FS.1).

La construction est même asymptotiquement exacte pour l'écart :

`(||C_q||_2-lambda)/(M-lambda)->1`

dans chacune des quatre classes obstructives. Dans une classe d'égalité,
les deux écarts peuvent être nuls et aucun rapport 0/0 n'est formé.

## 6. Portée de la preuve

Le résultat donne une limite exacte à m=4, pas une formule du minimum
pour chaque q fini. Il ne classe pas tous les blocs Z_q optimaux. Les
perturbations bornées du témoin construit ici peuvent influer sur les
termes d'ordre supérieur.

La réduction initiale dépend du théorème déjà prouvé d'équilibre éventuel.
L'exclusion des sous-degrés dispersés utilise l'écart strict entre 15/128
et 12/128, non une hypothèse de symétrie ou un optimum numérique.
Le point central de cette vérification distincte est la résolution convexe de la résolvante
sur la face limite des matrices à marges 2/3. La normalisation du résidu
est celle d'un vecteur unitaire en dimension quatre, puis de sa dilation
en dimension huit ; elle explique le facteur 9/128 dans (FS.3).
