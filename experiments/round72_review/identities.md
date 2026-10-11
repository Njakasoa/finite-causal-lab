# Conventions et identités exactes indépendantes72

Les variables sont α=a0/l,ρ=b0/r,p=1/l,q=1/r,a=z/X,b=u/X,
s∈{−1,1},αs=α−sp,ρs=ρ+sq. L'ordre des coordonnées de potentiel est
(1,Y,a,b,t),Y=eh+lh*t−ab. L'ordre des huit catégories est
AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1, de potentiels
(0,1,Y,Y+a,0,b,0,t) en unitésX.

## Cellules et marges

Les colonnes à six coordonnées (masse cube,masse ligne,A-bas-mark,
S-ou-A-bas-mark,ligne-singleton-mark,cube-singleton-mark) sont fixées
explicitement par layer et non réutilisées d'un nouveau modèle72 :

| Couche/cellule | Colonne |
|---|---|
| hard cube(I,J,K) | (1,0,I,J,0,K) |
| hard line(N,L) | (0,1,N,0,L,0) |
| soft cube(I,J,K) | (1,0,J,K,0,I) |
| soft line(N,L) | (0,1,0,0,L,N) |

Le sens des quatre dernières coordonnées est donné par ces formules, sans
identifier les groupes entre couches. Les seconds membres sont
hard=(2,1,4α,2ρ,ρs,2αs) et soft=(2,1,2α,2ρs,αs,4ρ).
Leur rang vaut6. Le circuit doux a coefficients−1,+1 sur les deux cubes
de sa fibre et+1,−1 sur les lignes inférieure/supérieure de sa paire.

Le circuit impose Y+εa+Lb=J+Kt. Si K=lh, il imposerait
εa+Lb−ab=J−eh, entier. Les quatre expressions−ab,b−ab,a−ab,a+b−ab
sont strictement entre entiers consécutifs pour0<a,b<1. Donc K=1−lh et
 t=(2lh−1)(J−eh+ab−εa−Lb).

## Charge et résidu

Poser S=p+q,H=3S(2q−p),Js=3S(2p−q). Les lignes de somme du potentiel
sont hard cube=(I,1,J,K,0), hard line=(N,0,0,0,L),
soft cube=(J,1,I,0,K), soft line=(0,2,N,L,0).
La matrice normalisée Mhat=9pqS M est reconstruite par les moments de
ces lignes, les termes diagonaux de catégories et les deux corrections
de jauge de energy.py. Aucun inverse de M n'est utilisé.

Avec les ancres θ=hardcube011,φ=softline(ε+1,L), écrire r=M0V,
A=V·r,C=3pq*bphysical et B=C·V. La charge est

    C=(6qα(1−α)+2spqα, −2spq,
       6pρ(1−ρ)−2spqρ,
       qαs[3(1−α)+sp], pρs[3(1−ρ)−sq]).

Les normales sont nh=(eh+ab,−1,−b,−a,lh),ns=(−J,1,ε,L,−K).
Le contrôle vérifie V·nh=Va·nh=Vb·nh=0 et de même pour ns,
puis dh=Hnh,ds=−aJsns. Leur mineur y,w vaut K−lh=±1.

Définir Ga=2B_a A−BA_a,Gb=2B_b A−BA_b,Res=AC−Br,d=2lh−1,
Nh=d(Res_w+KRes_y),Ns=−d(Res_w+lhRes_y). Alors

    2(Res−Nh nh+Ns ns)=(−aGa−bGb,0,Ga,Gb,0).

C'est une identité polynomiale, contrôlée sur les96 cas signés, sans
supposer Ga=Gb=0. Au point stationnaire, X=3SB/A,θ=Nh/(HB),
φ=Ns/(aJsB),Ga=Gb=0. Les numérateurs de cellules sont
HB*base+kNh ou aJsB*base+kNs ; les dénominateurs sont positifs
par le contrat et la preuve B>0. Les six marges de chaque couche sont
vérifiées après multiplication par ce dénominateur.

## Covecteurs des trois contrastes

Les covecteurs AH=(0,−ρ,1,0,0),SL=(0,−αs,0,1,0),
SH=(0,ρs,0,0,1) éliminent les corrections de jauge. Leur produit avec
C vaut6pρ(1−ρ),3qαs(1−αs),3pρs(1−ρs), respectivement.
Les marges de chaque catégorie, divisées par la fraction ou son complément,
ont multiplicité(2,4),(2,1),(1,2) dans les couches hard,soft.

Si D_j est somme_marqué*(1−fraction)−somme_non_marqué*fraction,
le produit avec r vaut6S*(covecteur·C)*contraste−H D_h−Js D_s.
La même identité est contrôlée dans les deux directions libres des masses.
Elle retrouve2g=1+Σ pente_j ΔR_j, avec les poids physiques
f_H=(2q−p)/(3p)=c/(3r),1−f_H=2h/(3r),
f_L=2(2q−p)/(3q)=2c/(3l),1−f_L=h/(3l), tous strictement positifs.
La borne CO globaleg≤1/2 est issue de la preuve primaire relue ; les
bornes inférieures des différences de compagnons viennent des cellules.

## Convention des empreintes

Un polynôme à six variables est sérialisé comme liste triée
[[[exposants],"fraction"],...] avec séparateurs JSON(',',':'), puis SHA256.
Les six polynômes A,B,Ga,Gb,Nh,Ns et les14 numérateurs par cas sont comparés
au résultat racine, soit96×20=1 920 empreintes. Pour les coûts réduits,
le hash porte sur la liste dense ordonnée de fractions Bernstein ; les
degrés sont enregistrés séparément et l'inversion complète est vérifiée.
