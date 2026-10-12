# SG78 — connexion sur les frontières de populations

Preuve analytique par root, contrelecture analytique et contrôle indépendant
favorables. Les contrôles exacts ci-joints sont distincts de cette preuve.
L'énoncé ne ferme aucun support par sa seule positivité et ne modifie aucune
borne de degré globale. Pas de formalisation compilée ni priorité nouvelle.

## Contrat

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
accessible seulement initialement, m états persistants, horloge extérieure,
aucune graine persistante gratuite. Fixer m,T,r et la classe CP avant la limite.
Il s'agit des transports limites, pas de noyaux optimaux à q fini.

Dans la branche canonique T=3,k=1,A2/S1, prendre l,r>0 entiers,
a,b entiers, s∈{−1,+1}, c=2l−r>0 et h=2r−l>0. Les huit populations

    nA=(l−a,a,r−b,b),
    nS=(l−a+s,a−s,r−b−s,b+s)

sont désormais NON NÉGATIVES. Dans chaque couche séparément, les marges
par mode et catégorie sont n_type u_type,j, avec

    uL,1=2c/(3l), uH,1=c/(3r),
    uL,2=h/(3l),  uH,2=2h/(3r).

Le transport est non négatif et invariant sous l'échange des deux A.
Une catégorie de population nulle est supprimée avant de définir le graphe,
le produit scalaire, l'opérateur pondéré ou le sous-espace physique.
Un triple de masse positive ne rencontre aucune catégorie supprimée, puisque
sa marge est nulle. Chaque catégorie conservée a une marge strictement
positive dans les DEUX couches.

## Connexion uniforme

Supposer au moins une population nulle. Pour une composante K du graphe
des catégories présentes, noter AL,AH,SL,SH ses sommes de populations dans
les quatre blocs. Les incidences A sont agrégées avec leur facteur deux.
Chaque triple de K a deux A et un S. Les bilans des deux couches donnent

    uL,j(AL−SL)+uH,j(AH−SH)=0, j=1,2.

Le déterminant vaut ch/(3lr)>0. Donc AL=SL et AH=SH. Une composante
non vide reçoit une masse σ1>0 en couche1, et chaque triple de cette couche
contient un haut et deux bas. Ainsi

    σ1=c AH/r, 2σ1=2c AL/l,
    AL/l=AH/r=SL/l=SH/r>0.

Chaque composante rencontre donc les quatre blocs. Chaque bloc contient au
plus deux catégories présentes et totalise l ou r>0. Un bloc dont une
catégorie est absente contient exactement UN sommet présent. Deux composantes
ne peuvent toutes deux le rencontrer. Le graphe est connecté.

La preuve vaut pour toutes les masses admissibles, nulles ou non, et n'utilise
aucune congruence CP, stationnarité, exposition ou optimalité. Il ne s'agit
pas d'une recherche de profils. Si les huit populations sont positives,
SG77 donne la connexion sous la condition CP nécessaire ; combiner les
deux énoncés couvre donc toute la branche canonique CP non négative avec
c,h>0. Les cas c=0,h=0,s=0 ou non invariant restent hors de cette extension.

## Énergie et dimension physique

Soit N le nombre de catégories présentes. N≥4, et N≤7 sur la frontière.
L'énergie brute est la somme positive

    Qβ(h)=Σ_(j,e) βj,e Σ_(i<k dans e)(h_i−h_k)².

Sur R^N, son noyau est exactement la constante globale, par connexion.
Le produit scalaire W=diag(2nA,nS) restreint aux sommets présents est
strictement positif. Poser ξ=−r en bas et l en haut. Le sous-espace H est
défini par les deux centrages par mode et l'orthogonalité W à ξ.
Les deux constantes modales et ξ sont W-orthogonales ; leurs normes au carré
valent 2(l+r),l+r,3lr(l+r)>0. Les trois contraintes ont donc rang trois,
et H a dimension N−3. La constante globale non nulle ne satisfait pas les
deux centrages. L'énergie restreinte à H est définie positive.

Il n'est PAS affirmé qu'une matrice5 soit définie positive avec des catégories
absentes. Une représentation par cinq contrastes redondants peut perdre son
injectivité. Choisir une base rationnelle de H par élimination des trois
contraintes donne le système physique correct de dimension N−3.

## Stationnarité complète

Sur les seuls sommets présents, L=W^−1Qβ est W-auto-adjoint. Les identités
des marges, déjà dérivées sans division par les populations dans SG77, donnent

    L1=0,
    Lγ=3γ, γ=1 sur A, −2 sur S,
    Lξ=λξ, λ=2(l+r)²/(3lr)>0.

Les trois directions engendrent H perpendiculaire ; H est préservé par L.
Prendre f=(3a−s)/(3l),g=(3b+s)/(3r) et δ=(−f,1−f,−g,1−g)
sur chaque mode, puis supprimer les catégories absentes. Les identités de
populations donnent ΣnAδ=ΣnSδ=0 et 2ΣnA,Hδ+ΣnS,Hδ=0. Ainsi δ∈H.
Pour une base rationnelle B de H et h=Bv,

    B'QβB v=B'Wδ  équivaut à  Qβh=Wδ.

En effet, Lh−δ∈H, et la première équation le rend orthogonal à H.
La matrice B'QβB est définie positive. Il existe donc un unique potentiel
physique stationnaire pour tout transport admissible du contrat frontière.
Sa rationalité n'est conclue QUE si le transport est lui-même rationnel.
Cette preuve de régularité ne prouve pas la rationalité d'un optimum,
la réalisation d'une carte, ni l'exposition d'un support.

## Contrôles et limites

Le contrôleur classe les80motifs de présence avec au moins une catégorie
absente et au moins une catégorie dans chacun des quatre blocs. Les1840
coupures non orientées ont toutes un côté qui manque un bloc : aucune ne
peut décrire deux composantes satisfaisant les bilans. Cette classification
finie est indépendante de l'infinité des populations et transports.
Des exemples rationnels vérifient les marges, le noyau, les trois identités
propres, la dimension N−3 et la stationnarité complète ; ils n'étendent pas
la portée universelle par une grille. Les contre-exemples SG77 hors contrat
et le théorème historique RC32 restent conservés.
