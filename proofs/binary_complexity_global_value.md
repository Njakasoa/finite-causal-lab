# BX — calcul exact de la valeur globale en complexité binaire

Boucle30, base4b17cc4. Déduction root à partir de PB/UD/CS et d'algorithmes
classiques. Preuve contre-relue analytiquement par Sol6.1Max et root. Aucun moteur KP, ellipsoïde,
QE ou reconstruction algébrique n'est implémenté dans les contrôles de ce lot.
Nouveauté historique et portée majeure externe non établies.

## 1. Énoncé et sortie

Conserver le contrat IG/CP : UN encodeur et transducteur communs à toutes
préparations et politiques adaptatives, action avant observation, m états
persistants, horloge externe, aucun label ou aléa persistant extérieur.
La cible est le coefficient asymptotique dans la classe de q, pas l'optimum
spectral à q fini. Les entiers m,T,r,q sont donnés en BINAIRE, avec m,T≥2
et0<r<m. On peut remplacer q par un représentant de sa classe CP.

**Théorème BX.** Il existe un algorithme déterministe qui calcule la valeur
globale E_IG, et donc C_IG=c²E_IG/(2m), en temps polynomial dans la longueur
binaire totale des paramètres. La sortie est un polynôme minimal primitif
sur Z et un intervalle rationnel isolant la racine réelle voulue.

En particulier, la rationalité de CHAQUE instance est décidable dans ce
même temps théorique. Cela ne résout pas l'énoncé universel « toutes les
instances sont rationnelles ». Aucun exposant pratique n'est revendiqué.
La sortie annoncée est la VALEUR ; ni un calendrier entier à q fini ni
la liste explicite de toutes les probabilités par cellule ne sont produits.
Ces listes peuvent avoir une taille exponentielle dans l'entrée binaire.

## 2. Données comprimées et taille de leurs coefficients

PB sélectionne un profil canonique, avec g≤2 groupes de modes et v≤8
catégories actives. Pour chaque catégorie i, K_i=t_g n_i est sa population
totale, delta_i sa charge. Les orbites d'une couche j sont exactement

    C_j={c∈Z_+^v : Σ_(i dans g)c_i=t_g, Σ_(i haut)c_i=j}.

Chaque compte est≤T, donc son encodage est O(log T). Les couches j=k,k+1
de masse positive ont marges b_j,i=K_i u_type,j. Tous les paramètres k,
t_g,n_i,delta_i,u,b se calculent par opérations rationnelles en temps
polynomial dans la taille L de l'entrée. Leur taille binaire est O(L).
Il n'est pas nécessaire d'écrire les O(T^5)orbites.

Soit W l'espace des potentiels invariants, à jauges par groupe nulles et
orthogonal au vecteur propre commun z_type. Une base rationnelle P de W
se calcule par élimination sur au plus8coordonnées. Choisir une base où
les coordonnées libres x sont un sous-ensemble des coordonnées p=Px ;
d=dim W≤5. Les coefficients de P ont une taille binaire O(L).

## 3. Oracle exact du transport, sans énumération des orbites

Pour un potentiel rationnel p, définir

    Pi_j(p)=min{Σ_(c∈C_j) beta_c(c·p)² :
                         Σ beta_c c=b_j, beta≥0}
           =max{b_j·lambda : c·lambda≤(c·p)², c∈C_j}.   (BX.1)

Le primal est non vide et compact, donc le dual a une valeur finie atteinte.
Son nombre de variables est≤8, même si sa liste de contraintes est grande.
À lambda rationnel donné, la séparation exacte consiste à minimiser

    q_(p,lambda)(c)=(c·p)²−c·lambda sur C_j.             (BX.2)

C'est une quadratique CONVEXE en c, de Hessienne2pp'. Après élimination
positive des dénominateurs, son degré vaut2 et ses coefficients ont une
taille polynomiale en L et celle de(p,lambda). Les contraintes de C_j sont
linéaires et le domaine est borné. Khachiyan–Porkolab2000, théorème1.2 et
application p209, résout cette optimisation entière en temps polynomial
car le nombre de variables entières est fixé. Si son minimum est négatif,
l'orbite retournée donne une contrainte violée ; sinon lambda est faisable.

Les contraintes du dual BX.1 ont une complexité d'encodage polynomiale en
L et celle de p, indépendamment de leur nombre. C'est donc un polyèdre
bien décrit au sens de GLS. Leur théorème6.4.9 calcule exactement l'optimum
rationnel avec cet oracle de séparation. Les lignes dépendantes et la
linéalité du dual ne constituent pas une hypothèse de dimension pleine.
Ainsi Pi(p)=Σ_j Pi_j(p) est évaluable EXACTEMENT en temps polynomial.

On peut aussi récupérer un transport optimal rationnel en utilisant les
sorties de l'oracle, par GLS6.5.15. La précision sur les seconds membres
est essentielle : pour chaque c, poser

    lambda_c=2(c·p)p−(c·p)²/T ·1.

Pour toute orbite d, Σd_i=T donne

    (d·p)²−d·lambda_c=(d·p−c·p)²≥0.                    (BX.3)

Chaque contrainte orbitale est donc déjà tendue quelque part ; resserrer
son second membre à son maximum sur le polyèdre ne le change pas. Les
multiplicateurs obtenus sont bien des beta satisfaisant les marges et le
coût originaux. Un optimum basique a au plus Σrank(A_j)≤12orbites.
Cette récupération n'est pas nécessaire au seul oracle de valeur ci-dessus.

## 4. Approximation binaire de la valeur par optimisation convexe

Sur W, le dual énergétique est

    F(p)=2ΣK_i delta_i p_i−TΣK_i p_i²+Pi(p),
    E_IG=max_(p∈W) F(p).                                (BX.4)

Il est concave : F(p)=2delta·p−max_B p'L_Bp et chaque L_B est PSD.
L'oracle de §3 donne une valeur rationnelle exacte à tout p rationnel.
Si un transport minimisant Pi est récupéré, il donne aussi le supergradient

    2P'[diag(K)delta−T diag(K)p+Σ beta_c c(c·p)]          (BX.5)

pour la fonction x↦F(Px). C'est le gradient d'une quadratique concave qui
majore F partout et lui est égale au point demandé.

Traiter N0=0 directement. Pour T=2, le nombre d'orbites est une constante ;
UD/QE calcule la valeur en temps polynomial dans les autres bits. Supposer
T≥3. UR donne L_B0≥(T−2)I sur U. Comme F(0)=0 et ||delta||²=N0≤mT/4,

    F(p)≤2sqrt(N0)||p||−(T−2)||p||².

Tout optimum peut donc être pris avec ||p||≤2sqrt(N0)/(T−2). Les coordonnées
libres x sont des coordonnées de p ; une boîte |x_i|≤R, R=4mT, contient
un optimum avec marge. Ne pas confondre cette coercivité et une stricte
concavité du maximum de formes quadratiques.

Voici des bornes rationnelles explicites suffisantes pour l'oracle convexe.
Prendre A=max(1,|P_ai|), H=8AR. Dans la boîte, |p_i|≤H. Puisque
0≤L_B≤T I, on peut prendre

    M=1+16mT H+8mT²H²,
    L_F=128A mT(1+T H),

comme borne de |F| et constante de Lipschitz euclidienne en x. Toutes ces
bornes ont une taille binaire O(L). Considérer le corps convexe plein

    HYP={(x,s) : |x_i|≤R, −M−1≤s≤F(Px)}.              (BX.6)

Il est contenu dans une boule de rayon R_out=8R+M+2 et contient la boule
centrée en(0,−1/2) de rayon rho=1/[4(1+L_F)]. En effet F(0)=0 et
|F(Px)|≤L_F||x|| près de0 ; rho≤1/4. Ce centre et ces rayons sont rationnels
et de taille polynomiale. Le cas d=0 se résout directement.

La valeur de F donne un oracle d'appartenance exacte à HYP, donc un oracle
d'appartenance faible. GLS4.3.2 puis4.2.5 permettent l'optimisation linéaire
faible sur ce corps CENTRÉ en temps polynomial dans L et log(1/eta).
On peut aussi utiliser BX.5 et GLS4.2.7 pour obtenir une séparation directe.
Les promesses de voisinage/érosion de l'optimisation faible donnent une
approximation numérique garantie : contracter un optimum vers le centre
d'un facteur eta/rho produit un point à distance≥eta du bord, et diminue
sa dernière coordonnée d'au plus2R_out eta/rho. L'écart au corps retourné
par l'oracle ajoute au plus eta. Choisir eta assez petit, par exemple

    eta=min(rho/2, epsilon*rho/[8(R_out+1)]),

donne une approximation de E_IG à erreur au plus epsilon. Le temps est
polynomial en L et log(1/epsilon). Aucun échantillonnage flottant non certifié
n'est utilisé dans cet argument d'existence algorithmique.

## 5. Hauteur de la valeur et reconstruction exacte

Poser alpha=E_IG/m. UR implique0≤alpha≤T/[4(T−2)]≤3/4 pour T≥3.
La formule UD/CS exprime la demi-droite

    {z∈R : ∃x,lambda, contraintes orbitales et objectif≥m z}
      = (−infini,alpha].                                 (BX.7)

Elle possède au plus17variables quantifiées, degré2, et des coefficients
rationnels de taille O(L). Éliminer les dénominateurs de CHAQUE polynôme
séparément garde cette borne : chaque polynôme a un nombre constant de
termes, même si la collection entière contient O(T^5)éléments.

BPR14.16 borne le degré des polynômes de sortie par une constante absolue D
et la taille de leurs coefficients entiers par C L, avec C absolue ; ces
bornes NE dépendent PAS du nombre de polynômes d'entrée. L'algorithme QE
lui-même dépend de ce nombre, mais nous n'allons PAS l'exécuter. La frontière
finie alpha de BX.7 doit annuler au moins un polynôme de sortie non nul :
sinon tous les signes seraient constants dans un voisinage et la formule
ne pourrait y changer de vérité. Par la borne classique des facteurs,
le polynôme minimal de alpha a degré≤D et hauteur≤2^(C' L), pour une
constante absolue effective C'. Les constantes peuvent être très grandes.

Kannan–Lenstra–Lovasz1988, théorème1.19, reconstruit ce polynôme minimal
en temps polynomial en D et log H à partir d'une approximation garantie
à2^(−O(D²+D log H)). Ici D est absolu et log H=O(L). Le §4 calcule cette
approximation en temps polynomial en L. Les racines du polynôme reconstruit
peuvent ensuite être isolées rationnellement ; la même approximation,
affinée à une borne de séparation des racines, désigne la racine alpha.
Multiplier par les facteurs rationnels m et c²/2 donne les représentations
exactes de E_IG et C_IG en temps polynomial. Cela prouve BX.

On utilise une borne de degré ET de hauteur prouvée avant la reconstruction.
Une reconnaissance numérique par une relation entière sans ces garanties
n'aurait pas la même portée. Aucun degré observé dans une expérience n'est
substitué à la borne universelle. La grande dimension combinatoire n'est
pas ignorée : elle est traitée par l'oracle entier convexe de §3.

## 6. Outils attribués et limites opérationnelles

- Khachiyan–Porkolab, *Integer Optimization on Convex Semialgebraic Sets*,
  DCG23(2000),207–224, théorème1.2 pp208–209.
- Grötschel–Lovasz–Schrijver, *Geometric Algorithms and Combinatorial
  Optimization*,1988 :4.3.2p107,4.2.5/4.2.7p106,6.4.9p179 et6.5.15pp186–187.
- Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*,2eédition,
  théorème14.16pp549–550 : degré et taille binaire, indépendants de s.
- Kannan–Lenstra–Lovasz, *Polynomial Factorization and Nonrandomness of Bits
  of Algebraic and Some Transcendental Numbers*, Math.Comp.50(1988),235–250,
  algorithme1.16 et théorème1.19pp240–241.

Les textes primaires et limites d'accès sont consignés dans literature/round30.md.
BX est une composition de ces outils connus avec la réduction spécifique PB.
Il ne constitue ni leur réinvention ni une annonce de logiciel opérationnel.
Les contrôles rationnels du lot vérifient les formules d'oracle, leurs marges
et des coupes de supergradient sur des cas finis ; ils ne remplacent pas les
preuves de complexité des algorithmes invoqués.
