# NR70 — dérivée normale négative et reconstruction de t

Statut : lemme préparatoire analytique, certificat rationnel exact séparé ;
contre-revues root et indépendante favorables. Ce lemme n'exclut pas114−.

Conserver le contrat de integer_reduction.md et la normalisation gelée68 :

    Mhat=9pq(p+q)M, charge=3pq*b5,
    V=(1,1−a²,a,a,t), r=M0V, C=charge_w, R=r_w,
    H=3(p+q)(2q−p), N_h=C*r_y−charge_y*R,
    θ=N_h/(H*C).

M0 correspond à θ=hardcube011=0 et φ=softline20=0, indépendamment
du signe des masses de ce particulier. On ne suppose pas M0 positif.
Fixer114−, a0=1 et k=r−b0∈{2,3}. Poser z=p/q=r/l, notation
locale distincte de l'ancien contraste nommé z ; le contraste est ici aX.
Alors α=p=zq,ρ=1−kq,αS=2p,ρS=1−(k+1)q. Par les marges,

    (3k+1)/8 ≤ z <2, q>0,
    (4k−2z)q≤1.                          (NR70.1)

## Contraction scalaire indépendante

Dans la normalisation ci-dessus, charge_y=2pq et
C=(3k+1)pqρS. Les termes de M0V dépendant de t donnent

    ∂t r_y=2ρS(p²−7pq+q²),
    ∂t r_w=18(p+q)pρS−[18p²+2(p+q)²]ρS². (NR70.2)

Voici le calcul depuis les supports. Dans le terme diagonal/centrage du
produit M0V, les deux dérivées valent respectivement
ρS[18p²−4(p+q)²] et
27(p+q)pρS−[18p²+2(p+q)²]ρS².
Pour r_y, les cubes doux101 de masse2ρS retranchent
6(p+q)(2p−q)ρS ; aucune ligne ni cube dur ne contribue à cette dérivée.
Pour r_w, la ligne dure01 de masseρS et le cube doux101 retranchent
3(p+q)(2q−p)ρS et6(p+q)(2p−q)ρS. Simplifier donne (NR70.2).
Les directions θ/φ ne dépendent pas de t dans cette contraction ;
les valeurs des autres masses n'ont pas été remplacées par des poids égaux.

Par conséquent

    ∂t N_h=6(k+1)z q⁴ Fk(z,q),            (NR70.3)
    Fk=1−7z+z²
       +q[−2(k+1)+(14k+8)z−2(k+4)z²]
       +q²[(k+1)²−(k+1)(7k+1)z+(k+1)(k+7)z²].

Cette identité est indépendante de a. Le checker la reconstruit à partir
de (NR70.2), sans charger les modèles historiques.

## Signe exact du dénominateur

Poser L=4k−2z et v=Lq. Dans (NR70.1), L>0 et0<v≤1.
Le polynôme −L²Fk(z,v/L) a degré≤4 en z et≤2 en v.
Ses coefficients Bernstein sur z∈[(3k+1)/8,2],v∈[0,1] sont :

| k | indice v | Cinq coefficients d'indice z=0,1,2,3,4 |
|---|---|---|
|2|0|174375/1024 ;101025/512 ;6147/32 ;171 ;144|
|2|1|122175/1024 ;17631/128 ;135 ;1971/16 ;108|
|2|2|79911/1024 ;44667/512 ;10323/128 ;2115/32 ;45|
|3|0|35739/64 ;37791/64 ;4803/8 ;594 ;576|
|3|1|25821/64 ;54819/128 ;7017/16 ;1755/4 ;432|
|3|2|17919/64 ;4725/16 ;300 ;297 ;288|

Les trente coefficients sont strictement positifs. Le contrôle vérifie
l'identité de conversion et son inverse, par différences finies. Donc
Fk<0 sur tout le rectangle, y compris ses frontières, puis

    ∂t N_h<0                              (NR70.4)

sur tout profil physique de ces deux branches. Ce certificat ne découpe
pas les tailles l,r, ne fait aucune recherche de multiplicateurs et
n'inverse aucune matrice énergétique.

## Reparamétrisation complète de la normale dure

À tout candidat stationnaire, poser θ=qζ. Les marges donnent exactement

    max(0,4z−2k,8z−4k−2) ≤ ζ
       ≤ min(2/q−2k,4z,8z−3k−1).

En particulier0≤ζ≤4z. Comme N_h est affine en t, écrire N0=N_h|t=0.
La formule de θ équivaut alors exactement à

    t=(N0−H*C*qζ)/(−∂t N_h).              (NR70.5)

Le dénominateur est strictement positif par (NR70.4), et H,C,q>0.
Le cas θ=0 est inclus. Aucune hypothèse de rang de M n'intervient.
Les deux compatibilités, les treize autres signes de masses, l'exposition,
CO et t>1 restent à vérifier après cette substitution. Ainsi (NR70.5)
n'est ni une existence de candidat, ni une exclusion de114−.

## Pourquoi les faces a=1 et p=q=0 sont dégénérées

Le développement exact du modèle gelé68, dans asymptotic.json, donne avec
T0=1+a−a² etF=z(z²−7z+1)<0 :

    N_h=6(k+1)F(t−T0)q⁴+O(q⁵),
    angular=(2a−3)6(k+1)F(t−T0)q⁴+O(q⁵),
    radial=[a²−3a−(k+3)/(k+1)]6(k+1)F(t−T0)q⁴+O(q⁵).

Pour une suite de candidats bornés avec q→0, z dans (NR70.1), a∈[1/2,1]
et t borné, HC=O(q⁴),0≤θ≤4p=O(q) imposent N_h=O(q⁵).
Les valeurs de F sont uniformément séparées de0 sur le segment fermé
de z considéré. Donc t−T0=O(q). Les candidats éventuels approchent une
liaison supplémentaire à la limite ; cela ne l'impose pas à taille finie.
Ce développement réutilise le modèle gelé68, contrairement au certificat
autonome de signe ci-dessus ; il est identifié comme tel dans la provenance.
