# HM — contraintes de marges sur les faces dures à trois tours

Boucle34, base45cce7c, travail Sol6.1Max. Preuve analytique et contrôles
rationnels structurels ; aucune nouvelle classe IG, aucun solveur flottant,
aucune formalisation compilée ou nouveauté historique revendiquée.

## HM.1 — Contrat, support étudié et résultat

Conserver IG/CP/PB/FD : un encodeur et un transducteur pour toutes les
préparations et politiques adaptatives, action avant observation, label
seulement initial, m états persistants, temps externe et aucune graine
persistante extérieure. Fixer m,T,r et la classe CP avant q→∞. Toutes
les marges de CHAQUE couche sont conservées. Il s'agit du transport limite
à potentiel fixé ; la stationnarité énergétique n'est pas supposée.

Supposer T=3,k=1,0<h=3r−m<m et rfH non entier. Le profil PB a deux modes
A identiques et un singleton S. Écrire l=m−r et, pour les marques,

    A : bas aL, hauts aH ; S : bas aL−s, hauts aH+s,
    s∈{−1,1}, α=aL/l, ρ=aH/r,
    αS=(aL−s)/l, ρS=(aH+s)/r.

Les quatre catégories A sont positives. Pour une face dure de couche1,
les deux catégories basses S sont aussi positives (sinon u peut être
posé nul et aucun circuit irréductible ne survit). Les deux catégories
hautes S peuvent être présentes ou l'une peut manquer.

Dans les coordonnées FD A=(0,x,y,y+z), S=(0,u,0,w), un cas dur vérifie
x>max(z,u),z,u>0. Son cube est exactement le tétraèdre1000 ou1110 ; ses
lignes contiennent au moins une paire consécutive utilisable.

**Théorème HM.** Sous les conditions de catégories précédentes, il existe
une face de transport exposée par un potentiel dur, avec toutes les
quatre colonnes du tétraèdre utilisables et une paire de lignes utilisable,
SI ET SEULEMENT SI la conjonction correspondante vaut :

    tétraèdre1000 : 3fL<2, 2α+ρ<2, 3fL+ρ>1 ;       (HM.1)
    tétraèdre1110 : 3fL>1, 2α+ρ>1, 3fL+ρ<3.         (HM.2)

Une colonne est UTILISABLE si elle reçoit une masse positive dans un
couplage du transport optimal. Ce terme distingue les colonnes simplement
tendues dans un dual, mais forcées nulles par une marge nulle.

Ce résultat ne fournit pas un point-selle énergétique : la faisabilité et
l'exposition d'une face sont distinctes de L_Bp=δ. Il n'établit ni
irrationalité, ni optimalité globale d'une face ainsi admissible.

## HM.2 — Élimination exacte des marges

La masse de couche1 est B=m−h=2l−r>0. Normaliser toutes ses masses par
t=B/3. Les marges S imposent une masse cube2 et une masse lignes1.
Noter q_JK les quatre masses cube normalisées, indexées par marque J
du haut A et marque K du bas S ; le marqueur I du bas A est déterminé
par le motif. Les marges hautes A et basses S donnent

    q00=2−2ρ−2αS+θ, q10=2ρ−θ,
    q01=2αS−θ, q11=θ.                             (HM.3)

Les quatre masses sont strictement positives exactement lorsque

    L=max(0,2ρ+2αS−2) < θ < U=min(2ρ,2αS).         (HM.4)

Soit ν la moyenne du nombre n de bas A marqués dans la loi de lignes,
de masse1. Sa marque haute S a moyenneρS. Le total des marques basses A
vaut4α. Dans1000, I vaut1 seulement en00 ; dans1110, il vaut0 seulement
en11. Par conséquent

    ν=4α−2+2ρ+2αS−θ             pour1000,
    ν=4α−2+θ                    pour1110.          (HM.5)

Une paire de lignes utilisable impose0<ν<2. Réciproquement, ce seul
intervalle, avec(HM.4), suffira pour une exposition dure, comme démontré
dans HM.4. Les intervalles exacts admissibles de θ sont donc

    1000 : max(0,2ρ+2αS−2,4α−4+2ρ+2αS)
                   < θ < min(2ρ,2αS,4α−2+2ρ+2αS),
    1110 : max(0,2ρ+2αS−2,2−4α)
                   < θ < min(2ρ,2αS,4−4α).         (HM.6)

Comparer chacune des trois bornes basses à chacune des trois hautes
donne les bornes de catégories et, respectivement,

    1000 : 2α+ρ+αS>1, 2α+ρ<2, 2α+αS<2 ;
    1110 : 2α+ρ>1, 2α+αS>1, 2α+ρ+αS<3.            (HM.7)

La neuvième comparaison est la constante2>0 ; les huit autres sont les
huit facettes de la projection, sans inégalité cachée. En effet, poser
X=2α,Y=ρ,Z=αS. Le polytope fermé est l'enveloppe des huit points
(I+n/2,J,K), pour les quatre points du tétraèdre et n=0ou2. Ses facettes
sont0≤Y,Z≤1 et :

    1000 : X≥0, X+Y+Z≥1, X+Y≤2, X+Z≤2 ;
    1110 : X≤2, X+Y+Z≤3, X+Y≥1, X+Z≥1.            (HM.8)

Les bornes restantes0≤X≤2 sont impliquées. Les inégalités strictes de
HM.7 correspondent à une préimage où le cube est strictement positif et
la moyenne de lignes est intérieure. Les conditions de catégories assurent
les autres facettes strictes.

Enfin les marges canoniques donnent les identités EXACTES

    2α+αS=3fL,
    ρ=fH−s/(3r),
    2α+ρ=μ1+s h/(3lr), μ1=2fL+fH.                (HM.9)

Substituer dans(HM.7) donne précisément(HM.1–2), avec des inégalités
strictes. Une égalité de facette ne permet pas un circuit dur utilisable.

## HM.3 — Toutes les lignes exposées, catégories S présentes

Supposer d'abord0<ρS<1. Modulo les marges, le coût de lignes est
g(n,L)=x²[n=2]−xy n+xw nL. Le dual partage avec le cube sa penteπ en n.
Poser d_L=x(wL−y)−π. Les coûts, après leur constante de ligne, sont

    0, d_L, x²+2d_L ; d1−d0=xw≥0.

En écrivant ζ_L=−d_L/x², les ensembles minimisants sont successivement
0 siζ<0, 01 siζ=0, 1 si0<ζ<1, 12 siζ=1, 2 siζ>1.
Commeζ0≥ζ1, les cas contenant au moins une paire sont exactement :

| L0 | L1 | Rapport w/x | Intervalle de ν pour masses utilisables |
|---|---|---|---|
| 01 | 0 | >0 | (0,1−ρS) |
| 1 | 01 | (0,1) | (1−ρS,1) |
| 12 | 1 | (0,1) | (1,2−ρS) |
| 2 | 12 | >0 | (2−ρS,2) |
| 12 | 0 | >1 | (1−ρS,2−2ρS) |
| 2 | 01 | >1 | (2−2ρS,2−ρS) |
| 01 | 01 | 0 | (0,1) |
| 12 | 12 | 0 | (1,2) |
| 12 | 01 | 1 | (1−ρS,2−ρS) |

01et12 désignent les paires consécutives ; un seul chiffre désigne une
colonne singleton. Pour les deux lignes avec une paire, les intervalles
sont ceux de leur somme de moyennes conditionnelles ; une interpolation
commune entre leurs extrémités donne toutes les masses strictement positives.
Cette classification vaut pour le transport à potentiel fixé. Elle ne
prouve pas que chaque ligne du tableau survienne à un optimum énergétique.

## HM.4 — Suffisance constructive de HM.1–2

Choisir un θ rationnel dans l'intervalle ouvert(HM.6), puis la moyenneν
de(HM.5). Les quatre premiers motifs de HM.3, réalisables avec0<w<x,
couvrent tout(0,2) sauf les trois jonctions1−ρS,1,2−ρS. On peut éviter
ces points : quatre choix rationnels distincts à l'intérieur de l'intervalle
de θ suffisent, car ν dépend de θ avec pente±1.

Les masses de lignes explicites sont :

| Intervalle de ν | Colonnes et masses |
|---|---|
| (0,1−ρS) | (0,0):1−ρS−ν ; (1,0):ν ; (0,1):ρS |
| (1−ρS,1) | (1,0):1−ρS ; (0,1):1−ν ; (1,1):ν−1+ρS |
| (1,2−ρS) | (1,0):2−ρS−ν ; (2,0):ν−1 ; (1,1):ρS |
| (2−ρS,2) | (2,0):1−ρS ; (1,1):2−ν ; (2,1):ν−2+ρS |

Elles ont masse1, moyenne n égaleν et moyenne L égaleρS. Avec(HM.3),
TOUTES les marges de couche1 sont satisfaites ; les non marqués suivent
par complément. La couche2 est faisable, par exemple grâce à B0, et peut
être optimisée indépendamment au même potentiel. Ce choix expose une face
du produit complet ; il n'affirme pas que B0 soit optimal à ce potentiel.
Aucune contrainte n'est déplacée d'une couche à l'autre.

Pour exposer exactement le support, choisir x>z=u>0 et0<w<x, par exemple
x=1/4,z=u=1/8,w=x/2. Le cube a une interpolation affine de pente

    π=zu pour1000, π=xz+xu−zu pour1110.

Tous ses coûts complémentaires sont stricts. Pour le motif de lignes
choisi, fixer y=wL+εx−π/x où la paire est(n,n+1), ε=n. Les lignes
minimisantes sont alors exactement celles du tableau. Les coûts réduits
sont positifs sur toute autre colonne. Les masses construites sont
positives sur les quatre points cube et sur la paire choisie ; la colonne
singleton a aussi masse positive lorsque0<ρS<1. On obtient donc un
véritable support UTILISABLE de la face optimale du transport.

SiρS=0ou1, une ligne entière a marge nulle. Supprimer ses colonnes ;
choisir θ en évitantν=1, puis utiliser la paire01ou12 de la ligne
restante, de moyenneν. Poser formellement w=0 et
y=εx−π/x. Les mêmes coûts du cube restent stricts et la paire présente
est tendue. La ligne absente peut avoir des coûts nuls, mais ses colonnes
ne sont PAS utilisables. Cette construction établit(HM.1–2) également
à ces bords, sans attribuer un contraste physique à une catégorie absente.

Réciproquement, si une face dure utilisable existe, un point relatif
intérieur de cette face est positif sur les quatre colonnes cube et la
paire utilisable. Alors(HM.3–6) imposent(HM.1–2). Cela termine la preuve.

## HM.5 — Exclusion arithmétique et couche miroir

Pour la couche2, échanger formellement les types :

    (l,r,α,ρ,αS,ρS,s,fL,fH) ↦
    (r,l,ρ,α,ρS,αS,−s,fH,fL).

La couche2 devient une couche1 de masse h ; les marges normalisées ont
la même forme. Les deux tests de faces dures sont donc

    miroir1000 : 3fH<2, 2ρ+α<2, 3fH+α>1 ;
    miroir1110 : 3fH>1, 2ρ+α>1, 3fH+α<3,           (HM.10)

avec les deux catégories hautes S présentes. Ici
2ρ+α=μ2−s(m−h)/(3lr), μ2=fL+2fH.

Ainsi une éventuelle irrationalité globale, dans le régime FD avec A4,
exige AU MOINS UNE des quatre conjonctions(HM.1),(HM.2),(HM.10), avec
les catégories S requises présentes. Si aucune n'est satisfaite, tous
les circuits potentiellement irréductibles du support optimal sont
exclus par les marges ou factorisent aux bords ; FD/RC donnent un
potentiel et un couplage optimaux rationnels. Le test est seulement
suffisant pour la rationalité : une face dure admissible peut avoir une
valeur globale rationnelle, ou ne jamais être énergétiquement optimale.

L'intégralité des nombres aL,aH et s=±1 est conservée dans ces formules,
mais aucune grille de classes n'est utilisée. Les égalités aux seuils
1/3et2/3 excluent exactement le motif concerné, sans argument de limite.

## HM.6 — Vérification et limites

Les fichiers réservés `experiments/round34_hard/` contiennent un certificat
universel de facettes, bornes de θ, neuf motifs de lignes, masses affines
et dix-huit expositions rationnelles (deux tétraèdres fois neuf motifs).
Ces expositions sont des contrôles de géométrie du transport, PAS des
instances IG ni des optima globaux annoncés.

Le checker indépendant n'importe ni constructeur ni ancien vérificateur.
Il reconstruit les enveloppes par plans de trois sommets et intersections
de trois facettes, vérifie les neuf différences de bornes, les identités
canoniques, les masses affines et les coûts réduits sur les14colonnes.
Il ne vérifie aucune stationnarité énergétique. Commandes, mutations,
échecs éventuels et empreintes sont conservés. La preuve universelle repose
sur les éliminations et constructions ci-dessus, non sur un scan fini.
