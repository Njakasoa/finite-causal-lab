# Profils échangeables à deux charges par type : rationalité à tout horizon

Boucle27. Preuve analytique EP dérivée par root, contre-revue Sol6.1Max du
lemme de grille et de la réduction quadratique. Aucune formalisation compilée.
Les outils de symétrie, dualité, triangulations entières et programmation
quadratique sont classiques ; la nouveauté de leur application reste ouverte.

## 1. Hypothèses et portée

Garder le contrat causal IG : encodeur et transducteur communs à toutes
préparations et politiques adaptatives, label initial seulement, action avant
observation, m états persistants, horloge externe et aucune graine extérieure.
Le théorème porte sur l’énergie continue d’un PROFIL FIXÉ. m,T,r sont fixés,
T≥2,0<r<m ; P a les marges séparées des deux couches IG. Supposer B0 positif
sur U, comme dans RT–K ; le cas T2,r=m/2 est exclu et globalement déjà résolu.

Supposer le profil delta rationnel, identique dans tous les modes après
permutations internes, de moyenne nulle dans chacun des deux types, et avec
au plus deux valeurs distinctes dans chaque type. La réalisabilité entière
CP, nécessaire pour interpréter un profil dans IG, n’est pas une prémisse
de l’optimisation continue ici.

**Théorème EP.** L’énergie min_(B∈P) E(B,delta) est rationnelle. Elle admet
un potentiel dual rationnel et un couplage optimal rationnel. Une réduction
exacte à O(T²) programmes quadratiques rationnels de dimension au plus2
permet de la calculer. Énumérer les bases de chaque couche donne un algorithme
théorique en O(T^8) opérations rationnelles, hors coût binaire des opérations.
Un prototype exact à deux contrastes et couches intérieures est implémenté
dans build_exchangeable.py ; les catégories absentes et tous les cas
singuliers généraux ne sont pas présentés comme une interface complète.

En particulier, EP traite tous les profils BR identiques dans tous les modes,
à tout horizon. Il ne démontre pas qu’un tel profil est globalement optimal
sur les profils CP ni qu’il existe dans toutes les classes. Les profils
asymétriques, dont IP irrationnel, sont hors de ces hypothèses.

## 2. Deux potentiels après suppression du contraste de types

Moyenner sur les permutations des modes et sur les permutations des sommets
ayant la même charge dans chaque type préserve delta, P et l’énergie. Le
minimax rationnel et l’atteinte du dual sont justifiés comme dans RT–K par
compacité de P et positivité de B0 sur U.

Dans chaque type, désigner une des deux catégories comme marquée. Poser
theta_H=r1/r et theta_L=l1/l, où r1,l1 sont les tailles marquées. Les types
à une seule catégorie n’ont pas de contraste interne. Poser uH égal à
I_marqué−theta_H sur les hauts et0 sur les bas, répété dans tous les modes ;
uL est défini symétriquement. Alors delta=dH uH+dL uL avec dH,dL rationnels.

L’espace invariant U^G est engendré par uH,uL et le contraste z0 entre hauts
et bas. Ce dernier est un vecteur propre de CHAQUE L_B invariant : sa somme
de cellule est constante dans une couche, donc L_B z0 dépend uniquement des
marges séparées ; ses composantes sont constantes par type et par mode et
leur somme par mode est nulle. Sa valeur propre est strictement positive
puisque B0 est positif et L_B z0=L_B0 z0. Il est orthogonal à delta,uH,uL.
Le maximum dual a donc composante z0 nulle. Écrire son potentiel

    h=x uH+y uL.

Il ne reste que deux variables réelles, ou une si un contraste manque.

## 3. Chaque couche est un problème de moments sur une grille entière

Dans la couche j, une cellule comporte i hauts marqués et v bas marqués.
Lorsque les deux catégories de chaque type sont non vides, tous les couples

    (i,v)∈G_j={0,…,j}×{0,…,T−j}

sont possibles. Les marges individuelles de la couche sont équivalentes à
une loi sur G_j de moyennes

    mu_j=(j theta_H,(T−j)theta_L).

Le relèvement choisit uniformément les modes des quatre catégories puis
les sommets de chaque catégorie. Réciproquement, symétriser tout couplage
admissible donne exactement cette loi. Chaque orbite est déterminée par
(i,v), sans autre contrainte cachée. Les catégories absentes réduisent la
grille à une dimension et sont traitées par la même construction univariée.

La somme du potentiel dans une cellule est

    x(i−mu_H)+y(v−mu_L).

Noter V_j(x,y) le minimum de son carré moyen sur les lois à ces moments.
Avec les masses w_k=m−h_IG,w_(k+1)=h_IG, le dual devient

    Psi(x,y)=2 delta·h−T||h||²+Σ_j w_j V_j(x,y).       (EP.1)

Les deux couches s’optimisent indépendamment. Seules les couches actives
sont conservées. Chaque polytope de moments a des données rationnelles,
trois égalités (masse, deux moyennes) et des sommets portés par au plus
3points affinement indépendants, ou moins aux bords.

## 4. Lemme de grille : unicité hors des collisions de projections

Soit G un rectangle entier complet du plan, une moyenne rationnelle mu
réalisable, et un vecteur c dont les projections c·p sont DISTINCTES pour
tous p∈G. Le programme minimisant E[(c·(p−mu))²] à moyenne mu possède
une unique loi optimale ; elle est rationnelle.

Preuve. Un plan dual affine ell(p)≤(c·(p−mu))² existe et le support de
toute loi optimale est dans l’ensemble A des points d’égalité. Si un point
entier p distinct des sommets appartenait à conv(A), Jensen strict donnerait
(c·(p−mu))²<ell(p), contradiction. La stricte convexité scalaire s’applique
parce que les projections distinctes ne peuvent toutes être égales. Tout
point entier de conv(A) appartient au rectangle G. Donc les actifs sont en
position strictement convexe, sans trois colinéaires, et leur polygone ne
contient aucun autre point entier, sur ses arêtes ou à l’intérieur.

Un triangle entier vide est unimodulaire. Justification élémentaire : si
ses deux vecteurs d’arête engendraient un sous-réseau d’indice>1, leur
parallélogramme fondamental contiendrait un autre point entier w. Soit w,
soit la réflexion u+v−w serait dans le triangle, hors de ses trois sommets.
Cela contredit le vide. Cette propriété est également l’outil classique des
triangulations unimodulaires planes audité dans literature/round27.md.

Si A avait au moins4points, quatre de ses sommets formeraient un quadrilatère
entier vide. Ses deux triangles sont unimodulaires. Après transformation
unimodulaire, trois sommets sont0,(1,0),(0,1), et le quatrième (a,b) a a,b>0
et a+b=2 : il vaut(1,1). Le quadrilatère est donc un parallélogramme.
Pour ses sommets p,p+u,p+v,p+u+v, l’affinité de ell impose

    2(c·u)(c·v)=0,

impossible lorsque les projections des points sont distinctes. Ainsi A a
au plus3points affinement indépendants. Les trois moments déterminent
uniquement les poids, rationnels. Les cas1ou2points se traitent identiquement.

L’unicité implique la stabilité locale de cette loi : parmi les sommets
finis du polytope de moments, tous les concurrents distincts ont un écart
strict au coût optimal. Cela ne requiert pas un plan dual unique.

## 5. Secteurs rationnels et optimum rationnel

Les collisions de projections se trouvent sur les droites

    x di+y dv=0,  (di,dv)∈Z²\{0}, |di|≤j, |dv|≤T−j. (EP.2)

Il y a O(T²) droites distinctes pour les deux couches. Elles découpent le
plan en O(T²) secteurs ouverts connexes. Le lemme montre que, dans chaque
secteur, la loi optimale de chaque couche est localement constante ; elle
est donc constante dans tout le secteur. Psi y est une unique quadratique
rationnelle concave. Par continuité, cette expression reste valable sur
la fermeture du secteur, même si les lois optimales y cessent d’être uniques.

Maximiser cette quadratique sur un cône rationnel de dimension2 donne une
valeur et un maximiseur rationnels : examiner l’intérieur, les deux rayons
et l’origine ; les équations de stationnarité sont linéaires rationnelles.
Si un système est singulier, l’ensemble affine de solutions critiques
s’intersecte avec des inégalités rationnelles ; dès qu’il est non vide,
un point rationnel existe et la valeur critique est constante. L’atteinte
et la borne finie viennent de la coercivité Psi≤2delta·h−h'L_B0 h.
Le maximum sur les fermetures des secteurs couvre le plan entier. On obtient
donc un potentiel optimal rationnel h* et une valeur optimale rationnelle.

Enfin, minimax et atteinte des deux optima donnent un couple selle (B*,h*).
L’identité radiale Psi(t h*)=2t delta·h*−t² max_B h*'L_B h* implique
E*=delta·h* en maximisant en t. La stationnarité du couple selle donne
L_B* h*=delta. À h* fixé, les équations de marges,
L_B h*=delta et les inégalités B≥0 forment un système linéaire rationnel
réalisable ; il possède une solution rationnelle. Pour celle-ci,
E(B,delta)=delta·h*=E*, donc elle est primale optimale.
Une loi optimale du seul secteur voisin ne satisfait pas nécessairement
L_B h*=delta au bord : cette dernière étape peut mélanger des lois liées.
Elle est indispensable pour conclure à un couplage optimal rationnel.

## 6. Algorithme et limites

Dans chaque secteur choisir une direction rationnelle intérieure. Chaque
grille a O(T²)points et O(T^6) bases d’au plus3points, conservées de
façon compacte pour ce compte théorique. Résoudre chaque base
et comparer son coût rationnel suffit à trouver la loi unique ; aucun
contrôle dual sur toute la grille n’est nécessaire pour chaque base.
Construire la quadratique, résoudre les systèmes de dimension≤2 sur le
secteur fermé, puis comparer les valeurs donne O(T^8) opérations rationnelles.
Les coordonnées des grilles et les directions ont une taille polynomiale
en log T ; la taille binaire des coefficients d’entrée est prise en compte
séparément. La reconstruction rationnelle du couplage se fait ensuite par
un système linéaire de faisabilité ; sa complexité n’est pas comprise dans
le seul compte de calcul de la valeur O(T^8).

Cette réduction ne porte pas sur des grilles approchant des noyaux : la
grille est l’ensemble EXACT des comptes d’une cellule symétrisée. Elle ne
s’étend pas aux profils avec plusieurs groupes de modes ni à trois charges
par type. EP ne ferme donc pas la rationalité globale d’IG. Elle précise
une grande classe structurelle où chercher une irrationalité est inutile.

Quatre contrôles du prototype ont un checker autonome par déterminants3×3 :
les deux profils CP m15T3r6q4 et m33T3r12q29 ont respectivement énergies
288/107 et1567500/247501 ; m7T3r3q12 donne90/49 et atteint AC ; le contrôle
continu m20T5r7, deux hauts marqués et cinq bas marqués, donne205/44.
Ce dernier n’est pas annoncé comme profil CP ; il teste un optimum sur
une frontière de secteurs, nécessitant le mélange de deux couplages.
