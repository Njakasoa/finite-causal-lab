# Trois tours et deux états : relaxation exacte à marges entières

10 octobre 2026. Preuve analytique de la boucle douze, relue intégralement
par le sous-agent construction sans défaut identifié. Aucun calcul flottant,
certificat fini ou assistant de preuve
ne tient lieu de preuve universelle ici. Les outils de convexité et le maximum
diagonal sont connus ; l'audit précis est dans `literature/round12.md`.
La nouveauté de l'application entière n'est pas établie.

## 1. Contrat, norme et domaine de la relaxation

La préparation i appartient à n labels. Un même encodeur E(s|i) et les mêmes
noyaux Q sont choisis avant toutes les lois de préparation p et toutes les
politiques adaptatives. Le label est lu seulement par E, deux états persistants
sont comptés avant et après chacune des trois émissions, et le temps est
externe. Dans l'interface modulaire, l'action précède l'observation ; aucun
aléa commun extérieur ne persiste. La forme normale de
`preparation_robust_encoding.md` donne trois partitions des labels, chacune
en au plus deux blocs, et le succès robuste est la plus petite probabilité
de reproduire le mot préparé. L'erreur minimax TV vaut un moins ce succès.

Étiqueter les blocs par 0 et 1, en autorisant un bloc vide. Le tenseur
A=(A_ijk), i,j,k dans {0,1}, compte les labels dans chaque intersection.
Ses huit coefficients sont entiers non négatifs et leur somme est n.
Pour tout tenseur réel non négatif de même format, définir

    F_A(x,y,z)=sum_(i,j,k) A_ijk x_i y_j z_k,
    nu(A)=max F_A(x,y,z),
          x,y,z>=0, ||x||_3=||y||_3=||z||_3=1.         (BR.1)

La fonction nu est convexe en A et invariante sous les permutations des
trois modes et les échanges indépendants de 0 et 1 dans chaque mode.
Le maximum existe par compacité. Pour des vecteurs non normalisés,

    F_A(x,y,z)<=nu(A)||x||_3||y||_3||z||_3.            (BR.2)

Le rayon du pont `partition_hypergraph_bridge.md` est
Lambda=3 max F_A(x,y,z) sous ||x||_3³+||y||_3³+||z||_3³=1.
L'inégalité arithmético-géométrique sur les trois masses cubiques donne
Lambda=nu(A) : le maximum a une masse cubique 1/3 dans chaque part.
Par conséquent le meilleur succès pour le calendrier A vaut nu(A)^(-3).
Il s'agit du rayon H avec normalisation d'adjacence 1/2!, et non d'un rayon Z
sur une sphère euclidienne.

Fixer q>=1 entier et n=2q+1. Noter D_q l'ensemble des tenseurs réels non
négatifs de somme n dont les six marges à un indice sont entières :
par exemple d_1(i)=sum_(j,k) A_ijk doit être entier, et de même dans les
deux autres modes. Les entrées de ces tenseurs peuvent être fractionnaires.
L'ensemble entier I_q est inclus dans D_q.

**Théorème BR.1.** Poser a=(q−1)/3 et b=a+1. Le tenseur C_q a ses deux
coins 000 et 111 nuls, ses trois coefficients de poids de Hamming un égaux
à a et ses trois coefficients de poids deux égaux à b. Alors

    min_(A in D_q) nu(A)=lambda_q=nu(C_q).             (BR.3)

Les seuls minimiseurs de D_q sont les images de C_q par les échanges
indépendants des deux indices dans chaque mode. Les permutations de modes
ne créent pas d'autres tenseurs, puisque C_q est symétrique.

Soit t_q l'unique racine positive du polynôme

    (q−1)t^4+2(q+2)t^3−2(q−1)t−q−2=0.               (BR.4)

Cette racine appartient à (0,1), et

    lambda_q=((q−1)t_q²+(q+2)t_q)/(1+t_q³).           (BR.5)

Pour le problème entier, en posant M_q=min_(A in I_q) nu(A),

    M_q=lambda_q  si et seulement si  3 divise q−1.   (BR.6)

Dans ce cas, les minimiseurs entiers sont exactement les images décrites
ci-dessus. Dans les deux autres classes, M_q>lambda_q ; aucune constante
quantitative de cet écart n'est affirmée par ce théorème.

La condition « marges entières » est essentielle. Sur tous les tenseurs
réels non négatifs de masse n sans cette condition, le tenseur uniforme
A_ijk=n/8 atteint nu(A)=n/2, strictement inférieur à lambda_q.

## 2. Maximum diagonal : preuve autonome de l'outil connu

**Lemme BR.2.** Si A est non négatif et invariant sous les permutations
de ses trois indices, alors

    nu(A)=max_(r,s>=0,r³+s³=1) F_A((r,s),(r,s),(r,s)). (BR.7)

Pour le démontrer, poser X_i=x_i³, Y_j=y_j³, Z_k=z_k³. Sur le produit
de trois simplexes, la fonction

    G_A(X,Y,Z)=sum A_ijk (X_i Y_j Z_k)^(1/3)

est concave : chaque moyenne géométrique à trois variables est concave
sur l'orthant non négatif, et les coefficients sont non négatifs.
Cette concavité découle directement de Hölder, appliqué aux termes de
la combinaison convexe. La symétrie de A rend G_A invariant sous les
permutations des trois arguments. La moyenne des six permutations de
(X,Y,Z) vaut (W,W,W), avec W=(X+Y+Z)/3. Jensen donne

    G_A(W,W,W)>=G_A(X,Y,Z).

Prendre les racines cubiques composante par composante prouve le lemme,
y compris aux bords du simplexe. C'est le cas ordre=p=3 du théorème 2
de Nikiforov, *Combinatorial methods for the spectral p-norm of
hypermatrices*, arXiv:1605.08665. Le lemme s'applique à un tenseur
symétrique donné ; il ne permet pas de supposer un minimiseur entier
symétrique.

Pour C_q, le polynôme diagonal est 3(a r²s+b rs²). Il est nul aux deux
extrémités r=0 ou s=0 et positif à l'intérieur, car b>0. Tout maximiseur
diagonal a donc r,s>0. En écrivant t=r/s,

    f_q(t)=3(a t²+b t)/(1+t³),  t>0.

L'annulation de sa dérivée équivaut à
a t^4+2b t^3−2a t−b=0. Pour a>0, les coefficients non nuls ont une seule
variation de signe ; la règle de Descartes donne au plus une racine
positive. La valeur à 0 est −b<0 et celle à 1 est b−a=1>0 : cette racine
existe et appartient à (0,1). Pour a=0, l'équation est 2t³−1=0 et la
même conclusion tient. La nullité aux extrémités et l'unicité du point
stationnaire montrent qu'il donne le maximum. Cela démontre (BR.4)–(BR.5)
et fournit un vecteur v=(r,s), r³+s³=1, avec 0<r<s.
Le point t=1 a valeur n/2 et n'est pas le maximum ; ainsi lambda_q>n/2.

## 3. Contraction réelle vers des marges équilibrées

Une matrice bistochastique P contracte la norme l³. En effet, Jensen
donne pour chaque j

    ((P^t x)_j)^3 <= sum_i P_ij x_i³,

et la somme sur j donne ||P^t x||_3³<=||x||_3³. Pour une action de P
sur un mode, l'identité F_(P·A)(x,y,z)=F_A(P^t x,y,z) et (BR.2) impliquent
nu(P·A)<=nu(A). La masse totale et les marges des autres modes sont
conservées.

Soit A dans D_q. Orienter indépendamment chaque mode pour que ses marges
soient k_j,n−k_j avec k_j<=q ; cette inégalité utilise leur intégralité.
Pour ce mode, poser

    theta_j=(q−k_j)/(n−2k_j),
    P_j=[[1−theta_j,theta_j],[theta_j,1−theta_j]].

Le dénominateur est positif et 0<=theta_j<1/2. La première marge après
transformation est k_j+theta_j(n−2k_j)=q ; l'autre est q+1. Agir sur les
trois modes donne

    B=(P_1 tensor P_2 tensor P_3)A,
    nu(B)<=nu(A),
    d_j(B)=(q,q+1), j=1,2,3.                         (BR.8)

Les entrées de B peuvent cesser d'être entières. Ce passage est légitime
pour une borne inférieure sur nu(A) ; ce n'est pas un rééquilibrage entier
qui prouverait, à lui seul, l'équilibre de tous les minimiseurs de I_q.

Moyenner B sur les six permutations des modes donne un tenseur symétrique
bar B avec les mêmes marges et nu(bar B)<=nu(B). Noter u=bar B_000,
w=bar B_111, alpha les trois coefficients de poids un et beta ceux de
poids deux. Les deux marges imposent

    u+2alpha+beta=q,  alpha+2beta+w=q+1,
    alpha=(q−1−2u+w)/3,
    beta=(q+2+u−2w)/3.                              (BR.9)

Évaluer au vecteur v=(r,s) qui maximise C_q. Une identité exacte donne

    F_(bar B)(v,v,v)−F_(C_q)(v,v,v)
        =u*r*(r−s)^2+w*s*(r−s)^2 >=0.               (BR.10)

On obtient la chaîne

    nu(A)>=nu(B)>=nu(bar B)>=F_(bar B)(v,v,v)
          >=lambda_q.                              (BR.11)

C_q appartient à D_q : ses marges sont 2a+b=q et a+2b=q+1.
Il atteint la borne, ce qui prouve (BR.3).

## 4. Tous les cas d'égalité

Supposons nu(A)=lambda_q pour A dans D_q, après les orientations de la
section précédente. Toutes les inégalités de (BR.11) sont des égalités.
Comme r,s>0 et r!=s, (BR.10) force u=w=0. Les coins sont invariants par
permutation des modes, donc ce sont aussi les deux coins de B.

L'évaluation sur le même vecteur dans les trois modes est invariante par
la moyenne des permutations. Ainsi

    lambda_q=F_B(v,v,v)
            =F_A(P_1^t v,P_2^t v,P_3^t v)
            <=nu(A) product_(j=1)^3 ||P_j^t v||_3.   (BR.12)

Chaque facteur est au plus un. Si theta_j>0, les deux lignes de P_j^t
mélangent r et s avec des coefficients strictement compris entre zéro
et un. La stricte convexité de x^3 sur les réels positifs impose alors
||P_j^t v||_3<1, contredisant (BR.12). Tous les theta_j sont donc nuls.
Les marges de A étaient déjà (q,q+1), et B=A. Les deux coins de A sont
nuls, et F_A(v,v,v)=nu(A).

Pour i dans {1,2,3}, noter e_i le mot dont le seul bit un est i,
a_i=A_(e_i), b_i=A_(1−e_i), et S=sum_i a_i. La marge zéro du mode i
donne S−a_i+b_i=q. La somme des six coefficients est n ; il en résulte

    S=q−1,  b_i=a_i+1.                              (BR.13)

Le tuple (v,v,v) est intérieur au domaine positif et maximise F_A sous
les trois contraintes de norme. Les multiplicateurs de Lagrange et
l'homogénéité séparée donnent, pour chaque mode i,

    gradient_i F_A(v,v,v)=nu(A)*(r²,s²).             (BR.14)

En particulier toutes les dérivées correspondant à la coordonnée zéro
sont égales. Cette dérivée dans le mode i vaut

    (S−a_i)rs+(a_i+1)s².

La différence entre les modes i et j vaut (a_i−a_j)s(s−r). Comme
s(s−r)>0, (BR.14) impose a_i=a_j pour tous i,j. Par (BR.13),
a_i=(q−1)/3 et b_i=(q+2)/3 : le tenseur orienté A est exactement C_q.
Réciproquement, ses échanges d'indices préservent la norme et les marges
entières. Cela caractérise tous les cas d'égalité dans D_q.

C_q a des entrées entières exactement lorsque 3 divise q−1. Si cette
divisibilité échoue, aucun élément de I_q n'atteint lambda_q. L'ensemble
I_q est fini et non vide ; son minimum est donc strictement supérieur.
Cela prouve (BR.6), avec l'ensemble complet des minimiseurs lorsque
l'égalité arithmétique est possible.

## 5. Conséquence opérationnelle et limite du résultat

Pour n=6h+3, h>=0 entier, le calendrier qui place h labels sur chacun des
trois mots de poids un et h+1 labels sur chacun des trois mots de poids
deux est globalement optimal parmi tous les simulateurs à deux états et
trois tours du contrat ci-dessus. Son succès robuste est lambda_(3h+1)^(-3)
et son erreur est 1−lambda_(3h+1)^(-3). Les seules orbites de calendriers
optimaux sont celles décrites au théorème. Le mot « calendrier » distingue
ce résultat d'une classification de tous les noyaux probabilistes qui
peuvent représenter le même calendrier.

Pour h=0, t³=1/2 et lambda_1³=4 ; on retrouve le succès 1/4 à n=3.
Le pont spectral fournit l'atteinte par des noyaux réels. Des noyaux
rationnels peuvent approcher leur succès arbitrairement ; cette preuve
ne prétend pas que les probabilités optimales soient toujours rationnelles.

Pour n congru à 1 ou 5 modulo 6, le théorème établit seulement la borne
relâchée stricte et l'impossibilité entière de l'atteindre. Il ne démontre
ni l'équilibre global des marges des minimiseurs entiers ni l'optimalité
du candidat dont les trois a_i sont les arrondis équilibrés de (q−1)/3.
Ces affirmations exigent des arguments supplémentaires.
