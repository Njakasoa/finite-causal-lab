# Contre-revue des trois séparateurs71

Verdict favorable, analytique et exact, sous le contrat de PL71.
Le dossier ne contient aucune formalisation compilée ni audit nouveau
de priorité historique.

Poser angular=A0+A1t,radial=R0+R1t,Nh=N0+N1t etT=1+a−a². Les
trois identités vérifiées coefficient par coefficient sont

    E=A0R1−A1R0=R1*angular−A1*radial,
    Fexp=A0+A1T=angular+A1(T−t),
    Fθ=A1N0−N1A0=A1Nh−N1*angular.

À stationnarité, E=0. L’exposition faible de114 donne t≤T. La masse
dure θ vérifie Nh=HCθ≥0 avec H,C>0. Ainsi A1>0 implique
Fexp,Fθ≥0. On ne divise par aucune pente ; θ=0 et les matrices
singulières restent admises.

Pour A=1,k2/3, les populations et marges imposent
z≥(3k+1)/8,z<2,q>0,(4k−2z)q≤1 et3zq≤1. Les deux dernières bornes
se croisent en z=8/5 pour k2. Les boîtes exactes sont

| k | z | L(z), avec q=v/L(z) | μ | ν |
|---|---|---|---|---|
|2|[7/8,8/5]|8−2z|10000|1|
|2|[8/5,2]|3z|0|1|
|3|[5/4,2]|12−2z|0|7|

Dans chaque boîte, L>0,v∈[0,1] et a=(1+τ)/2,τ∈[0,1]. Les domaines
fermés sur-couvrent le domaine physique, sans lacune au raccord8/5.
Pour k3, ne garder que12−2z élargit le domaine, ce qui est licite.

Les facteurs q retirés sont4,9,5,9 pour A1,E,Fexp,Fθ ; les puissances
de L ajoutées sont3,5,2,4. Chaque division est monomiale exacte et
chaque facteur strictement positif sur un profil physique. La positivité
de A1_hat implique celle de A1. Les signes E_hat=0,Fexp_hat≥0,Fθ_hat≥0
sont préservés malgré les puissances différentes de chaque source.

Le certificat canonique donne, sur chaque boîte,

    E_hat−μFexp_hat−νFθ_hat>0.

Ses390coefficients ainsi que les390de A1_hat sont tous stricts aux
degrés(12,5,4). Les2340coefficients excluent toute stationnarité
admissible, puisque le membre de gauche devrait être≤0. Deux boîtes
utilisent seulement θ≥0 ; la première utilise aussi l’exposition.

check_signs.py reconstruit les sources depuis les moments indépendants
round68_review, effectue les substitutions par expansion binomiale directe,
convertit puis inverse intégralement les bases Bernstein et compare les
six listes denses et leurs empreintes. Aucune routine de découverte ou LP
n’est importée par ce contrôleur. Trois mutations ciblées sont rejetées.

Les profils CP70 (101,89,1,87,−1) et(395,494,1,491,−1) sont également
rejoués : congruences, périodes, marges intérieures et valeurs Q<0. Le
séparateur spécialisé a cinq coefficients angulaires stricts pour chacun,
ce qui exclut toutes leurs racines dans a∈[1/2,1) sous les conditions
nécessaires. Aucune nouvelle isolation de racines n’est effectuée.

La lecture intégrale des deux preuves racines est favorable : la réduction
entière k≤4A est exacte, les26cellules ferment onze branches distinctes,
et les trois boîtes ferment les deux restantes. Le contrôle des26cellules
appartient au contre-auditeur distinct, pas à check_signs.py.

Avec PL66–PL70, les neuf cartes pures ligne sont exclues seulement lorsque
leurs sept colonnes douces sont toutes tendues pour le même dual. Le
résultat ne s’étend pas par inclusion à un sous-support non exposant.
Il ne démontre pas H0∪H1 pour tous les optima. Les42cartes mixtes et
158cartes sans circuit, ainsi que les autres obligations du contrat,
restent distinctes ; borne32 et degré maximal certifié6 inchangés.
