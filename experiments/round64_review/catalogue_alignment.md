# Inventaire SC51 après PC62/PC63 : alignement et obligations restantes

Statut : analyse structurelle exacte ; aucune couverture générale des optima
par H0/H1 établie. Le catalogue est une sur-couverture de supports doux dans
une branche conditionnelle, pas une liste de profils CP réalisables.

## 1. Périmètre et convention

Conserver IG/CP/PB : un encodeur/transducteur pour toutes les préparations et
politiques adaptatives, action avant observation, label accessible initialement,
m états persistants, horloge externe et aucune graine persistante extérieure
gratuite. Fixer m,T=3,r et une classe CP avant la limite q→∞. Aucun noyau
optimal à q fini ni changement de mémoire n'est déduit ici.

La branche considérée est A2/S1, huit populations positives, tétraèdre dur
1000, exactement une paire dure utilisable, et

    A=(0,x,y,y+z), S=(0,u,0,w), x>max(z,u)>0, w>0.
    a=z/x, b=u/x, t=w/x, 0<a,b<1.
    H0 : y=0 ; H1 : Y=y−x+z+u−w=0.

Le complément formel de toutes les marques envoie y sur −Y et Y sur −y ;
il échange H0/H1 et le tétraèdre1000/1110. Il ne garantit pas la réalisation
CP du profil complémentaire dans une classe q donnée. L'échange des types,
utilisé par FD pour choisir la couche dure, doit également transporter les
équations : on ne remplace pas silencieusement les noms A/S.

SP51 distingue quatre paires dures (εh,Lh), de quadrique
y/x=εh+Lh t−ab. Avec des masses nulles admises, les supports de lignes sont :

| Paire | Autre cellule(n,L), t<1 | Autre cellule(n,L), t>1 | Alignement possible |
|---|---|---|---|
|(0,0)|01|01|aucun : y/x<0 et Y/x<0|
|(1,1)|20|20|aucun : y/x>0 et Y/x>0|
|(1,0)|11|01|H1 seulement, t=a+b−ab<1|
|(0,1)|10|20|H0 seulement, t=ab<1|

Les paires (1,0)/(0,1) à t=1 forcent une seconde paire dure utilisable par
SP51 ; TP50 exclut ce cas énergétique. Le cas w=0 est exclu dans cette
branche par ST. Les contextes d'ordres faibles de SC51 ne vérifient pas toutes
ces compatibilités : un même numéro peut conserver un contexte irréalisable.

## 2. Taille, circuits et portée de la suppression pure cube

Le contrôle autonome inventory.py reconstruit les7800 instances de phases,
les222 supports, leurs rangs et les équations de compatibilité de marges.
Les numéros ci-dessous sont les source_index gelés de SC51.

| Famille douce | Colonnes | Rang | Dimension du noyau | Nombre | Équations si les colonnes du circuit sont tendues |
|---|---:|---:|---:|---:|---|
|Indépendante|5|5|0|55|aucune ; une compatibilité affine de marges|
|Indépendante|6|6|0|103|aucune|
|Mixte : une fibre et une paire|7|6|1|42|y+εz+Lu=Jx+Kw|
|Pure ligne : deux paires|7|6|1|9|u=z|
|Pur cube : deux fibres|7|6|1|6|w=x|
|Double liaison : une fibre et deux paires|8|6|2|7|u=z et y+z=Jx+Kw|

Les deux paires douces sont12/L0 et01/L1. Les fibres cubes doubles sont
(J,K)=(1,0),(0,1). La restriction d'un circuit mixte est la forme linéaire
(-J,1,ε,L,−K) sur(x,y,z,u,w).

Les six étiquettes pures cube se répartissent en130/131 exclus par
SP51/TP50 et les quatre cartes78,79,218,219 exclues par PC62/PC63. Après
cette suppression conditionnelle restent216 étiquettes, dont58 ont un noyau
non trivial. Ce nombre ne compte ni des profils CP ni des faces physiques.

Une colonne de masse nulle peut rester tendue. Les preuves PC62/PC63 admettent
ces frontières tant que w=x et la quadrique dure sont encore imposés. Si une
colonne est retirée et cesse aussi d'être tendue, le circuit peut disparaître ;
son égalité ne se transmet pas automatiquement au sous-support. On ne peut
donc supprimer tous les sous-supports d'une carte exclue par simple inclusion.

## 3. Les42 liaisons mixtes : seules six sont compatibles avec H0/H1

| Équation du circuit | Numéros | Rapport à H0/H1 sous le hard strict |
|---|---|---|
|y+z+u=w|48,49,188,189|hors des deux plans|
|y+u=w|50,51,76,77,190,191,208,209|hors des deux plans|
|y+z=w|52,53,74,75,192,193,206,207|hors des deux plans|
|y+z+u=x|107,108|H0 possible si x=z+u ; H1 impossible|
|y+u=x|109,110,128,129|hors des deux plans|
|y+z=x|111,112,126,127|hors des deux plans|
|y=0|113|impose H0|
|y=x|144,145,216,217|hors des deux plans|
|y+z+u=x+w|161|impose H1|
|y+u=x+w|162,173|hors des deux plans|
|y+z=x+w|163,172|hors des deux plans|
|y=w|164,165|H1 possible si x=z+u ; H0 impossible|

Justification indépendante de l'énumération : une paire douce et SP51
imposent K=1−Lh. Sous H0, le hard est(0,1), K=0 et l'équation devient
εz+Lu=Jx. Si J=0, la positivité impose ε=L=0 : c'est113. Si J=1,
x>z,u impose ε=L=1 et x=z+u : ce sont107/108. Sous H1, le hard est
(1,0), K=1 et l'équation devient
(1−ε)z+(1−L)u=(1−J)x. Le même raisonnement donne161 ou164/165.
Ainsi36 des42 étiquettes mixtes sont hors H0∪H1 lorsqu'elles sont exposées
sous ces hypothèses. Cela est une obligation d'exclusion énergétique, pas
une preuve qu'elles ne sont pas optimales.

## 4. Les neuf purs ligne et les sept doubles liaisons

Les purs ligne sont54,55,56,57,114,115,166,194,195. Ils imposent seulement
u=z. Les seuls compatibles avec un alignement sont54/55 dans H0 et114/115
dans H1. Pour H0, t=a² et le seuil cube π/(zx)=a ; pour H1,
t=2a−a² et π/(zx)=1+a−a². Les deux choix de triangle donnent les deux
numéros de chaque paire. Les cinq autres étiquettes sont hors des deux plans.

Pour les doubles liaisons, u=z=a x et SP51 donnent :

| Numéros | Paire dure | Fibre(J,K) | t=w/x | y/x | Y/x |
|---|---|---|---|---|---|
|58,59|(0,0)|(0,1)|a(1−a)|−a²|a−1|
|116,117|(0,1)|(1,0)|1−a+a²|1−a|−(1−a)²|
|167|(1,0)|(1,1)|a(1−a)|1−a²|a|
|196,197|(1,0)|(0,1)|1+a−a²|1−a²|a−1|

Les sept sont hors H0∪H1 pour0<a<1. Le fichier double_link_bounds.md
établit indépendamment a≥1/2 pour ces cartes et les neuf purs ligne, exclut
58/59/167 par CO.1–2 pour les deux signes et donne a>8/13 pour196/197.
La stationnarité tangentielle et les marges ferment les autres doubles
liaisons, sauf196−, dans le contrôle64. Le raccord65 ferme séparément ce
dernier cas par une masse dure non négative et une partition entière ; voir
experiments/round65_analytic/. Les sorties64 conservent leur périmètre initial.

## 5. Stratification exhaustive des alignements, sans argument de grille

Sous H0, les seuils cubes sont0,ab,1,1+ab et les seuils lignes0,a,b,a+b.
Pour0<a,b<1,

    0<ab<min(a,b)≤max(a,b)<1,
    max(a,b)<a+b<1+ab.

Seuls les signes de a−b et a+b−1 restent à choisir : neuf strates.
Sous H1, les seuils cubes sont0,t,1,1+t, t=a+b−ab, et les lignes
1−ab,1−ab+a,1−ab+b,1+t. On a

    0<min(t,1−ab)≤max(t,1−ab)<1,
    1<min(1−ab+a,1−ab+b)≤max(1−ab+a,1−ab+b)<1+t.

La comparaison t versus1−ab est celle de a+b versus1, et la comparaison
des deux seuils intermédiaires est celle de a versus b : neuf strates aussi.
Chaque strate est non vide ; les témoins rationnels du vérificateur servent
seulement à encoder cet ordre analytiquement déterminé. Toutes les phases,
égalités comprises, et les deux triangles sont ensuite reconstruits.

Parmi les58 étiquettes à circuit restantes après purecube63, exactement dix
sont contenues dans un gabarit aligné compatible avec le contexte dur :

    54,55,107,108,113,114,115,161,164,165.

Les48 autres sont hors des deux plans sous les hypothèses indiquées. Pour
les supports sans circuit,30 des55 à cinq colonnes et40 des103 à six
colonnes sont contenus dans un tel gabarit. Les nombres de gabarits exactement
égaux sont28 et36 : la différence rappelle que l'ajout d'une colonne tendue
de masse nulle et l'ajout d'une colonne non tendue sont deux opérations
différentes. Aucune existence de masses, stationnarité ou réalisation CP
n'est inférée de ces inclusions.

## 6. Rapport exact à FD et cible encore ouverte

FD annule les facteurs rationnels des circuits doux sur un sous-espace W.
La seule variation irréductible restante est alors la quadrique dure, de
rang≤4 ; FD en déduit un degré≤6. Avec u=z, son rang est≤3 et le même
argument donne au plus quatre. Ni un rang réduit, ni une énergie rationnelle,
ni le degré≤6 ne force H0 ou H1.

Une cible mathématique concrète est d'exclure énergétiquement toutes les
cartes exposées hors H0∪H1. Les doubles liaisons sont maintenant fermées
par64/65, sous les hypothèses conditionnelles de ces preuves. Le cas196− montre
pourquoi une simple positivité du gradient tangent sur la relaxation des
marges peut échouer ; les conditions de masse de la stationnarité complète
peuvent être indispensables. Après l'exclusion des sept doubles, restent
36 mixtes, cinq purs ligne et des supports sans circuit à analyser. Les
frontières où une paire dure cesse d'être utilisable, et les régimes FD.1
extérieurs à cette branche, demandent leurs propres raccords.

Pour utiliser une équation de circuit, il suffit que toutes ses colonnes
soient tendues pour un même dual optimal. Pour engendrer toutes les variations
de la face par ses circuits, FD utilise un transport relatif intérieur,
positif exactement sur les colonnes utilisables. Une paire est utilisable
si ses deux colonnes peuvent être positives dans la face optimale ; des
transports distincts se moyennent pour obtenir leur positivité simultanée.
Ces quantificateurs ne sont pas remplacés par la positivité d'un seul
transport arbitrairement choisi ni par l'appartenance à un sur-support SC51.
