# Audit root de CU38 — raccord analytique

Les éléments suivants sont relus directement. Ils complètent le contrôle
coefficientiel indépendant et le traitement exhaustif des petites tailles.

1. CH35 impose x=w=X,z=u=λX et0<λ<1. CO donne X≤1/2. ST appliqué au
contraste u donne X[2λ+c(1−λ)/(3l)]≥1/2. Avec X=B/A>0 et A>0, il suit
Q=2DB−A≥0 et D≥1, donc λ≥(l+r)/(4l+r). Il n’est pas permis de remplacer
Q≥0 par cette seule borne sur λ : le diagnostic l=r=1000 le rappelle.

2. En posant d=1−g, les conditions de support nécessaires donnent
f≤2d,d≤2f,2d−f≤1/3,2f−d≤1. Les populations entières positives donnent
f≥K/(3l),d≥K/(3r), avec K=5 pour s+1 et K=4 pour s−1. Pour n=min(l,r)≥15,
les deux bornes f0,d0 sont≤1/9 ; le rapport f0/d0=r/l est dans(1/2,2).
L’intersection est le polygone de sommets successifs
(f0,d0),(2d0,d0),(2/3,1/3),(7/9,5/9),(1/9,2/9),(f0,2f0).
Les quatre triangles issus de son premier sommet le couvrent. Les domaines
fermés de rapport[1,2] dans les deux orientations élargissent c,h>0 et
couvrent notamment l=r. Une éventuelle coïncidence de sommets ne crée pas
un trou dans cette couverture.

3. Avec l=nL,r=nR, H0=18n(1+t), N=9(L+R)L²R², k=H0²/n, le constructeur
utilise aa=NkA et bb=kB. Le numérateur Qscript vaut3LNkQ. Avant la
substitution de λ, son polynôme final vaut donc
3LNk²[λC−2B(1−λ)²Q]. Ce facteur est positif sur le domaine. La substitution
λ=(L+R+3Lv)/(4L+R),0≤v≤1, couvre la borne nécessaire jusqu’à1 ; il faut
traiter la stricte positivité pour v<1, et non inférer celle-ci du seul
fait que tous les coefficients sont non négatifs.

4. Si l’expression entre crochets est strictement positive, C=0 et Q≥0
sont incompatibles car B>0. Cette conclusion exclut uniquement la branche
CH décrite, avec son support doux et ses égalités. Elle n’exclut pas toutes
les faces dures centrales, ni une éventuelle irrationalité globale. Le
complément change aussi le triangle doux ; il ne préserve pas littéralement
les hypothèses de support CH.

5. Lecture du vérificateur indépendant : reconstruction par les quinze
orbites, contrôle symbolique des marges de chaque couche, puis ré-expansion
des trois bases de Bernstein. La tranche de puissance N^0 et indice Z=0
est strictement positive dans chaque carte. La somme des bases ratio et
simplexe vaut1 ; B0,8(Z)=(1−Z)^8>0 pour Z<1. Cela établit la stricte
positivité requise, même pour n=15 et aux bords des triangles.

Le complément entier min(l,r)≤14 implique max(l,r)≤27 :44616 profils
avec populations positives sont énumérés,2983 satisfont les conditions
fermées de support. Leurs quartiques ont tous leurs cinq coefficients
Bernstein strictement positifs. Le filtre est une condition nécessaire
de support ; il ne doit pas être interprété comme une recherche de
classes CP par grille. Les autres profils entiers n’ont pas ce support.

Le checker rejette26 altérations. Root a demandé une assertion explicite
d’annulation des puissances au-delà de quatre dans finite_critical ;
elle est intégrée et sera incluse dans la reproduction finale.
Avis favorable au théorème de branche, sans extension aux autres supports.
