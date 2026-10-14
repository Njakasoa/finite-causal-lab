# Construction entière dans les deux couches : écart effectif en q^(-3)

10 octobre 2026. Boucle quinze. Preuve analytique, sans formalisation
compilée. Cette note applique la relaxation GH ; elle ne prétend pas
établir une priorité. Aucun résultat numérique n'intervient dans la preuve.

## 1. Contrat et énoncé

Le contrat est celui de `general_horizon_integer_margins.md` §1 : une
préparation parmi n labels, un encodeur commun, T tours action puis émission,
un transducteur commun à toutes les préparations et politiques adaptatives,
et m états comptant toute mémoire persistante. Le temps est externe. Aucun
registre auxiliaire de préparation ou d'historique n'est fourni. Le tenseur
entier A, de format m^T et de masse n, encode les T partitions des labels.
Sa norme multilinéaire sur les sphères positives lT est notée nu(A), selon
GH.1 ; le succès robuste associé vaut nu(A)^(-T). La construction qui suit
porte sur ces tenseurs entiers, sans supposer l'intégralité du relaxé GH.

Fixer m>=2, T>=2 et 0<r<m. Poser

    l=m-r, theta=Tr/m, k=floor(theta), N=mT,
    M_j=binom(T,j) r^j l^(T-j) pour j=k,k+1,
    M=max(M_k,M_(k+1)), R=M_k+M_(k+1),
    Q=max(2mT,4M),
    C=64 M m^2 N^2 (N-1) R^2.                         (EC.1)

Pour chaque entier q>=Q, poser n=mq+r et

    b=Tr(q+1)-kn,       a=n-b.                         (EC.2)

Ces nombres sont les masses des deux couches du théorème GH. Pour chaque
mode, les l indices bas ont marge q et les r indices hauts marge q+1.
La couche j est l'ensemble des cellules contenant j indices hauts.
On note C_* le tenseur constant de masse a dans la couche k et de masse b
dans la couche k+1, et lambda=nu(C_*) la valeur du relaxé GH.

**Théorème EC.1.** Pour tout q>=Q, il existe un tenseur entier A à marges
q/q+1, de support dans les couches k et k+1, tel que

    lambda <= nu(A) <= lambda+C/q^3.                  (EC.3)

Il est construit explicitement ci-dessous. L'écart cellule par cellule
entre A et C_* est borné par R, indépendamment de q. Cette proximité est
une conclusion de la construction, non une hypothèse sur les minimiseurs.
Aucune connexité n'est supposée pour les tenseurs concurrents.

Dans le cas T=2 et r=m/2, un tenseur entier atteint exactement lambda pour
tout q>=1 ; la restriction q>=Q n'est alors pas nécessaire. Les constantes
EC.1 sont volontairement grossières. En particulier, cette note ne donne
pas le meilleur seuil q pour un couple m,T fixé.

## 2. Stabilisation et taille des couches

La moyenne exacte du nombre d'indices hauts est

    Tr(q+1)/(mq+r) = theta+Trl/[m(mq+r)].              (EC.4)

Le dernier terme est strictement positif et inférieur à T/q. Pour
q>=2mT, il est inférieur à 1/(2m). Comme theta est un multiple de 1/m,
son plancher reste donc k, que theta soit entier ou non. Ainsi EC.2
coïncide avec les définitions GH.2 et 0<=k<=T-1.

Écrire beta=Tr-km. Alors

    b=beta q+r(T-k),
    a=(m-beta)q-r(T-k-1).                             (EC.5)

Si theta n'est pas entier, 1<=beta<=m-1 : on a b>=q et a>=q-mT>=q/2.
Si theta est entier, beta=0, 1<=k<=T-1, b=r(T-k)=kl est constant, et
la même borne a>=q/2 reste vraie. Le cas de couche supérieure de masse
bornée est donc inclus explicitement.

## 3. Arrondi exact des marges

Pour j=k,k+1, noter a_k=a, a_(k+1)=b et poser

    c_j=floor(a_j/M_j),     R_j=a_j-c_j M_j.           (EC.6)

Construire B en mettant c_j dans CHAQUE cellule de couche j. B est entier,
B<=C_* entrée par entrée, et ses degrés sont uniformes dans chaque groupe
bas/haut de chaque mode. Ces degrés sont des entiers. Les déficits jusqu'à
q et q+1 sont donc des entiers non négatifs d_L et d_R, indépendants du
mode et de l'état à l'intérieur du groupe. La masse restante est

    n_0=R_k+R_(k+1)<R,
    k R_k+(k+1)R_(k+1)=Tr d_R.                        (EC.7)

On construit n_0 lignes de T états. Les R_k premières doivent avoir k
modes hauts, les R_(k+1) suivantes k+1. Parcourir les positions entières
0,1,...,Tr d_R-1 modulo T, puis les couper successivement en segments de
ces longueurs. Le compteur CONTINUE au changement de couche. Chaque
segment contient des modes distincts puisque sa longueur est au plus T.
Le nombre total de positions étant divisible par T, chaque mode apparaît
r d_R fois comme haut. Ses n_0-r d_R=l d_L occurrences restantes sont
basses. Les segments de longueur zéro ne consomment aucune position.

Dans chaque mode séparément, répartir ses occurrences hautes cycliquement
sur ses r états hauts, et ses occurrences basses cycliquement sur ses l
états bas. Tous les états hauts ont alors degré d_R et tous les bas degré
d_L. Il n'y a pas de contrainte supplémentaire entre les états choisis
dans les différents modes. Les lignes ainsi obtenues définissent un
tenseur entier D, éventuellement avec cellules répétées. Poser A=B+D.
Il a les bonnes marges, les bonnes masses de couche et le support annoncé.
La construction fonctionne aussi si n_0=0, avec D nul.

Pour chaque sommet v=(mode,état), noter delta_v la différence des degrés
de couche k entre A et C_*. Les degrés totaux étant identiques, la
différence dans la couche k+1 vaut -delta_v. Puisque D et C_*-B ont tous
deux masse n_0, leurs degrés de couche sont dans [0,n_0]. Par conséquent

    |delta_v|<=n_0<R.                                (EC.8)

Le même raisonnement donne |A_e-(C_*)_e|<=n_0 pour chaque cellule e.
Cette réalisation n'exige pas que les quatre degrés de couche GH soient
entiers ; le compteur continu remplace ici le compteur séparé de GH §6.

## 4. Le point de référence et son gradient

Le maximiseur positif de C_* a valeur u sur chaque état bas et v=zu sur
chaque état haut, avec z>1 et l u^T+r v^T=1. GH donne q<lambda<q+1.
Les équations stationnaires de C_* fournissent, pour ses degrés de couche,

    low : lambda=z^k(d_k+z d_(k+1)),
    high: lambda z^(T-k)=d_k+z d_(k+1).               (EC.9)

Si k>=1, la première équation implique lambda>=q z^k. Si k=0, tous les
hauts sont dans la couche1, donc la seconde donne
lambda=(q+1)z^(1-T). Dans les deux cas,

    1<z<1+1/q.                                      (EC.10)

Passer aux variables de probabilité p_(t,s)=x_(t,s)^T. Elles appartiennent
au produit des T simplexes. La forme devient la fonction concave

    G_A(p)=sum_e A_e prod_(v in e) p_v^(1/T).          (EC.11)

Au point p_* commun à tous les modes, les coordonnées sont

    p_*L=1/(l+r z^T),      p_*R=z^T/(l+r z^T).

Comme q>=2T, l'inégalité binom(T,j)<=T^j donne
z^T<(1+1/q)^T<=sum_(j=0)^T(T/q)^j<2. Ainsi toutes les coordonnées de p_*
sont strictement supérieures à 1/(2m). G_A(p_*)=lambda, puisque les deux
masses de couche sont a,b. Le gradient de G_(C_*) en chaque sommet vaut
lambda/T. Écrire g=grad G_A(p_*)-grad G_(C_*)(p_*). Pour un sommet bas
(sigma=0) ou haut (sigma=1), EC.8 donne exactement

    g_v=(1-z) z^(k-T sigma) delta_v/T.                (EC.12)

En effet, les monômes de couches k,k+1 au point p_* valent u^T z^k et
u^T z^(k+1), et la dérivée divise par T p_*v. Puisque k<=T-1 et z^T<2,

    |g_v|<=2R/(Tq),       ||g||_2^2<=4 N R^2/(T^2 q^2). (EC.13)

Le terme constant lambda/T disparaît dans tout produit scalaire avec
Delta=p-p_*, car la somme des Delta de chaque mode est nulle.

## 5. Courbure globale apportée par les couches complètes

Pour des nombres t_1,...,t_T dans [0,2m], AM-GM appliquée aux racines
carrées, puis l'identité de variance, donnent

    (sum_i t_i)/T-(prod_i t_i)^(1/T)
      >= (1/T^2) sum_(i<j)(sqrt(t_i)-sqrt(t_j))^2
      >= [1/(8mT^2)] sum_(i<j)(t_i-t_j)^2.            (EC.14)

La dernière inégalité utilise (sqrt(t_i)+sqrt(t_j))^2<=8m ; elle vaut
aussi aux valeurs nulles. Pour un point quelconque p des simplexes,
poser alpha_v=(p_v-p_*v)/p_*v. Les rapports 1+alpha_v sont dans [0,2m].
Chaque monôme de G_A au point p_* est au moins 1/(2m). Son défaut à sa
tangente est donc au moins

    [1/(16m^2 T^2)] sum_(v<w in e)(alpha_v-alpha_w)^2. (EC.15)

Les défauts de tous les monômes sont non négatifs. Si A contient au moins
c copies de chaque cellule d'un ensemble E, on obtient

    G_A(p_*)+grad G_A(p_*) dot Delta-G_A(p)
      >= c Q_E(alpha)/(16m^2 T^2),
    Q_E(alpha)=sum_(e in E) sum_(v<w in e)(alpha_v-alpha_w)^2. (EC.16)

Considérer le graphe à N=mT sommets (mode,état), où deux sommets sont
adjacents s'ils apparaissent ensemble dans une cellule de E. S'il est
connecté, un chemin d'au plus N-1 arêtes reliant un minimum de alpha à
un maximum donne, par Cauchy–Schwarz,

    (max alpha-min alpha)^2<=(N-1)Q_E(alpha).

Or sum_v p_*v alpha_v=sum_v Delta_v=0, avec p_*v>0. Donc min alpha<=0<=
max alpha et chaque |alpha_v|<=max alpha-min alpha. Comme p_*v<=1,

    Q_E(alpha)>=||alpha||_2^2/[N(N-1)]
               >=||Delta||_2^2/[N(N-1)].             (EC.17)

Cette estimation est globale sur tous les simplexes, y compris leur bord.
Elle ne fait appel ni à la connexité d'un concurrent, ni à une hypothèse
de positivité de son propre maximiseur.

## 6. Connexité de la couche dominante et le cas T=2

Pour T>=3 et 1<=j<=T-1, la couche j complète a un graphe d'incidence
connecté. En effet, tout sommet haut du mode i coexiste avec tout sommet
bas du mode h!=i : il reste j-1 modes hauts à choisir parmi T-2 modes.
Le graphe biparti des T types hauts et T types bas, avec toutes les
arêtes entre modes distincts, est connecté pour T>=3. Remplacer chacun
de ses sommets par les r ou l états correspondants conserve la connexité,
chaque type ayant un voisin.

La réunion des couches0 et1 est aussi connectée pour T>=2 : la couche0
relie tous les états bas de tous les modes, et tout état haut est relié
aux bas d'un autre mode par la couche1. Le cas des couches T-1 et T est
symétrique. Par conséquent, quand theta n'est pas entier, les deux
couches complètes forment un support connecté pour tout T>=2. Si theta
est entier et T>=3, la couche k seule suffit.

Si theta est entier et T=2, alors r=m/2=l, k=1, b=l et a=mq. Les deux
conditions d'intégralité GH.5 sont Tr=m divisant a et Tl=m divisant a.
La construction GH atteint donc exactement lambda pour tout q>=1.
La construction de la section3 convient également : les degrés de couche
entiers de C_* restent entiers après retrait de B. Chaque segment de
couche contient alors un nombre de positions divisible par T ; dans
chaque mode, ses occurrences hautes et basses sont respectivement des
multiples de r et l. Les compteurs continus parcourent donc des cycles
complets séparément dans chaque couche, et tous ses degrés de couche
sont ceux de C_*. GH donne nu(A)=lambda, tout en conservant EC.8.
Le graphe de la couche1 seule est effectivement déconnecté dans ce cas,
mais aucune estimation de courbure n'est nécessaire. Cela traite la seule
exception de connexité, sans l'omettre ni lui appliquer EC.17.

## 7. Borne effective de l'écart

Hors de ce dernier cas exact, choisir E comme la réunion des deux couches
si theta n'est pas entier, et comme la couche k si theta est entier.
Pour q>=Q, EC.5 et q>=4M impliquent

    c_k=floor(a/M_k)>=q/(4M_k)>=q/(4M).

Quand beta>0, la même borne vaut pour c_(k+1), puisque b>=q>=q/2.
Ainsi A contient c>=q/(4M) copies de chaque cellule de E, dont le graphe
est connecté par la section6. EC.16–17 donnent

    G_A(p_*)+grad G_A(p_*) dot Delta-G_A(p)
      >= gamma q ||Delta||_2^2,
    gamma=1/[64 M m^2 T^2 N(N-1)].                   (EC.18)

Avec EC.13, pour tout p dans les simplexes,

    G_A(p)<=lambda+g dot Delta-gamma q ||Delta||_2^2
           <=lambda+||g||_2^2/(4 gamma q)
           <=lambda+64 M m^2 N^2(N-1)R^2/q^3.        (EC.19)

Prendre le maximum prouve la borne supérieure EC.3. La borne inférieure
est GH puisque A appartient au domaine entier et donc au domaine réel
à marges entières. Tous les arrondis et toutes les estimations sont
explicites ; aucun solveur flottant, passage asymptotique non uniforme
ou théorème de proximité n'est utilisé.

## 8. Portée et limites

Le minimum ENTIER global est donc compris entre lambda et lambda+C/q^3,
même dans les classes où les conditions de divisibilité GH échouent.
L'existence de cette construction n'affirme pas que tout minimiseur a
le même support, qu'il est proche de C_*, ou qu'il est connecté. Elle ne
prouve pas à elle seule l'équilibre des marges ni l'exclusion des autres
couches pour tous les minimiseurs ; ces exclusions exigent des bornes
inférieures séparées pour les concurrents.

Le point délicat Tr/m entier est résolu : la masse constante de la couche
supérieure ne détruit pas la courbure d'ordre q, car la couche dominante
complète fournit déjà la connexité pour T>=3. Pour T=2, cette connexité
échoue exactement dans un cas où l'optimum GH admet une réalisation
entière exacte. La construction, la borne et cette exception sont
analytiques ; aucun certificat informatique n'a été exécuté pour cette
note et aucune nouveauté autonome n'est revendiquée.
