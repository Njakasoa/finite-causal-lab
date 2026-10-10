# ST — stationnarité du singleton et deux paires sur la face dure

Boucle35, preuve root relue intégralement par Sol6.1Max. Dépendances CO/MC, FD et HM.
Aucune nouveauté historique ni formalisation compilée annoncée.

## ST.1 — Contrat et bornes du singleton

Conserver intégralement IG/CP/PB : un encodeur et un transducteur communs
à toutes les préparations et politiques adaptatives, action avant observation,
m états persistants, horloge externe, aucun aléa persistant extérieur gratuit.
Fixer m,T=3,r et une classe q avant la limite. Supposer k=1,
l=m−r, h=3r−m=2r−l>0, c=m−h=2l−r>0, profil canonique A2/S1.
Les quatre catégories A sont présentes. On considère un point-selle global
invariant (B,p), dont les contrastes A bas/haut sont x,z et ceux de S u,w
lorsque les catégories correspondantes sont présentes. CO donne 0≤x,z≤1/2.

Pour le singleton haut, si ses deux catégories sont présentes, les pentes
par couche sont β1=c/(3r), β2=2h/(3r), de somme1. Dans la couche1, les
AUTRES potentiels sont ceux de deux A bas : leur somme a étendue2x.
Dans la couche2, ce sont un A bas et un A haut : étendue x+z.
Les constantes par mode/type disparaissent dans chacune de ces étendues.

Noter Rb,j la moyenne de cette somme conditionnellement au marqueur b de S.
La stationnarité complète, comme CO.1, donne

    1=2w+Σ_j βj(R0,j−R1,j).

La différence de deux moyennes de la même variable est au plus son étendue,
même si w=0. Donc

    w ≥ 1/2−x + h(x−z)/(3r).                     (ST.1)

Aucune domination couche par couche entre groupes A et S n'est supposée.
Les poids conditionnels sont ceux des marges du singleton, non ceux d'une
loi uniforme hypothétique sur les cellules.

Pour S bas, si ses deux catégories sont présentes, les pentes sont
α1=2c/(3l), α2=h/(3l). Les autres potentiels sont respectivement un A bas
et un A haut, puis deux A hauts. De la même façon,

    u ≥ 1/2−z − c(x−z)/(3l).                     (ST.2)

Ces deux bornes concernent TOUS les points-selles globaux invariants du
régime indiqué ; aucune localisation sur V n'est requise.

## ST.2 — Exclusion énergétique de deux motifs exposables

Supposer la couche1 strictement dure : x>max(z,u), z,u>0. Si les deux
catégories hautes S existent, ST.1 et x≤1/2 donnent

    w ≥ h(x−z)/(3r) > 0.                         (ST.3)

Si deux paires de lignes sont UTILISABLES dans la face dure, les deux
catégories hautes S doivent exister. FD/HM imposent alors w=0 ou w=x.
La première option est exclue par ST.3. Seul le motif P10 survit :

    L0 : n=1,2 ; L1 : n=0,1 ; w=x.

Ainsi P00 et P11, bien qu'exposables comme faces de transport, ne peuvent
porter un point-selle global strictement dur. Si une catégorie haute S
manque, il n'y a qu'une ligne utilisable, donc pas de contre-exception.
Le miroir exclut de même les deux paires à u=0 dans une couche2 dure.

## ST.3 — Aucune liaison mixte dans la couche douce

Dans la branche globale précédente, w=x et 0<z,u<x. Les deux motifs durs
imposent respectivement

    y=x−zu/x                       (1000),
    y=x−z−u+zu/x                   (1110).         (ST.4)

Dans la couche2, les coordonnées du cube sont (z,x,w=x). Un circuit
mixte fibre complète/paire de ligne consécutive imposerait, par FD.3–4,

    y+uL+εz = x(J+K),
    J,K,L,ε ∈ {0,1}.                              (ST.5)

Poser a=z/x,b=u/x, avec 0<a,b<1. Le membre gauche divisé par x vaut :

| L,ε | Motif1000 | Intervalle | Motif1110 | Intervalle |
|---|---|---|---|---|
|0,0|1−ab|(0,1)|(1−a)(1−b)|(0,1)|
|1,0|1+b(1−a)|(1,2)|1−a(1−b)|(0,1)|
|0,1|1+a(1−b)|(1,2)|1−b(1−a)|(0,1)|
|1,1|2−(1−a)(1−b)|(1,2)|1+ab|(1,2)|

Aucune de ces valeurs n'est l'entier J+K. La liaison est donc impossible.
Une paire non consécutive demanderait z=0, déjà exclu. Les circuits mixtes
à tétraèdre sont exclus par FD, puisque leur exposition irréductible dans
la couche2 demanderait z≥max(x,w)=x. Tous ses contrastes sont ici positifs,
donc les motifs non monotones et les cas dégénérés n'ajoutent rien.

Les circuits purs restants du cube doux sont des produits de deux formes
rationnelles ; avec 0<z<x=w, seule l'égalité w=x peut les annuler. Les
circuits à cinq sommets sont exclus par la positivité de z,x,w. Dans les
lignes, deux paires consécutives imposent u=0 ou u=z ; la première option
est exclue par u>0. Les seuls nouveaux hyperplans doux sont donc u=z.

Après les restrictions forcées, la quadrique dure est de rang4 sur les
coordonnées (x,y,z,u) lorsque aucune égalité u=z n'est imposée par la face,
ou de rang3 après u=z. Elle ne devient jamais une forme binaire
irréductible du seul fait des circuits exposés de cette branche. Cela
exclut ici la construction par sécante quadratique envisagée dans la
revue Claude34 ; une coupe rationnelle choisie arbitrairement ne serait
pas une contrainte de face.

Si u=z est vérifié au potentiel optimal, même sans être imposé par un
circuit, on peut ajouter cet hyperplan rationnel contenant p* : les deux
inégalités du point-selle FD.7 restent valables. FD/AW donnent alors un
corps commun de témoins de degré≤4 (rang3). Sinon la borne reste≤6.
La classification précédente ne porte que sur les restrictions imposées
PAR LA FACE ; elle ne prétend pas exclure une valeur quadratique fortuite,
ni toute autre relation rationnelle accidentelle du potentiel. Aucune
rationalité générale ni instance IG irrationnelle n'est obtenue ici.

## ST.4 — Orientation des liaisons mixtes lorsqu'une seule paire subsiste

Plus généralement, soit (εh,Lh) une paire consécutive UTILISABLE de la
couche dure1, avec εh∈{0,1} et Lh∈{0,1}. Ne pas supposer w=x.
L'équation dure donne, pour t=w/x, a=z/x,b=u/x,

    y/x = εh+Lh t−ab                     (1000),
    y/x = εh+Lh t−a−b+ab                 (1110).

Une fibre complète douce aux marques (J,K), couplée à une paire douce
(ε,L), demanderait

    y/x+bL+aε=J+Kt.

Si K=Lh, le terme en t s'annule. Les huit expressions du tableau ST.3,
translatées par l'entier εh−1, sont encore strictement entre deux entiers
consécutifs. Aucune ne vaut l'entier J. Ainsi

    K ≠ Lh.                                       (ST.6)

Ce critère concerne les liaisons utilisables d'un point-selle strictement
dur, et vaut aussi hors V. Il redonne l'absence de liaison mixte fibre/paire
lorsque les deux valeurs de Lh apparaissent dans la couche dure.

Si une seule valeur Lh apparaît, toutes les liaisons mixtes douces ont le
même K=1−Lh. Soustraire deux de leurs équations donne

    ΔJ x = ΔL u + Δε z,
    ΔJ,ΔL,Δε ∈ {−1,0,1}.                          (ST.7)

Pour une relation non nulle et 0<z,u<x, les seules possibilités sont
u=z ou x=u+z. En effet, si ΔJ=0, les deux coefficients non nuls doivent
être opposés. Sinon on peut changer le signe pour ΔJ=1 ; si les deux
coefficients droits ne valent pas1, le membre droit est strictement
inférieur à x. Si les deux relations sont imposées, x=2z=2u.

Ces relations donnent deux conséquences conditionnelles. Si u=z ou
x=u+z est effectivement vrai au potentiel optimal, la forme dure sur
l’hyperplan rationnel n’a plus que trois variables effectives : son rang
est au plus3. FD/AW donnent donc des témoins dans un corps de degré≤4.
Si les deux relations tiennent, u=z=x/2 et les formes dures deviennent

    x·(y−εh x−Lh w+x/4)          (1000),
    x·(y−εh x−Lh w+3x/4)        (1110).

Comme x>0, le facteur linéaire rationnel s’annule. On ajoute son hyperplan
aux restrictions contenant p*. La variation dure s’annule identiquement ;
les autres variations sont déjà éliminées comme dans FD. Le problème
projeté devient rationnel constant, et l’argument AW fournit un potentiel
et un couplage globaux rationnels. Il s’agit d’une implication à ces
égalités effectivement vérifiées, sans affirmer leur réalisation.

Ce catalogue réduit les égalités candidates ; il ne démontre pas que
ces relations soient réalisables conjointement avec les marges, ni qu'un
support exposable soit énergétiquement optimal. Il ne donne pas une
preuve de rationalité universelle.

## Statut

Preuve relue intégralement ; correction de la portée de l’égalité u=z
apportée après la revue. Les inégalités d'étendue utilisent la
stationnarité globale, tandis que ST.5 utilise l'exposition du transport.
Les deux mécanismes sont distincts. Les contrôles finis des identités et
facteurs seront séparés de la preuve universelle. Les faces à une seule
paire restent ouvertes, ainsi que la stationnarité complète du motif P10.
