# UW55 — Témoins dans un corps commun de degré au plus32

Tour55, base6377a8c. Preuve analytique contre-relue Sol6.1Max ; aucune
formalisation compilée ni priorité historique revendiquée.

## 1. Contrat et énoncé

Conserver IG/CP/PB : UN encodeur et UN transducteur pour TOUTES les
préparations et politiques adaptatives, action avant observation, label
seulement initial, m états persistants, horloge externe et aucune graine
persistante gratuite. Fixer m,T≥2,0<r<m et une classe CP ; q→infini.
L'horizon est arbitraire mais fixé avant cette limite.

**Théorème UW55.** Il existe un corps réel K avec [K:Q]≤32,
un potentiel dual optimal et un couplage limite primal globalement optimal
du profil canonique PB, dont TOUTES les coordonnées appartiennent à K.
Le couplage peut être choisi sur au plus16orbites, avec relèvement uniforme
sur les cellules. La constante IG appartient au même corps.

Le degré est celui du corps JOINT, pas une borne séparée par coordonnée.
Aucune égalité K=Q(E), rationalité des témoins, atteinte de32 ni optimum
à q fini n'est annoncée. D6 impose un degré collectif d'au moins6 pour
son exemple ; AW donne déjà une borne6 dans son régime à trois tours.

## 2. Lemme de spécialisation d'un tuple borné

Reprendre Q54 et son chemin rationnel epsilon, ses minimiseurs uniformément
bornés y_epsilon∈R^k et son nombre de points critiques
N_a=2^a binom(k,a) pour a+1 fonctions actives. Choisir une suite epsilon>0
tendant vers zéro et évitant les exceptions génériques. Par compacité,
extraire UNE sous-suite convergente y_epsilon→y*. Puis extraire de celle-ci
une sous-suite où UN ensemble actif S revient. Poser N=N_(|S|−1).
Le point y* minimise F par la convergence uniforme et celle des valeurs.
Ces choix sont faits une fois pour toutes, AVANT ce qui suit.

Pour chaque vecteur c∈Q^k FIXÉ, la multiplication par c·Y dans l'algèbre
critique finie réduite de S sur Q(epsilon) a un polynôme caractéristique
unitaire de degré N. Il annule c·y_epsilon sur la sous-suite hors d'un
ensemble FINI de paramètres, par les mêmes identités spécialisées que Q54.
Les exceptions peuvent dépendre de c : retirer finitement de termes ne
change ni y* ni l'ensemble actif S choisi.

Éliminer les dénominateurs de cet annihilateur puis la plus grande puissance
d'epsilon commune à tous ses coefficients. On obtient A_c(epsilon,Z)
avec A_c(0,Z) non nul et deg_Z A_c≤N. La convergence donne
A_c(0,c·y*)=0. Par conséquent

    POUR TOUT c∈Q^k, deg_Q(c·y*)≤N.                   (UW55.1)

Il n'est pas nécessaire de trouver une sous-suite qui évite simultanément
les exceptions de tous les c ; l'assertion se prouve séparément pour
chaque c sur la MÊME limite. Aucun choix diagonal infini n'est utilisé.

Prendre d'abord les vecteurs coordonnés : chaque y*_i est algébrique,
donc K0=Q(y*_1,...,y*_k) est une extension finie de Q. En caractéristique
zéro elle est séparable ; le théorème de l'élément primitif permet un
vecteur c∈Q^k tel que K0=Q(c·y*). Choisir CE c après avoir fixé K0,
puis appliquer UW55.1. Il vient

    [K0:Q]≤N≤max_(0≤a≤k) 2^a binom(k,a).              (UW55.2)

Pour expliciter la forme linéaire primitive, les plongements distincts
sigma,tau de K0 diffèrent sur au moins un y*_i. Les c satisfaisant
Σ c_i[sigma(y*_i)−tau(y*_i)]=0 sont un sous-espace propre de Q^k.
Une union finie de tels sous-espaces ne couvre pas Q^k. Un c extérieur
sépare tous les plongements ; son élément possède [K0:Q] conjugués
et engendre donc K0. Cette justification ne multiplie pas les degrés
individuels des coordonnées.

**Lemme JT55.** Tout maximum coercif fini de polynômes rationnels de degré
au plus2 sur R^k possède un minimiseur dont le corps joint a degré au plus
max_a 2^a binom(k,a). Sa valeur est dans ce même corps, puisqu'elle égale
l'un des polynômes évalué au minimiseur. Pour k=0, K0=Q.

Les minimiseurs ne sont pas tous annoncés algébriques. Le raisonnement
est existentiel ; il ne produit pas un moteur de calcul d'élément primitif.

## 3. Retour au potentiel IG sans extension de corps

DG54 réduit l'énergie E à E=1/rho, où rho>0 est le minimum d'un maximum
coercif de quadratiques rationnelles sur R^k, k≤4. JT55 fournit un
minimiseur z* dans un corps réel K0 de degré≤32. La paramétrisation de
l'hyperplan b·y=1 est affine rationnelle, donc y*∈K0^d. La valeur
rho=max_i f_i(z*) appartient à K0 : elle est égale à une des valeurs
polynomiales dans ce corps. Le potentiel h=P y*/rho est donc dans K0,
et il est dual optimal par DG54. E et le coefficient IG sont aussi dans K0.

Si b=0 ou d=0, DG54 donne E=0 ; h=0 convient. Le point-selle et la
positivité de l'énergie imposent delta=0 ; on choisit un sommet rationnel
du polytope de marges. Pour le cas exceptionnel T=2,r=l=m/2, IG§1 donne k=1,h_arith=0,
a(q)=mq et d*_L=d*_H=q. Donc fL=fH=0 et delta canonique est nul.
Le couplage de poids2/m sur chaque cellule LH ou HL, nul ailleurs, a
marges1 et est rationnel ; il forme une seule orbite après moyennage.
Dans les cas nuls non exceptionnels, les seules marges donnent un sommet
sur au plus12orbites, par CS. Ainsi K0=Q suffit dans tous les cas nuls.

## 4. Un sommet de polytope n'exige pas un corps réel clos

Soit K⊂R un corps et P={z≥0:Az=b} un polytope non vide borné avec
coefficients A,b dans K. Choisir un sommet réel z*. Les colonnes A_i
d'indice i dans son support I sont linéairement indépendantes : sinon
un petit déplacement de chaque signe dans leur noyau conserverait la
positivité des coordonnées strictement positives et contredirait l'extrémalité.
Un sous-système carré inversible détermine donc z*_I par opérations dans K,
et les autres coordonnées sont nulles. Ainsi z*∈K^m.

La nonnégativité est celle du sommet réel déjà choisi ; elle n'exige ni
racines nouvelles ni changement de plongement de K dans R. Cette preuve
est une application d'algèbre linéaire, pas un théorème de clôture réelle.

## 5. Couplage optimal dans K0 et support au plus16

Fixer le potentiel h∈K0 trouvé plus haut, et le profil canonique PB.
Par CS il existe un couplage primal optimal invariant B0' sur un ensemble
I d'au plus16orbites. Ce couplage est stationnaire pour le potentiel h
choisi, même si CS l'avait construit à partir d'un autre potentiel :
TOUT primal optimal et TOUT dual optimal forment un point-selle. En effet,
pour f(B,h)=2delta·h−hᵀL_Bh, la valeur duale impose f(B,h)≥E pour chaque
B, et la valeur primale de B0' impose f(B0',h)≤sup_p f(B0',p)=E.
Donc égalité et stationnarité, sans hypothèse d'unicité ou de connexité.

Restreindre les masses beta aux orbites de I et imposer les marges et
l'équation CS.5 :

    beta≥0, A_j beta_j=b_j,
    PᵀL_B h=Pᵀdelta.

Ce polytope est non vide (B0' en est un point), borné par les masses de
couche, et défini sur K0, car h∈K0 et toutes les données de marge sont
rationnelles. Son sommet appartient à K0 par la section4. Les composantes
hors W sont satisfaites automatiquement par symétrie, jauges et direction
propre commune, comme dans CS. Le couplage obtenu est donc optimal,
avec au plus|I|≤16orbites, et appartient au même corps K0.

Il n'est pas nécessaire d'adjoindre les multiplicateurs de transport ayant
servi à prouver la sparsification CS : le support I est un ensemble FINI
d'indices, et aucune valeur de ces multiplicateurs n'entre dans ce système.
Le relèvement uniforme divise chaque masse par une taille entière d'orbite ;
il conserve le corps. Cela prouve UW55 sous le contrat indiqué.

## 6. Polytope de tous les couplages optimaux du profil canonique

Fixer le profil canonique delta et le potentiel h∈K0 précédent. Revenir
au polytope de couplages ÉTIQUETÉS Pcal, sans imposer leur invariance.
Le potentiel invariant h est dual optimal aussi sur ce polytope : moyenner
un couplage conserve la valeur de hᵀL_Bh. Le même argument de point-selle
montre exactement

    Popt={B∈Pcal : L_B h=delta}.                      (UW55.3)

La nécessité est la stationnarité pour toute paire d'optima. Pour la
suffisance, si L_Bh=delta, le maximum de 2delta·p−pᵀL_Bp vaut delta·h=E
par positivité semi-définie, même si L_B est singulier ; B est donc optimal.

Popt est ainsi un polytope non vide compact défini sur K0. Tous ses sommets
ont leurs coordonnées dans K0 par la section4. Les combinaisons convexes
rationnelles de ses sommets sont denses dans Popt et restent dans K0.
La même assertion vaut sur toute face obtenue en imposant des cellules
nulles. Pour approcher un point de support EXACT J, travailler dans la
face B_e=0 hors J et suffisamment près du point pour conserver positives
ses finitement nombreuses coordonnées de J. On obtient donc des couplages
optimaux dans K0, de même support, arbitrairement proches.

Ce corollaire porte sur TOUS les couplages optimaux du PROFIL CANONIQUE
FIXÉ, y compris non invariants. Il ne prétend pas qu'une union sur tous
les autres profils CP soit un seul polytope ou possède le même corps.
Les points intérieurs peuvent avoir des coordonnées transcendantes ;
l'appartenance à K0 est affirmée pour les sommets et un sous-ensemble dense.

## 7. Portée et dépendances

JT55 renforce Q54 à un corps joint de minimiseurs ; UW55 combine ensuite
ce lemme à DG54 et CS. La borne32 s'applique à l'existence d'un témoin ;
elle ne borne pas le degré de tous les optima. Une face optimale peut
contenir des points de degrés supérieurs ou des coordonnées transcendantes.
Seize orbites ne signifie ni seize cellules ni seize états persistants.
La représentation exacte et son calcul effectif restent distincts.

Outils classiques : comptage critique de Nie–Ranestad déjà audité au54,
Cayley–Hamilton, élément primitif en caractéristique zéro et sommets de
polytopes. Aucune valuation ni série de Puiseux n'est nécessaire. L'audit
primaire et la nouveauté spécifique sont consignés séparément.
