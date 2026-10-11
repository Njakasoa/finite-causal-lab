# Marges de114/115, contexte hard10 et t>1

Statut : preuve analytique élémentaire, vérification affine exacte séparée ;
contre-revue root favorable. Aucune formalisation compilée ni nouveauté historique
revendiquée. Ce document n'utilise aucune équation énergétique.

## Contrat et portée

Conserver IG/CP/PB, T=3, un encodeur/transducteur commun à toutes les préparations
et politiques, action avant observation, label initial seulement, m états
persistants, horloge externe et aucune graine persistante gratuite. Fixer m,r
et la classe de quotients avant la limite en taille. Le couplage limite ne
représente pas un noyau optimal à taille finie.

On considère hard1000 strict, huit populations entières positives et les
sept colonnes douces de114 ou115 toutes tendues. Ici le contexte dur est10
avec t>1, X>0, u=z=aX, y=(1−a²)X, w=tX. Les masses nulles et matrices
singulières sont admises. Les conclusions marginales restent valables sans
CO ni stationnarité, et même si la condition de colonnes tendues est retirée
après que ces supports ont été fixés. Elles ne se transfèrent pas à un
sous-support différent portant d'autres colonnes.

Poser α=a0/l, ρ=b0/r, p=1/l, q=1/r, s=±1,
αS=α−sp, ρS=ρ+sq. Les populations sont

    A=(l−a0,a0,r−b0,b0),
    S=(l−a0+s,a0−s,r−b0−s,b0+s).

Elles impliquent l,r≥3, p,q>0, 2q−p>0 et2p−q>0 sous le contrat T3
central. Normaliser θ comme la masse du cube dur011 et φ comme la masse
de la ligne douce20.

## Une identité exclut115− pour tous l,r

Les quatre cubes durs100,010,001,011 et les trois lignes10,20,01 ont masses

    Q+θ, 2ρ−θ, 2αS−θ, θ ; P−U+θ, U−θ, ρS,
    Q=2−2ρ−2αS, P=1−ρS,
    U=6α+3ρ−2sp+sq−3.

Pour115, le cube doux011 a masse −2+2α+2ρS. Par conséquent

    βhard,line10 + βhard,cube001 + 2βsoft,cube011 = 2sq.     (M69.1)

À s=−1, le membre gauche est non négatif et le membre droit vaut−2q<0.
Aucun couplage de ces supports n'existe. Cette exclusion admet toutes les
frontières de masses et ne demande pas que les quatorze masses soient
strictement positives.

Dans la relaxation fermée incluant p,q≥0, les inégalités2q−p≥0 et
M69.1 imposent q=p=0. Alors α+ρ=1 etθ=2α. Les lignes douces ont masses

    4α−1+φ, 1−α−φ, 1−3α−φ, φ.

Elles sont réalisables exactement lorsque

    0≤α≤1/3, max(0,1−4α)≤φ≤1−3α.

Les autres masses sont alors non négatives. La projection fermée est donc
exactement le segment [(0,1,0,0),(1/3,2/3,0,0)] en coordonnées(α,ρ,p,q).
Ce segment ne contient aucun profil physique.

À s=+1, M69.1 donne seulement une bande nécessaire :

    1−q ≤ α+ρ ≤ 1−q/2,
    l/2 ≤ lr−a0*r−b0*l ≤ l.                                  (M69.2)

Elle ne constitue pas une exclusion115+ pour l≠r.

## Classification CP nécessaire sur l=r=L

Écrire K=a0+b0. Le critère AR52 donne, lorsque l=r=L et c=2l−r=L,

    2LQ ≡ 2L+3a0−s (mod3L),
     LQ ≡  L+3b0+s (mod3L).

Donc L divise3a0−s et3b0+s, puis3K. Si L=3, la première divisibilité est
impossible. On peut supposer L≥4. Il s'agit de conditions CP, pas seulement
de populations abstraites positives.

Pour114, deux sommes de masses non négatives donnent

    βhard,line20+θ = U ≥0,
    βsoft,line11+φ = α+4ρ−sp−3 ≥0.

Leur somme, multipliée par L, donne exactement

    7K ≥ 6L+2s.                                             (M69.3)

Le coefficient2s est celui de l'identité linéaire. Si on arrondit d'abord
U à l'entier, on obtient les renforcements7K≥6L+4 pour s=+1 et
7K≥6L−1 pour s=−1 ; ces arrondis ne sont pas nécessaires ici.

La somme βhard,line10+βhard,cube001 impose2K+s≤2L. Ainsi K≤L dans
les deux signes. M69.3 implique K>2L/3 pour L≥4. Comme L divise3K,
il faut K=L.

Pour114+, le cube doux100 impose en plus K+1≤L : contradiction. Pour114−,
la seconde somme ci-dessus et K=L donnent3a0≤L+1. Or L divise3a0+1 et

    0<3a0+1≤L+2<2L.

Il faut donc3a0+1=L. La seule famille diagonale CP encore compatible
avec les marges est

    l=r=3n+1, a0=n, b0=2n+1, s=−1, n≥1.                    (M69.4)

Les deux congruences complètes ont alors membre droit3L et sont
équivalentes à Q≡0(mod3). Cette famille est réellement CP.

Pour115+, M69.2 sur la diagonale donne L−1≤K≤L−1/2. L'intégralité
impose K=L−1. La divisibilité L|3K impose alors L|3, impossible à L≥4.
115− est déjà exclu par M69.1. Il reste donc seulement M69.4 dans ce
sous-lot diagonal. Son exclusion énergétique éventuelle exige un autre
argument ; elle n'est pas affirmée ici.

## La famille restante a quatorze masses strictement positives

Pour M69.4, poser p=q=1/(3n+1)∈(0,1/4],

    α=(1−p)/3, ρ=(2+p)/3,
    θ∈[2(1−p)/3,2(1−p)/3+2p], φ∈[0,2p].

Ces intervalles sont exactement les contraintes marginales sur les deux
masses libres. Le choix θ=(2+p)/3, φ=p donne, dans l'ordre déjà fixé :

| Couche | Sept masses |
|---|---|
| dure | (2−5p)/3 ; (2+p)/3 ; p ; (2+p)/3 ; p ; (1−p)/3 ; 2(1−p)/3 |
| douce114 | 2p ; 4(1−p)/3 ; 2(1−p)/3 ; (1−p)/3 ; (2−5p)/3 ; p ; p |

Toutes sont strictement positives sur0<p≤1/4. Les huit populations sont
(2n+1,n,n,2n+1 ;2n,n+1,n+1,2n), également positives. Ce témoin empêche
de confondre la réduction CP avec une impossibilité marginale de114−.

## Contrôle et limites

`check.py` ne charge aucun modèle historique. Il reconstruit les colonnes
de marges, vérifie336coefficients des48équations affines sur les quatre
cas signés, leurs rangs6 et leurs ancres θ/φ, puis M69.1 etM69.3. Il vérifie
symboliquement les quatorze masses du témoin sur l'intervalle entier de p
et les deux congruences de M69.4. Les inégalités et divisibilités qui fondent
la classification sont démontrées ci-dessus ; aucun balayage de profils
n'est utilisé comme preuve universelle.

Les cas asymétriques114± et115+ avec hard10,t>1 restent ouverts dans ce
sous-lot. Aucun résultat H0∪H1, aucune nouvelle borne de degré ni aucun
optimum global ne découle de ces seules marges.
