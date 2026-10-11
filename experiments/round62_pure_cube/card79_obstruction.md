# PC62.79 — obstruction uniforme de la carte douce79

Statut : preuve analytique avec certificat rationnel exact, contre-revue
root favorable et reconstruction indépendante des256coefficients. Pas de
formalisation compilée ni de nouveauté historique annoncée.

## 1. Contrat et énoncé

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, m états
persistants, horloge externe, label initial seulement, aucune graine
persistante extérieure gratuite. m,T=3,r et la classe CP sont fixés avant
qIG→∞. Le q ci-dessous désigne exclusivement 1/r.

Poser l=m−r, c=2l−r>0, h=2r−l>0. Le profil A2/S1 a populations

    A=(l−a0,a0,r−b0,b0),
    S=(l−a0+s,a0−s,r−b0−s,b0+s),  s∈{−1,1},

toutes strictement positives, avec l,r,a0,b0 entiers. Écrire

    p=1/l, q=1/r, α=a0/l, ρ=b0/r,
    αS=α−sp, ρS=ρ+sq, Tsize=p+q.

Les potentiels bruts sont A:(0,x,y,y+z), S:(0,u,0,w). On suppose

    x=w=X>max(z,u)>0,  y=−zu/X.

La couche1 est supportée dans les cubes100,010,001,011 et les lignes
00,10,01. La couche2 est supportée dans les cubes001,010,011,101,110
et les lignes20,21, c'est-à-dire le sur-support SC51 d'indice79.
Les conventions cube/ligne sont celles de CS/FD ; elles sont reconstruites
par comptes catégoriels dans le contrôleur indépendant.

**Théorème.** Aucun point-selle énergétique global canonique ne satisfait
ces hypothèses. Les masses peuvent s'annuler ; aucun argument ne suppose
les sept colonnes douces effectivement positives ou utilisables. Le
théorème couvre donc les sous-supports conservant les égalités de potentiel.
Il n'exclut pas les cartes78,218,219, ni tout potentiel exposant79 sans
stationnarité, ni toute la branche à une paire dure.

Les équations nécessaires sont celles de CH.4/FD pour la matrice physique
projetée M et la charge b5 : Mv=b5, v=(x,y,z,u,w). La projection élimine
les jauges modales et le type commun ; elle n'ajoute aucune mémoire.

## 2. Marges et réduction entière complète

Diviser les masses de la couche j par tj>0, avec t1=c/3,t2=h/3.
Poser C0=2−2ρ−2αS, q00=C0+θ, ν=4α−q00. Les masses dures sont

| Cube |100|010|001|011|
|---|---|---|---|---|
|Masse|q00|2ρ−θ|2αS−θ|θ|

Les lignes00,10,01 portent 1−ρS−ν, ν, ρS. En particulier

    hardSlack = (masse cube001)+(masse ligne00)
              = 3−4α−2ρ−ρS ≥0.                         (1)

Les masses douces, avec une liberté φ conservée, sont

| Cellule | Masse |
|---|---|
|cube001|4−2α−4ρ+φ|
|cube010|2−2ρS−φ|
|cube011|−2+2α+2ρS|
|cube101|−2+4ρ−φ|
|cube110|φ|
|ligne20|1−αS|
|ligne21|αS|

Ainsi phaseSlack=α+ρS−1≥0 et ρ≥1/2. Le tableau est la solution
générale des marges sur ce support, pas un choix de couplage particulier.

La combinaison exacte

    hardSlack+3 phaseSlack = 2sq−α ≥0                  (2)

exclut immédiatement s=−1, puisque α,q>0.

Supposer s=+1 et poser d=r−b0. Les populations positives donnent a0≥2
et d≥2. Les inégalités (1), phaseSlack≥0 et (2) donnent respectivement

    4a0 r ≤ l(3d−1),  a0 r ≥ l(d−1),  a0 r ≤2l.

Donc d≤3. Si d=2, la première inégalité donne a0 r≤5l/4 ; comme
r>l/2, on a a0<5/2, donc a0=2 et

    1/2<r/l≤5/8,  r≥4, α=2p, ρ=1−2q.                (3)

Si d=3, les deux dernières inégalités imposent a0 r=2l. Avec r>l/2
et a0≥2, il reste exactement

    a0=2, p=q, ou a0=3, p=2q/3,
    r≥6, α=2q, ρ=1−3q.                              (4)

Les bornes r≥4 et r≥6 viennent de ρ≥1/2. Elles sont faibles et incluent
ρ=1/2. Les cas d=3 ne sont pas écartés au motif que cube011 est alors
de masse nulle : les quatre autres cubes peuvent encore porter le circuit
pure cube w=x. Ils seront traités par le même calcul de stationnarité.
La réalisation arithmétique CP n'est pas utilisée ; la réduction vaut sur
un ensemble plus large de profils entiers canoniques.

## 3. Moments universels et équation tangentielle

Poser ξ=z/X,η=u/X∈(0,1), Y=−ξη et V=(1,Y,ξ,η,1). Les lettres
a,b dans le code désignent ξ,η, jamais a0,b0. Définir

    A=9pqTsize VᵀM(θ=φ=0)V,
    B=3pq b5ᵀV,  Ga=2 B_ξ A−B A_ξ.                  (5)

Les échelles sont strictement positives et indépendantes de ξ,η.
Ces polynômes sont reconstruits indépendamment à partir des comptes des
cellules. Pour rendre le calcul entièrement explicite, les deux moments
normalisés de sommes de potentiels, à θ=φ=0, sont

    T1=C0(Y+1)²+2ρ(Y+ξ)²+2αS(Y+η)²+4α−C0+ρS,
    T2=(6−2α−4ρ−2ρS)(Y+1)²
       +2(α+ρS−1)(Y+2)²+(4ρ−2)(Y+ξ+1)²
       +(1−αS)[2(Y+ξ)]²+αS[2(Y+ξ)+η]².

Écrire

    U=qα+pY+pρξ−qαSη−pρS,
    W=−2α+2Y+2ρξ−αSη+ρS,
    Z=2qα+2p(1−ρ)Y²+2pρ(Y+ξ)²+qαSη²+pρS.

Alors la matrice projetée physique donne exactement

    A=27Tsize Z−3Tsize(2q−p)T1−3Tsize(2p−q)T2
      −18U²−2Tsize²W²,
    B=6qα(1−α)+2spqα−2spqY
      +[6pρ(1−ρ)−2spqρ]ξ
      +qαS[3(1−α)+sp]η+pρS[3(1−ρ)−sq].            (6)

La variation dure θ du moment vaut 2(Y+ξη)=0. La variation douce φ
vaut zéro car les paires001/010 et101/110 ont chacune la même somme de
potentiels lorsque w=x. Ces annulations sont des identités sur toute la
surface V(ξ,η), donc portent aussi sur ses dérivées tangentielles.
Les libertés θ,φ restent présentes dans le couplage physique ; aucune
valeur admissible particulière n'est fixée dans la stationnarité.

Pour tout couplage physique fixé satisfaisant Mv=b5, les produits avec
V et V_ξ donnent

    X A=3Tsize B,  X A_ξ=6Tsize B_ξ.

Donc XGa=0, et X>0 impose Ga=0. Aucun déterminant, A, B ou masse n'est
inversé. L'argument conserve notamment les éventuels Laplaciens singuliers.

## 4. Certificat rationnel strict

Les familles (3)–(4) sont couvertes par les substitutions suivantes,
avec t∈[0,1], vsize∈(0,1] et ξ,η∈(0,1).

| Famille | Substitution |
|---|---|
|d2_a2|q=vsize/4 ; p=(4+t)q/8 ; α=2p ; ρ=1−2q|
|d3_a2|q=vsize/6 ; p=q ; α=2q ; ρ=1−3q|
|d3_a3|q=vsize/6 ; p=2q/3 ; α=2q ; ρ=1−3q|

Dans chaque famille, Ga=vsize⁴ R. Le contrôleur développe R exactement
et le convertit dans la base de Bernstein tensorielle sur[0,1]^4,
dans l'ordre(t,vsize,ξ,η). La conversion élémentaire utilise

    βi=Σj≤i cj binom(i,j)/binom(n,j)

sur chaque axe de degré n. Les résultats complets, y compris les zéros,
sont conservés dans verification.json.

| Famille | Degrés | Coefficients >0 / =0 | Minimum du bloc ξ0,η0 |
|---|---|---|---|
|d2_a2|(5,3,1,3)|186 /6|243/512|
|d3_a2|(0,3,1,3)|31 /1|163/324|
|d3_a3|(0,3,1,3)|31 /1|569/2187|

Tous les coefficients sont non négatifs. Pour CHAQUE indice de Bernstein
dans les deux variables de profil, le coefficient d'indice ξ0,η0 est
au moins le minimum m de la dernière colonne. Comme les bases de profil
somment à1 et les degrés de contraste sont1 et3,

    R(t,vsize,ξ,η) ≥ m(1−ξ)(1−η)³ >0.

Cela reste vrai aux frontières t=0,1 ou vsize=1. Avec vsize>0, Ga>0,
en contradiction avec Ga=0. Les trois familles entières et les deux signes
sont donc exclus, masses nulles comprises. ST et une borne X≤1/2 ne sont
pas nécessaires à cette obstruction.

## 5. Portée restante

Cette preuve ferme la seule carte79 de la liste pure cube, pour les deux
signes. Elle ne ferme pas les cartes78,218,219 et ne démontre pas la
couverture des optima par H0∪H1. La borne générale de degré32 demeure.
Le contrôle fini root des480cartes est un résultat distinct ; il ne sert
pas à étendre cette preuve aux trois cartes restantes. Aucun énoncé sur
l'irrationalité de noyaux finis ou sur une mémoire croissante n'en découle.
