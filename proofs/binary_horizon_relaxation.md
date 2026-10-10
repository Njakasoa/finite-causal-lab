# Deux états à horizon arbitraire : relaxation à marges entières

10 octobre 2026, boucle treize. Preuve analytique autonome, relue intégralement
par les sous-agents littérature et contre-exemples, sans défaut identifié.
Les outils de concavité, de contraction bistochastique, de maximum diagonal
et de minimisation convexe à moyenne fixée sont connus ; aucune priorité
bibliographique, vérification finie ou formalisation compilée n'est affirmée.

## 1. Contrat, domaine et énoncé

Le contrat est celui de `preparation_robust_encoding.md` : un même encodeur
E(s|i) et les mêmes noyaux Q servent pour toutes les préparations et toutes
les politiques adaptatives. Le label i n'est disponible qu'à l'encodeur,
deux états persistants sont comptés, l'horloge est externe et aucun aléa
commun extérieur ne persiste. L'action précède l'observation. La forme
normale donne T partitions des n labels en au plus deux blocs, représentées
par un tenseur entier A indexé par {0,1}^T, de masse n. Les blocs vides
sont permis. L'erreur TV minimax est un moins le succès robuste.

Pour tout tenseur réel non négatif A, définir

    F_A(x^(1),...,x^(T)) = sum_e A_e product_i x^(i)_(e_i),
    nu(A) = max F_A(x^(1),...,x^(T)),
            x^(i)>=0, sum_j (x^(i)_j)^T=1 pour chaque i.       (BH.1)

Pour T>=2, la normalisation du pont `partition_hypergraph_bridge.md`
donne Lambda=nu(A), donc le meilleur succès d'un calendrier entier A
vaut nu(A)^(-T). En effet, dans la définition globale de Lambda,
l'inégalité arithmético-géométrique sur les T masses des parts impose
une masse 1/T par part. La norme (BH.1) n'est pas la norme euclidienne
d'un tenseur, sauf lorsque T=2.

Fixer q>=1 et T>=2 entiers, et poser n=2q+1. Le domaine D(n,T) contient
les tenseurs REELS non négatifs de masse n dont les 2T marges à un indice
sont entières. Le domaine I(n,T) impose en outre que toutes les cellules
soient entières. Ainsi I(n,T) est un ensemble fini inclus dans D(n,T).

Définir les entiers

    k = floor(T(q+1)/n),
    b = T(q+1) - kn,
    a = n-b.                                                   (BH.2)

Alors 1<=k<=T-1, a>0 et 0<=b<n. Pour une cellule e, écrire |e| pour
son poids de Hamming. Le tenseur C répartit la masse a uniformément
sur la couche |e|=k et la masse b uniformément sur |e|=k+1 ; la seconde
couche est absente lorsque b=0. Ses marges valent (q,q+1).

**Théorème BH.1.** La valeur de la relaxation est

    min_(A dans D(n,T)) nu(A) = lambda,
    lambda = max_(r>0) (a r^k+b r^(k+1))/(1+r^T).                (BH.3)

Le maximum scalaire est atteint en un unique r>1, racine positive de

    ak+b(k+1)r-a(T-k)r^T-b(T-k-1)r^(T+1)=0.                    (BH.4)

Après des échanges indépendants des états 0 et1 dans chaque mode,
TOUS les minimiseurs réels sont exactement les tenseurs tels que :

1. les cellules hors des couches k et k+1 sont nulles ;
2. la masse de la couche k vaut a et celle de la couche k+1 vaut b ;
3. dans chaque mode i, les masses des cellules de chaque couche dont
   le bit i vaut1 sont respectivement

       sum_(|e|=k,e_i=1) A_e = ka/T,
       sum_(|e|=k+1,e_i=1) A_e = (k+1)b/T.                     (BH.5)

Ces conditions impliquent les marges (q,q+1). Elles n'imposent pas la
symétrie du tenseur et ne donnent pas une orbite unique en général.

**Théorème BH.2.** Le minimum entier M(n,T) vaut lambda si et seulement si

    T divise ka,
    ou, de manière équivalente, T divise k(k+1)n.               (BH.6)

Dans ces cas les tenseurs entiers satisfaisant (BH.5), et leurs images
par les échanges d'états, sont exactement les minimiseurs entiers.
Sinon M(n,T)>lambda. Cette stricte inégalité ne fournit pas à elle seule
une estimation quantitative de l'écart, ni la structure des minimiseurs
entiers dans les classes obstructives.

## 2. Deux outils élémentaires

Écrire p^(i)_j=(x^(i)_j)^T. Sur le produit des simplexes, la fonction

    G_A(p^(1),...,p^(T)) = sum_e A_e product_i (p^(i)_(e_i))^(1/T)

est concave : chaque moyenne géométrique à T variables est concave.
Elle est continue jusqu'au bord. Si A est invariant sous les permutations
des modes, moyenner les T! permutations des arguments et appliquer Jensen
montre que le maximum de G_A est atteint avec tous les arguments égaux.
Ainsi un tenseur symétrique non négatif a un maximiseur diagonal pour
la norme l^T. Cette propriété connue est ici démontrée pour la normalisation
exactement utilisée ; elle ne rend pas symétrique un minimiseur ENTIER.

Deuxièmement, toute matrice bistochastique P contracte la norme l^T.
Jensen donne

    sum_j ((P^t x)_j)^T <= sum_j sum_i P_ij x_i^T = ||x||_T^T.

Si P agit sur un mode de A, son action transfère P^t sur l'argument
correspondant de F_A. Par homogénéité de chaque argument, elle ne peut
augmenter nu. Pour T>1, x positif avec deux composantes distinctes,
et P=[[1-theta,theta],[theta,1-theta]] avec 0<theta<1, la contraction
est stricte, par stricte convexité de t -> t^T.

## 3. Candidat et unique maximum scalaire

Le tenseur C est symétrique. Le premier outil donne son maximum sur
les vecteurs identiques (u,v), avec u^T+v^T=1. Pour u>0, poser r=v/u.
Le polynôme diagonal vaut exactement la fonction dans (BH.3).
Sa dérivée a le signe du polynôme (BH.4), après suppression du facteur
positif r^(k-1)/(1+r^T)^2. Les coefficients non nuls de ce polynôme
ont une seule variation de signe, ordonnés par degré décroissant.
Il a donc au plus une racine positive par la règle de Descartes.
Sa valeur en1 est

    2(ka+(k+1)b)-T(a+b) = 2T(q+1)-Tn = T>0,

et son terme dominant est négatif. Il a donc exactement une racine
positive r, qui vérifie r>1 ; la dérivée est positive avant et négative
après. Les bords ne créent pas un autre maximum. En particulier, si
k+1=T, la limite à l'infini est b et la fonction décroît vers elle.
On a lambda>n/2, puisque la valeur en1 est n/2 et la dérivée y est positive.

Lorsque b=0, les mêmes arguments donnent explicitement

    r^T=k/(T-k),
    lambda=n r^k/(1+r^T).                                      (BH.7)

Ici k=T(q+1)/n>T/2. Le cas d'une seule couche ne crée donc pas de
maximiseur uniforme ni de défaut de stricte contraction.

## 4. Borne universelle et équilibre nécessaire des marges

Soit A dans D(n,T). Orienter chaque mode pour que ses marges soient
(c_i,n-c_i), avec c_i<=q ; cette inégalité utilise l'intégralité des
marges. Poser

    theta_i=(q-c_i)/(n-2c_i),
    P_i=[[1-theta_i,theta_i],[theta_i,1-theta_i]].

On a 0<=theta_i<1/2. Le tenseur B=(tensor_i P_i)A est non négatif,
de masse n, et ses marges sont toutes (q,q+1). La contraction donne
nu(B)<=nu(A). Ce passage est réel et n'est pas un rééquilibrage entier.

Noter w_j la masse de B sur la couche de poids j. Alors

    sum_j w_j=n,     sum_j j w_j=T(q+1)=ka+(k+1)b.

Fixer r>1 obtenu à la section3. La suite j -> r^j est strictement convexe.
La droite passant par (k,r^k) et (k+1,r^(k+1)) est strictement en dessous
de (j,r^j) pour tout entier j hors de {k,k+1}. Donc

    sum_j w_j r^j >= a r^k+b r^(k+1),                            (BH.8)

avec égalité si et seulement si B est porté par ces deux couches.
Si b=0, la contrainte de moyenne force alors toute la masse sur k.
Poser u=(1+r^T)^(-1/T), v=(u,ru). On obtient

    nu(A) >= nu(B) >= F_B(v,...,v) >= lambda.                    (BH.9)

Le candidat C atteint lambda ; cela établit la valeur relâchée.

Supposons maintenant nu(A)=lambda. Par (BH.9), F_B(v,...,v)=lambda.
D'autre part,

    F_B(v,...,v) = F_A(P_1^t v,...,P_T^t v)
                 <= nu(A) product_i ||P_i^t v||_T.

Comme v est positif et ses composantes sont distinctes, une seule
valeur theta_i>0 rendrait ce produit strictement inférieur à1. Il faut
donc theta_i=0 pour tout i. Ainsi A avait déjà les marges (q,q+1),
et A=B. L'égalité dans (BH.8) impose son support, puis ses masses de
couches sont nécessairement a et b.

## 5. Régularité de chaque couche : nécessité et suffisance

Pour un tenseur minimal ainsi orienté, définir

    d_i = sum_(|e|=k,e_i=1) A_e,
    e_i = sum_(|e|=k+1,e_i=1) A_e.

Le vecteur commun v=(u,ru) est un maximiseur strictement positif.
Les équations de Lagrange pour chaque sphère l^T donnent

    partial_(x^(i)_j) F_A(v,...,v) = lambda v_j^(T-1).

Le multiplicateur vaut lambda parce que F_A est homogène de degré1
dans chacun de ses arguments. Pour la coordonnée1, cette équation
équivaut à

    d_i r^k+e_i r^(k+1)=lambda r^T.                             (BH.10)

On a aussi d_i+e_i=q+1. Puisque r!=1, ces deux équations rendent d_i
et e_i indépendants de i. En sommant sur les modes,

    sum_i d_i=ka,     sum_i e_i=(k+1)b,

d'où (BH.5). Cette argumentation vaut aussi lorsque b=0.

Réciproquement, supposons (BH.5). Le polynôme scalaire stationnaire
(BH.4) équivaut à

    ka r^k+(k+1)b r^(k+1)=T lambda r^T.

Cela donne (BH.10) pour chaque mode. Pour la coordonnée0, l'équation
complémentaire suit en soustrayant de

    a r^k+b r^(k+1)=lambda(1+r^T).

Toutes les équations de Lagrange sont donc satisfaites en v.
Dans les variables de probabilité p, la dérivée de G_A dans chaque
coordonnée est lambda/T au point intérieur p=(u^T,r^T u^T) répété.
La concavité de G_A implique alors que ce point est un maximum global
sur le produit des simplexes : sa tangente est constante sur ce domaine.
Ainsi nu(A)=lambda. Ni connexité ni irréductibilité ne sont nécessaires.
Cette preuve termine la classification de tous les minimiseurs réels.

## 6. Atteinte entière et construction explicite

Si A est entier et minimal, (BH.5) impose T|ka et T|(k+1)b. Leur somme
vaut T(q+1), donc une seule de ces conditions suffit. Or

    a=(k+1)n-T(q+1),

ce qui rend T|ka équivalent à T|k(k+1)n.

Pour montrer la suffisance, utiliser le lemme élémentaire suivant.
Pour 0<=ell<=T et N>=0 entiers avec T|ell N, il existe un multiensemble
de N sous-ensembles de taille ell de {0,...,T-1}, dans lequel chaque
coordonnée apparaît exactement ell N/T fois. Prendre, pour j=0,...,N-1,

    E_j={j ell,j ell+1,...,j ell+ell-1} modulo T.                 (BH.11)

Chaque E_j contient ell coordonnées distinctes. La concaténation des
listes couvre les entiers de0 à ell N-1, donc chaque résidu apparaît
ell N/T fois. Les répétitions d'un même sous-ensemble sont autorisées.
Pour ell=0, utiliser N exemplaires de l'ensemble vide ; pour N=0,
le multiensemble est vide.

Appliquer (BH.11) à (ell,N)=(k,a) puis (k+1,b). Le tenseur qui compte
ces cellules est entier et vérifie (BH.5). Ses n cellules avec
multiplicités définissent un calendrier sur n labels distincts. Le
pont spectral fournit des probabilités réelles optimales ; aucune
rationalité de ces probabilités n'est prétendue en général.

Lorsque la divisibilité échoue, aucun tenseur entier n'atteint lambda.
Le domaine entier étant fini, son minimum est strictement supérieur.
Cela prouve BH.2.

## 7. Conséquences arithmétiques et absence d'unicité

Si n>T et T est impair, k=(T-1)/2 et k(k+1)=(T²-1)/4 est premier
avec T. La relaxation est donc atteinte dans le domaine entier
exactement lorsque T divise n.

Si n>T et T est pair, écrire T=2h. Alors k=h, b=h, a=n-h et la
condition devient 2|n-h. Puisque n est impair :

    T=2 modulo4 : atteinte entière pour tout n impair >T ;
    T=0 modulo4 : aucune atteinte entière pour n impair >T.       (BH.12)

Ces résultats résolvent l'optimum entier dans les classes atteignables,
avec succès lambda^(-T). Les autres classes restent seulement bornées
par la relaxation présente. En particulier T=3 retrouve l'atteinte
exactement pour q=1 modulo3, déjà établie à la boucle douze.

Lorsque b=0, n divise T(q+1), donc n divise T car gcd(n,q+1)=1.
L'atteinte entière est alors automatique, et (BH.7) donne

    lambda^T=q^(T-k)(q+1)^k.

C'est le cas d'égalité de la borne entropique antérieure, dont la
convention de normalisation est conservée.

La classification réelle n'implique pas une orbite unique. Exemple :
T=4,n=3 donne k=2,a=1,b=2. Sur les quatre cellules de poids3,
mettre une masse1/2. La couche2 peut être uniforme (six masses1/6),
ou portée sur {1,2} et {3,4}, chacune de masse1/2. Les degrés de la
couche2 sont1/2, ceux de la couche3 sont3/2. Les deux tenseurs minimisent
la relaxation ; leurs supports de tailles10 et6 empêchent toute équivalence
par permutation des modes ou échanges d'états.

L'absence d'unicité subsiste dans le problème entier atteint. Pour
T=6,n=7, on a k=3,a=4,b=3. Mettre une cellule de multiplicité1 sur
chacun des ensembles {1,2,3,4}, {1,2,5,6}, {3,4,5,6}. La couche3 peut
être soit deux exemplaires de {1,2,3} et deux de {4,5,6}, soit un
exemplaire de chacun de {1,2,3}, {1,4,5}, {2,4,6}, {3,5,6}. Dans
chaque couche, toutes les coordonnées ont degré2. Les deux calendriers
sont optimaux, avec supports de tailles5 et7, donc non équivalents.

## 8. Bords et portée de la preuve

Pour T=1, la norme l^1 donne nu(A)=max(A_0,A_1). Le domaine à marges
entières coïncide avec le domaine entier, et le minimum vaut q+1,
atteint seulement par (q,q+1) et son échange. Il n'y a pas de maximum
scalaire intérieur ni de stricte contraction l^1 ; ce cas est séparé.
Pour n<=2, le modèle opérationnel à deux états reproduit exactement
la source ; le théorème ci-dessus suppose n=2q+1>=3.

La contrainte de marges entières est indispensable : sans elle, le
tenseur uniforme de masse n atteint la borne n/2, strictement inférieure
à lambda. La preuve ne suppose ni symétrie ni équilibre des concurrents
initiaux. Elle n'établit pas que les minimiseurs ENTIERS des classes
obstructives ont des marges équilibrées. Elle caractérise exactement
le relaxé, tous ses cas d'égalité et les classes où cette borne est
réalisée par un calendrier entier.
