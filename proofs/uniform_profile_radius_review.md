# Revue du rayon uniforme des profils IG

Boucle25, 10 octobre2026. Revue analytique indépendante, sans grille,
optimiseur, nouvelle délégation ni modification d'un lot gelé. Aucune
nouveauté historique ni formalisation compilée revendiquée.

**Conclusion : proposition correcte pour T≥3.** Le profil d'arrondi proposé
est CP admissible dans chaque classe éventuelle, y compris aux pentes0et1.
Le spectre, l'énergie E0 et le rayon annoncés sont corrects. Le comptage
O_T(m^(T−1)) porte sur les profils BR à permutations internes près, dans
UNE classe arithmétique, avec T fixé. Il ne compte pas tous les profils
étiquetés avant BR. Le cas T=2 doit rester séparé.

On obtient même un renforcement : E0 est le MINIMUM EXACT de
E(B0,delta) sur tous les profils CP de la classe, et pas seulement l'énergie
d'un concurrent. Cela n'identifie pas min_(B,delta) E(B,delta) à E0.

## 1. Contrat conservé et notations

Conserver P,U,L_B et les quantificateurs d'IG/CP : UN encodeur et UN
transducteur pour TOUTES les préparations et politiques adaptatives,
label lu seulement à l'initialisation, action avant observation,
m états comptant toute mémoire persistante, temps externe, aucune graine
persistante extérieure. m,T,r sont fixés ; q tend vers l'infini dans une
classe modulo P_deg. Les marges de CHAQUE couche sont imposées.

Supposer m≥2,0<r<m,T≥3. Poser

    l=m−r, p=r/m, sigma²=p(1−p)=lr/m²,
    k=floor(Tp), beta=Tp−k=h/m, tau=beta(1−beta),
    alpha=(tau/(T sigma²)−1)/(T−1).

B0 est uniforme dans chaque couche centrale, de masses m−h et h.
La loi auxiliaire nu(e)=B0_e/m sert uniquement à calculer une forme
quadratique ; elle ne modifie pas les mémoires du modèle opérationnel.

## 2. Spectre exact sur U

Sous nu, les indicateurs hauts Y_1,...,Y_T sont échangeables, avec

    H=sum_t Y_t ∈{k,k+1}, E H=Tp, Var H=tau,
    E Y_t=p, Var Y_t=sigma²,
    Cov(Y_s,Y_t)=alpha sigma²  (s≠t).

Conditionnellement aux types Y, les états des modes sont indépendants et
uniformes dans leur bloc bas/haut. Comme B0 a toutes ses marges égales à1,
chaque état d'un mode a probabilité1/m sous nu.

Pour toute variable entière de moyenne k+beta, sa variance est au moins
tau : appliquer E[(H−k)(H−k−1)]≥0. Une binomiale de paramètres T,p a
variance T sigma² ; donc tau≤T sigma². Avec tau≥0, cela donne

    −1/(T−1)≤alpha≤0.                                  (UR.1)

Définir g_i=1_(i haut)−p, de somme nulle et norme carrée
||g||²=m sigma²=lr/m. L'espace U se décompose orthogonalement en :

- V : somme nulle dans chaque bloc (mode,type), dimension T(m−2) ;
- les contrastes x_(t,i)=a_t g_i, de dimension T.

Pour x∈V, les moyennes conditionnelles par type sont nulles. Les termes
croisés entre modes disparaissent, ainsi que ceux avec les contrastes.
L'identité x^t L_B0 x=T||x||²−m E_nu[(sum_t x_(t,i_t))²] donne

    L_B0|V=(T−1)I.

Sur les coefficients a des contrastes, cette même identité donne

    L_B0=(T−1+alpha)I−alpha J.

Il en résulte exactement :

| Sous-espace | Multiplicité | Valeur propre |
|---|---:|---:|
| V | T(m−2) | T−1 |
| contraste commun z0=(g,...,g) | 1 | (T−1)(1−alpha) |
| contrastes avec sum_t a_t=0 | T−1 | T−1+alpha |

Les multiplicités somment à T(m−1)=dim U. Pour T≥3,

    lambda_min(L_B0|U)≥T(T−2)/(T−1)>0.                 (UR.2)

Ainsi B0 donne une énergie finie pour tout profil de U. Si un bloc a
taille1, son espace de variations internes est simplement de dimension0.
Si m=2, tout V disparaît ; les deux espaces de contrastes restent valides.
Aucun dénominateur l,r,sigma² n'est nul.

## 3. Énergie de B0 pour tout profil CP

Pour un profil CP, poser z_t=sum_(i haut) delta_(t,i). Le centrage par mode
et le centrage haut total donnent

    delta·z0=sum_t z_t=0.

Sa projection sur les contrastes a donc uniquement la valeur propre
T−1+alpha. La norme carrée de cette projection vaut

    W(delta)=1/(m sigma²) sum_t z_t²
            =m/(lr) sum_t z_t²,   0≤W(delta)≤N=||delta||².

Le spectre fournit l'identité exacte, valable pour TOUT profil CP :

    E(B0,delta)=(N−W(delta))/(T−1)
               +W(delta)/(T−1+alpha).                 (UR.3)

La conservation des marges par couche reste indispensable à la définition
de B0 et au centrage haut CP ; on ne remplace pas P par le polytope des
seules marges totales.

## 4. Existence de l'arrondi minimal et équilibre modal

Fixer une classe. Écrire fL=frac(d*_L), fH=frac(d*_H), puis

    K=l fL+r fH ∈Z, A=r fH, T A∈Z.

Ces intégralités suivent respectivement de l d*_L+r d*_H=a(q) entier et
de Tr d*_H=k a(q) entier. Poser b=floor A, theta=frac A et c=T theta∈Z.
Choisir c modes avec j_t=b+1 sommets hauts arrondis vers le haut et
T−c modes avec j_t=b. Leur somme vaut T A.

Le nombre bas de plafonds dans le mode t est K−j_t. Les choix sont
possibles car

    max(0,K−l)≤j_t≤min(r,K).

En effet A∈[0,r), K−A=l fL∈[0,l), et les extrémités de l'intervalle
admissible sont entières. Si theta>0, floor A et ceil A appartiennent à
cet intervalle ; si theta=0, A lui-même y appartient. La construction
satisfait donc le centrage de chaque mode et le centrage haut total.
Elle produit un profil delta0 utilisant les deux arrondis voisins, avec

    N0=T[l fL(1−fL)+r fH(1−fH)],
    W0=m/(lr) T theta(1−theta).                         (UR.4)

Il reste à vérifier les contraintes CP persistantes ; elles ne sont pas
automatiques pour un profil arbitraire, mais passent pour celui-ci.

## 5. Pentes0et1 : vérification complète

Les pentes et constantes de CP sont

    uL=(T−k)(m−h)/(Tl), uH=k(m−h)/(Tr),
    vL=r(T−k)(k+1−T)/(Tl), vH=k(k+1−T)/T.

uL>0 toujours ; uH=0 exactement lorsque k=0. De plus

    1−uL=(T−k−1)h/(Tl), 1−uH=(k+1)h/(Tr).

Les seuls cas à examiner sont donc les suivants.

**k=0.** Alors uH=vH=fH=0. La construction a A=j_t=0 et delta haut=0.
La contrainte persistante vH+delta≥0 est satisfaite.

**k=T−1, h>0.** Alors uL=1,vL=fL=0. K=A est entier ; tous les j_t=A,
et K−j_t=0. Les charges basses sont nulles et vérifient delta bas≤0,
exactement la contrainte complémentaire persistante.

**h=0.** Alors uL=uH=1 et d*_L=d*_H=q−gamma, où

    gamma=k(T−k−1)/T≥0.

Les contraintes CP sont delta bas≤gamma et delta haut≤1+gamma.
Si gamma est entier, fL=fH=0 et la construction donne delta0=0.
Sinon, fL=fH=1−frac(gamma) et la plus grande charge arrondie vaut
1−fL=frac(gamma)≤gamma. Les deux bornes persistantes sont donc satisfaites.
Cela couvre aussi k=T−1,h=0, où gamma=0.

Toutes les autres bornes ont une pente strictement positive dans le sens
favorable et sont satisfaites pour q assez grand, avec le seuil explicite
CP.5. L'intégralité est constante dans la classe. CP construit donc un
tenseur entier pour delta0 à CHAQUE q de cette classe au-dessus du seuil.
Aucune réalisation à q=s, éventuellement trop petit, n'est supposée.

## 6. Minimum exact à B0 et rayon global

Pour tout profil CP, écrire delta_v=n_v−f_type(v), n_v entier. Les sommes
CP impliquent

    N−N0=sum_v n_v(n_v−1)≥0.

Par ailleurs z_t appartient au réseau Z−A et sa somme est nulle.
L'équilibrage entier des j_t montre

    sum_t z_t²≥T theta(1−theta), donc W(delta)≥W0.

Réécrire (UR.3) sous la forme

    E(B0,delta)=N/(T−1)
      +W(delta)[1/(T−1+alpha)−1/(T−1)].

Les coefficients sont non négatifs par (UR.1). Le profil delta0 atteint
simultanément N0 et W0 ; ainsi

    min_(delta CP) E(B0,delta)=E0
      =(N0−W0)/(T−1)+W0/(T−1+alpha).                  (UR.5)

Cette formule est rationnelle et indépendante du choix des sommets qui
reçoivent les plafonds, à permutations internes près.

Le minimum global e*=min_(delta,B) E(B,delta) vérifie e*≤E0. Tout profil
globalement optimal delta* satisfait N*/T≤e*, par IG.4. Donc

    N*≤T E0≤(T−1)/(T−2) N0
             ≤mT(T−1)/(4(T−2)).                       (UR.6)

La deuxième inégalité suit de W0≤N0 et
T−1+alpha≥T(T−2)/(T−1) ; la dernière de f(1−f)≤1/4.
Si N0=0, la construction donne E0=0 et le rayon impose delta*=0.

Pour relier ceci aux listes D_s initiales d'IG, noter aussi
c=T sigma²/(T² sigma²−tau)≤1/(T−1). Leur ancien rayon
R=2mT(C+1)/c², avec C≥0, contient donc delta0, puisque N0≤mT/4.
La comparaison ne fait pas entrer un concurrent hors du domaine d'IG.

La borne (UR.6) ne prouve pas N*=N0 : les profils de norme supérieure mais
inférieure au nouveau rayon ne sont pas écartés sans argument additionnel.

## 7. Comptage BR précis

BR permet de conserver un minimiseur équilibré dans chaque bloc.
À permutations internes près, ses T totaux hauts entiers H_t le déterminent.
Pour z_t=H_t−r d*_H(s), la somme est nulle, le réseau a pas1, et

    N≥m/(lr)sum_t z_t².

Poser kappa_T=sqrt(T(T−1)/(4(T−2))). Le rayon universel (UR.6) implique

    sum_t z_t²≤kappa_T² lr,
    |z_t|≤kappa_T sqrt(lr)≤kappa_T m/2.

Les T−1 premiers totaux hauts ont donc au plus

    (2 kappa_T sqrt(lr)+1)^(T−1)
      ≤(kappa_T m+1)^(T−1)=O_T(m^(T−1))                (UR.7)

choix ; le dernier est imposé par leur somme. Après reconstruction,
il faut encore filtrer CP et la vraie norme N≤T E0. Trier les modes peut
réduire davantage la liste. L'offset de réseau et les fractions sont fixes
dans la classe ; aucune énumération des q grands n'est nécessaire.

La borne est polynomialement meilleure que FA.6, mais seulement en la
VALEUR NUMÉRIQUE m à T fixé. Elle n'est pas un temps polynomial en log m,
ne compte pas les profils étiquetés avant BR et ne résout pas l'optimisation
continue de chaque profil. Aucun profil irrationnel nouveau n'en découle.

## 8. Revue séparée de `scalar_equality_product.md`

La preuve SE intégrée a également été relue analytiquement, notamment sa
congruence SE.3 et sa famille infinie. Aucun défaut trouvé. Les conclusions
sont correctement restreintes : une condition nécessaire à l'ÉGALITÉ à la
borne de norme ne devient pas une condition nécessaire à l'irrationalité.
La réciproque générale de SE.1 n'est pas affirmée.

### 8.1. Égalité à la borne de norme

Pour T≥2, la borne E≥N/T et N≥N0 donne
Lambda=c²N0/(2mT)≤C_s. Si N0>0 et l'égalité est atteinte, alors N=N0 et
la variance de la somme des charges de cellule est nulle :

    sum_e B_e (sum_(v dans e)delta_v)²=0.

Chaque cellule positive a donc somme0. Réciproquement, cette condition
implique L_B delta=T delta, donc E=N/T même pour B singulier. Pour N0=0,
le profil nul fournit directement l'égalité ; tous les profils optimaux
ont alors N=0. Compacité et atteinte du minimum IG justifient la stricte
inégalité quand aucune égalité n'est possible.

Si h>0, les deux couches ont masse positive. La présence d'une somme0
impose l'intégralité de

    (T−k)fL+k fH,   (T−k−1)fL+(k+1)fH.

Leur différence est fH−fL∈Z. Comme fL,fH∈[0,1), on a fL=fH=f, puis
Tf∈Z. L'argument ne prouve que la nécessité pour C_s=Lambda ; il ne
compare pas une constante strictement supérieure à Lambda à Q.

### 8.2. Construction produit et CP

Si f∈(0,1) et lf,rf,Tf sont entiers, les quatre catégories
bas/haut × marqué/non marqué sont non vides : leurs tailles lf,l(1−f),
rf,r(1−f) sont des entiers strictement positifs. Les blocs de taille1
ne peuvent donc satisfaire cette hypothèse non triviale ; il n'existe
pas de choix uniforme dans une catégorie vide à traiter subrepticement.

Dans une couche j, choisir indépendamment un j-sous-ensemble de modes
hauts et un Tf-sous-ensemble de modes marqués, puis uniformément un état
de la catégorie obtenue dans chaque mode. Pour un sommet haut marqué,
la probabilité conditionnelle au type haut est f/(rf)=1/r ; celle d'un
haut non marqué est (1−f)/(r(1−f))=1/r. Les mêmes identités valent en bas.
Les marges séparées sont exactement celles de P, et toute cellule a
Tf charges1−f et T−Tf charges−f, donc somme0.

Les centrages CP sont vérifiés dans CHAQUE mode et même séparément dans
chaque type du mode. Pour expliciter la phrase sur les bornes d'arrondi,
les masses centrales a(q),b(q) de CP satisfont les identités

    q−d*_L=(T−k−1)b(q)/(Tl),
    q+1−d*_H=(k+1)b(q)/(Tr).

Dès que a(q),b(q)≥0, les d* sont donc entre0etq+sigma. Arrondir un nombre
compris entre deux bornes entières, vers le bas ou vers le haut, le laisse
entre ces bornes. Cela vérifie aussi directement toutes les contraintes
persistantes u=0ou1. CP fournit une réalisation entière pour chaque q
suffisamment grand dans la classe. N0=Tm f(1−f), d'où exactement

    C_s=c² f(1−f)/2.

La régularisation IG traite les supports déconnectés ; aucune connexité
du couplage produit n'a besoin d'être supposée.

### 8.3. Congruence et famille infinie

Poser r0=2k+1,l0=2T−2k−1,P=l0r0, sous les hypothèses écrites dans SE.
On a gcd(T,l0)=gcd(T,r0)=1 ; donc gcd(T,P)=1. La congruence

    Tq+r0(k+1−T)≡0 mod P

a bien une UNIQUE classe de solutions modulo P. Écrire
Tq+r0(k+1−T)=Pz. La réduction modulo T donne

    l0r0 z≡r0(k+1) mod T,
    l0 z≡k+1 mod T,

où la cancellation de r0 est autorisée par gcd(T,r0)=1. Pour
m=2Td,r=r0d,l=l0d, les degrés indépendants de d sont

    d*_H=k l0 z/T,   d*_L=(T−k)r0 z/T,
    d*_L−d*_H=z.

Leurs fractions communes valent donc exactement
f={k(k+1)/T}. L'hypothèse T ne divise pas k(k+1) assure f∈(0,1).
Le dénominateur de f divise T ; ainsi Tf est entier. Si den(f) divise d,
les produits lf et rf sont eux aussi entiers. Toutes les hypothèses de
la suffisance produit sont vérifiées.

Ici Tp=k+1/2,h=Td>0,beta=1/2,sigma²=P/(4T²), et

    c=P/[T(P−1)],
    C_s=P² f(1−f)/[2T²(P−1)²].

Le dénominateur P−1 ne s'annule pas : r0≥3 et l0≥1 donnent P≥3.
Les paramètres sont effectivement non commensurables, indépendamment de d.

On peut renforcer la remarque sur la période : P_deg=P EXACTEMENT.
En effet uL=(T−k)/l0, uH=k/r0, et

    gcd(T−k,l0)=1, gcd(k,r0)=1,
    gcd(l0,r0)=gcd(2T,r0)=1

(r0 est impair). Les dénominateurs réduits sont donc l0 et r0, premiers
entre eux. La progression SE.3 est une classe CP entière, sans raffinement
caché supplémentaire.

Les deux exemples affichés passent le calcul symbolique :

- T=4,k=1,d=2 : P=15,f=1/2,4q−6≡0 mod15, soit q≡9 ;
  c=15/56 et C_s=225/25088 pour m16,r6 ;
- T=5,k=1,d=5 : P=21,f=2/5,5q−9≡0 mod21, soit q≡6 ;
  c=21/100 et C_s=1323/250000 pour m50,r15.

À T,k admissibles fixés, les multiples positifs de den(f) donnent déjà
une infinité de paramètres d. Les hypothèses ne sont pas vides, comme
les deux exemples le montrent. La preuve établit cette famille rationnelle
exacte ; elle ne classe pas les cas fL=fH qui échouent aux divisibilités
lf,rf,Tf, et n'en déduit aucune condition nécessaire à l'irrationalité.
