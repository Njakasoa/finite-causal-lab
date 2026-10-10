# Rayon universel des profils compétitifs à horizon fixé

Boucle25, 10 octobre2026. Preuve analytique UR ; contrôle rationnel fini
séparé. Aucune nouveauté historique ni formalisation compilée établie.

## 1. Contrat et énoncé

Contrat IG inchangé : un encodeur et un transducteur communs à toutes
préparations et politiques adaptatives, action avant observation i+u mod n,
label accessible seulement à l'initialisation, m états persistants,
horloge externe et aucune graine persistante extérieure. Fixer m,T,r,
avec T≥3 et 0<r<m, puis q→∞ dans une classe CP de période P_deg.
Toutes les mémoires et les deux marges de couche sont celles d'IG/CP.
Le résultat concerne l'énergie limite, pas la norme entière à q fini.

Poser l=m−r, p=r/m, k=floor(Tp), beta=Tp−k, sigma²=p(1−p),

    alpha=[beta(1−beta)/(T sigma²)−1]/(T−1),
    fL={d*_L}, fH={d*_H}, eta={r fH},
    N0=T[l fL(1−fL)+r fH(1−fH)],
    W=mT eta(1−eta)/(lr),
    E0=(N0−W)/(T−1)+W/(T−1+alpha).

**Théorème UR.** Il existe un profil CP d'arrondi de norme N0 et un
couplage rationnel B0 tels que son énergie vaut exactement E0. De plus,
E0=min_delta E(B0,delta), où delta parcourt tous les profils CP éventuels.
Tout profil qui minimise globalement l'énergie IG vérifie

    ||delta||² ≤ T E0 ≤ [(T−1)/(T−2)]N0
                    ≤ mT(T−1)/[4(T−2)].                  (UR.1)

Avec BR, on peut donc calculer le minimum en examinant au plus
O_T(m^(T−1)) profils entiers comprimés, chaque problème continu ayant
au plus4^T variables comme dans FA. L'algorithme exact théorique coûte
O_T(m^(T−1) poly(log m)) opérations binaires, en conservant les outils
d'élimination réelle de FA. Aucun moteur d'élimination n'est exécuté ici.
Il s'agit de la valeur numérique m, et non d'un temps polynomial en log m.

## 2. Le couplage de référence et son spectre exact

Tirer J=k avec probabilité1−beta et J=k+1 avec probabilité beta ; tirer
uniformément un J-sous-ensemble des T modes hauts, puis indépendamment
un sommet uniforme de chaque type choisi. Multiplier cette loi par m.
On obtient B0, de marges totales1 et des deux marges de couche requises.
Les événements de masse nulle sont omis. Ce B0 est rationnel.

Écrire X_t l'indicateur haut. L'échangeabilité donne

    E X_t=p, Var(X_t)=sigma²,
    Cov(X_s,X_t)=[beta(1−beta)−T sigma²]/[T(T−1)]
               =alpha sigma², s≠t.                     (UR.2)

La variance minimale d'une variable entière de moyenne Tp vaut
beta(1−beta), donc elle est au plus celle d'une binomiale(T,p), T sigma².
Ainsi −1/(T−1)≤alpha≤0. Cette inégalité est élémentaire ; elle ne suppose
pas une indépendance des X_t.

L'espace U des potentiels de somme nulle par mode se décompose
orthogonalement en variations internes de somme nulle dans chaque bloc
(mode,type), et contrastes h_(t,v)=A_t(sigma_v−p). Le premier sous-espace
est propre de L_B0 pour la valeur T−1 : tous les termes croisés disparaissent
par moyennage uniforme conditionnel aux types. Sur les contrastes, la norme
est m sigma² ΣA_t² et, par UR.2, la forme quadratique vaut

    m sigma²[(T−1+alpha)ΣA_t²−alpha(ΣA_t)²].             (UR.3)

Les deux autres valeurs propres sont donc (T−1)(1−alpha), sur le contraste
commun A_t constant, et T−1+alpha, sur ΣA_t=0. Pour T≥3, toutes sont au
moins T(T−2)/(T−1)>0. Les blocs de taille1 ont simplement une dimension
interne nulle. Le calcul vaut aussi pour h=0, où alpha=−1/(T−1).

Un profil CP est orthogonal au contraste commun par son total haut nul
et les sommes nulles par mode. Poser z_t=Σ_(v haut dans mode t)delta_v.
Sa projection interbloc a valeur z_t/r en haut et −z_t/l en bas ; sa norme
carrée vaut W_delta=m/(lr)Σz_t². Donc, pour TOUT profil CP,

    E(B0,delta)=(||delta||²−W_delta)/(T−1)
                         +W_delta/(T−1+alpha).          (UR.4)

## 3. Un profil de norme minimale existe toujours

Poser K=l fL+r fH. L'égalité de somme par mode d*=a implique K entier ;
le total haut Tr d*_H=ka implique H=Tr fH entier. Dans chaque mode,
choisir j_t hauts et K−j_t bas arrondis vers le haut. Les contraintes sont

    max(0,K−l)≤j_t≤min(r,K),    Σj_t=H.

La moyenne H/T=r fH appartient à cet intervalle à extrémités entières :
K−r fH=l fL∈[0,l]. On peut donc choisir les j_t parmi floor(r fH) et
ceil(r fH), en nombre imposé par H. Les sommes CP s'annulent exactement.
Les charges valent −f ou1−f ; leur norme est N0, et z_t=j_t−r fH donne
Σz_t²=T eta(1−eta), soit W_delta=W.

Les bornes persistantes de CP sont respectées. Si une pente u=0 ou1,
l'identité d*=u q+v et l'existence du relaxé garantissent 0≤d*≤q+sigma
pour q grand. L'arrondi inférieur ou supérieur d'un nombre compris entre
ces bornes ENTIÈRES reste entre elles. Si f=0, la somme des charges de ce
type force zéro plafond strict : toutes les charges de ce type sont0.
CP assure alors une réalisation entière dans toute la classe au-delà de
son seuil explicite. Il n'est pas supposé que q=s est déjà assez grand.

L'identité N−N0=Σn_v(n_v−1)≥0, avec delta_v=n_v−f_type, montre de plus que
N0 est la norme minimale sur tous les profils CP. L'énergie finie E0 du
concurrent est donnée par UR.4. La borne universelle E(delta)≥N/T implique
UR.1, y compris pour les minimiseurs non équilibrés. Si N0=0, tout est nul.
La restriction à la liste D_s originelle d'IG ne pose aucun problème :
N0≤mT/4 est en dessous de son rayon R_IG (déjà ≥2mT).

Enfin E(B0,delta)=N/(T−1)+W_delta[1/(T−1+alpha)−1/(T−1)].
Les deux coefficients sont non négatifs, N≥N0 et W_delta≥W : les z_t
sont des entiers translatés de somme nulle, dont la norme est minimale
quand les entiers sont les deux voisins de leur moyenne r fH. Notre
profil atteint ces deux minima simultanément. Cela prouve l'optimalité
EXACTE de E0 à B0 fixé, sans la confondre avec min_B E(B,delta).

## 4. Conséquence algorithmique exacte

BR assure l'existence d'un minimiseur équilibré à l'intérieur de chaque
bloc mode/type. Il est déterminé, à permutation interne près, par les T
sommes hautes H_t entières, ou z_t=H_t−r d*_H, avec Σz_t=0. Jensen donne

    Σz_t² ≤ (lr/m)||delta||²
           ≤ lr T(T−1)/[4(T−2)] = O_T(m²).             (UR.5)

Chaque z_t appartient à un réseau translaté de pas1. Il suffit d'énumérer
les T−1 premiers dans un intervalle O_T(m) ; le dernier est imposé, puis
on filtre par CP et UR.1, et on reconstruit les degrés équilibrés BR.
D'où O_T(m^(T−1)) possibilités, avant quotient par permutations des modes.
Les bornes et les coefficients gardent O_T(log m) bits, comme dans FA.
L'épigraphe PSD et l'élimination de FA s'appliquent sans modification.
Ce résultat améliore la borne très grossière FA.6 ; il ne résout pas le
programme continu, n'affirme pas que N=N0 suffit toujours, et ne prouve
pas la rationalité générale des constantes IG.
