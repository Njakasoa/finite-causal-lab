# Contre-revue indépendante Claude35 — SY, EO, P2

Sol6.1Max, boucle35. Source lue : `result.json`, champ `result`, sections5–8
et les conventions nécessaires des sections1–4. Revue analytique sans
nouvel appel Claude, sans sous-agent, sans expérience de classe ni
modification des preuves root ou des lots gelés. Les identités EY/EE/EX–EW
sont traitées comme celles revérifiées indépendamment par root ; le verdict
ci-dessous porte sur leur utilisation dans SY/EO/P2.

## 1. SY — tableaux validés, complément à restreindre

L’activité doit signifier UTILISABILITÉ des quatre colonnes du tétraèdre,
donc possibilité d’un couplage de sa face qui leur donne toutes une masse
positive. De simples égalités du dual sur des colonnes forcées nulles ne
suffiraient pas aux échanges. Un couplage relatif intérieur de la face
permet de travailler simultanément avec toutes ces masses positives.

Pour1000, écrire τ=q100 et t=q011. Le cube de masse2 porte en moyenne
2+t marques. Si μ1≤1, la ligne a au plus1−t marques en moyenne ; sa masse
00 est donc au moins t>0. Si μ1≥2, sa masse21 est au moins2−t>0.
Pour1110, écrire q=q100 ; le cube porte4−q marques en moyenne.
Les bornes analogues sont b00≥2−q>0, puis b21≥q>0.
Ces quatre bornes sont correctes, y compris aux moyennes entières1ou2.

Les échanges écrits donnent respectivement

    1000, μ1≤1 : xy+zu≤0 ;
    1110, μ1≤1 : xy+xz+xu−zu≤0 ;
    1000, μ1≥2 : xy+zu−x²−xw≥0 ;
    1110, μ1≥2 : xy+xz+xu−zu−x²−xw≥0.

Ils donnent exactement les quatre conclusions du tableau SY. Le miroir
donne les signes annoncés pour la couche2. Pour1110 et μ2≤1, la borne
miroir est même y≥x+w−xw/z>xw/z ; la borne commune plus faible écrite
dans la sortie reste donc valide.

**Correction nécessaire du complément.** Sous μ1≤1,w>0, le dual du cube
partage avec les lignes la pente

    π=xy+zu                    pour1000,
    π=xy+xz+xu−zu              pour1110.

La présence de00 impose π≤0. Les seules lignes minimisantes sont alors
00,01 et éventuellement10 ;20,11,21 ont un coût réduit strictement
positif. Si ν>0,10 doit être présent et π=0. Par conséquent,

    xy=−zu                     pour1000 seulement,
    xy=−x(z+u)+zu              pour1110.

La phrase non qualifiée « si de plus ν>0,xy=−zu » est fausse pour1110.
P2, qui suppose explicitement1000, n’est pas affecté par cette correction.

## 2. EO — deux critères suffisants validés

Réécrire EY sous la forme

    y=αx−ρz−αS u+ρS w
      +(3m/(2Ω))[cx(τ−2α)−hz(τ′−2ρ)]−3ms/Ω.

Pour s=−1, αS=α+1/l. Les contraintes de comptes donnent
τ≥τV=max(0,2−2ρ−2αS) dans chacun des deux motifs et τ′≤4ρ.
Avec0<z,u<x, les termes dont les coefficients sont négatifs peuvent être
minorés en remplaçant z,u par x ; le terme ρS w est non négatif.
On obtient exactement

    y≥3m/Ω+x Bx
      ≥3m/Ω+(1/2)min(0,Bx),

où Bx est celui de la sortie. La positivité stricte du dernier membre
contredit SY. Il s’agit bien d’un critère suffisant, sans supposer V.

Pour s=+1 et μ1≥2, soustraire w. Avec τ≤min(4α,2), τ′≥0, les termes
en u et w sont non positifs. Le coefficient de x retenu est non négatif
car min(4α,2)−2α≥0 pour0≤α≤1. On peut donc remplacer x par1/2 et
majorer le terme en z par (1/2)max(0,ρ(3mh/Ω−1)). Cela redonne EO(ii).
Les deux images miroir ont les signes de s annoncés.

Les bornes MC concernent les contrastes réellement définis. En présence
d’une catégorie S absente, on doit supprimer ses coordonnées inutilisées,
pas supposer un contraste physique supplémentaire. Cela ne nuit pas à
l’application de EO(i) ci-dessous : ρS=0 annule entièrement son terme
en w, et aucune borne sur un contraste haut S absent n’y est nécessaire.

## 3. Classe m8,T3,r3,q≡20mod45

Les calculs arithmétiques annoncés sont exacts : l5,h1,c7,Ω71,
fL4/15,fH2/9, aL=aH=1,s=−1,

    A=(4,1,2,1), S=(3,2,3,0),
    μ1=34/45, μ2=32/45,
    τV=8/15, Bx=−104/213,
    3m/Ω+(1/2)Bx=20/213>0.

Ainsi1000 ne peut être actif à un point-selle global strictement dur.
1110 est marginalement exclu par HM, car sa condition nécessaire3fL>1
échoue (3fL=4/5). La catégorie S_H1 est absente : la couche2 ne peut
porter aucun tétraèdre dur utilisable. Sa suppression ne crée pas de
nouveaux circuits, et les autres circuits actifs se traitent par les
restrictions/factorisations FD. Les contrastes nuls ou les frontières
d’égalité sont déjà couverts par FD/RC.

**Conséquence logique validée :** FD, puis RC.1, donnent une valeur, un
potentiel et un couplage global optimaux rationnels pour cette classe.
Ce n’est pas un calcul de leur valeur, un certificat primal/dual chiffré
ou une réalisation opérationnelle à q20. L’existence et la portée globales
utilisent PB et les arguments d’atteinte déjà établis.

Cette conséquence n’est pas une application directe de RC.2 : A a quatre
catégories. CS donne une réduction algébrique et de support, pas à lui
seul la rationalité. La classe n’est pas répliquée puisque rfH=2/3.
La recherche textuelle ciblée dans les preuves et archives proches n’a
pas retrouvé un certificat antérieur de cette classe ; elle ne constitue
pas un audit exhaustif d’antériorité interne ou externe. Aucune nouveauté
historique n’est revendiquée par cette revue.

## 4. P2 — valide sous toutes ses hypothèses explicites

Supposer1000 dur, μ1≤1,w>0,ν>0. Le complément corrigé donne
y=−zu/x, donc0<−y<min(z,u). Dans la couche2, son coût modulo les marges
est

    −yz τ′+xz P′IJ+xw P′IK+zw P′JK+z²Q′2+zu Q′K.

La relation point par point

    n′≤1−K′+n′K′+[n′=2]

donne τ′≥4ρ+αS−1−Q′K−Q′2. Avec τ′≥0, il vient
τ′≥τ′m−Q′K−Q′2, où τ′m=max(0,4ρ+αS−1). Par conséquent le coût est
au moins

    −yz τ′m+z(z+y)Q′2+z(u+y)Q′K
      +xz P′IJ+xw P′IK+zw P′JK.

Tous les coefficients des cinq co-produits sont strictement positifs.
Si la loi sans co-occurrence à τ′m est réalisable, elle atteint la borne.
Tout optimum doit donc avoir tous ces co-produits nuls, puis τ′=τ′m
puisque −yz>0. C’est exactement P2. La faisabilité ne peut pas être
supprimée ; les masses cube doivent avoir somme des marques≤2, ce qui
donne la condition2α+τ′m+2ρS≤2 écrite. Les bornes de la loi de lignes
suivent de la définition de τ′m et0≤αS≤1. Ces conditions impliquent
en particulier μ2≤1 : P2 ne traite pas automatiquement la couche douce
centrale. L’unicité de τ′ et des co-produits n’affirme pas l’unicité
du couplage étiqueté.

## 5. Système HO — identités utiles, reconstruction non achevée

Les cinq équations HO sont les spécialisations correctes de EX/EZ/EU/EW/EY
avec P_IJ=P_IK=0,P_JK=t, les co-produits de lignes nuls et ceux de la
couche2 nuls par P2. La relation xy+zu=0 est celle du motif1000 avec
la paire basse de lignes. Aucun optimum IG n’est construit par ce système.

L’intervalle de τ écrit dans la sortie n’est PAS toute la faisabilité.
Les quatre masses du tétraèdre1000 imposent aussi

    τ<2−2ρ,       τ<2−2αS.

Avec ν>0, l’intervalle strict exact pour ces masses est donc

    max(0,2−2ρ−2αS)<τ<min(4α,2−2ρ,2−2αS).

Sous μ1≤1, les autres masses de lignes00,10,01 sont alors non négatives ;
les catégories nulles doivent être supprimées explicitement. Il faut encore
vérifier le transport dual complet, les signes de tous les contrastes
définis et la faisabilité de P2. « p(τ) rationnel en τ » demande aussi
un argument de rang, une sélection rationnelle sur le noyau et un
traitement des valeurs singulières. Une inversion formelle générique
ne règle pas ces strates.

À ν=0, les masses de la couche1 sont fixées rationnellement, mais dire
seulement qu’un primal choisi est un sommet n’exclut pas toutes les
directions de la face optimale complète. La réserve finale de Claude
est donc pertinente : toute conséquence supplémentaire doit passer
par la face active FD/RC ou par un problème restreint atteint bien défini.

## Verdict borné

SY validé après restriction du complément au motif approprié ; EO et
son application de rationalité m8r3q20 sont analytiquement validés.
P2 est validé avec la faisabilité explicitement conservée. HO reste une
réduction conditionnelle, sans reconstruction complète d’un point-selle.
Aucune irrationalité centrale, rationalité universelle ou existence d’un
minimum IG irrationnel n’est conclue. Le lot central CH est resté gelé.
