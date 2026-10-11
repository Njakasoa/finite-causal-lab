# Contre-revue CR55 : signe dual, saturation faible et rang comprimé

Tour56, base `6258af2`. Preuve analytique et vérification exacte ciblée
distinctes. Le circuit source est `experiments/round55_rank5/candidate.json`.
Les catégories sont (AL0,AL1,AH0,AH1;BL0,BL1,BH0,BH1), groupes2+2,
couche2 ; les34orbites sont disponibles. CS conserve le contrat IG/CP/PB,
horizon fixé, action avant observation et mémoires définies dans IG.

## Le majorant donne l'obstruction annoncée

Pour q(c)=(c·h)^2 et un milieu c=(a+b)/2,

    λ·c−q(c) = [(λ·a−q(a))+(λ·b−q(b))]/2 + ((a−b)·h)^2/4.

Sous un majorant global λ·c≥q(c), une saturation au milieu impose
(a−b)·h=0. Les cinq milieux indiqués pour c0,c4,c6,c2,c5 sont exacts
et leurs extrémités appartiennent aux34orbites. Ils donnent successivement
AH0=AH1, BH0=BH1, AL0=AL1, puis BL0=BL1 et un contraste haut-bas commun.
Le système a rang5 ; son noyau est exactement l'espace de dimension3
engendré par les constantes de groupeA/B et l'indicatrice haute commune.
Son intersection avec l'espace utile physique est nulle.

Cette implication est donc correcte POUR UN MAJORANT et les sept
colonnes toutes serrées. Elle ne s'étend pas au sens dual CS.

## Le dual CS est un minorant : contre-exemple exact

UD§3 minimise Σβ_c q(c) sous Aβ=b. Son dual atteint est
max b·λ sous λ·c≤q(c). CS§4 utilise la complémentarité de CE minorant.
Le maximum du Laplacien revient bien au minimum de la variance.

Prendre h=λ=e_AH0. Pour toute orbite, n=c_AH0∈{0,1,2} et

    q(c)−λ·c=n(n−1)≥0.

Les sept colonnes CR55 ont n∈{0,1} ; elles sont toutes serrées, mais
AH0≠AH1. Exactement31orbites sont serrées ; les trois autres ont slack2.

Le témoin peut être placé dans l'espace utile du profil CP positif
m9,T4,r5,q≡6mod40, populations (1,3,2,3;2,2,1,4) :

    h=(-5,-5,31,-14;5,5,-4,-4)/45,
    λ=(1,1,6,1;1,1,1,1)/25.

Ses sommes pondérées par groupe et son produit pondéré avec la direction
de type z=(-5,-5,4,4;−5,−5,4,4) sont nuls. Pourtant AH0−AH1=1.
Sur toute la couche, c·h=n−2/5 et λ·c=n/5+4/25 ; les mêmes slacks
n(n−1) sont donc obtenus. La faisabilité CP et les sept poids positifs
du certificat parent sont aussi contrôlés, sans déduire stationnarité
ni optimalité énergétique de ce témoin.

La complétion uniforme de couche3 donne un couplage admissible distinct
de ce potentiel exposant. Le contrôleur reconstruit ses24orbites et résout
exactement les huit équations physiques avec les deux jauges pondérées.
Le transfert retirant133/240 à chacune de c0,c1 et ajoutant133/120 à c*
préserve les marges et diminue strictement son énergie. Les deux valeurs
rationnelles de `experiments/round56_cp/verification.json` sont retrouvées
sans importer son contrôleur. Cette vérification valide la phrase§2 d'EF56
sur CE couplage ; elle n'exclut pas tous les poids sur le support CR55.

## Huitième orbite forcée et impossibilité du support serré exact

Les deux colonnes c0,c1 ont le milieu entier

    c*=(c0+c1)/2=(0,0,1,1;1,1,0,0),

présent parmi les34orbites mais absent des sept. Pour le minorant et
g(c)=q(c)−λ·c, l'identité des milieux a le signe opposé :

    g(c*)=[g(c0)+g(c1)]/2−((c0−c1)·h)^2/4.

Si c0,c1 sont serrées, g(c*)≥0 impose BL0=BL1 ET g(c*)=0.
Aucun minorant global ne peut donc serrer exactement les sept colonnes
CR55 en laissant les27autres slacks stricts. Parmi les21paires de ces
sept colonnes, c0,c1 est la seule dont le milieu est une nouvelle orbite
entière ; ce petit contrôle ne classe pas toutes les combinaisons convexes.

Cette obstruction ne force pas une masse positive sur c*. Une saturation
dualement supplémentaire est compatible avec un poids primal nul.
Les couplages de support positif exactement CR55 ne sont donc pas exclus.

## Le rang trois est une compression

Après BL0=BL1, les trois jauges permettent le représentant
h=(0,x,y,z;0,0,0,w). Le moment M=Σν_c ccᵀ du circuit se comprime sur
les indices (1,2,3,7) en

    [[−4,0,2,4],[0,0,0,0],[2,0,0,−2],[4,0,−2,8]].

Ce bloc a rang3, son mineur d'indices (1,3,7) vaut−48, et sa forme est
−4(x−z/2−w)^2+z²+12w². Le rang complet de M reste5 ; l'application
de M depuis ce même domaine de quatre variables vers l'espace complet
a rang4. Il faut donc parler de compression bilinéaire, sans remplacer
le moment complet par une matrice de rang3 dans les équations restantes.

Portée : seul le circuit CR55 est concerné. Ni tous les supports, ni tous
les optima, ni une borne de degré énergétique ne sont classés. La présence
de masses CP positives, l'exposition faible, l'exposition stricte et la
stationnarité énergétique restent des conditions distinctes.
