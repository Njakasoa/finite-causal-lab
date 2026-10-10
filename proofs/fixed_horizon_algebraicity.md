# Horizon fixé : compression et degré algébrique uniforme

Boucle22, 10octobre2026. Preuve analytique, dépendance explicite envers
l'élimination réelle des quantificateurs classique. Aucune formalisation
compilée, aucune nouveauté historique établie. Le solveur d'élimination
théorique n'est PAS implémenté ni exécuté par les certificats de ce lot.

## FA.1 — Énoncé et portée

Conserver exactement le contrat opérationnel IG et fixer T>=2. Pour tout
m>=2,0<r<m et toute classe s modulo P_deg de CP, la constante

    C_(m,T,r,s)=lim_(q→∞,q≡s mod P_deg) q³(M_q−lambda_q)

est un nombre algébrique réel. Il existe une borne D(T), indépendante de
m,r,s, telle que son degré sur Q soit <=D(T). On peut prendre une borne de
la forme (4T+1)^[O(4^T)], avec la constante universelle de l'élimination
quantitative citée en FA.5 ; aucune petite valeur numérique n'est annoncée.

Il existe en outre un algorithme exact calculant cette constante, à T fixé,
en un nombre d'opérations binaires polynomial en la VALEUR NUMÉRIQUE m.
Ce n'est pas un temps polynomial en log(m). Les dépendances en T sont très
grande taille ; aucune efficacité pratique ni uniformité en T croissant
n'est affirmée. Le cas T2,r=m/2 retourne0 directement par GH.

Le résultat concerne la constante asymptotique, pas l'optimum à q fini.
Il n'affirme pas sa rationalité ni l'existence d'un exemple irrationnel.

## FA.2 — Profils équilibrés et catégories

BR et CP permettent de chercher un minimiseur de IG parmi les profils dont
les degrés sont équilibrés dans chaque bloc (mode,type). Pour un tel profil,
il y a au plus deux valeurs par type, donc au plus quatre catégories par
mode. Omettre les catégories vides. Numéroter les d<=4T catégories ; K_i
est le nombre de sommets dans la catégorie i, et delta_i sa valeur.

Moyenner B par les permutations des sommets à l'intérieur de chaque catégorie
préserve P et delta, et n'augmente pas E(B,delta), par convexité. Un tenseur
invariant est décrit par des masses w_e>=0, une pour chaque choix d'une
catégorie par mode qui appartient aux couches centrales actives. Il y a
au plus 4^T choix. Pour ce choix, c_e∈{0,1}^d désigne l'incidence catégorielle.
La masse w_e se répartit uniformément sur produit_(i∈e)K_i cellules réelles.

Les contraintes exactes sont

    somme_(e de couche k) w_e c_(e,i)=K_i u_i,
    somme_(e de couche k+1) w_e c_(e,i)=K_i(1−u_i).     (FA.1)

Si h=0, la seconde couche a masse nulle et peut être supprimée. L'ensemble
des w est un polytope rationnel compact, car sa masse totale vaut m. Aucune
hypothèse d'intégralité de w n'est faite : il s'agit du polytope limite IG.

## FA.3 — Épigraphe exact, y compris les singularités

Un potentiel constant par catégorie est décrit par x∈R^d. Sa forme de
Laplacien et son couplage avec le profil sont

    Q(w)=T diag(K)−somme_e w_e c_e c_e',
    f=diag(K)delta,
    x'Q(w)x = potentiel développé ' L_B potentiel développé,
    f'x = profil développé · potentiel développé.    (FA.2)

L'invariance par les permutations internes assure que le sous-espace des
potentiels constants par catégorie est invariant par L_B. Pour delta dans
ce sous-espace, moyenner le potentiel dans le supremum quadratique ne peut
le diminuer : l'énergie complète est donc exactement la même.

On peut employer tout R^d, sans ajouter les jauges modales au bloc PSD.
Dans l'espace complet, U est invariant par L_B et son orthogonal également ;
delta appartient à U. La composante orthogonale du potentiel n'apporte
aucun terme linéaire et ajoute une quantité quadratique non négative.
Le supremum complet est donc celui sur U. Cela reste vrai si L_B est singulier.

Par l'identité de complément de Schur généralisée,

    E(B,delta)<=z  <=>  [[Q(w),f],[f',z]] est PSD.      (FA.3)

En effet, cette positivité équivaut à Q>=0, f∈im(Q) et z>=f'Q^dagger f.
Lorsque f n'annule pas le noyau, les deux assertions sont fausses pour tout
z fini. La taille du bloc est d+1<=4T+1 ; FA.3 n'est pas une relaxation.

## FA.4 — Taille de la liste entière

Distinguer R_IG du R_EC=M_k+M_(k+1) de la construction EC. On a

    M<=m^T, R_EC<=m^T, N_EC=mT,
    C_EC<=64 T³ m^(3T+5).

Comme V=Tg−beta(1−beta)<=Tg et V>0, c=g/V>=1/T. La borne IG donne donc

    R_IG=2mT(C_EC+1)/c² <=130 T^6 m^(3T+6).           (FA.4)

BR paramètre les profils équilibrés par z_t=H_t−r d*_H(s), de somme nulle,
avec z_t dans un réseau translaté de pas1 et

    somme z_t²<=lrR_IG/m<=R_IG m/4.                   (FA.5)

Poser A=ceil sqrt(lrR_IG/m). Pour les T−1 premiers z_t, il y a au plus
(2A+3)^(T−1) choix ; le dernier est imposé par la somme. Reconstruire les
degrés équilibrés, puis filtrer par CP et la borne exacte de norme R_IG.
On obtient au plus

    O_T(m^((3T+7)(T−1)/2))                            (FA.6)

profils avant quotient par permutation des modes. Cet exposant grossier ne
prétend pas décrire la difficulté réelle des petits cas.

Les dénominateurs des pentes divisent Tl et Tr ; P_deg<=lcm(Tl,Tr)<=Tlr.
Choisir0<=s<P_deg. Les coefficients rationnels de d*(s), les bornes et les
z_t ont O_T(log m) bits. Même si s est trop petit pour une réalisation finie,
CP.4 définit correctement le profil éventuel ; aucune graine à q=s n'est
supposée. Les calculs de planchers, congruences et bornes sont entiers exacts.

## FA.5 — Élimination et représentation exacte

Pour un profil retenu, exprimer FA.1 et FA.3 par une formule existentielle
sur les w_e, avec z seul libre. Remplacer PSD par la non-négativité de TOUS
les mineurs principaux (pas seulement les mineurs dominants). Il y a au
plus4^T variables quantifiées, un nombre de contraintes dépendant seulement
de T, et un degré au plus4T+1. Après élimination des dénominateurs, les
coefficients entiers ont O_T(log m) bits.

Le théorème14.16 de Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*,
2eédition, pp549–550, donne une formule sans quantificateurs en z dont les
degrés sont bornés par (4T+1)^[O(4^T)]. Sa complexité arithmétique et la
croissance des tailles binaires dépendent seulement des nombres de variables,
contraintes, degrés et bits d'entrée. À T fixé, le coût binaire est polynomial
en log(m). Source primaire lue, y compris la borne de bits :
https://www.cs.umd.edu/~gasarch/COURSES/752/S26/slides/AlgorithmsInRealAlgGeom.pdf

Le domaine en z est exactement [e_delta,+∞) : la valeur est finie grâce à
B0 (hors exception traitée), et le minimum est atteint par compacité et
semi-continuité. Toute frontière finie d'une formule univariée à coefficients
rationnels est racine d'un de ses polynômes non nuls : hors de leurs racines,
les signes sont localement constants. Ainsi e_delta est algébrique de degré
borné seulement par T. L'isolation des racines univariées et leurs comparaisons
exactes donnent un polynôme entier et un intervalle rationnel isolant sa
valeur. À degré fixé, ces opérations ont un coût polynomial en la taille
binaire des coefficients (algorithmes univariés classiques du même ouvrage).

Prendre le minimum sur la liste finie des profils ne multiplie PAS les degrés
algébriques : le minimum est l'une de ces valeurs. Multiplier par le facteur
rationnel c²/(2m) ne change pas le degré. FA.1 suit. FA.6 fois le coût par
profil donne le temps polynomial en m annoncé. On peut traiter toutes les
classes P_deg et tous les r au prix de facteurs polynomiaux supplémentaires.

## FA.6 — Preuve et calculs à ne pas confondre

Le degré uniforme et l'algorithme d'existence reposent sur BR,CP,IG et sur le
théorème cité d'élimination quantitative. Les calculs locaux vérifient des
compressions rationnelles et des équations inverses finies ; ils ne sont
ni une implémentation de cette élimination ni une formalisation du théorème.
La compression de symétrie, l'épigraphe matriciel et l'élimination sont des
outils connus. L'audit précis de la nouveauté de leur application au problème
causal reste ouvert. L'importance majeure n'est pas déclarée établie.
