# RC37 — construction et localisation des optima rare/rare

Statut : corollaires analytiques du certificat universel RF, relus
indépendamment au tour37 (experiments/round37_feasibility/rc37_review.md). Ce texte ne change aucun quantificateur opérationnel. Dans IG/PB,
un encodeur et un transducteur communs servent toutes les préparations et
politiques adaptatives ; l’action précède l’observation, m états persistants,
label initial seulement, horloge externe, aucune graine persistante gratuite.
La construction ci-dessous est un couplage limite IG ; elle n’est pas à elle
seule un noyau à horizon fini. La récupération entière reste celle d’IG/CP.

## 1. Domaine et formule d’énergie

Conserver RP36 : T=3,k=1,c=2l−r>0,h=2r−l>0, s=±1, huit populations
A=(l−a,a,r−b,b), S=(l−a+s,a−s,r−b−s,b+s) strictement positives.
Les paramètres sont entiers, f=(a−s/3)/l, g=(b+s/3)/r,
μ1=2f+g≤1, μ2=f+2g≤1. Pour une classe CP, PB fait de ce profil un
profil globalement optimal parmi tous les profils admissibles.

Avec D,C1,C2 et les contrastes x,z,u,w de RP36, l’énergie globale est

    E* = (3/2)[lf(1−f)²+rg(1−g)²]
         + [s(g−f)C1+3lr(g−f)(1−f−g)C2]/2.                 (RC37.1)

Cette formule est rationnelle. Elle résulte de E*=b4ᵀ(x,z,u,w) et de
la stationnarité complète obtenue ci-dessous. Le coefficient de C1 dans
ce produit est s(g−f)/2 ; celui de C2 est
3lr(g−f)(1−f−g)/2. Aucune minimisation résiduelle ne subsiste dans RC37.1.

## 2. Couplage explicite, y compris le rectangle dégénéré

Définir L1,U1,L2,U2 comme RP36. Soient R−=Ry(U1,L2) et R+=Ry(L1,U2).
RF établit universellement R−≤0≤R+. Si R+>R−, poser

    θ=−R−/(R+−R−),
    τ=(1−θ)U1+θL1, τ′=(1−θ)L2+θU2.                       (RC37.2)

Sinon R+=R−=0 ; choisir θ=0. Les masses écrites dans RP36§4 sont
non négatives, rationnelles, ont toutes les marges requises et Ry=0.
Les quatre autres équations sont celles de la projection M4p4=b4.
La règle fonctionne également sur μ1=1 ou μ2=1, sans inversion d’une
matrice5×5 à une extrémité singulière.

La réalisation en catégories se relève en sommets originaux en distribuant
chaque masse uniformément sur ses produits de catégories, et en partageant
les deux ordres du groupe A lorsqu’ils sont distincts. Les populations sont
entières strictement positives ; les dénominateurs sont donc définis et
les masses restent rationnelles. Les marges de chaque mode et chaque couche
sont conservées. Aucune mémoire supplémentaire n’est introduite par ce calcul
limite ; le passage à des modèles opérationnels utilise IG.

## 3. Potentiel complet et duals de transport

Écrire α=a/l,ρ=b/r,αS=(a−s)/l,ρS=(b+s)/r. Le potentiel à y=0 se rétablit
sans ambiguïté dans la jauge choisie par

    P=lr(−αx+ρz+αS u−ρS w)/(3m),
    A0=−(P+ax)/l, H0=(P−bz)/r,
    S0=(2P−(a−s)u)/l, R0=(−2P−(b+s)w)/r,
    p=(A0,A0+x,H0,H0+z,S0,S0+u,R0,R0+w).

La source de catégorie est δ=(−f,1−f,−g,1−g,−f,1−f,−g,1−g), avec
multiplicités (2(l−a),2a,2(r−b),2b,l−a+s,a−s,r−b−s,b+s).
La stationnarité des cinq coordonnées, les jauges de modes et le vecteur
propre commun éliminé donnent L_Bp=δ sur l’espace opérationnel IG.

Dans la couche1, les bases des sommes non marquées sont identiques pour le
cube et la ligne : B1=A0+H0+S0=2A0+R0. Dans la couche2,
B2=A0+H0+R0=2H0+S0. Pour une catégorie dont le contraste marqué vaut d,
choisir le dual λ=Bj²/3+2Bj d+d² ; prendre d=0 si elle est non marquée.
La somme des trois duals est majorée par le carré de la somme des potentiels.
Le défaut est deux fois la somme des produits des contrastes des paires
marquées. Sur une ligne, les termes répétés sont inclus : n(n−1)x²+2nxw,
ou n(n−1)z²+2nzu dans l’autre couche. Tous sont non négatifs et le défaut
est nul exactement quand la cellule contient au plus une marque, puisque
x,z,u,w≥1/4. Le couplage de RC37.2 réalise donc l’optimum de transport
pour p ; avec L_Bp=δ, il forme un point-selle global. Cela prouve RC37.1.

## 4. Tous les couplages optimaux et rationalité du polytope

Fixer le potentiel rationnel p* construit. Pour n’importe quel couplage B
admissible, la dualité précédente donne

    f(B,p*)=2δ·p*−p*ᵀL_Bp* ≥ E*.

Si B est globalement optimal, sup_p f(B,p)=E*. Les deux inégalités forcent
f(B,p*)=E*, donc tous les défauts de transport sur les cellules de poids
positif sont nuls et L_Bp*=δ. Ainsi TOUS les couplages optimaux sont sans
cooccurrence. Réciproquement, marges, support sans cooccurrence et équation
L_Bp*=δ suffisent à l’optimalité.

L’ensemble optimal complet est donc un polytope rationnel, décrit par ces
contraintes linéaires dans les masses B. Ceci ne signifie pas que tous ses
points sont rationnels : ses sommets le sont et il possède des témoins
rationnels. Après moyennisation des deux modes A, sa description devient
exactement le rectangle [L1,U1]×[L2,U2] intersecté avec la droite Ry=0.
Aucune unicité générale du potentiel ni du couplage n’est revendiquée.

## 5. Régime dense/dense par complément des marques

Si μ1,μ2≥2, compléter les marques dans chaque type et mode :

    (a,b,s,f,g) ↦ (l−a,r−b,−s,1−f,1−g).

Les huit populations restent positives ; les nouvelles moyennes valent
3−μ1 et3−μ2, donc sont≤1. La permutation des catégories transforme la
source en son opposé. La même permutation des masses et l’opposé du
potentiel conservent l’énergie, les marges et le point-selle. Tous les
couplages optimaux ont donc au plus un NON marqué par cellule. Leur
ensemble est un polytope rationnel, et RC37.1 s’applique aux paramètres
complémentés. Aucune extension aux régimes contenant une moyenne centrale
n’est déduite de cet argument.

## 6. Contrôles et limites scientifiques

Le constructeur paramétré build_optimal_witness.py et le checker indépendant
check_optimal_witness.py donnent quatre contrôles : cible m13, contre-exemple
ancien COX, rectangle effondré l5r4, et complément dense. Le contrôle de bord
n’est pas déclaré être une classe CP. Le checker vérifie32 équations Lp=δ,
112 inégalités de transport et52 égalités de support, et rejette14 mutations.
Il ne constitue pas la preuve universelle RF, portée par les identités
polynomiales et le certificat de signe séparé.

Cette fermeture d’un régime entier dépasse la recherche finie précédente,
mais ne résout pas toute rationalité à T3. Les textes proches sont comparés
dans literature/round37.md ; nouveauté spécifique et portée majeure externe
restent non établies. Aucun théorème n’a été compilé dans un assistant de preuve.
