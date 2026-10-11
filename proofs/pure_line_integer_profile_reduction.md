# PL71 — réduction entière de114− à deux branches de populations

Statut : preuve analytique contre-relue favorablement et certificat
rationnel exact. Avis et contrôles consignés dans reports/round71_review.md.
Aucune formalisation compilée ni priorité historique annoncée.

## Énoncé et contrat

Sous IG/CP/PB,T=3,huit populations entières strictement positives,
c=2l−r>0,h=2r−l>0,hard1000 strict et exactement une paire dure
utilisable, tout point-selle énergétique global d'une carte pure ligne
avec ses sept colonnes douces tendues doit, après PL66–PL70, être114−,
hard10,t>1,l≠r, et avoir

    A=a0=1, k=r−b0∈{2,3}.

Le résultat est une réduction nécessaire, pas une exclusion de ces deux
branches. Il admet les masses nulles et les matrices énergétiques singulières.
La tension des sept colonnes douces concerne un même dual ; retirer une
colonne change le contrat, sans exclusion de sous-support par inclusion.
Les42cartes mixtes,158sans circuit,populations absentes et raccord global
restent distincts. H0∪H1 demeure ouvert ; borne32 et degré maximal certifié6
inchangés. Aucune percée majeure externe n'est établie.

Conserver un encodeur/transducteur commun pour toutes les préparations
et politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T,r et la classe CP avant la limite IG. Les couplages limites ne
sont pas des noyaux optimaux à taille finie. Le symboleq=1/r ci-dessous
est une coordonnée de profil, distincte du paramètre de taille IG.

## Disjonction entière complète

Écrire α=A/l,ρ=B/r,p=1/l,q=1/r,s=−1,k=r−B. Les huit populations
positives imposent A≥1,k≥1 ; les populations douces sont celles de
(α+p,ρ−q). La centralité stricte donne p<2q etq<2p.

Dans la carte114−, la masse de la ligne dure20 et celle du cube dur011
ont pour somme exacte

    U=6α−3+3ρ+2p−q.

La non-négativité des masses implique U≥0, même lorsque l'une des deux
masses est nulle. Sous α=Ap,ρ=1−kq, cela donne

    U=(6A+2)p−(3k+1)q,
    U+(6A+2)(2q−p)=3(4A+1−k)q.             (PL71.1)

À un profil physique, le membre gauche est strictement positif : U≥0,
6A+2>0 et2q−p>0. Puisque q>0, on obtient k<4A+1. L'intégralité de k
impose k≤4A. Il ne s'agit pas d'un balayage borné des tailles l,r.

La disjonction exhaustive est donc

    A≥3 ; ou A=2,k∈{1,…,8} ; ou A=1,k∈{1,…,4}. (PL71.2)

Pour A≥3, on conserve le domaine marginal fermé en ajoutant α≥3p.
Pour chaque branche A fixe,k fixe, ajouter exactement α=Ap,ρ=1−kq.
Pour A=1, les trois marges projetées supplémentaires du jalon70 sont
conservées :8p−(3k+1)q≥0,(2k+1)q−2p≥0,1+2p−4kq≥0.
Elles sont déjà nécessaires, comme le vérifient leurs identités de sommes
de masses. Toutes les inégalités de populations et marges historiques
restent présentes. Les domaines fermés sur-couvrent tous les profils
physiques correspondants ; aucune borne supérieure à l,r n'est imposée.

## Résultant nécessaire et facteur positif

Les compatibilités de stationnarité de PL69 s'écrivent

    angular=A0+A1t=0, radial=R0+R1t=0.

Il en résulte, sans division par une pente,

    E=A0R1−A1R0=0,
    E=36C(p+q)Q114,−,
    C=p(ρ−q)[3(1−ρ)+q].                   (PL71.3)

La reconstruction catégorielle indépendante vérifie cette identité
polynomiale par multiplication retour. Elle reste vraie sur les frontières
C(p+q)=0. Sur un profil physique, p,q>0,ρ≥2q et1−ρ≥q, donc C(p+q)>0.
Ainsi Q114,−>0 contredit la stationnarité, y compris lorsque les pentes
s'annulent. Aucune inversion de matrice énergétique n'intervient.

## Certificat uniforme de onze branches

Le certificat canonique experiments/round71/certificate.json couvre les
onze branches A≥3,A=2,k1..8,A=1,k1/4, par26simplexes de profils.
Le quotient Q114,− a degré profil10 et degré angulaire4. Après

    a=(1+τ)/2, 0≤τ<1,

ses coefficients Bernstein sont tous non négatifs sur les26cellules :
130130positions,67680coefficients strictement positifs.

Sur chaque face physique, un coefficient strictement positif d'indiceτ=0
a son support barycentrique inclus dans cette face. Le facteur(1−τ)^4
reste positif pourτ<1 ; le quotient y est donc strictement positif.
Les126faces sans cet ancrage ont p,q,2p−q ou2q−p identiquement nul ;
elles ne contiennent aucun profil physique. Aucune face n'est retirée
par non-intégralité ou congruence CP. Les autres frontières, notamment
celles des masses nulles, restent admises.

Le contrôleur racine reconstruit chaque domaine, chaque coefficient et
chaque ancrage ; six altérations de l'en-tête sont rejetées. Le contre-check
indépendant doit reconstruire les matrices et le résultant depuis les
catégories, contrôler la couverture géométrique, inverser les bases et
comparer les26empreintes rationnelles. Ces vérifications dépassent
une grille de profils ou d'angles.

Ces onze branches sont donc incompatibles avec(PL71.3). La disjonction
entière complète(PL71.2) ne laisse que A=1,k=2 ou3, ce qui démontre
la réduction annoncée sous le contrat.

## Échecs conservés et obligations restantes

L'élévation de degré10à15 de la cellule0 du domaine plus large A≥2
conserve deux coefficients négatifs. Le pilote et leurs valeurs exactes
sont archivés dans experiments/round71/degree_elevation.json. Ce constat
n'est pas un contre-exemple à Q>0 ; la partition entière plus fine permet
ici de produire le certificat.

En revanche, les deux contre-exemples CP intérieurs de PL70 appartiennent
aux branches A=1,k2/3 et ont réellement Q<0 à a<1. Leur présence interdit
de rechercher une positivité brute uniforme de Q sur ces deux domaines.
La preuve complémentaire pure_line_last_card_obstruction.md exploite
précisément l'exposition et la masse dure pour fermer ces deux branches.
La présente réduction seule ne vaut pas cette exclusion. Une racine de
résultant ne constitue pas un point-selle admissible ni un noyau optimal.

Aucun nouvel audit primaire de priorité n'est effectué ici. Claude
Opus5.5High reste prévu avec timeout3600s ; le prompt68 précis attend
l'autorisation déjà demandée après rejet automatique. Aucun nouvel
appel Claude n'intervient dans cette réduction.
