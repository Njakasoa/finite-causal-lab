# Reconstruction uniforme des deux masses — quatre cartes pures ligne

Statut : dérivation analytique et contrôle polynomial exact sur les22contextes
signés ; contre-revue root favorable. Ce document n'exclut aucune carte et ne prouve
aucun alignement. Aucune formalisation compilée ni nouveauté externe annoncée.

## Contrat et contextes

Conserver IG/CP/PB, T=3, huit populations entières positives, hard1000 strict
et une seule paire dure utilisable. Les sept colonnes douces de la carte
considérée sont toutes tendues pour le même dual, notamment les quatre du
circuit pur ligne ; leurs masses peuvent être nulles. Le même transducteur
sert toutes les préparations et politiques adaptatives, action avant
observation, label initial seulement, m états persistants, horloge externe
et aucune graine persistante gratuite. Les paramètres m,r et la classe CP
sont fixés avant la limite en taille. Il s'agit du couplage limite, pas d'un
noyau optimal à taille finie.

Les contextes suivants restent après l'exposition et CO66. Le signe s vaut±1.
Les contextes01/10 ont t≠1 sous SP51 ;11 admet t=1.

| Cartes | (εh,Lh) | Restriction d'exposition | Plans compatibles |
|---|---|---|---|
|54,55|01|t≤1−a+a²<1|H0 seulement, si t=a²|
|114,115|01|t≥1−a+a², de part et d'autre de1|aucun|
|114|10|t≤1+a−a², de part et d'autre de1|H1 seulement si t<1 et t=2a−a²|
|115|10|a−a²≤t≤1+a−a², de part et d'autre de1|même condition|
|114|11|t>0|aucun|

Ainsi il y a11contextes,22cas signés, et aucune égalité d'alignement implicite
dans ce tableau. Poser α=a0/l,ρ=b0/r,p=1/l,q=1/r,S=p+q,
αS=α−sp,ρS=ρ+sq, et

    H=3S(2q−p)>0, J=3S(2p−q)>0,
    V=(1,εh+Lh*t−a²,a,a,t), h=X V,
    X>0, a∈[1/2,1), t>0.

L'ordre informatique0 pour11 signifie que la troisième ligne dure ne
dépend pas de t ; il ne signifie pas t=1.

## Les quatorze masses avant stationnarité

Normaliser θ comme la masse réelle du cube dur011 et φ comme la masse
réelle de la ligne douce20. Les quatre cubes durs100,010,001,011 ont masses

    Q+θ, 2ρ−θ, 2αS−θ, θ,       Q=2−2ρ−2αS.

Les trois lignes dures sont (εh,Lh),(εh+1,Lh),(n,1−Lh), avec n donné
par le contexte :01 donne n=1 pourt<1 et n=2 pourt>1 ;10 donne n=1
pourt<1 et n=0 pourt>1 ;11 donne n=2. Poser P=ρS si Lh=1 et
P=1−ρS si Lh=0, O=1−P, ν=4α−Q et U=ν−εh*P−n*O.
Les trois masses correspondantes sont

    P−U+θ, U−θ, O.

La direction dure est donc toujours(1,−1,−1,1,1,−1,0).

Les trois masses cubes douces ne dépendent pas de φ :

| Carte | Cubes doux, dans l'ordre | Masses |
|---|---|---|
|54|010,100,101|2α ;2−2α−2ρS ;2ρS|
|55|010,011,101|2−2ρS ;−2+2α+2ρS ;2−2α|
|114|100,101,110|2−2α−2ρS ;2ρS ;2α|
|115|011,101,110|−2+2α+2ρS ;2−2α ;2−2ρS|

Les lignes douces01,10,11,20 ont masses

    κ+φ, 1−αS−φ, αS−κ−φ, φ,

où κ=3−2α−4ρ pour54/55, κ=3−4ρ pour114 et
κ=5−2α−4ρ−2ρS pour115. La direction douce est donc
(0,0,0,1,−1,−1,1). Ces formules satisfont identiquement les six marges
de chaque couche, sans hypothèse de stricte positivité des masses.

## Directions normales et équation d'échelle

Noter Mhat=9pqS*M pour la matrice comprimée et c=3pq*b5 pour la charge.
La stationnarité complète s'écrit X*Mhat*V=3S*c. Avec les bases de masses
précédentes àθ=φ=0, on a Mhat=M0+θDh+φDs. Le calcul catégoriel donne

    dh=Dh V=H(εh+a²,−1,−a,−a,Lh),
    ds=Ds V=J(0,0,−a,a,0).

Le mineur y,z vaut aHJ>0 : les deux directions sont indépendantes.
Leur annulateur est exactement l'espace de dimension3 engendré par
V,Va=(0,−2a,1,1,0) et Vt=(0,Lh,0,0,1). Éliminer les deux masses sans
leurs signes ne crée donc pas une quatrième condition tangentielle.

La charge a coordonnées

    cx=2qα[3(1−α)+sp], cy=−2spq,
    cz=2pρ[3(1−ρ)−sq],
    cu=qαS[3(1−α)+sp], cw=pρS[3(1−ρ)−sq].

Poser r=M0V. Le covecteur Vt annule dh etds ; il fixe l'échelle via

    C=cw+Lh*cy, R=rw+Lh*ry,     XR=3SC.

La charge C est strictement positive dans tous les contextes :

    Lh=0 : C=pρS[3(1−ρ)−sq],
    Lh=1 : C=p(1−ρS)(3ρ+sq).

La seconde ligne est une factorisation exacte, pas une minoration de
concavité. Les populations donnent 0<ρS<1 ; pour s=+1,
3(1−ρ)−q≥5q ; pour s=−1, 3ρ−q≥5q. Tous les autres facteurs sont positifs.

Le signe de R n'est pas affirmé sur toute relaxation. L'équation XR=3SC
avec X>0,C>0 impose R>0 à tout candidat stationnaire, et exclut R≤0 sans
division. Sur cette branche nécessaire, X=3SC/R. Cette étape n'inverse
ni Mhat ni un déterminant ; elle conserve les matrices singulières.

## Reconstruction et compatibilités

Poser W=R*c−C*r, de sorte que Ww+Lh*Wy=0 identiquement. Puis

    Nh=C*ry−cy*R,
    Ns=R(cu−cz)−C(ru−rz),
    θ=Nh/(HC), φ=Ns/(2aJC).

Les deux dénominateurs HC et2aJC sont strictement positifs sur le domaine
physique, indépendamment du signe encore inconnu de R sur la relaxation.
Pour une masse dure β0+dθ, son numérateur réduit est HC*β0+dNh ; pour
une masse douce β0+dφ, il est2aJC*β0+dNs. Un dénominateur commun est
D=2aHJC>0, avec numérateurs respectifs2aJ(HC*β0+dNh) et
H(2aJC*β0+dNs). Cela fournit les quatorze contraintes faibles de signe.

Les deux compatibilités restantes sont

    T0=Wx+(εh+a²)Wy=0,
    Ta=Wz+Wu−2aWy=0.

L'identité vectorielle exacte

    2aHJ W−2aJ Nh dh−H Ns ds
      =(2aHJ T0,0,aHJ Ta,aHJ Ta,0)

prouve que R>0 et ces deux compatibilités, avec les masses reconstruites,
sont équivalents aux cinq équations de stationnarité du modèle fixé.
Cette équivalence ne garantit pas le dual complet ni l'optimalité globale.
Les signes des masses restent indispensables.

Avec A=VᵀM0V etB=Vᵀc,

    radial=R B−C A=T0+aTa,
    angular=R Ba−C Aa/2=Ta,
    Gt=−2 radial,
    C Ga−Ba Gt=2B angular.

Les deux premières compatibilités s'utilisent directement sans diviser parB.
À un candidat physique stationnaire, Mhat est PSD et c≠0. Si A était nul,
Mhat V serait nul, contredisant X Mhat V=3Sc. Donc A>0 etB>0 à ce
candidat ; aucune stricte convexité globale n'est invoquée.

CO.2 impose X,w≤1/2. Les numérateurs supplémentaires sont donc
R−6SC≥0 etR−6StC≥0, ainsi queR>0. La borne sur aX est redondante
puisque0<a<1. Aucune masse n'a été supposée positive pour cette réduction.

## Vérification et limite du résultat

`check.py` vérifie les formules fermées contre les marges, les matrices
catégorielles contre la reconstruction RREF66, les directions, le mineur,
la factorisation de C et les14numérateurs. Le modèle scalaire root68,
construit par une autre route, concorde coefficient par coefficient sur
les22contextes. Le contexte11 utilise order=0 ici etorder=−1 chezroot ;
les trois lignes sont les mêmes et aucun t n'est fixé.

Aucune division de signe indécidable ne subsiste à un candidat physique.
La difficulté ouverte est le système de deux compatibilités et17signes,
avec exposition et CO. Les formules n'imposent ni t=a² ni t=2a−a².
Une exclusion de ce sur-support ne se transfère pas à un sous-support
dont une colonne cesse d'être tendue. Les42cartes mixtes et158sans circuit,
la couverture générale H0∪H1 et la borne universelle32 restent inchangées.
