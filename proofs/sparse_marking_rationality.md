# NX — rationalité canonique à trois tours sous marquage peu dense

Boucle29. Proposition Claude Opus5.5High, réécrite dans la normalisation énergie
et relue par root et Sol6.1Max. Les conditions sont suffisantes, pas nécessaires. Outils
classiques : échange de coordonnées, transport fini, dualité et QP rationnels.
Aucune nouveauté historique ni formalisation compilée revendiquée.

## Contrat et énoncé

Conserver IG/CP/PB : un encodeur et un transducteur communs à toutes préparations
et politiques, action avant observation, m états persistants et horloge externe.
T=3,k=1,0<h=3r−m<m. Poser l=m−r. Si rfH est entier, RP/EP s'applique déjà.
Sinon PB donne deux modes identiques A et un singleton S ; leurs nombres de
hauts marqués jA,jS sont voisins. Avec K=lfL+rfH entier, poser

    alphaA=(K−jA)/l, alphaS=(K−jS)/l,
    rhoA=jA/r, rhoS=jS/r.

Si

    rhoA + alphaS + min(1,2alphaA) ≤ 1,                 (NX.1)
    alphaA + rhoS + min(1,2rhoA) ≤ 1,                  (NX.2)

la valeur globale et un couplage limite optimal sont rationnels.
Le résultat concerne la constante asymptotique, pas les optima à q fini.
Pour la preuve ci-dessous, les quatre catégories existent dans chaque groupe ;
on n'annonce pas ici une extension aux catégories vides.

## 1. Ordre des potentiels et décomposition des couches

Écrire la valeur énergie comme max_h 2delta·h−R(h), où
R(h)=max_B h'L_Bh=T||h||²−Pi(h) et Pi(h)=min_B Σ B_e(c_e·h)².
Échanger deux coordonnées d'un même mode/type laisse R invariant. Si la
coordonnée marquée était plus petite que la non marquée, leur échange
augmenterait strictement le terme linéaire, puisque leurs charges diffèrent
de1. Tout optimum a donc les quatre contrastes marqués moins non marqués
non négatifs. Ce lemme MC vaut à tout horizon et pour tout profil canonique.

Par symétrisation, choisir h invariant dans les catégories et sous échange
des deux modes A. Noter les contrastes bA,aA,bS,aS≥0, bas puis hauts ;
gA=h_A,HU−h_A,LU et gS=h_S,HU−h_S,LU sont libres. Les jauges restent imposées.
L'existence d'un maximum fini vient de l'atteinte duale UD ; elle n'est pas
déduite d'une stricte concavité supposée du maximum de quadratiques.

La couche1 se partage en trois blocs selon l'unique mode haut ; chacun
porte la masse w=(m−h)/3. Après symétrisation, les fractions marquées sont

    haut en S : (phi,phi,rhoS),
    haut en A1 : (rhoA,2alphaA−phi,alphaS),
    haut en A2 : permutation du précédent,

avec max(0,2alphaA−1)≤phi≤min(1,2alphaA). Les fractions hautes et celles du
mode S sont fixées par les marges ; la somme des deux fractions basses d'un
mode A vaut2alphaA, ce qui explique l'unique paramètre libre phi.
La couche2 se décompose de même selon l'unique mode bas, de masse w'=h/3 :

    bas en S : (psi,psi,alphaS),
    bas en A1 : (alphaA,2rhoA−psi,rhoS),
    bas en A2 : permutation du précédent,

avec max(0,2rhoA−1)≤psi≤min(1,2rhoA).

## 2. Coûts factorisés et secteurs linéaires

Dans un bloc de somme de base c et contrastes d_i, le coût normalisé vaut

    c² + Σ_i (2c d_i+d_i²)p_i + 2Σ_(i<j)d_i d_j o_ij,

où p_i sont les fractions marquées et o_ij les chevauchements. Tous les
produits d_i d_j sont non négatifs. NX.1 garantit, pour TOUT phi admissible,
que les trois fractions du bloc haut en A1 ont somme≤1. Une loi rationnelle
sur les configurations sans aucun double marquage réalise ces marges et
annule tous les chevauchements. Cela minimise simultanément leurs coûts.
Même conclusion pour A2 et, par NX.2, pour les blocs bas en A.

Restent les blocs spéciaux haut en S et bas en S. Dans le premier, les
produits de contrastes sont bA²,bA aS,bA aS : tous divisibles par bA.
La somme des termes linéaires en phi de toute la couche1 vaut
4w bA(gS−gA)phi ; les termes bA²phi des trois blocs se compensent.
Les autres termes qui varient avec la loi du bloc spécial sont aussi bA
fois une forme linéaire rationnelle de h. Ainsi la couche1 vaut

    Q1(h) + bA min_v ell_v(h),                         (NX.3)

où Q1 est une quadratique rationnelle et v parcourt les sommets d'un
polytope rationnel fini de lois binaires du bloc spécial, phi inclus.
Comme bA≥0, le minimum est déterminé par des comparaisons linéaires ell_v.
La couche2 donne Q2(h)+aA min_w ell'_w(h), par le même calcul.
Les facteurs w,w' sont rationnels et inclus dans Q et ell.

Les choix de sommets optimaux définissent donc un recouvrement fini du cône
des contrastes par des polyèdres rationnels. À chaque paire de sommets
correspond une loi complète B rationnelle, choisie par la construction
disjointe dans les quatre blocs ordinaires. Sur son polyèdre, Pi(h) est le
coût de cette loi fixe. Le dual est donc une quadratique concave rationnelle.
Les frontières bA=0 ou aA=0 sont incluses, quel que soit le sommet retenu.

## 3. Rationalité de la valeur et du couplage

Prendre un optimum global h* et une cellule fermée du recouvrement qui le
contient. Il maximise la quadratique rationnelle de cette cellule. Sur
l'enveloppe affine de la face minimale contenant h*, le gradient projeté
est nul. Ces conditions forment un système linéaire rationnel. Ses solutions
rationnelles sont denses près de h*, donc l'une reste dans l'intérieur relatif
de cette face. La quadratique y a la même valeur : sa variation est nulle
entre deux solutions stationnaires. Il existe ainsi un potentiel optimal
rationnel h0 et une valeur rationnelle E.

L'atteinte primale et la dualité fournissent un couplage optimal avec
L_B h0=delta. Cette équation et les marges sont un système linéaire rationnel
non négatif, non vide et borné ; il possède un point extrémal rationnel.
Le relèvement uniforme donne un couplage rationnel sur les cellules étiquetées.
La constante IG est un facteur rationnel fois E. Cela prouve l'énoncé NX.

## 4. Un exemple strictement au-delà des critères précédents

m13,T3,r6,q≡26 modulo63 : h5,l7,a202 à q26 ; fH2/9,fL5/21,
rfH4/3 non entier, K3, jA1,jS2. Catégories A(5,2,5,1), S(6,1,4,2),
toutes positives. Les membres gauches de NX.1/NX.2 sont37/42 et20/21.
La classe est donc rationnelle par NX sans relever de fL=fH, rfH entier
ou couches extrêmes. Aucune valeur numérique particulière n'est annoncée.
L'arithmétique est vérifiée séparément dans experiments/round29/verify_nx.py ;
la preuve universelle ne dépend pas de ce seul contrôle.
