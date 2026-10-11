# Circuits mixtes72 : deux angles indépendants

Statut : dérivation analytique et vérification exacte, contre-revues favorables,
GEL scientifique72. Aucun théorème de couverture H0∪H1 ne découle de cet inventaire.

## Contrat et élimination sans branche singulière

Conserver IG/CP/PB : encodeur et transducteur communs à toutes les préparations
et politiques adaptatives, action avant observation, label initial seul,
m états persistants, horloge externe, aucune graine persistante extérieure
gratuite. Fixer m,T=3,r et une classe CP avant la limite. Les couplages limites
ne sont pas des noyaux optimaux à taille finie.

Supposer huit populations positives, c=2l−r>0, h=2r−l>0, groupe A de deux
modes et singleton S, hard1000 strict, exactement une paire dure utilisable.
Les sept cellules d'une carte mixte SC51 sont tendues pour le même dual.
Écrire

    A=(0,X,y,y+z), S=(0,u,0,w), X>max(z,u)>0, w>0,
    a=z/X, b=u/X, t=w/X, 0<a,b<1.

La fibre douce(J,K), sa paire(ε,L), et la quadrique dure donnent

    y/X+εa+Lb=J+Kt,     y/X=eh+lh*t−ab.

Si K=lh, alors −ab+εa+Lb=J−eh serait entier ; cette expression est dans
(−1,0) pour(ε,L)=(0,0), et dans(0,1) dans les trois autres cas. Donc
K=1−lh, même lorsque certaines masses douces sont nulles. Ainsi

    (2lh−1)t=J−eh+ab−εa−Lb,
    t=(2lh−1)(J−eh+ab−εa−Lb).

Le seul inverse est ±1. Aucune matrice énergétique ni pente variable n'est
inversée ; a et b ne sont pas identifiés.

SC51 conserve80 contextes bruts après le filtre de seconde paire dure,
avec le signe de a−b. Ils donnent48 contextes après normalisation des ordres
t pour eh=lh. La formule élimine10 contextes bruts, soit6 normalisés :
113,161,162,163,172,173 avec t>1. Restent70 bruts,42 normalisés et84 signés.
Ce sont des contextes de support, pas des profils CP ni des optima.

## Domaines d'exposition exacts

Poser δ=J+Kt. Une cellule cube(I,J′,K′) tendue impose δ≤J′+K′t pour I=0,
et δ≥J′+K′t pour I=1. Une cellule ligne(n,L′) impose

    y/X+(n−1)a+L′b ≤ δ          si n≥1,
    δ ≤ y/X+n a+L′b            si n≤1.

Ces inégalités sont faibles : une masse nulle ou une cellule additionnelle
tendue n'est pas supprimée. La colonne de l'autre ligne suffit à déterminer
l'ordre angulaire indiqué ci-dessous ; les autres inégalités en découlent.
« Libre » signifie aucun ordre supplémentaire entre a,b, toujours dans(0,1)².

|Cartes|Paire dure|t|Ordre angulaire|
|---|---|---|---|
|48,49|00|a+b−ab|libre|
|50,51|00|b(1−a)|a≤b|
|52,53|00|a(1−b)|a≤b|
|74,75|00|a(1−b)|b≤a|
|76,77|00|b(1−a)|b≤a|
|107,108|01|(1−a)(1−b)|libre|
|109,110|01|1−b(1−a)|a≤b|
|111,112|01|1−a(1−b)|a≤b|
|113|01|ab|libre|
|126,127|01|1−a(1−b)|b≤a|
|128,129|01|1−b(1−a)|b≤a|
|144,145|01|1+ab|libre|
|161|10|a+b−ab|libre|
|162|10|b(1−a)|a≤b|
|163|10|a(1−b)|a≤b|
|164,165|10|1−ab|libre|
|172|10|a(1−b)|b≤a|
|173|10|b(1−a)|b≤a|
|188,189|10|1+a+b−ab|libre|
|190,191|10|1+b(1−a)|a≤b|
|192,193|10|1+a(1−b)|a≤b|
|206,207|10|1+a(1−b)|b≤a|
|208,209|10|1+b(1−a)|b≤a|
|216,217|11|ab|libre|

Chaque formule est strictement dans(0,1), sauf les formules
explicitement de la forme1+… qui sont dans(1,2). Donc t=1 ne revient pas
par une frontière a=b du domaine ouvert.

## Ce que vérifie le programme

model.py lit SC51 et l'inventaire64 comme données, identifie la fibre et la
paire, puis reconstruit les cellules et les huit catégories. check.py prouve
les signes par coefficients Bernstein rationnels et inverse la conversion
vers les coefficients de puissance. Pour a≤b, la substitution a=uv,b=v
couvre le triangle fermé ; pour b≤a, a=u,b=uv. Aucun signe universel n'est
inféré d'une grille.

L'exposition ainsi vérifiée est celle du coût de transport à potentiel fixé.
Elle ne vérifie ni la réalisation CP des populations ni la stationnarité
énergétique. Les six cartes compatibles avec un alignement dans64 ne sont
pas assimilées à des optima.
