# CP, défaut marginal et deux familles asymétriques infinies

Statut : preuve analytique élémentaire, contre-vérification exacte séparée ;
contre-revue root favorable. Aucune formalisation compilée ou priorité
historique revendiquée. Aucun couplage optimal n'est construit ici.

Le contrat, les supports hard10,t>1, les préparations et mémoires sont ceux
de integer_reduction.md. On conserve toutes les masses nulles dans les
réductions ; les deux familles ci-dessous ont même quatorze masses strictes.
Poser A=a0,B=b0, D=lr−Ar−Bl, c=2l−r, s=±1.

## Filtres structurels valables pour tout profil CP

AR52 impose, pour g=gcd(l,r),

    g | 3A−s, g | 3B+s, gcd(g,3)=1, g | A+B,
    g² | 3D+s(r−l).                       (A70.1)

En effet c est divisible par g. Réduire les deux congruences modulo g
donne les deux premières divisibilités. Écrire l=gL,r=gR :
3D/g=3gLR−3AR−3BL≡s(L−R) (modg), d'où la dernière.
Ce sont des conditions nécessaires, jamais un remplacement du CRT complet.

À s=+1, le cube doux100 de114 impose D≥l. La somme du cube dur001
et de la ligne dure10 impose D≥l/2. Pour115, le cube doux011 impose
D≤l. Ainsi

    114+ : D≥l,
    115+ : l/2≤D≤l.                        (A70.2)

Pour114+, les sommes βhard,line20+θ et βsoft,line11+φ donnent

    3Ar≥3D+2r−l, 3Ar≤lr−4D−r,
    7D≤lr+l−3r.                           (A70.3)

En particulier lr−6l−3r≥0 est nécessaire avec D≥l. Ces contraintes
ne sont pas une impossibilité uniforme CP/marginale : les témoins suivants
les réalisent pour une infinité de tailles asymétriques.

## Famille114+

Pour tout entier j≥0, poser n=10j+5 et

    l=8n+1, r=10n, A=2n, B=7n, s=+1,
    D=4n²+3n, θ=2/5,
    φ=((2n−1)/(8n+1)−1/5)/2.

Les huit populations sont positives, l≠r et l/2<r<2l.
Tous les quatorze numérateurs de masses, sur le dénominateur commun lr,
sont des polynômes en j à coefficients non négatifs et constante positive.
Le checker en donne les coefficients exacts et vérifie les douze équations
marginales. Cette vérification polynomiale établit tous les j≥0, sans grille.

Pour CP, écrire

    Q1=(26n−1)(144n/5+4),
    Q2=(31n+1)(1−3n)/2,
    J=((Q2−Q1)/3)(1−8n),
    Q=Q1+(24n+3)J.                         (A70.4)

Ce sont des entiers pour n=10j+5. La première congruence a module24n+3
et coefficient12n+4, dont l'inverse est144n/5+4. La seconde, divisée
par2, a module15n et coefficient3n+1, dont l'inverse est1−3n.
Les deux résidus Q1,Q2 coïncident modulo3. Puis8n+1 a inverse1−8n
modulo5n, ce qui donne le CRT explicite (A70.4). Le checker vérifie
directement les deux congruences par division polynomiale exacte et leurs
quotients entiers en j. On peut ajouter la période CP à Q pour obtenir
des quotients positifs arbitrairement grands dans chaque profil fixé.

## Famille115+

Pour tout entier j≥0, poser l=2j+11 et

    r=l+1, A=2, B=l−2, s=+1, D=l−2,
    θ=(l+6)/(l(l+1)),
    φ=1+9/(2l)−16/(l+1),
    Q=4+3(l+1)(l−5)/2.                    (A70.5)

Là encore les huit populations et les quatorze masses sont strictes,
l≠r, la centralité vaut et l/2≤D≤l. Pour CP, les identités sont

    2cQ−(2r+3A−1)=3l(l²−5l+1),
     cQ−(r+3B+1)=3r(l−1)(l−5)/2.

Les quotients sont entiers car l est impair. Le checker vérifie ces
identités et toutes les marges symboliquement en j. L'exemple j=0 donne
(l,r,A,B,s)=(11,12,2,9,+1), Q=112. Si l était pair dans ce même
paramétrage, la première congruence serait impossible par parité ;
la restriction impaire est réelle.

## Limites

Ces familles réfutent une exclusion des profils114+/115+ par CP et marges
seules, même avec quatorze masses positives. Elles ne fournissent aucun
potentiel exposant et ne satisfont pas par construction les cinq équations
stationnaires. Elles ne contredisent donc aucune exclusion énergétique.
H0∪H1, la borne de degré et les autres supports restent hors de ce sous-lot.
