# PC63.78 — exclusion uniforme de la dernière carte pure cube

Statut : preuve analytique, certificats rationnels exacts et contre-revue
Sol6.1Max favorables ; aucune formalisation compilée ni priorité historique
revendiquée.

## Contrat et portée

Conserver IG/CP/PB : un encodeur et un transducteur communs aux préparations
et aux politiques adaptatives, action avant observation, label initial
seulement, m états persistants, horloge externe, aucune graine persistante
extérieure gratuite. Fixer m,T=3,r et une classe CP avant la limite de taille.
Les incidences limites ont des marges séparées par couche.

Poser l=m−r,c=2l−r>0,h=2r−l>0 et les populations entières positives

    A=(l−a0,a0,r−b0,b0), S=(l−a0+s,a0−s,r−b0−s,b0+s), s=±1.

Noter α=a0/l,ρ=b0/r,p=1/l,q=1/r,αS=α−sp,ρS=ρ+sq.
Le potentiel brut est A=(0,X,y,y+z), S=(0,u,0,X), avec

    0<z,u<X, y=−zu/X, a=z/X, b=u/X.

La couche dure a les cubes100,010,001,011 et les lignes00,10,01.
La couche douce78 a les cubes001,010,100,101,110 et les lignes20,21.
Les masses nulles sont admises, ainsi que les Laplaciens singuliers.

**Théorème.** Aucun point-selle énergétique global canonique d'une classe CP
ne satisfait ces hypothèses, pour l'un ou l'autre signe.

## Marges et petit profil arithmétique

Les contraintes nécessaires archivées et reconstruites au tour62 sont

    3α+ρ−sp≥1, 6α+ρ−2sp+sq≤3, 4α+3ρ+sq≤3,
    ρ≥1/2, α+ρ+sq≤1, α+3ρ+sq≥2.

Elles proviennent des marges dures de PC62.79 et de l'élimination exacte de
la masse douce libre dans round62_search/soft_facets_proof.md. Les autres
contraintes sont p,q,2p−q,2q−p≥0 et les bornes de populations :

| signe | bornes |
|---|---|
|+1|α≥2p,1−α≥p,ρ≥q,1−ρ≥2q|
|−1|α≥p,1−α≥2p,ρ≥2q,1−ρ≥q|

Le domaine fermé contient tous les profils physiques ; ceux-ci satisfont
strictement p,q,2p−q,2q−p>0. Il est borné par0≤α,ρ≤1 et0≤p,q≤1/3.

Pour s=−1, la positivité des populations hautes impose r≥3. Si r=3,
nécessairement b0=2,ρ=2/3,q=1/3. Les deux contraintes
α+3ρ−q≥2 et4α+3ρ−q≤3 donnent α≥1/3 etα≤1/3. Donc α=1/3.
Les populations basses impliquent l≥3 ; h>0 impose l<6. Comme a0=l/3
est entier, l=3 et a0=1. Le critère nécessaire AR52 donne

    gcd(2r,l) | (a0−2b0−s), soit 3 | −2,

impossible. Ce n'est pas un rejet numérique de quelques profils : tous
les cas r=3 ont été réduits analytiquement à ce seul profil non CP.
Par conséquent, tout profil CP de signe négatif vérifie r≥4, donc q≤1/4.
Ajouter cette inégalité au domaine négatif est légitime. Elle n'est pas
requise au signe positif. Aucun profil de population abstrait n'est exclu
par arithmétique sans mentionner explicitement l'hypothèse CP.

## Borne stationnaire et identités tangentielles

ST63 (round63_margins/singleton_bound.md) s'applique à78. La somme des
compagnons A dans les cubes durs de S bas est y+X,y+z,y,y+z, de largeur X ;
elle est constante2(y+z) dans les lignes douces. La pente dure est2c/(3l).
CO.1 donne2u=1+[2c/(3l)]ΔR_hard et ΔR_hard≥−X. Avec CO.2 X≤1/2,

    b≥(p+q)/(3q), b=[p+q+(2q−p)t]/(3q), 0≤t<1.

Pour V=(1,−ab,a,b,1), définir Ahat=9pq(p+q)VᵀMV et Bhat=3pq b5ᵀV.
Les deux directions libres de masse θ,φ s'annulent identiquement sur cette
surface, donc dans ses dérivées. La stationnarité M(XV)=b5 implique

    X Ahat=3(p+q)Bhat,
    X Ahat_a=6(p+q)Bhat_a, X Ahat_b=6(p+q)Bhat_b.

Ainsi Ga=2Bhat_a Ahat−Bhat Ahat_a=0 et
Gb=2Bhat_b Ahat−Bhat Ahat_b=0. Seul X>0 est utilisé pour cette conclusion ;
aucun déterminant, masse, Ahat ou Bhat n'est inversé.

## Deux polynômes strictement positifs

Choisir H+=Ga−(b/2)Gb et H−=Ga−(3b/5)Gb. Après la substitution ST63,
multiplier par(3q)³>0. Les deux polynômes ont degré total10 dans le profil
(α,ρ,p,q) et degrés3,3 dans(a,t).

Le domaine positif est couvert par6simplexes ; le domaine négatif q≤1/4
par17simplexes. Tous les coefficients de Bernstein sont non négatifs.
La couverture est contrôlée indépendamment par sommets complets et chaînes
de bords orientées récursives, via round63_margins/coverage.py. L'expansion
ST par binomiaux et la substitution affine par produits de monômes sont
indépendantes du constructeur initial ; la conversion Bernstein est
inversée entièrement par différences finies.

Pour chacune des31faces non vides d'un simplexe, le contrôleur vérifie soit
qu'une des quantités p,q,2p−q,2q−p est identiquement nulle, soit l'existence
d'un coefficient strictement positif dont le support barycentrique est
inclus dans la face et dont l'indice t vaut0. Sur la face minimale d'un
point physique, le second cas s'applique : les coordonnées barycentriques
actives sont positives, toutes les bases en a le sont puisque0<a<1, et
la base t=0 vaut(1−t)³>0. Le polynôme est donc strictement positif, y
compris à t=0 et aux frontières de marges. C'est incompatible avec Ga=Gb=0.

Les contrôleurs check_transforms.py (signe+) et check_negative78.py (signe−)
conservent empreintes, comptes de coefficients, domaines et faces nulles.
Ce sont des identités polynomiales exactes sur des domaines continus ;
aucune grille finie de profils ou solveur flottant ne remplace la preuve.

Avec PC62.79 et PC63.218–219, cette obstruction ferme les quatre cartes
strictes pure cube1000 sous leurs hypothèses. D'autres supports à une paire
dure restent à traiter. La couverture H0∪H1 et une portée majeure ne sont
pas démontrées ; la borne universelle de degré32 reste inchangée.
