# Profils minimaux asymétriques : séparation quantitative des comptes modaux

Boucle 28, base 19f1ee0. Dérivation Sol6.1Max, échanges et contre-revue root.
Preuve analytique et certificats rationnels exacts distincts ; aucune
formalisation compilée ni nouveauté historique établie. Les deux classes
testées sont celles déjà ouvertes en boucle 27, sans nouvelle classe ni
optimisation des énergies asymétriques.

## 1. Contrat et portée

Garder IG : un encodeur et un transducteur communs à toutes préparations et
politiques adaptatives, label seulement à l'initialisation, action avant
observation, m états persistants, horloge externe, aucune graine extérieure.
Fixer m,T,r et une classe CP de q, puis q→∞. Les marges des DEUX couches
sont conservées ; il ne s'agit pas d'une optimisation générale à q fini.

Poser l=m−r, k=floor(Tr/m), h_IG=Tr−km, fH={dH*}, fL={dL*},

    N_H=Tr fH(1−fH),  N_L=Tl fL(1−fL),  N0=N_H+N_L,
    K=r fH+l fL∈Z,    H=Tr fH∈Z.

Supposer N0>0 et la positivité de B0 sur U : elle vaut pour T≥3, et
pour T=2 hors du cas r=m/2 déjà résolu. F(delta)=min_B E_B(delta).
Un profil minimal a delta_v=n_v−f_type avec n_v∈{0,1}. Si j_t désigne
son nombre de hauts marqués dans le mode t, le nombre bas est K−j_t et

    z_t=j_t−r fH,       Σ_t z_t=0,       Z=Σ_t z_t².

**Théorème AM.** Définir E_rel et les deux coefficients x,y du potentiel
échangeable du clone comme en §2. Pour TOUT profil minimal original,

    b=(T/m)(x−y)² Z,
    0≤b<E_rel,
    F(delta) ≥ E_rel²/(E_rel−b) ≥ E_rel+b.           (AM.1)

Cette borne reste valide lorsque r fH n'est pas entier. Si r fH est
entier, E_rel est exactement l'énergie optimale du profil identique
original. Lorsque x≠y, chaque profil minimal avec des comptes j_t
différents de r fH a une énergie STRICTEMENT supérieure à cette valeur.

La preuve utilise les comptes entiers des cellules, une projection
orthogonale des potentiels et la dualité faible. Elle ne suppose pas que
l'équilibrage des modes préserve l'énergie. Elle ne donne pas l'énergie
exacte des profils asymétriques.

## 2. Référence échangeable, même sans divisibilité originale

Dilater (m,r) en (Tm,Tr), en gardant T,q. Les degrés relaxés, les fractions,
les pentes CP et p=r/m sont inchangés ; chaque masse de couche est
multipliée par T. Dans CHAQUE mode du clone, placer Tr fH hauts marqués et
Tl fL bas marqués. Ces nombres sont entiers par CP. Le profil eta ainsi
obtenu est identique dans tous les modes et de moyenne nulle par type.

Par EP, il possède un potentiel optimal rationnel de la forme

    h_clone=x eta_H+y eta_L,
    E_rel=F_(Tm,Tr)(eta)/T.

La direction commune de contraste de types a été retirée comme dans EP.
Les catégories absentes omettent simplement leur contraste. Les constantes
de mode sont nulles pour ce potentiel. E_rel>0, puisque N0>0.

Pour chaque couche active j, de masse M_k=m−h_IG ou M_(k+1)=h_IG, poser

    mu_j=(j fH,(T−j)fL),
    V_j(x,y)=min E[(x(i−mu_H)+y(v−mu_L))²],

où la loi est portée par la grille EXACTE
{0,…,j}×{0,…,T−j}, de moyenne mu_j. Le dual EP du clone, divisé par T,
est

    Phi(x,y)=2(N_H x+N_L y)−T(N_H x²+N_L y²)
                        +Σ_j M_j V_j(x,y).          (AM.2)

Au potentiel optimal choisi, l'optimisation de son échelle réelle donne

    N_H x+N_L y
      =T(N_H x²+N_L y²)−Σ_j M_j V_j(x,y)
      =E_rel.                                       (AM.3)

En effet Phi(tx,ty)=2tA−t²B, et t=1 est un maximum ; donc A=B et la
valeur vaut A. La formule traite aussi un optimum sur une frontière de
secteurs : V_j est homogène de degré2 et aucune dérivée angulaire n'est
utilisée.

Si r fH et l fL sont entiers dans le système original, eta est son clone
identique. L'identité exacte de quotient RP.4 donne alors
E_rel=F_m(delta_id). Sans ces intégralités, E_rel demeure une référence
rationnelle calculable, et non un profil déclaré réalisable à m états.

## 3. Un potentiel admissible pour chaque profil asymétrique

Fixer un profil minimal original quelconque. Avant projection, prendre
g_v=x delta_v en haut et y delta_v en bas. Les totaux hauts et bas par
mode valent z_t et −z_t ; la moyenne de g dans ce mode est donc

    c_t=(x−y)z_t/m,       Σ_t c_t=0.

Poser h_v=g_v−c_t pour tout sommet du mode t. Alors h∈U. Puisque delta
est de somme nulle par mode et que ses normes par type sont N_H,N_L,

    delta·h=N_H x+N_L y=E_rel,
    ||h||²=N_H x²+N_L y²−(x−y)²Z/m.                (AM.4)

La projection retire un carré de norme ; il ne s'agit pas d'un mélange
de profils et elle ne modifie aucune charge CP.

Dans une cellule de couche j, soient i et v ses nombres de hauts et bas
marqués. Comme Σ_t c_t=0, la somme du potentiel vaut exactement

    S_e(h)=x(i−j fH)+y(v−(T−j)fL).                  (AM.5)

Pour TOUT couplage original B, les marges séparées impliquent que la loi
normalisée de ces comptes a moyenne mu_j. En effet, un sommet haut a
degré M_j j/(Tr) dans cette couche, et le nombre TOTAL de hauts marqués
sur tous les modes est Tr fH. D'où E i=j fH. Le calcul bas donne
E v=(T−j)fL. Les états de catégories absentes n'apportent aucune masse.

Cette loi réelle peut avoir un support restreint par les catégories
disponibles dans chaque mode. La minimisation sur la grille complète
reste donc une borne inférieure valable :

    Σ_e B_e S_e(h)² ≥ Σ_j M_j V_j(x,y).             (AM.6)

Comme chaque degré total vaut1,

    h'L_Bh=T||h||²−Σ_e B_e S_e(h)² ≤ E_rel−b.      (AM.7)

Le membre droit est strictement positif : h∈U et delta·h=E_rel>0 forcent
h≠0 ; appliquer AM.7 au B0 positif sur U donne E_rel−b>0.

Pour tout réel t, la dualité faible donne alors

    F(delta)≥2tE_rel−t²(E_rel−b).

Prendre t=E_rel/(E_rel−b) prouve AM.1. La seconde inégalité vient de
E_rel²/(E_rel−b)=E_rel+b+b²/(E_rel−b).

## 4. Quand la séparation est strictement positive

Si r fH est entier et x≠y, tout profil minimal asymétrique a Z>0 et
AM.1 donne F(delta)>F(delta_id). Cela force des comptes modaux identiques
parmi les minimiseurs minimaux, sans prétendre que le couplage optimal
soit unique.

Un critère suffisant ne nécessite pas de lire les coefficients du
potentiel : si E_rel>g(N0), où g(N)=N²/(TN−D) est la borne AC, alors
TOUT potentiel EP optimal a x≠y. Sur la droite x=y=s, on a

    Σ_j M_j V_j(s,s)=s²D,
    max_s Phi(s,s)=g(N0).                            (AM.8)

Pour justifier la première identité, la moyenne mu_j appartient au
rectangle intersecté par floor(mu_H+mu_L)≤i+v≤ceil(mu_H+mu_L).
Ce polygone possède des sommets entiers : ses contraintes sont les
bornes entières de coordonnées et deux diagonales de somme entière.
La moyenne est donc une combinaison de points de grille dont les
sommes sont les deux voisins de sa moyenne, ce qui atteint exactement
la variance arithmétique. Les bords ou une grille univariée se traitent
de la même façon.

Sans divisibilité, tout profil minimal vérifie
Z≥T eta(1−eta), eta={r fH}. Ainsi AM.1 fournit aussi une borne uniforme
rationnelle plus forte que E_rel dès que x≠y et eta≠0. Elle n'affirme
pas que cette borne soit atteinte par le profil équilibré : il faudrait
à la fois relever les lois de moments optimales et satisfaire l'équation
image L_B h*=delta.

La preuve PB distincte de root et Claude, dans
`population_balancing_global.md`, établit qu'un optimum global peut être
choisi minimal avec comptes équilibrés. AM appliquée à ce seul profil
donne donc désormais la borne GLOBALE

    E_global ≥ E_rel²/(E_rel−b_min),
    b_min=(T²/m)(x−y)² eta(1−eta).                   (AM.8b)

Cette conséquence utilise PB comme prémisse analytique séparée. Les deux
clôtures et unicités du paragraphe suivant restent indépendantes de PB :
elles utilisent les exclusions GN déjà gelées et toutes leurs listes.

## 5. Deux classes désormais globales, avec unicité d'orbite

Les références exactes gelées de boucle 27 donnent :

| Classe CP, T=3 | (x,y) | E_rel | Coefficient de Z dans b |
|---|---|---:|---:|
| m15,r6,q4 mod9 | (44/107,42/107) | 288/107 | 4/57245 |
| m33,r12,q29 mod42 | (95340/247501,95445/247501) | 1567500/247501 | 11025/673824195011 |

Les dix listes minimales complètes sont celles du lot27. Pour m15 :
(0,3,3),(1,2,3),(2,2,2), avec Z=6,2,0. Pour m33 :

    (6,12,12), (7,11,12), (8,10,12), (8,11,11),
    (9,9,12), (9,10,11), (10,10,10),
    Z=24,14,8,6,6,2,0, respectivement.

La pénalité est strictement positive dans les huit profils asymétriques.
Les valeurs N0,D et les seuils GN déjà gelés sont

    m15 : N0=20/3,  D=94/27,   g(N0+2)=507/152>288/107,
    m33 : N0=115/7, D=1961/294, g(N0+2)=99846/14293>1567500/247501.

GN exclut TOUS les profils de norme>N0, pas seulement ceux du rayon UR.
AM exclut tous les autres profils minimaux. On obtient donc exactement

    m15 : E_global=288/107,          C_s=3888/334375,
    m33 : E_global=1567500/247501,   C_s=41895000/3623662141. (AM.9)

Dans chaque classe, le profil globalement minimisant possède une UNIQUE
orbite sous les permutations des modes et les permutations internes de
chaque type : respectivement comptes (2,2,2) et (10,10,10). C'est une
unicité de PROFIL ; aucune unicité du couplage optimal ni des réalisateurs
entiers à q fini n'est annoncée. CP réalise les références au-delà de son
seuil, comme dans les graines déjà gelées du lot27.

Cette clôture utilise une comparaison structurelle commune, et non le
calcul séparé des huit énergies asymétriques. RP fournit indépendamment
l'existence d'un optimum identique dans toute classe à r fH entier,
pour tous les horizons. AM ajoute ici une séparation stricte et l'unicité
d'orbite grâce à GN.

## 6. Certificats et limites

Le générateur `experiments/round28_profiles/build.py` lit seulement les
deux certificats EP gelés et extrait leurs plans duaux de moments
ell_j(i,v)≤[x(i−mu_H)+y(v−mu_L)]². Aucun solveur d'optimisation de profils
asymétriques n'est exécuté. Pour chaque profil, le potentiel projeté de
§3 est multiplié par t=E_rel/(E_rel−b). Le dual par sommet/couche est

    Y_(j,tau)=T h_tau²−t²[ell_(j,0)/T
                +ell_(j,H) I_haut_marqué+ell_(j,L) I_bas_marqué].

Sa somme dans une cellule majore h'L_eh. Les marges donnent
Σ Y·marges=t²(E_rel−b), et le dual énergétique vaut AM.1.

Le checker indépendant n'importe ni générateur, ni solveur, ni ancien
checker. Il reconstruit les catégories et TOUTES les cellules comprimées
de chaque profil ; vérifie 383 inégalités duales, les 96 cellules primales
des deux références, les dix listes minimales, GN, AM.9 et les coefficients.
Dix altérations invalides sont rejetées. La reproduction garde les
commandes, empreintes et résultats déterministes, sans modifier les
archives anciennes.

Il faut préserver le domaine « profils minimaux » de la nouvelle borne.
Les plans de grille ne sont pas automatiquement valables sur Z² entier
non borné. Par exemple m15,couche1 possède

    ell(i,v)=(576−176i−252v)/11449,
    coût=[(44/107)(i−1/3)+(42/107)(v−2/9)]².

Au point entier hors grille (21,−22), le coût vaut 576/11449 tandis que
ell vaut 2424/11449. Cette extension naïve est donc fausse. L'exclusion
des normes supérieures dans AM.9 vient bien de GN ; on ne l'infère pas de
ces plans bornés. Le raisonnement ne prouve pas la rationalité générale
des énergies de profils asymétriques ni celle de toutes les classes IG.
Le témoin hors grille est conservé et recalculé dans le certificat.
