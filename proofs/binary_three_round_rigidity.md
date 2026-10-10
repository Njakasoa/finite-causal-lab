# Trois tours binaires : rigidité de l'équilibrage entier

10 octobre 2026. Lemme proposé par le sous-agent construction, dérivation
stationnaire et réduction algébrique relues indépendamment par le sous-agent
antériorité. Preuve analytique ; aucune formalisation compilée ni nouveauté
établie. Le calcul rationnel fini décrit à la fin est auxiliaire.

## 1. Domaine et résultat

On conserve le contrat de `binary_three_round_construction.md` : deux états
persistants, trois tours, action avant observation, un même encodeur et les
mêmes noyaux pour toutes préparations et politiques, horloge externe et aucun
aléa partagé persistant extérieur. La présente preuve est une classification
des calendriers de la forme normale, et non des différentes représentations
possibles de leurs noyaux.

Pour q>=1 entier et a=(a_1,a_2,a_3) entier non négatif de somme q−1,
le tenseur A(a) est défini par

    A_000=A_111=0,
    A_(e_i)=a_i,  A_(1−e_i)=a_i+1.

Noter Lambda(a) sa norme multilinéaire l3, soit le maximum de F_A(x,y,z)
sur les trois vecteurs non négatifs de norme l3 un. Son cube inverse est
le succès robuste optimal à calendrier fixé.

**Théorème BI.1.** Si a_i−a_j>=2 et a' est obtenu en remplaçant
(a_i,a_j) par (a_i−1,a_j+1), alors

    Lambda(a')<Lambda(a).                              (BI.1)

Ainsi tous les minimiseurs entiers de cette famille ont leurs trois
a_i équilibrés, et ils constituent une seule orbite sous permutations
des trois modes. Après les exclusions globales de BB.1 et BC.1, cela
donne une seule orbite de tenseurs optimaux pour chaque n=2q+1>=3,
sous permutations des modes et échanges indépendants des deux indices.
Les cas globaux q=2,3 utilisent les justifications distinctes précisées
dans `binary_three_round_corners.md` ; le présent lemme n'en dépend pas.

## 2. Ce qu'imposerait une égalité de convexité

Poser k=a_i−a_j>=2 et a^s le triplet obtenu en échangeant i et j.
On a exactement

    a'=(1−1/k)a+(1/k)a^s.

La convexité de Lambda et son invariance sous permutations donnent
Lambda(a')<=Lambda(a). Supposons l'égalité. Le maximiseur positif X de
A(a') donne alors, par linéarité de F en a, simultanément

    F_(A(a))(X)=F_(A(a^s))(X)=Lambda(a).

La positivité et l'unicité du maximiseur normalisé sont établies au §3
de `binary_three_round_construction.md`. Elles s'appliquent ici même
lorsque certains a_i sont nuls : les trois cellules complémentaires ont
des poids a_i+1>0 et leur hypergraphe est connexe. Pour mémoire, l'unicité
se prouve en prenant le plus grand rapport des coordonnées de deux
vecteurs de Perron positifs ; l'égalité dans l'équation au sommet où ce
rapport est atteint se propage dans toutes les arêtes, puis par connexité.

Échanger les modes i,j transforme A(a) en A(a^s). Le fait que X maximise
les deux tenseurs et l'unicité précédente imposent donc que les vecteurs
des modes i,j de X soient identiques. Renommer les modes pour que ce
soient les modes 1 et 2 ; écrire ces deux vecteurs (u,v), avec u,v>0.
Écrire (w_0,w_1)>0 celui du troisième mode.

Les équations stationnaires de la norme normalisée disent que le gradient
dans chaque mode est Lambda(a) fois le carré coordonnée par coordonnée
du vecteur de ce mode. La différence des dérivées de coordonnée zéro
dans les modes 1 et 2 est directement

    (a_1−a_2)*v*(w_1−w_0).

Elle doit être nulle puisque les deux vecteurs sont égaux. Comme a_1!=a_2
et v>0, le troisième vecteur est plat : w_0=w_1=w>0.

## 3. Deux équations incompatibles avec les paramètres entiers

Poser

    r=v/u>0,  C=a_3>=0,  H=a_1+a_2+1>=1,  D=C+1.

Les deux dérivées dans le mode 3 sont

    partial_0 F=(H−1)uv+D v²,
    partial_1 F=C u²+(H+1)uv.

Puisque ce mode est plat, elles sont égales. Après division par u²,

    D r²−2r−C=0.                                     (BI.2)

Dans le mode 1, les deux dérivées sont respectivement
w(Cu+Hv) et w(Hu+Dv). Leur rapport doit être r². Après multiplication
par r, on obtient

    P(r)=H r+D r²−C r³−H r⁴=0.                        (BI.3)

Si C=0, la racine positive de BI.2 est r=2. L'équation BI.3 devient
4−14H=0, donc H=2/7, impossible pour H entier positif.

Supposons C>=1. L'unique racine positive de BI.2 est

    r=(1+sqrt(C²+C+1))/D.

Comme C²<C²+C+1<(C+1)², son radical est irrationnel ; r est donc
irrationnel. Réduisons BI.3 à l'aide des identités exactes

    r²=(C+2r)/D,
    r³=[2C+(CD+4)r]/D²,
    r⁴=[C(CD+4)+(4CD+8)r]/D³.

On obtient P(r)=U+V r, où

    U=C[D(C²+1)−H(C²+C+4)]/D³,
    V=[H(C³−C²−C−7)+D(−C³+C²+2)]/D³.                (BI.4)

Les coefficients U,V sont rationnels. L'irrationalité de r et P(r)=0
imposent U=V=0. Comme C>0, U=0 entraîne

    H=D(C²+1)/(C²+C+4).

Substituer cette valeur dans V donne

    V=−(C²+C−1)/(C²+C+4),                            (BI.5)

qui est strictement négatif pour C>=1. L'identité utilisée dans cette
dernière simplification est

    (C²+1)(C³−C²−C−7)
    +(C²+C+4)(−C³+C²+2)=−(C+1)²(C²+C−1).

Cette contradiction exclut toute égalité dans le transfert et prouve
BI.1 pour tous les entiers admissibles, sans recherche bornée.

## 4. Classification et vérification auxiliaire

Tout triplet non équilibré contient deux coordonnées de différence au
moins deux. Le transfert BI.1 préserve sa somme et sa non-négativité,
diminue sa norme strictement et diminue la somme des carrés des a_i.
L'itération finit donc sur un triplet équilibré. Les triplets équilibrés
de même somme se permutent entre eux, d'où leur valeur commune et leur
unique orbite. Aucun triplet non équilibré ne peut être minimiseur.

Un contrôle auxiliaire Python standard a recalculé la division polynomiale
en arithmétique `Fraction` pour 0<=C<=40 et 1<=H<=80 : 3 280 identités
de reste, puis 41 substitutions BI.5, toutes vérifiées. Ces paramètres
et ce résultat sont conservés pour tracer la vérification effectuée ;
la preuve universelle est la réduction symbolique BI.2–BI.5 ci-dessus,
et non ce contrôle fini. Aucun certificat opérationnel nouveau ni test
de tous les noyaux n'est revendiqué par cette vérification.
