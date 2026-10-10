# Tous horizons et toutes mémoires : relaxation exacte à marges entières

10 octobre 2026. Boucle treize. Preuve analytique ; aucune formalisation
compilée ni priorité établie. Les outils sont classiques : contraction
bistochastique, concavité des moyennes géométriques, ordre convexe discret
et réalisation de marges. Le cas matriciel T=2 est couvert par
Ben-Shimon–Eisner–Hoory (2026). L'audit ciblé est `../literature/round13.md`.

## 1. Contrat, normalisation et domaine

On conserve le contrat robuste de `preparation_robust_encoding.md`.
Une préparation i parmi n labels est lue par UN encodeur E qui transmet
un état parmi m. UN transducteur, commun à TOUTES préparations et politiques
adaptatives, reçoit ensuite les actions courantes, puis émet et met à jour
son état. Le temps est externe ; m compte tous les états persistants
avant et après émission. Aucun registre de préparation, historique relu
ou graine commune persistante n'est fourni hors de cette mémoire.
L'interface modulaire répond i+u modulo n ; l'action précède l'observation.
On emploie ici la convention robuste de `preparation_robust_encoding.md`
§6. Si l'action du premier tour est ignorée, comme dans l'autre convention
du laboratoire, enlever seulement ce premier décalage conserve exactement
la réduction et la valeur. Les certificats de cette boucle décalent tous les tours.
Le succès est la plus petite probabilité de reproduire i à chacun des T
tours après décodage des actions ; l'erreur minimax TV vaut un moins ce succès.

La forme normale donne T partitions des n labels en au plus m blocs.
Leur tenseur d'incidence A a format m^T, entrées entières non négatives
et somme n. Les blocs vides sont permis. Pour T>=2, définir

    nu(A)=max sum_(i_1,...,i_T) A_(i_1,...,i_T) prod_t x_(t,i_t),
    x_t>=0, sum_i x_(t,i)^T=1 pour chaque t.             (GH.1)

Le pont `partition_hypergraph_bridge.md` donne le succès nu(A)^(-T).
Cette convention est le rayon H normalisé, et non un rayon Z euclidien.
Pour la relaxation, D_(n,m,T) contient les tenseurs REELS non négatifs
de même masse dont toutes les marges à un indice sont ENTIÈRES. Les
entrées peuvent être fractionnaires. I_(n,m,T), le domaine entier,
est inclus dans D. L'intégralité des marges est une contrainte essentielle.

Supposer désormais T>=2, n=mq+r, q>=1 et 0<r<m. Poser

    l=m-r,  H=r(q+1),
    k=floor(T H/n),  b=T H-nk,  a=n-b.                 (GH.2)

Alors 0<=k<=T-1, 0<=b<n, a>0. Si b=0, on a 1<=k<=T-1.
Dans chaque mode, appeler L les l indices bas et R les r indices hauts.
Une cellule de couche j utilise exactement j indices hauts.

## 2. Énoncé global

**Théorème GH.1.** Le minimum de nu sur D est

    lambda=max_(z>0) (a z^k+b z^(k+1))/(l+r z^T).       (GH.3)

Le maximum est atteint en une unique racine positive z=z_* de

    l[ka+(k+1)b z]
       -r z^T[(T-k)a+(T-k-1)b z]=0,                  (GH.4)

et z_*>1. En particulier q<lambda<q+1.

Après permutations indépendantes des indices de chaque mode, TOUS les
minimiseurs de D sont exactement les tenseurs qui vérifient :

1. marges q sur L, q+1 sur R ;
2. support dans les couches k et k+1, de masses respectives a et b ;
3. dans la couche k, chaque sommet bas a degré (T-k)a/(Tl), et chaque
   sommet haut degré ka/(Tr) ; dans la couche k+1, les degrés respectifs
   sont (T-k-1)b/(Tl) et (k+1)b/(Tr).

Les degrés de couche comptent les entrées incidentes, avec multiplicité.
Cette description ne suppose ni symétrie du tenseur minimisant ni connexité.
Elle permet plusieurs orbites différentes.

**Corollaire GH.2.** Le minimum entier atteint lambda si et seulement si

    Tr divise ka,          Tl divise (T-k)a.           (GH.5)

Les deux conditions équivalentes pour b suivent par somme des degrés.
Quand GH.5 est satisfaite, le succès robuste exact est lambda^(-T), réalisé
par un calendrier entier construit explicitement ci-dessous. Sinon, le
succès est strictement inférieur à lambda^(-T). Aucun optimum entier dans
ces classes obstructives n'est donné par le seul corollaire.

## 3. Réduction réelle vers les marges équilibrées

Si deux degrés entiers d_i,d_j d'un mode satisfont d_i>=d_j+2, mélanger
leurs tranches par la matrice bistochastique de paramètre
alpha=1/(d_i-d_j), avec diagonale1-alpha et hors diagonale alpha. Les
nouveaux degrés sont d_i-1,d_j+1 ; la somme de leurs carrés diminue.
Les marges des autres modes sont conservées. Répéter et permuter donne
l degrés q et r degrés q+1 dans chaque mode.

Toute matrice bistochastique P contracte lT : Jensen donne
sum_j (sum_i P_ij x_i)^T<=sum_i x_i^T. Agir par P sur un mode remplace
x par P^t x dans GH.1, donc ne peut augmenter nu. Les produits des
opérations précédentes donnent un tenseur B à marges équilibrées et

    B=(P_1 tensor ... tensor P_T)A,  nu(B)<=nu(A).     (GH.6)

B peut perdre l'intégralité de ses entrées. Il s'agit d'une relaxation,
pas d'une construction entière prouvant l'équilibre de tous les optima
quand GH.5 échoue.

## 4. Symétries et deux couches adjacentes

Moyenner B sur les permutations internes de L et R indépendamment dans
chaque mode, puis sur les permutations des T modes. Le tenseur C obtenu
reste non négatif à marges équilibrées et nu(C)<=nu(B), par convexité
de nu en ses coefficients. Il est constant sur chaque couche ; noter N_j
sa masse de couche j. Les contraintes sont

    sum_j N_j=n,       sum_j j N_j=T H.                (GH.7)

Pour un tel tenseur, le maximum GH.1 admet un vecteur commun à deux
niveaux, u sur L et v sur R, avec l u^T+r v^T=1. En effet, remplacer
les coordonnées par leurs puissances T-ièmes rend chaque monôme une
moyenne géométrique concave de T variables. La fonction devient concave
sur un produit de simplexes. Moyenner ses arguments sur le même groupe
de symétries ne diminue pas sa valeur et donne précisément ce vecteur.
Cette preuve du maximum diagonal est autonome ; elle emploie des outils
connus, pas une hypothèse de symétrie sur A.

Construire C_* en répartissant uniformément la masse a sur les
binom(T,k) r^k l^(T-k) cellules de couche k, et la masse b sur la couche
k+1. Ses marges sont bien q/q+1 : les degrés par sommet sont les nombres
du théorème, dont les sommes valent ces deux entiers. Sa norme est GH.3.

L'équation stationnaire est GH.4. Ses coefficients non nuls ont une seule
variation de signe, donc au plus une racine positive. Le polynôme est
positif immédiatement à droite de zéro (si k=0, b>0), négatif à l'infini,
et vaut T r l>0 en z=1. Il a donc exactement une racine positive z_*>1.
Le signe de la dérivée suit le même polynôme : il s'agit de l'unique
maximum global, y compris lorsque k=0 ou k=T-1. Si b=0, la formule
se réduit à z_*^T=lk/[r(T-k)]. Les coordonnées u,v sont strictement positives.

Pour chaque z>1, la suite z^j est strictement convexe en j. La droite
passant par (k,z^k) et (k+1,z^(k+1)) est inférieure à z^j pour tout
entier j, avec égalité seulement pour j=k,k+1. Par GH.7,

    sum_j N_j z^j >= a z^k+b z^(k+1).                 (GH.8)

Évaluer C en z_* donne nu(C)>=lambda. La chaîne GH.6 prouve donc la
borne globale ; C_* l'atteint. Cette étape est le minimum classique de
l'ordre convexe discret à moyenne fixée, explicitement attribué dans l'audit.

Enfin lambda>n/m>q par l'évaluation en z=1 et la dérivée strictement
positive en ce point. AM–GM appliquée aux T coordonnées de chaque cellule,
au vecteur positif normalisé de C_*, donne

    lambda <= l q u^T+r(q+1)v^T=q+1-l u^T<q+1.       (GH.9)

## 5. Tous les cas d'égalité, sans supposer les marges

Supposer nu(A)=lambda. Toutes les inégalités des sections3–4 deviennent
des égalités. En notant X le vecteur à niveaux u,v de C_*, l'évaluation
sur X est conservée par toutes les symétries, d'où

    lambda=F_B(X,...,X)
          =F_A(P_1^t X,...,P_T^t X)
          <=nu(A) prod_t ||P_t^t X||_T.               (GH.10)

Chaque facteur est au plus un. La stricte convexité de s^T force, dans
chaque colonne de chaque P_t, tous les indices de poids positif à avoir
la même valeur de X. Donc chaque colonne est entièrement dirigée vers L
ou entièrement vers R. La bistochasticité impose l colonnes du premier
type et r du second. Après relabelage des indices originaux,
P_t^t X=X et les sommes de degrés de A dans ces groupes valent lq et
r(q+1) pour chaque mode. On ne conclut PAS que P_t est l'identité.

Appliquer GH.8 directement à A, en comptant le nombre d'indices hauts
de ses cellules. Les sommes GH.7 restent valides. Comme son évaluation
en X vaut exactement lambda et z_*>1, l'égalité dans GH.8 force les
couches k,k+1 de masses a,b ; si b=0, seule la couche k est occupée.

Le tuple positif X maximise aussi A. Les équations stationnaires dans
chaque mode sont partial_v F=lambda X_v^(T-1). Pour un sommet bas, noter
d_k,d_(k+1) ses deux degrés de couche ; pour un sommet haut utiliser
la même notation. Les deux équations se lisent respectivement

    low :  lambda=z_*^k(d_k+z_* d_(k+1)),
    high:  lambda z_*^(T-k)=d_k+z_* d_(k+1).           (GH.11)

La marge totale d=d_k+d_(k+1) est ENTIÈRE. Au sommet bas, GH.9 et z_*>1
imposent d<=lambda<q+1, donc d<=q. Au sommet haut,

    d>=lambda z_*^(T-k-1)>=lambda>q,

puisque k<=T-1 ; donc d>=q+1. Les sommes lq et r(q+1) dans chaque mode
forcent alors toutes les marges individuelles à être exactement q/q+1.
Ce passage est nécessaire pour m>2 : la stricte contraction seule ne
rend pas les marges individuelles équilibrées.

Dans chaque groupe, d_k+d_(k+1) est maintenant fixé et GH.11 a le même
second membre pour tous les sommets de ce groupe dans tous les modes.
Comme z_*!=1, chaque degré de couche est constant. Le double comptage
des incidences donne exactement les quatre degrés du théorème GH.1.

Réciproquement, un tenseur vérifiant ces conditions a les mêmes gradients
en X que C_*. Les équations stationnaires avec un vecteur strictement
positif donnent nu(A)<=lambda par AM–GM pondérée, comme dans
`partition_hypergraph_bridge.md` ; son évaluation vaut lambda, donc
nu(A)=lambda. Ni connexité ni égalité des probabilités hors des mots
constants n'est nécessaire. La classification du relaxé est complète.

## 6. Réalisation entière : nécessité et construction explicite

Si A est entier et atteint lambda, les quatre degrés du théorème sont
entiers, ce qui impose GH.5. Les deux conditions de la couche supérieure
en découlent, puisque chaque degré total est q ou q+1.

Réciproquement, supposons GH.5. Pour une couche j de masse N (j=k,N=a
ou j=k+1,N=b), les nombres

    d_R=jN/(Tr),        d_L=(T-j)N/(Tl)                (GH.12)

sont entiers non négatifs. Construire N lignes, une par label, chacune
avec j modes hauts. Prendre les positions 0,...,jN-1 modulo T et les
couper en N segments de longueur j. Puisque j<=T, chaque segment
contient j modes distincts. Puisque T divise jN, chaque mode apparaît
jN/T=r d_R fois comme haut. Les autres positions sont basses et
chaque mode apparaît (T-j)N/T=l d_L fois comme bas.

Dans chaque mode indépendamment, distribuer ses occurrences hautes
cycliquement entre ses r états hauts et ses occurrences basses entre
ses l états bas. Leurs nombres sont des multiples de r et l,
respectivement, donc les degrés par état valent exactement d_R,d_L.
Les choix d'états de différents modes n'ont aucune contrainte commune
supplémentaire. L'arête de chaque label est son T-uplet d'états. Les
cellules répétées restent des labels distincts, ce qui est autorisé.
Les cas j=0,j=T et N=0 ont la même interprétation, avec groupes vides
d'occurrences. Concaténer les deux couches donne le tenseur entier voulu.

Il s'agit d'une construction élémentaire de marges uniformes, compatible
avec les théorèmes classiques de réalisation de matrices d'incidence.
Elle ne nécessite aucun nouveau théorème de designs simples. Si GH.5
échoue, aucun tenseur entier n'atteint lambda ; leur nombre étant fini,
leur minimum est STRICTEMENT supérieur.

## 7. Réalisateur probabiliste et meilleure borne entropique

Dans une construction d'égalité, donner le poids1 à chaque label de
couche k et le poids z_* à chaque label de couche k+1, puis normaliser
ces poids dans chaque bloc. L'équation GH.4 assure que le rapport des
masses d'un bloc haut et bas est z_*^T. Tous les produits de probabilités
le long d'un label valent alors lambda^(-T). La première partition donne
E ; chaque émission actualise l'état vers le bloc du label émis au tour
suivant. Cela réalise le contrat commun à toutes préparations et politiques.
Des approximations rationnelles de z_* donnent des noyaux rationnels
normalisés et des produits calculables exactement ; leur limite atteint
le succès réel. Aucune atteinte rationnelle générale n'est supposée.

La borne améliore strictement l'ancienne borne entropique sauf au cas de
divisibilité déjà exact. Poser

    h=[l q log q+r(q+1)log(q+1)]/n,
    z_0=((q+1)/q)^(1/T).

Le dénominateur l+r z_0^T=n/q et GH.3 donnent, par AM–GM pondérée,

    lambda >= q[(a/n)z_0^k+(b/n)z_0^(k+1)] >= exp(h). (GH.13)

La seconde inégalité est stricte si b>0. Si b=0, GH.4 donne z_*=z_0
et lambda=exp(h). Ainsi lambda^(-T)<=exp(-Th), strictement dès que
n ne divise pas T r(q+1). Pour b=0, GH.5 est automatiquement satisfaite :
on retrouve le critère entropique antérieur, sans le présenter comme nouveau.

## 8. Frontières et portée

Si m divise n, le succès est q^(-T) et, pour T>=2, les minimiseurs ont
toutes leurs marges égales à q. Si n<=m, la reproduction exacte donne
succès1. Si T=1, le succès est1/ceil(n/m) ; la classification d'équilibre
des marges ne s'étend pas telle quelle à ce cas (m3,n4 : (0,2,2) atteint2).

Pour m=2, GH.5 équivaut à T|n k(k+1), et le fichier
`binary_horizon_relaxation.md` donne les spécialisations et des exemples
de non-unicité. Pour T=2, les couches possibles et GH.5 redonnent les
quotients et divisibilités connus de `dimension_general_extrema.md` ;
il ne s'agit pas d'une nouvelle borne matricielle. Pour T3,m2, on retrouve
l'atteinte exactement quand q≡1 mod3, distincte de l'optimisation entière
complète obtenue à la boucle douze dans les autres classes.

GH.1 résout une relaxation globale pour tous n,m,T ; GH.2 résout le
problème opérationnel dans toutes ses classes d'atteinte. Il ne résout
PAS le minimum entier dans chaque classe obstructive. Les outils et les
sources proches sont audités dans `../literature/round13.md`. Les preuves
et certificats de cette session ne suffisent pas à certifier une priorité
ni l'expression « percée majeure ».
