# Réduction des cartes114/115 aux trois contextes asymétriques — PL69

Statut : dérivation analytique et vérifications rationnelles exactes. Les
verdicts des contre-revues sont conservés dans reports/round69_review.md.
Aucune formalisation compilée, priorité historique ou percée majeure.

## Énoncé et contrat

Sous IG/CP/PB, T=3, huit populations entières positives, hard1000 strict
et exactement une paire dure utilisable, tout point-selle énergétique global
sur une carte pure ligne114 ou115 doit satisfaire simultanément

    carte/signature ∈ {(114,−1),(114,+1),(115,+1)},
    (εh,Lh)=(1,0), t=w/X>1, l≠r.                         (1)

Les sept colonnes douces de la carte doivent être tendues pour le même dual.
Leurs masses peuvent s'annuler ; les matrices singulières sont admises.
L'énoncé ne se transmet pas à un sous-support dont une colonne cesse d'être
tendue. Les trois cas (1) restent des obligations ouvertes.

Conserver un même encodeur/transducteur pour toutes les préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T=3,r et la classe CP avant la limite IG. Il s'agit de couplages
limites, sans affirmation d'optimalité d'un noyau à taille finie.

Notations héritées de PL68 : l=m−r, c=2l−r>0, h=2r−l>0, s∈{−1,+1},

    α=a0/l, ρ=b0/r, p=1/l, q=1/r, S=p+q,
    αS=α−sp, ρS=ρ+sq,
    A=(0,X,y,y+aX), S_mode=(0,aX,0,tX),
    X>0, 0<a<1, t>0,
    y/X=εh+Lh*t−a², η=εh+Lh*t+a(1−a).

Les huit populations sont
(l−a0,a0,r−b0,b0,l−a0+s,a0−s,r−b0−s,b0+s).
Le symbole q=1/r n'est pas le paramètre de taille de la limite IG.

## Exposition, CO et stationnarité nécessaires

Les conditions faibles d'exposition déjà auditées au jalon66 sont
η≥max(1,t) pour114 et max(1,t)≤η≤1+t pour115. Poser d=a(1−a).
Elles laissent114 hard01 avec t≥1−d, hard10 avec t≤1+d, hard11 ;
115 hard01 avec t≥1−d et hard10 avec d≤t≤1+d.
Pour hard01/10, t=1 rend utilisable une deuxième paire et est exclu.
Pour hard11, t=1 demeure inclus. L'étiquette informatique order=−1
pour11 ne restreint pas l'ordre de t.

CO donne X,w≤1/2, a≥1/2 et

    3q*t≤2aS+2q−p.                                      (2)

Pour t≤1 ou hard11, l'étendue des compagnons du singleton haut est au
plusX dans chaque couche. Donc1≤X(2t+1), d'où t≥1/2.
Pour les contextes à t>1, cette dernière minoration est automatique.

La reconstruction PL68 est conservée : avec V=(1,εh+Lh*t−a²,a,a,t),
r=M0V, charge=cvec, H=3S(2q−p)>0, J=3S(2p−q)>0,

    C=cw+Lh*cy>0, R=rw+Lh*ry>0, X=3SC/R,
    θ=(C*ry−cy*R)/(HC),
    φ=[R(cu−cz)−C(ru−rz)]/(2aJC),
    angular=R*Vaᵀcvec−C*Vaᵀr=0,
    radial=R*Vᵀcvec−C*Vᵀr=0,
    Va=(0,−2a,1,1,0).                                  (3)

Chaque masse affine enθ ouφ fournit un numérateur Ni≥0 après multiplication
par HC ou2aJC. Tous ces dénominateurs sont strictement positifs. Le
certificat conserve les14signes, R et les deux bornes d'échelle, les deux
bornes CO par étendues et les deux bornes CO exactes du singleton haut.
Pourhard10, il conserve également t≤1+d. Aucun déterminant n'est inversé.

Les moyennes exactes douces du singleton haut sont−X*D/E, avec
(D,E)=(α,1−ρS) pour114 et
(D,E)=(aρS+(1−a)(1−α),ρS) pour115. Les deuxE sont positifs.
Le coefficient dur kh=−ΔRhard/X appartient à[1,2] pourhard01/10,t>1,
et à[0,1] autrement, y compris11. Ces intervalles donnent les deux
numérateurs nécessaires exacts décrits dans round68_review/co_bounds.md.
Le lot69 n'utilise pas la borne supplémentaire du groupe A bas dans ses
290témoins.

## Quatorze contextes fermés par un certificat exact

Traiter tous les contextes signés114/115 saufhard10,t>1. Les domaines de
profils sont les projections exactes des marges non négatives, augmentées
des contraintes nécessaires des huit populations positives et de
p,q,2p−q,2q−p≥0. Ils sur-couvrent le domaine physique.

Pour a=(1+τ)/2, 0≤τ<1, substituer les intervalles nécessaires suivants,
avec0≤v≤1 :

| Contexte | Substitution de t |
|---|---|
|01,t<1|1−a+a²+(a−a²)v|
|10,t<1|1/2+v/2|
|01,t>1|1+(4a−2)Sv/(6q)|
|11|1/2+[(4a−2)p+(4a+1)q]v/(6q)|

Les deux dernières lignes multiplient chaque polynôme par6q>0. L'intervalle
fermé inclut parfois des points supplémentaires (par exemplet=1) ; une
contradiction sur cet élargissement reste suffisante. Les intervalles
résultent respectivement de l'exposition, de CO et de (2).

Sur chacun des290simplexes, certificate_below.json donne ε∈{−1,0,+1},
un rationnel k et di≥0 tels que

    P=ε*angular+k*radial−ΣdiNi>0.                       (4)

Au candidat supposé, (3) etNi≥0 imposentP≤0, contradiction.
Les coefficients Bernstein sont tous non négatifs. Sur chaque face de
profil physique, pour chacun des endpointsv=0,1, un coefficient positif
d'indiceτ=0 a son support barycentrique inclus dans cette face. Son facteur
(1−τ)^A est strictement positif pourτ<1. L'affinité env conclut.
Les seules faces sans ancrage ont p,q,2p−q ou2q−p identiquement nul ;
aucune face n'est supprimée par une heuristique d'intégralité ouCP.

Le diagnostic68 laissait la cellule6 de114−,hard10,t<1 avec deux témoins
non négatifs séparément non stricts. Leurs faces sans ancrage àτ=0 sont complémentaires à chaque endpointv.
Le certificat69 additionne les deux témoins : ε=+1−1=0, k etlesdi sont
additionnés. Leur somme est strictement positive ; son coefficient radial
peut être quelconque puisque radial=0. Aucune obligation d'un coefficient
angulaire non nul n'est nécessaire à (4).

Le checker racine vérifie1133550positions,936124coefficients positifs,
1102faces exclues et quatre mutations de signe, couverture ou convention.
Le contre-audit reconstruit séparément les domaines, matrices catégorielles,
transformations affines et coefficients ; ses résultats sont consignés dans
round69_certificate_review. Ce contrôle porte sur les14contextes et non
sur les trois cas asymétriques de (1).

## Obstruction marginale115− dans le dernier contexte

Pourhard10,t>1, les lignes dures sont10,20,01. Avec Q=2−2ρ−2αS,
U=6α+3ρ−2sp+sq−3, les masses dures comprennent

    hard10=1−ρS−U+θ, hard001=2αS−θ.

La masse cube douce011 de115 vaut−2+2α+2ρS. L'identité exacte est

    hard10+hard001+2*soft011=2s q.                       (5)

Pour s=−1, le membre de gauche est non négatif et le membre de droite
strictement négatif. Il n'existe donc aucun profil physique115− dans ce
contexte, indépendamment de CO, de CP et de la stationnarité.
Combinée aux14contextes précédents, cette obstruction exclut115− en entier.

## Réduction arithmétique de la diagonale l=r=L

Supposerhard10,t>1 etl=r=L. Les huit populations impliquentL≥3. Poser
K=a0+b0. Les congruences CP héritées sont, pour un entier de classeQ_CP,

    2cQ_CP≡2r+3a0−s (mod3l),
    cQ_CP≡r+3b0+s (mod3r).

Sur la diagonale, elles imposentL|3a0−s etL|3b0+s, doncL|3K.
Ce sont des conséquences nécessaires, sans prétention de suffisance.

Pour114, le cube doux100 donneK≤L−s. Pour s−, la somme non négative
hard10+hard001=4−4K/L−2s/L renforce ce résultat enK≤L par intégralité.
Pour s+, on conserveK≤L−1. Par ailleurs,

    hard20+hard011=6α+3ρ−2sp+sq−3≥0,
    soft11+soft20=α+4ρ−sp−3≥0,

d'où sur la diagonale7K≥6L+2s. PourL≥3, ceci impliqueK>2L/3.
AvecL|3K etK≤L, on obtientK=L. C'est incompatible avec114+.
Pour114−, soft11+soft20≥0 donne ensuite3a0≤L+1. Comme
L|3a0+1 et1≤a0≤L−2, nécessairement3a0+1=L. Il reste donc seulement

    L=3n+1, a0=n, b0=2n+1, s=−1, n≥1.                (6)

Pour115+, le cube doux011 et la somme dure de (5) donnent respectivement
K≥L−1 etK≤L−1/2, doncK=L−1. CP imposeL|3. PourL≥4 c'est impossible.
PourL=3, a0≥2,b0≥1 donnentK≥3, contrairement àK=2. Le cas115− est
déjà exclu par (5).

La famille (6) est réellement CP et marginalement réalisable : cette
réduction arithmétique ne suffit pas à l'exclure. Un témoin intérieur de
ses14masses est conservé dans le lot analytique69.

## Résultant strict de la famille diagonale restante

Dans (6), p=q=1/(3n+1)∈(0,1/4], α=(1−p)/3, ρ=(2+p)/3.
Les deux polynômes de (3) sont affines ent. Écrire
angular=A0+A1t etradial=R0+R1t. Toute racine commune impose, sans
division par une pente éventuellement nulle,

    E=A0R1−A1R0=0.

La substitution exacte dans le modèle catégoriel donne

    E=(64/27)*p^6*Q(p,a).

Le polynômeQ a degré6 enp et4 ena. Sur le rectangle
[0,1/4]×[1/2,1], ses35coefficients tensoriels Bernstein sont strictement
positifs ; leur minimum est1701/64. Ils figurent dans
round69/verification_diagonal_resultant.json. L'inversion exacte de la base
retrouve le polynôme. AinsiQ>0 sur tout le rectangle etE>0 pour tout
profil physique de (6), contradiction. La preuve n'utilise ni une grille
surp,a, ni une borne supérieure surn, ni une matrice inversible.

Le modèle de découverte et la reconstruction matricielle indépendante
concordent. Un deuxième calcul du résultant et une autre conversion
Bernstein confirment les35coefficients exactement. Ceci termine la
réduction àl≠r annoncée dans (1).

## Portée des recherches complémentaires

Le balayage3≤l,r≤12 conserve5050profils entiers positifs,1720réalisablesCP
et3440cas114/115. Les97cas marginalement réalisables n'ont aucune racine
stationnaire dansa∈[1/2,1), avec certificat de signe de leur résultant.
Cette absence est strictement bornée et ne prouve pas une exclusion
uniforme des trois cas (1).

Les essais de multiplicateurs constants sur la première cellule de chacun
des trois contextes résistants échouent, même après ajout de
2q−p−pq≥0 et2p−q−pq≥0 (c,h entiers positifs), puis subdivision de
l'intervalle angulaire en quatre parties. Les paramètres et échecs sont
conservés ; ils ne sont pas des contre-preuves d'impossibilité.

Les cartes42mixtes,158sans circuit, les populations absentes etle raccord
global restent distincts. H0∪H1 demeure ouvert, la borne universelle32 et
le degré maximal certifié6 sont inchangés. Aucun nouvel audit primaire de
priorité n'a été réalisé au jalon69 ; aucune nouveauté historique n'est
revendiquée. L'appel Claude68 préparé attend toujours l'accord précis sur
son unique fichier après rejet automatique ; aucun résultat Claude69 n'est
invoqué dans cette preuve.
