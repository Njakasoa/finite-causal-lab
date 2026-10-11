# Obstruction de trois supports purs ligne — PL66

Statut : preuve analytique contre-relue favorablement ; certificat rationnel
root et contre-vérification indépendante Sol6.1Max PASS. Le détail figure
dans reports/round66_review.md. Aucune formalisation compilée ni priorité
historique annoncée.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières positives et branche strictement
dure1000 à exactement une paire dure utilisable, aucun point-selle énergétique
global ne réalise les cartes SC51 **166,194,195**, pour l'un ou l'autre signe.
Les colonnes du circuit doivent toutes être tendues. Les masses nulles et les
matrices singulières sont admises. L'exclusion ne supprime pas automatiquement
des sous-supports dont une colonne du circuit n'est plus tendue.

Le contrat conserve un même encodeur/transducteur pour toutes les préparations
et politiques adaptatives, action avant observation, m états persistants,
horloge externe, label de préparation initial seulement et aucune graine
persistante gratuite. Fixer m,T=3,r et la classe CP avant q_IG→∞.

Poser l=m−r, c=2l−r>0, h=2r−l>0, s∈{−1,+1},
α=a0/l, ρ=b0/r, p=1/l, q=1/r, αS=α−sp etρS=ρ+sq.
Les huit populations sont

    (l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s).

Les lettres p,q sont les réciproques des populations de groupe, pas q_IG.
Le potentiel brut vaut A=(0,X,y,y+z), S=(0,u,0,w), avec
X>max(z,u)>0 etw>0. Les neuf cartes pures ligne possèdent les quatre
lignes douces01,10,11,20. Leur circuit impose u=z=aX,0<a<1.
Écrire t=w/X>0. La paire dure (εh,Lh) impose

    y/X=εh+Lh*t−a²,    V=(1,εh+Lh*t−a²,a,a,t).

La masse de chaque cellule du catalogue peut être nulle, mais ses égalités
d'exposition sont requises. Le problème porte sur les couplages limites et
ne fournit pas d'optimalité à taille finie.

## Exposition et bornes conditionnelles

Écrire d=a(1−a) etη=y/X+a=εh+Lh*t+d. Les trois cubes doux de166
sont101,110,111 ; ceux de194 sont001,100,110 ; ceux de195 sont001,011,110.
L'exposition faible des cubes, comparée aux deux paires de lignes douces,
impose respectivement

    166 : η≥1+t,       194/195 : 1≤η≤t.

Le catalogue SP51 et ces inégalités ne laissent pour166 que hard10,t<1
ou hard11 ; pour194/195, hard10,t>1. Le cas166 hard10 impose t≤d≤1/4.
Dans ce cas, les compagnons de S haut ont une étendue X dans la couche dure
et dans les trois cubes doux. CO.1 donne2w≥1−X ; CO.2 donneX≤1/2,
donct≥1/2 : contradiction, pour les deux signes.

Pour166 hard11, les mêmes étendues X donnentt≥1/2. L'ordre de t autour
de1 ne change ni les lignes dures11,21,20 ni les moments : le cas t=1
est inclus. Pour194/195 hard10, l'exposition donne

    t≥1+d=1+a−a²>1.

Dans les neuf cartes, la borne S bas de la note64 donnea≥1/2. Avec
f=2c/(3l)∈(0,1), sa forme avant élimination de X est

    X[2a(2−f)+f]≥1.

Puisquew=tX≤1/2, on obtient la borne nécessaire supplémentaire

    t≤a(2−f)+f/2=2a+f(1/2−a)≤2a.             (CO66)

Le certificat ci-dessous n'a pas besoin de cette borne supérieure : il
traite une demi-droite entière en t. CO66 est conservée pour les cartes
restantes. Les moyennes conditionnelles restent définies parce que les
huit populations sont positives ; aucun argument ne suppose toutes les
masses de couplage positives.

## Domaines exacts des profils

Les marges normalisées dures sont(2,1,4α,2ρ,ρS,2αS), les douces
(2,1,2α,2ρS,αS,4ρ), dans les ordres de colonnes de model.py.
Chaque couche possède une direction de couplage libre. Leur élimination
de Fourier–Motzkin donne les inégalités exactes de masses non négatives.
Ajouter les contraintes fermées nécessaires des populations entières :

    p,q,2p−q,2q−p≥0,
    α≥la*p, 1−α≥ha*p, ρ≥lb*q, 1−ρ≥hb*q,

où(la,ha,lb,hb)=(2,1,1,2) pours=+1 et(1,2,2,1) pours=−1.
Ces polytopes fermés sur-couvrent chaque profil physique. Le certificat
admet les frontières de masses ; les seules faces retirées ont p,q,2p−q
ou2q−p identiquement nul et ne peuvent contenir un profil physique.

Pour195−, une preuve de marges suffit. La masse doucecube011 impose
α+ρ−q≥1. La somme hardline10+hardcube001 imposeα+ρ≤1+q/2.
Doncq≤0, puisq=0 etp=0. Le domaine fermé est exactement le segment

    (α,ρ,p,q)=(α,1−α,0,0), 2/5≤α≤1/2.

Aucun profil physique n'y appartient. Pour les cinq autres cas, les
cellules affines sont les suivantes.

| Carte, signe | Cellules de profils | Demi-droite de t |
|---|---:|---|
|166,−|31|t≥1/2|
|166,+|24|t≥1/2|
|194,−|42|t≥1+a−a²|
|194,+|14|t≥1+a−a²|
|195,+|22|t≥1+a−a²|

## Stationnarité à deux paramètres

Dans l'échelle9pq(p+q), soitM0 la matrice catégorielle obtenue en mettant
les deux paramètres libres de masse à zéro. Pour leurs variationsD,
VᵀDV=0 identiquement en a,t ; les dérivées tangentielles s'annulent aussi.
Poser S0=p+q, A=VᵀM0V etB=chargeᵀV, oùcharge=3pq*b5.

La stationnarité complète M(XV)=b5 implique, après cette normalisation,

    X A=3S0 B,    X A_a=6S0 B_a,    X A_t=6S0 B_t.

En éliminant X sans division par A,B ni déterminant :

    Ga=2B_a*A−B*A_a=0,    Gt=2B_t*A−B*A_t=0.

Gt est affine en t. La preuve utilise ces seules conséquences nécessaires,
donc reste valable pour une matrice singulière estimable. Les modèles root
et Sol sont reconstruits séparément à partir des catégories et des marges.

## Certificats sur une demi-droite non bornée

Pour chaque cellule, certificate.json donne un rationnel c tel que

    P=Ga+c*Gt>0.

Substituer a=(1+τ)/2,0≤τ<1, et t=t_lower(a)+v,v≥0. DévelopperP
par puissances de v. Chaque coefficient polynomial dans le profil etτ
est converti en base Bernstein sur le simplexe de profils et[0,1]τ.
Tous les coefficients sont non négatifs. Aucun changement v/(1+v),
troncature, plafond de t ni grille n'intervient.

Le coefficient de v⁰ est strictement positif pour tout profil physique et
τ<1 : sur chaque face admissible, un coefficient positif d'indiceτ=0 a
son support barycentrique contenu dans cette face. Son terme reste positif
car(1−τ)^n>0. Les faces sans cet ancrage sont physiquement impossibles.
Les puissances v^k étant non négatives, P>0 sur la demi-droite entière.

Au point-selle supposé,Ga=Gt=0 donneraitP=0, contradiction. Les133cellules
comptent735570positions de coefficients,658551coefficients positifs et
228faces exclues. Le contrôle root rejette trois mutations du certificat :
cellule retirée, demi-droite modifiée et endpoint strict changé.

## Résultats partiels et limites

57− est exclue par les seules marges, indépendamment de la stationnarité.
Ses cubes doux001,010,011 imposentη≤min(1,t). Puisque
η=εh+Lh*t+d avecd>0, seule la paire dure00 reste possible :01 donneη>t,
10 donneη>1 et11 donne les deux contradictions. La ligne dure00
utilisée ci-dessous appartient donc à chaque contexte admissible de57−.
Les trois formes nécessaires non négatives

    H=3−6α−ρ−2p+q,
    L=2−α−4ρ−p,
    C=α+ρ−q−1

proviennent respectivement de hardline00+hardcube010,
softline01+softline10 etsoftcube011/2. Or

    3H+5L+23C=−4−11p−20q<0

pour s=−1,p,q≥0, contradiction. 57+ demeure ouverte.

Les recherches de séparateurs sur56± et57+ avec CO66 et une masse dure
non négative ne ferment pas ces domaines. Les coefficients négatifs ou
l'échec d'une recherche de multiplicateurs bornée ne constituent pas des
contre-exemples ni une impossibilité générale ; tous les diagnostics sont
conservés sous experiments/round66_line/.

Restent six étiquettes pures ligne54,55,56,57,114,115,42 mixtes et158 sans
circuit. Les quatre cartes autres que56/57 possèdent encore des contextes
horsH0∪H1 ; leur nom de catalogue ne prouve aucun alignement. Aucune
couverture générale des deux plans, réduction de la borne32, nouvelle
irrationalité de degré>6 ou percée majeure extérieure n'est établie.
