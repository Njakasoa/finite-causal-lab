# MX72 — reconstruction des masses des circuits mixtes

Statut : dérivation analytique contre-relue favorablement et identités
rationnelles exactes vérifiées par deux reconstructions catégorielles et
scalaires distinctes. Aucune formalisation compilée. Aucun résultat
d'exclusion énergétique découle du seul modèle ci-dessous.

Conserver le contrat IG/CP/PB : encodeur et transducteur communs pour toutes
les préparations et politiques adaptatives, action avant observation, label
initial seul, m états persistants, horloge externe, aucune graine persistante
gratuite. Fixer m, T=3, r et la classe CP avant la limite IG. Les couplages
limites ne sont pas des noyaux optimaux à taille finie. Le q=1/r utilisé
ci-dessous est une coordonnée de population, distincte de la taille IG.

Supposer huit populations entières strictement positives, c=2l−r>0,
h=2r−l>0, hard1000 strict, exactement une paire dure utilisable, et les sept
colonnes d'une carte mixte tendues pour un même dual. Supposer en outre
que le couplage stationnaire doux du point-selle considéré est supporté
dans ces sept cellules. L'existence d'un autre transport optimal ayant ce
support ne suffirait pas. Cette
hypothèse de contenu est requise par les formules à quatorze masses. Le
raccord ci-dessous la justifie pour un candidat global à partir du serrage
des sept colonnes, après exclusion explicite des branches doubles. Toutes
les masses peuvent s'annuler. Ne transférer aucune égalité à un sous-support
dont une colonne cesse d'être tendue.

## Deux contrastes et un mineur constant

Écrire A=(0,X,y,y+z), S=(0,u,0,w), a=z/X, b=u/X, t=w/X,
avec X>0, 0<a,b<1 et t>0. Les deux contrastes a,b restent indépendants.
Une fibre douce (J,K) et une paire douce (ε,L) imposent

    y/X+εa+Lb=J+Kt,
    y/X=eh+lh*t−ab,
    K=1−lh,
    t=(2lh−1)(J−eh+ab−εa−Lb).                  (MX72.1)

Poser V=(1,eh+lh*t−ab,a,b,t) et les normales

    nh=(eh+ab,−1,−b,−a,lh),
    ns=(−J,1,ε,L,−K).

V et ses deux dérivées angulaires sont orthogonaux aux deux normales.
Le mineur des normales dans les coordonnées y,w est K−lh=±1.
Il n'existe donc aucune branche singulière à retirer pour cette élimination.

Ancrer θ à la masse dure cube011, et φ à la masse de la ligne supérieure
(ε+1,L) de la paire douce. Les autres masses sont base+kθ ou base+kφ,
les bases étant nulles aux deux ancres. Pour la matrice énergétique normalisée
Mhat=9pq(p+q)M, leurs variations appliquées à V sont exactement

    dh=H*nh, ds=−a*Js*ns,
    H=3(p+q)(2q−p)>0, Js=3(p+q)(2p−q)>0.        (MX72.2)

Ces identités doivent être reconstruites depuis les cellules ; le signe
de ds dépend de l'ancre choisie et ne peut être repris d'une autre carte.

## Raccord des colonnes tendues au contenu du support

Ce raccord concerne les égalités du même dual, et non l'inclusion abstraite
d'un support. Le circuit force un ordre strict de t par rapport à 1 sur
chaque carte mixte : les quatre niveaux cube 0,1,t,1+t sont distincts.
Seule la fibre choisie peut donc avoir simultanément ses deux marques tendues.

Avec δ=J+Kt, soustraire la pente de marque à la somme quadratique donne
sur les quatre coins du carré cube

    g(j,k)=(y/X+j+kt)²+min(0,2a(j+kt−δ)).

Sa différence croisée est 2t si la fibre est00 ou11 ; sinon elle est
2[t−a*min(1,t)]. Dans tous les cas elle est au moins 2t(1−a)>0.
Le plan affine déterminé par les trois coins du triangle a donc un coût
réduit strictement positif au quatrième coin. Aux deux autres coins du
triangle, la marque non choisie a un coût réduit strictement positif.
Toutes les colonnes cube hors de la carte sont ainsi strictes.

Sur les lignes, les deux seuils de chaque marque L sont y/X+Lb et
y/X+a+Lb. Une colonne supplémentaire peut apparaître seulement lorsque
a=b, et uniquement pour les paires10/L0 ou01/L1. L'union contient alors
les deux paires douces et la même fibre : c'est exactement une des sept
doubles liaisons58,59,116,117,167,196,197. Leurs circuits sont tous présents ;
DL65/FCL-239 les exclut comme candidats globaux sous ce même contrat.
Les paires00/L0 et11/L1 ne produisent pas de colonne supplémentaire.

L'audit indépendant experiments/round72_review/exposure_check.py résout
les deux duals depuis les colonnes, puis reconstruit les quatorze coûts de
chaque couche. Sur98 domaines, incluant les diagonales ajoutées, il vérifie
1 372 coûts réduits hors support par6 696 coefficients Bernstein non négatifs,
dont3 682 positifs, avec inversion exacte. Les28 coûts identiquement nuls
supplémentaires sont tous les lignes diagonales décrites ; chaque union8
est comparée au catalogue SC51 et à DL65. Tout autre coût réduit est strict
sur son domaine ouvert. À l'optimalité, la complémentarité impose donc
le contenu dans7, ou dans l'union8 explicitement exclue par DL65.

## Positivité uniforme de la charge B

Noter α=a0/l, ρ=b0/r, p=1/l, q=1/r et s∈{−1,1},
αs=α−sp, ρs=ρ+sq. Les populations entières positives donnent

    s=+1 : 2p≤α≤1−p ; s=−1 : p≤α≤1−2p ; p≤1/3.

Avec la charge normalisée C=3pq*bphysical, écrire

    c0=6qα(1−α)+2spqα, c1=−2spq,
    c2=6pρ(1−ρ)−2spqρ,
    c3=qαs[3(1−α)+sp],
    c4=pρs[3(1−ρ)−sq].

Les termes c2,c3,c4 sont strictement positifs. De plus

    Ct=c4+lh*c1
      = c4                                      si lh=0,
      = p(1−ρ−sq)(3ρ+sq)>0                     si lh=1.

La concavité en α permet de borner c0 aux deux extrémités de son intervalle.
Pour s=+1, c0/(2pq) a pour valeurs 6−10p et 4(1−p), donc
c0≥16pq/3. Pour s=−1, les valeurs sont 3−4p et 5(1−2p), donc
c0≥10pq/3. En particulier c0>2pq dans les deux cas.

Puisque −1<eh−ab<1 et |c1|=2pq,

    B=C·V=c0+c1(eh−ab)+c2*a+c3*b+Ct*t>0.         (MX72.3)

Cette positivité ne demande ni a=b ni alignement ni positivité de chaque
masse de cellule. À un point stationnaire, X*A=3(p+q)B impose A>0,
même si la matrice énergétique est singulière.

## Deux masses et deux compatibilités

Soit r=M0*V avec les deux ancres θ=φ=0, et A=V·r. Poser

    Ga=2B_a*A−B*A_a, Gb=2B_b*A−B*A_b,
    Res=A*C−B*r, d=2lh−1,
    Nh=d(Res_w+K*Res_y),
    Ns=−d(Res_w+lh*Res_y).

La stationnarité complète impose

    X=3(p+q)B/A,
    θ=Nh/(H*B), φ=Ns/(a*Js*B),
    Ga=Gb=0.                                   (MX72.4)

Chaque dénominateur écrit est strictement positif à un candidat physique.
La multiplication retour, sans division polynomiale, donne

    2(Res−Nh*nh+Ns*ns)=(−a*Ga−b*Gb,0,Ga,Gb,0).  (MX72.5)

Les quatorze numérateurs de masses sont donc H*B*base+k*Nh pour les masses
dures, a*Js*B*base+k*Ns pour les masses douces. Les bornes CO X,w≤1/2
donnent aussi A−6(p+q)B≥0 et A−6(p+q)tB≥0. Aucun déterminant de M
ni pente de signe inconnu n'est inversé. Les masses nulles restent admises.

Ces conditions sont nécessaires. Leur satisfaction ne prouve pas
l'optimalité globale ni la réalisation CP du couplage. La couverture H0∪H1,
les supports sans circuit et les populations absentes restent ouverts.
La borne universelle32 et le degré maximal certifié6 sont inchangés ; aucune
formalisation compilée, nouvelle priorité historique ou percée majeure
externe n'est annoncée.

Le contrôle racine vérifie96 cas signés de sur-couverture, dont84 ont l'ordre
physique de t :2 208 comparaisons explicites et1 344 numérateurs de masses.
La contre-construction indépendante vérifie en plus les variations des
ancres et les composantes de(MX72.5). Les48 contextes normalisés initiaux
correspondent à80 contextes bruts distinguant a≶b ; six normalisés, soit
dix bruts, sont impossibles par l'ordre forcé de t. Restent42 normalisés
et70 bruts. Ces décomptes ne sont pas des nombres de couplages réalisables.
