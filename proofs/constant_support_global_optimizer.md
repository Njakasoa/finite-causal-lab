# CS — un optimum global sur un nombre constant d'orbites

Boucle29, base202e357. Conséquence constructive de PB/UD, dérivée par root ;
comptage, quotient et sparsification contre-vérifiés par Sol6.1Max. Les outils
sont dualité linéaire, solutions basiques et géométrie algébrique réelle connues.
Preuve analytique, pas de formalisation compilée ni de nouveauté établie.

## 1. Contrat et coordonnées

Conserver IG/CP : UN encodeur et transducteur pour toutes préparations et
politiques adaptatives, action avant observation, m états persistants, temps
externe, aucune graine extérieure. m,T,r sont fixés dans la limite q→infini
sur une classe CP. PB choisit son profil canonique global delta, sans changer
ces quantificateurs. Écarter T2,r=m/2, dont le coefficient vaut déjà zéro.

UD partage les modes en g≤2 groupes de tailles t_g>0. Omettre les catégories
vides ; v≤4g désigne leur nombre total. Pour une catégorie i, n_i est sa
population par mode et K_i=t_g n_i sa population totale. Chaque groupe
possède au moins un type bas et un type haut puisque 0<r<m. Il y a
ell≤2 couches de masse positive. Les orbites de la couche j sont les
vecteurs entiers c avec somme par groupe t_g et somme des comptes hauts j.
Toutes les cellules étiquetées d'une orbite ont le même poids après moyennage.

## 2. Une direction propre commune à tous les couplages

Poser z=−r sur les états bas et z=l=m−r sur les hauts, dans tous les modes.
Il appartient à U et la somme de ses coordonnées dans une cellule de couche j
vaut mj−Tr. Pour j=k,k+1 ces sommes valent −h et m−h. Les marges fixées
couche par couche donnent, pour TOUT B∈P,

    L_B z = lambda z,
    lambda = T − h(m−h)/(T r l) > 0.                     (CS.1)

Vérification basse : Σ_j u_L,j(mj−Tr)=(m−h)−m u_L,k,
et m u_L,k−(m−h)=h(m−h)/(Tl). La vérification haute est analogue.
La positivité suit par exemple de h(m−h)≤T r l : la variance du nombre
haut de la loi à deux entiers voisins est au plus celle de la loi binomiale
ayant même moyenne. Donc lambda≥T−1>0.

CP donne delta·z=0. Décomposer un potentiel en sa composante orthogonale
à z et sa composante selon z : le terme linéaire de cette dernière est nul,
son terme quadratique vaut −lambda fois sa norme au carré, indépendamment
de B. Tout potentiel dual optimal peut donc être choisi orthogonal à z.
Les g jauges de modes et cette condition sont rationnelles et indépendantes.
L'espace W des potentiels invariants utiles a dimension

    d = v−g−1 ≤ 5.                                      (CS.2)

Choisir une base rationnelle P de W, et écrire le potentiel comme P x.

## 3. Rang des marges et formulation à17variables

La matrice A_j a les colonnes c de la couche j. Elle possède g−1 relations
indépendantes entre les sommes de groupes normalisées par t_g, et la relation
somme des comptes hauts −(j/T)somme de tous les comptes=0. Cette dernière
est indépendante des premières puisque les deux types existent dans chaque
groupe actif. Ainsi

    rank(A_j) ≤ v−g ≤ 6.                                 (CS.3)

Les mêmes relations sont satisfaites par les marges b_j, puisque la couche
est réalisable. Retenir une base de lignes ne change donc pas son polytope.
Le dual LP réduit a rank(A_j)variables, et le potentiel a d variables.
UD se réécrit avec

    d + Σ_j rank(A_j) ≤ (ell+1)(v−g)−1 ≤17               (CS.4)

variables réelles, des coefficients rationnels et O(T^5)contraintes de degré2.
Le maximum est atteint comme dans UD. L'énumération des orbites et le calcul
des bases sont polynomiaux en T numérique et les bits des autres paramètres.
Pour un seul groupe à quatre catégories, d=2 : on retrouve la dimension EP.

## 4. Préserver un potentiel et réduire le support

Fixer un potentiel dual optimal h=P x*. Un couplage primal optimal existe.
La dualité et l'atteinte fournissent un point-selle ; pour ce couplage,
L_B h=delta. À h fixé, imposer aux masses beta des orbites :

    beta≥0, A_j beta_j=b_j pour chaque couche,
    P' [T diag(K)h − Σ_(j,c) beta_(j,c)c(c·h)]
       = P' diag(K)delta.                               (CS.5)

Ce système est LINÉAIRE en beta, avec au plus Σrank(A_j)+d lignes
indépendantes. Les composantes hors W de l'équation stationnaire sont déjà
satisfaites : jauges U, direction commune z et symétrie du couplage.
Tout beta satisfaisant CS.5 donne donc l'équation complète L_Bh=delta.
Son énergie vaut delta·h, la valeur globale. Aucune inversion non continue
d'un Laplacien singulier n'est utilisée.

Le polytope CS.5 est non vide et compact, puisque les masses des couches
sont fixées. Un point extrémal possède au plus son rang de colonnes positives :
sinon une dépendance linéaire permet une perturbation dans les deux sens
jusqu'à annuler un poids. Itérer cette opération donne constructivement
un optimum sur au plus17orbites. On améliore ce nombre à16 à l’optimum.

Choisir aussi des multiplicateurs duaux optimaux lambda_j. Par complémentarité,
toute orbite positive du couplage optimal vérifie (c·h)²=c·lambda_j. Restreindre
CS.5 à ces orbites de coût réduit nul. Si h=P x* est non nul, combiner les
d lignes de moments avec les coefficients x* donne la ligne (c·h)² ; sur
les colonnes retenues, elle est combinaison des lignes de marges, couche
par couche. La dépendance est non triviale puisque x*≠0. Le rang descend
donc à Σrank(A_j)+d−1≤16. Le système restreint reste non vide et un point
extrémal a au plus16orbites positives. Si h=0, l’équation L_Bh=delta impose
delta=0 ; les seules marges suffisent et donnent au plus12orbites.

Le relèvement uniforme des orbites donne
un couplage sur les états originaux, sans augmentation de leur mémoire.

**Théorème CS.** Tout coefficient global IG admet un couplage limite optimal
qui est mélange d'au plus16lois uniformes d'orbites du profil canonique PB.
Le nombre de cellules ÉTIQUETÉES peut rester énorme ;16 ne borne ni ces
cellules, ni les états persistants, ni la longueur d'un calendrier entier.
Cette conclusion ne classe pas les optima à q fini.

## 5. Corps algébrique et approximation rationnelle sur le même support

UD donne d'abord la valeur E dans un corps Q(E) de degré absolument borné.
Ajouter l'égalité objectif=E aux contraintes de CS.4 définit un ensemble
semi-algébrique non vide sur Q(E), toujours en17variables et de degré2.
L'échantillonnage réel de BPR, algorithme13.2 et théorème13.11 pp513–514,
fournit un point par une représentation univariée de degré borné en dimension
fixée. Après suppression des infinitésimaux, ses coordonnées appartiennent
à un même corps réel de degré borné sur Q(E), donc aussi sur Q. Le nombre
de contraintes n'entre pas dans cette borne de degré. L'algorithme14.9 p556
donne une formulation directe de l'optimisation avec témoin. Aucun de ces
moteurs d'élimination ou d'échantillonnage n'est exécuté dans ce lot.

Choisir ce h algébrique. Une base inversible de CS.5 calcule les poids beta
par opérations dans Q(h) ; le degré du corps n'augmente pas. Les probabilités
par cellule s'obtiennent en divisant ces masses par un nombre entier de
cellules. Elles sont donc algébriques dans le même corps. Cette représentation
comprend16orbites au plus et une quantité constante de nombres algébriques ;
les tailles binaires dépendent bien des paramètres.

Pour tout epsilon>0, on peut en outre choisir un couplage rationnel sur le
MÊME support d'orbites, de mêmes marges, avec énergie à moins de epsilon de
l'optimum. En effet, sur ce support positif, le polytope des seules marges
est rationnel ; ses points rationnels approchent beta en restant positifs.
L_B est somme de matrices PSD fixes pondérées par ces masses : son noyau ne
dépend que du support tant que tous les poids sont positifs. Puisque delta
est dans l'image de l'optimum, l'énergie est continue sur cette face à support
fixé. La conclusion suit. Les approximants ne sont pas déclarés exactement
optimaux ; la rationalité de l'optimum global reste une question distincte.

Les routines classiques fournissent théoriquement aussi un témoin algébrique
et un tel support en temps polynomial en T numérique et les bits des paramètres,
avec exposants absolus possiblement énormes. La recherche linéaire sur CS.5
se fait dans un corps de degré borné. L'énoncé porte sur cette formulation
mathématique, pas sur un logiciel de QE implémenté ou testé.

## 6. Contrôles finis distincts de la preuve

Les quatre certificats reconstruisent370orbites indépendamment. Deux couplages
uniformes passent de28à17 et de60à17orbites en conservant exactement leur
potentiel et leur énergie ; ils ne sont pas déclarés optimaux. Le rang17
est effectivement atteint par leur système complet, ce qui contrôle le
comptage, sans établir que17 serait nécessaire à un optimum global.
Deux couplages globalement optimaux d'égalité scalaire passent de20à8 et
37à3orbites : m8T4r3q9, C225/25088 ; m8T8r3q20, C1/512. Les94transferts
sont vérifiés rationnellement avec marges et équation propre commune.
Treize altérations sont rejetées. Le checker n'importe aucun constructeur.
