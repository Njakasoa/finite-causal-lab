# CK51 — circuits et paramètres libres de la couche douce

Base07b583d ; suite locale du tour51. Preuve analytique et vérification
exacte distinctes ; contre-revue root favorable consignée dans
[la revue dédiée](../round51/circuits_root_review.md). Aucune stationnarité
nouvelle, rationalité générale, irrationalité, priorité historique ni
formalisation compilée revendiquée. DépendancesFD,SC51 etSP51.

## Contrat et résultat

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes les
préparations et politiques adaptatives, action avant observation, label
seulement initial, m états persistants, horloge externe, aucune graine
persistante extérieure gratuite. Fixer m,T,r et une classeCP avant la
limite q→∞ ; aucun noyau optimal à q fini n'est construit.

IciT=3,k=1,c=2l−r>0,h=2r−l>0,A2/S1 et huit populations positives.
La couche1 est strictement dure : x>max(z,u),z,u>0,w>0, avec une paire
utilisable(εh,Lh). Le motif1000 vérifiey=εh x+Lh w−zu/x ; son complément
traite1110. On ne suppose pasw=x. Les conclusions de projection ci-dessous
s'appliquent à tout support deSC51 effectivement exposé au potentiel
considéré, avec les marges conservées dans chaque couche.

Le catalogueSC51 contient57sur-supports de7colonnes, tous de rang6,
et7sur-supports de8colonnes, tous de rang6. Les158autres sur-supportsSC51 ont un noyau nul :103à6colonnes/rang6
et55à5colonnes/rang5. Le mot « sur-support » rappelle
que positivité des masses et réalisation de l'ordre faible ne sont pas
acquises. La classification de leurs noyaux affines est exactement :

|Colonnes|Nombre|Configuration cube/lignes|Circuits minimaux|Restrictions rationnelles|
|---|---:|---|---|---|
|7|42|Une fibre complète, une paire|Un mixte|y+εz+Lu=Jx+Kw|
|7|9|Aucune fibre complète, deux paires|Un pur ligne|u=z|
|7|6|Deux fibres complètes, aucune paire|Un pur cube|w=x|
|8|7|Une fibre complète, deux paires|Deux mixtes et un pur ligne|u=z et y+z=Jx+Kw|

Chaque circuit minimal utilise quatre colonnes. Au total,78circuits sont
vérifiés, comptés avec multiplicité des sur-supports :56mixtes,16purs
lignes et6purs cubes. Il existe14formes linéaires distinctes à facteur
rationnel non nul près :12mixtes, u−z et w−x.

## Équations de marges et variations

Dans la couche2, les colonnes et leurs vecteurs de marges sont

    cube(I,J,K) : (1,0,J,K,0,I),
    ligne(n,L)  : (0,1,0,0,L,n).

Le second membre vaut(2,1,2α,2ρS,αS,4ρ). Aux termes de marges près,
les coûts sont

    f(I,J,K)=zx IJ+zw IK+xw JK,
    g(n,L)=z²[n=2]+zy n+zu nL.

Une variation du couplage est un vecteurC dans le noyau de cette matrice
de marges. Sa variation de coûtP_e estΣe CeP_e ; sa variation du carré
des sommes vaut exactement2Σe CeP_e, puisque la partie diagonale a des
marges fixées. Les corrections énergétiques de jauge/type ne dépendent
pas du couplage. L'annulation polynomiale des coûts après restriction
annule donc aussi celle des matrices énergétiques projetées.

Pour une fibre complète(J,K) et une paire(ε,ε+1)/L, prendre la différence
des deux colonnes cube puis l'opposé de la différence des deux colonnes
ligne. Les marges s'annulent et la variation de coût vaut

    z[Jx+Kw−y−εz−Lu].

Commez>0, l'exposition simultanée impose précisément le facteur linéaire.
Pour les deux paires de lignes, la convexité stricte etu>0 ne permettent
que12/L0 et01/L1. Leur différence donne

    z(z−u).

Pour deux fibres complètes distinctes, leurs prix communs donnent
xΔJ+wΔK=0. Puisquex,w>0, les deux fibres sont(0,1) et(1,0), avecw=x.
Leur différence donne

    z(w−x).

Ces facteurs sont imposés par l'exposition du circuit, indépendamment
d'une équation de stationnarité énergétique. Si les colonnes sont
utilisables, ils sont en particulier des circuits de la vraie face.

## Exhaustivité structurelle et deux dimensions

SC51 restreint les projections(J,K) du cube à un triangle de trois sommets.
Sans fibre complète, le cube contient au plus trois colonnes indépendantes.
Une fibre complète ajoute une colonne et la coordonnéeI ; deux fibres
ajoutent un circuit pur cube. Une paire dans une ligne peut se combiner
avec une fibre complète, tandis que deux paires donnent le circuit pur
ligne. Il n'existe pas de tétraèdre mixte doux irréductible puisquez<x.
Les circuits minimaux de tous les sur-supports considérés sont donc ceux
du tableau. Le contrôle énumère aussi TOUS les sous-ensembles jusqu'à7
colonnes et vérifie directement cette exhaustivité, sans importer le
constructeur ni le contrôleurSC51.

Dans les sept cas à8colonnes, les trois circuits sont :

    z[Jx+Kw−y−z],
    z[Jx+Kw−y−u],
    z(z−u).

Le troisième est la différence des deux premiers, à orientation près.
Ils engendrent exactement le noyau de dimension2. Les deux restrictions
indépendantes sontu=z et y+z=Jx+Kw. Aucun troisième paramètre libre n'est
perdu ; aucune égalitéx=u+z n'est imposée par ces circuits.

## Raccord aux paramètres libres et portée exacte

Les implications exigent que TOUTES les colonnes du circuit considéré
soient tendues dans un même dual optimal ; cela vaut en particulier pour
les colonnes utilisables de la vraie face. Les circuits d’un sur-support
arbitraire ne se transfèrent pas à un sous-support si les colonnes retirées
ne sont pas exposées. Il faut alors reclasser les circuits du sous-support ;
une solution de marges seule ne fournit aucune égalité supplémentaire.

SoitW le sous-espace rationnel défini par la ou les restrictions de la
ligne correspondante du tableau. Si le support est effectivement exposé
au potentielp*, alorsp*∈W. Toutes les variations des coûts s'annulent
IDENTIQUEMENT surW. Pour deux couplages de ce même espace affine de
marges, les restrictions àW de leurs matrices énergétiques sont égales.
Ainsi les un ou deux paramètres libres du couplage doux disparaissent du
problème énergétique projeté. On peut employer une solution particulière
rationnelle des marges pour CALCULER cette matrice, même si cette solution
particulière n'est pas positive : son égalité à la projection d'un vrai
couplage admissible doit être justifiée séparément par la faisabilité.
Aucune matrice non positive particulière n'est déclarée couplage physique.

Le vérificateur reconstruit696identités de polarisation nulles après
projection surW. Cela contrôle les formes calculées ; la preuve universelle
repose sur les facteurs précédents. La quadrique dure, elle, subsiste en
général. Pouru=z elle a rang au plus3, donnant la borne conditionnelle de
degré4 deFD/AW ; aucune rationalité ne découle de ce seul raccord.

SP51 impose au plus une fibre complète dès qu'une paire douce existe.
Le catalogue ne contient aucun sur-support avec deux fibres et une paire,
ce qui est vérifié exactement. Les six cas purs cube restent permis par
ce critère puisqu'ils n'ont aucune paire douce. Cependant deux d'entre eux,
ayant lignes douces(n,L)=(1,0),(0,1), n'apparaissent dansSC51 que pour
w=x et une paire dure(εh,Lh)=(1,0) ou(0,1). Le lemme d'insertionSP51
force alors la seconde paire dure utilisable ; ce sont des casTP50 et
ils sont exclus du contrat « exactement une paire dure ». Les quatre
autres cas purs cube proviennent de(εh,Lh)=(0,0) ou(1,1).

Le filtre laisse62sur-supports combinatoires parmi les64étudiés ; il
n'établit ni leur faisabilité ni leur nombre de faces physiques. Les
colonnes forcées nulles réduisent éventuellement le noyau effectivement
utilisable. Les ordres faibles non réalisables restent explicitement une
sur-couverture. Le complément1110 est celui deSP51 ; les équations de
circuits doux elles-mêmes valent pour les deux motifs.
