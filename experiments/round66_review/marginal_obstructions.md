# Deux contradictions de marges :57− et195−

Conserver le contrat de exposure_and_co.md : T3, huit populations positives,
hard1000 strict à une paire dure utilisable, toutes les colonnes de la carte
considérée tendues. Les masses sont seulement non négatives. Poser s=−1,
αS=α+p,ρS=ρ−q. Les lettres p=1/l,q=1/r ne sont pas la taille asymptotique.
Les identités ci-dessous sont reconstruites par check_models.py depuis les
marges catégorielles, indépendamment des solutions particulières SC51.

##57− : même la relaxation fermée est vide

Les cubes001,010,011 imposentη≤min(1,t) ; la quadrique dure avecd>0
ne laisse que hard00. Noter respectivement les trois formes de masses

    H=hardline00+hardcube010=3−6α−ρ−2p+q≥0,
    L=softline01+softline10=2−α−4ρ−p≥0,
    C=softcube011/2=α+ρ−q−1≥0.

Elles ne dépendent pas des deux paramètres de couplage. Mais

    3H+5L+23C=−4−11p−20q<0 pourp,q≥0.

Contradiction. Cela exclut57− sans stationnarité, sans condition CP
supplémentaire, et même avec des populations de taille limite nulle.

##195− : le domaine fermé n'a aucun profil physique

L'exposition des cubes001,011,110 impose1≤η≤t ; seule hard10,t>1 reste.
La somme de masses H=hardline10+hardcube001 etC=softcube011/2 donne

    H=4−4α−4ρ+2q≥0,
    C=α+ρ−q−1≥0,
    H+4C=−2q.

Doncq=0 dans le domaine fermé oùq≥0. La contrainte2q−p≥0 etp≥0 imposep=0 ;
H,C imposent alorsα+ρ=1. Aucun profil physique n'est possible puisqueq>0.

Pour identifier tout le domaine fermé, écrire θ=hardcube011. Enp=q=0,
les masses dures pertinentes sont hardcube001=2α−θ ethardline10=θ−2α ;
elles forcentθ=2α. hardcube010=2−2α−θ imposeα≤1/2.
Dans la couche douce, avecφ=softline20, les quatre masses de lignes sont

    (6α−3+φ, 1−α−φ, 3−5α−φ, φ),

dans l'ordre01,10,11,20. Les deux premières imposentα≥2/5. Réciproquement,
pour2/5≤α≤1/2, choisirθ=2α etφ=3−6α rend toutes les masses non négatives.
Le domaine est donc exactement le segment

    (α,ρ,p,q)=(α,1−α,0,0), α∈[2/5,1/2].

Le contrôle de tous les sommets, calculés indépendamment, retrouve les deux
extrémités. Aucune recherche bornée en l,r ne sert à cette preuve.
