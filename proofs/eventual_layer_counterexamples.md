# Revue contradictoire : couches dominantes et confinement éventuel

10 octobre 2026, boucle quinze, base `41816fc`. Preuve analytique et
relecture interne ; aucune expérience numérique, formalisation compilée
ou priorité établie. Cette note complète
[GH](general_horizon_integer_margins.md), la
[construction EC](eventual_layer_construction.md) et la
[preuve de structure ES](eventual_integer_structure.md), sans modifier
leur périmètre. Aucun contre-exemple à ES n'a été trouvé ; deux extensions
abusives de ses arguments sont explicitement réfutées ci-dessous.

## 1. Contrat et paramètres fixés

On conserve le contrat robuste : UN encodeur lit une préparation parmi n
labels une seule fois et transmet un état parmi m ; UN transducteur sert
TOUTES les préparations et politiques adaptatives. L'action précède
l'observation, l'interface est i+u modulo n, le temps est externe et les
m états comptent toute mémoire persistante avant et après chaque émission.
Aucune graine ou préparation persistante extérieure n'est fournie.
La forme normale représente les T partitions par un tenseur entier A de
format m^T et de masse n. Son succès vaut nu(A)^(-T), avec la norme
multilinéaire lT de GH.1 ; l'erreur TV minimax vaut un moins ce succès.

Fixer m>=2, T>=2 et 1<=r<m. Poser

    l=m-r, n=mq+r, alpha=r/m, theta=T alpha,
    k=floor(theta), beta=theta-k dans [0,1).

Ici beta est la PARTIE FRACTIONNAIRE de theta ; la quantité appelée beta
dans EC.5 est m fois celle-ci. Toutes les constantes asymptotiques de
cette note peuvent dépendre de m,T,r. Aucune borne uniforme en T n'est
annoncée.

## 2. Stabilisation et couche dominante intérieure

La moyenne exacte du nombre de coordonnées hautes est

    T r(q+1)/(mq+r)=theta+T r l/[m(mq+r)].             (EL.1)

Le dernier terme est strictement positif et tend vers zéro. Pour q assez
grand, le plancher de cette moyenne vaut donc k, y compris lorsque theta
est entier. Les masses de GH deviennent

    a=m(1-beta)q+a_0, b=m beta q+b_0,
    b_0=r(T-k), a_0=r(k+1-T).                         (EL.2)

Si beta>0, les deux masses sont de l'ordre q. Si beta=0, seule a est de
l'ordre q, tandis que b=r(T-k)>0 reste constant. Il serait donc incorrect
d'exiger que les deux couches aient chacune une masse proportionnelle à q.

Pour T>=3, il existe toujours une couche DOMINANTE intérieure j, de masse
proportionnelle à q, avec 1<=j<=T-1. Si beta=0, prendre j=k ; theta est
alors un entier strictement entre 0 et T. Si beta>0 et k=0, prendre j=1 ;
si k=T-1, prendre j=T-1 ; sinon j=k convient. Dans le tenseur C_* uniforme
par couche, chaque cellule de cette couche dominante a donc poids >=c q
pour une constante c>0 et q assez grand.

## 3. Connexité, tous les états compris

Les sommets sont les mT couples (mode,état). Deux sommets sont adjacents
s'ils figurent ensemble dans une cellule. Pour la couche COMPLETE j,
1<=j<=T-1, chaque état bas du mode s est adjacent à chaque état haut du
mode t!=s : on choisit les j-1 autres modes hauts parmi les T-2 modes
restants. Cette possibilité inclut j=1 et j=T-1.

Pour T>=3, ces seules arêtes croisées rendent déjà le graphe connexe :

- deux sommets bas de modes distincts ont un voisin haut commun dans un
  troisième mode ; deux sommets bas du même mode ont un voisin haut dans
  n'importe quel autre mode ;
- les mêmes chemins fonctionnent entre deux sommets hauts ;
- un bas et un haut de modes distincts sont directement adjacents ; pour
  un bas et un haut du même mode t, choisir deux autres modes s,h et le
  chemin bas_t, haut_s, bas_h, haut_t.

Chaque groupe contient au moins un état. Ces chemins fonctionnent pour
TOUTES les multiplicités l,r, y compris l=1 ou r=1, et pour tous les
états individuels dans un groupe. La connexité n'est donc pas seulement
celle d'un quotient où chaque groupe aurait été remplacé par un sommet.

Au point uniforme p_(t,i)=1/m des coordonnées probabilistes, la dérivée
seconde d'un monôme le long d'une direction delta est

    d²/ds² [prod_t(1/m+s delta_(t,i_t))]^(1/T)|_(s=0)
      =-m/T² sum_(s<t)(delta_(s,i_s)-delta_(t,i_t))².  (EL.3)

Sur une couche complète connexe, le noyau de la somme de ces formes
quadratiques est constitué des vecteurs constants sur tous les sommets.
Les contraintes tangentes sum_i delta_(t,i)=0 pour chaque mode ne
contiennent aucune telle direction non nulle. La courbure est donc
strictement négative sur l'espace tangent. EC.14–18 en donnent une
version quantitative GLOBALE, jusqu'au bord des simplexes, en utilisant
les rapports p/p_* ; une simple affirmation locale sur la Hessienne
n'aurait pas suffi à borner tous les maximiseurs.

### Exception réelle à deux tours

Pour T=2 et r=m/2, la seule couche dominante j=1 a DEUX composantes :
bas_1–haut_2 et haut_1–bas_2. Par exemple, m=2 donne exactement deux
arêtes disjointes. La direction constante +1 sur la première composante
et -1 sur la seconde est tangente à chaque simplex et annule EL.3. Cela
réfute l'affirmation sans exception « la couche dominante est connexe ».

Ce n'est pas un contre-exemple au théorème éventuel : ici l=r=m/2,
a=mq,b=r, et les deux conditions GH.5 sont m|mq. L'optimum GH est donc
atteint par un tenseur entier pour TOUT q>=1. La courbure n'est pas
nécessaire dans cette branche.

Pour T=2 et r!=m/2, les deux couches dominantes sont 0/1 ou 1/2. Leur
réunion est connexe : la couche0 relie tous les bas entre les deux modes,
puis la couche1 y rattache tous les hauts ; le cas1/2 est symétrique.
La réunion, et non chaque couche séparément, donne la courbure nécessaire.

## 4. Coût exact d'une cellule extérieure

Pour z>1 et 0<=j<=T entier, définir le défaut à la sécante centrale

    D_j(z)=z^j-z^k-(j-k)(z^(k+1)-z^k).                (EL.4)

On a D_k=D_(k+1)=0 et

    D_(j+1)-D_j=(z-1)(z^j-z^k).                      (EL.5)

Le premier défaut au-dessus vaut z^k(z-1)², lorsqu'il existe ; le premier
en dessous vaut z^(k-1)(z-1)², lorsqu'il existe. EL.5 montre ensuite la
croissance des défauts quand on s'éloigne de ces deux couches. Ainsi

    D_j(z)>=(z-1)² pour j hors de {k,k+1}.            (EL.6)

Cette minoration est exacte et inclut les frontières k=0 et k=T-1 : on
emploie seulement le côté extérieur existant. Aucun développement limité
avec un reste non contrôlé n'est utilisé dans cette étape.

Soit A quelconque dont la masse est n et dont le nombre total d'incidences
hautes est T r(q+1). Il n'est pas nécessaire que ses marges individuelles
soient équilibrées. Si N_j est sa masse dans la couche j, l'évaluation
au vecteur de GH de rapport z_q donne exactement

    F_A(p_*)=lambda_q+
      sum_j N_j D_j(z_q)/(l+r z_q^T).                (EL.7)

Elle est inférieure ou égale à nu(A). Si A est entier et possède une
cellule extérieure positive, sa masse extérieure est au moins un, d'où

    nu(A)>=lambda_q+(z_q-1)²/(l+r z_q^T).             (EL.8)

Cette implication n'impose ni symétrie, ni connexité, ni positivité des
autres cellules. Elle est applicable dans ES après que les sommes de
groupes ont été obtenues, avant l'équilibre individuel.

## 5. Paramètre spectral : asymptotique positive et coût uniforme

Poser

    V=(1-beta)k(T-k)+beta(k+1)(T-k-1)
      =T² alpha(1-alpha)-beta(1-beta),
    c_0=T alpha(1-alpha).                            (EL.9)

La quantité V est strictement positive : elle est la moyenne de j(T-j)
sur les couches dominantes, et au moins l'une d'elles est intérieure.
Cette justification couvre également T=2. Ecrire l'objectif scalaire GH
sous la forme f_q(z)=q g(z)+h(z), où

    g(z)=m[(1-beta)z^k+beta z^(k+1)]/(l+r z^T),
    h(z)=(a_0 z^k+b_0 z^(k+1))/(l+r z^T).

Un calcul direct donne

    g(1)=1, g'(1)=0, g''(1)=-V,
    h(1)=alpha, h'(1)=c_0.                           (EL.10)

Pour vérifier le signe de g'', on peut poser z=exp(t). Le numérateur
normalisé est E exp(tJ), où J vaut k,k+1 et E J=T alpha. Le dénominateur
normalisé est (1-alpha)+alpha exp(Tt). La dérivée seconde du quotient
en t=0 vaut E J²-T² alpha=-E[J(T-J)]=-V ; sa dérivée première étant
nulle, il s'agit aussi de g''(1).

Pour une constante A fixée, Taylor dans un voisinage fixe de1 donne

    f'_q(1+A/q)=c_0-V A+O(1/q).                      (EL.11)

Aux deux valeurs A=c_0/(2V) et A=2c_0/V, les signes sont respectivement
positif et négatif pour q assez grand. L'unicité de la racine stationnaire
positive de GH l'encadre entre ces deux points. En réinjectant cet
encadrement dans EL.11, on obtient

    q(z_q-1) -> c=c_0/V>0,
    lambda_q=q+alpha+c_0²/(2Vq)+O(1/q²).             (EL.12)

Le second développement suit de f_q=qg+h et du premier, amélioré en
z_q-1=c/q+O(q^-2) par le même Taylor, uniforme pour A dans l'intervalle
compact précédent. Tous les restes sont uniformes pour q assez grand
avec m,T,r FIXES. En particulier,

    q² (z_q-1)²/(l+r z_q^T) -> c²/m>0.               (EL.13)

Chaque unité entière extérieure coûte donc au moins c_out/q² pour une
constante c_out>0. Face à EC, qui réalise un écart <=C/q³, cette pénalité
exclut les cellules extérieures de tous les minimiseurs ayant les bonnes
sommes de groupes, pour q assez grand. L'obtention de ces sommes à partir
de concurrents arbitraires relève de ES, pas de ce seul lemme.

## 6. Pourquoi l'horizon doit rester fixé

Une extension uniforme de la stabilisation ou du coût EL.13 est fausse.
Prendre m=2,r=1,n=2q+1 et T=2q+1. Alors

    floor(Tr/m)=q, mais floor[Tr(q+1)/n]=q+1.

Les couches prédites par le plancher de la limite à T fixé ne sont donc
pas les bonnes. Ici b=0 dans les définitions GH exactes et

    z_q=((q+1)/q)^(1/(2q+1)).

On a z_q-1 asymptotique à 1/(2q²), donc q(z_q-1)->0. La quantité du
membre gauche de EL.13 tend maintenant vers zéro, et le coût élémentaire
est de l'ordre q^-4. Cela réfute la borne c_out/q² avec une constante
positive indépendante de l'horizon. Ce n'est pas une réfutation d'ES,
dont les quantificateurs fixent explicitement T avant q.

## 7. Profils de degrés de couche : finitude uniforme

**Corollaire EL.1.** Fixer m,T,r comme ci-dessus. Il existe Q et D finis,
ne dépendant que de ces paramètres, tels que pour chaque q>=Q et CHAQUE
minimiseur entier A, après orientation bas/haut donnée par ES, les degrés
de chaque couche à chaque sommet diffèrent d'au plus D de ceux de GH.
Les profils CENTRES de ces degrés appartiennent à un ensemble fini
indépendant de q. Cela ne borne pas le nombre de tenseurs réalisant un
profil et ne classe pas leurs normes respectives.

Preuve. ES donne le support central et les marges exactes. Au point p_*,
F_A(p_*)=lambda_q. Si delta_v est l'écart du degré de couche k, celui de
couche k+1 vaut -delta_v et |delta_v|<=q+1. Le gradient résiduel est

    g_v=(1-z_q)z_q^(k-T sigma_v)delta_v/T,            (EL.14)

avec sigma_v=0 en bas et1 en haut. Les identités d'Euler par mode donnent
sum_i p*_(t,i)g_(t,i)=0. Ainsi la dérivée dans la direction tangente
h_v=e_i-p*_t d'un seul mode est EXACTEMENT g_v.

Pour q assez grand, EC donne z_q-1<1/q et z_q^T<2, d'où |g_v|<=4/T.
Toutes les coordonnées de p_* sont au moins 1/(2m). Sur un segment
|s|<=1/(4m) dans la direction h_v, elles restent donc dans un compact
intérieur indépendant de q, et ||h_v||_infty<=1. Les dérivées secondes
de chaque monôme y sont uniformément bornées. Comme sum_e A_e=n=O(q),
il existe H>=1, indépendant de A,q,v, tel que

    |d²/ds² F_A(p_*+s h_v)|<=Hq.                    (EL.15)

Choisir s=g_v/(Hq). La borne préalable |g_v|<=4/T assure que ce segment
est admissible pour tout q assez grand ; il n'y a pas d'hypothèse cachée
selon laquelle le gradient serait déjà petit. Taylor donne

    nu(A)-lambda_q >= g_v²/(2Hq).

EC impose nu(A)-lambda_q<=C/q³, donc |g_v|<=sqrt(2HC)/q. Enfin EL.12 et
z_q^(k-T sigma_v)->1 montrent que q(z_q-1)z_q^(k-T sigma_v) est minoré
par une constante positive uniforme. EL.14 implique |delta_v|<=D.

Pour la finitude, les degrés GH de couche k sont

    d*_(bas)=(T-k)a/(Tl), d*_(haut)=ka/(Tr).

Une fois k stabilisé, a est une fonction affine entière de q. Tous les
delta_v appartiennent donc au réseau (1/L)Z, où L=lcm(Tl,Tr), et à
l'intervalle [-D,D]. Il n'existe qu'un nombre fini de vecteurs possibles
sur les mT sommets ; les autres degrés de couche s'en déduisent. Les
profils ABSOLUS croissent avec q ; seule cette liste de profils centrés
est indépendante de q. Le cas exact T=2,r=m/2 est inclus avec delta=0
par la classification GH.

## 8. Revue des deux preuves complémentaires

EC a été relu intégralement : les planchers cellule par cellule laissent
des déficits entiers uniformes par groupe ; le compteur cyclique doit
continuer entre les deux couches, ce que fait la construction. Son total
est T r d_R et les affectations d'états donnent les marges exactement.
Les cas résidu nul, k=0 et k=T-1 sont couverts. Le calcul de EC.19 donne
bien 64 M m² N²(N-1)R²/q³ avec ses notations.

ES a été relu intégralement : le power mean donne des écarts de marges
bornés ; le lissage appartient alors à un ensemble fini indépendant de q.
Un mélange haut/bas perd un ordre q^-1 en norme, incompatible avec EC.
Si les groupes sont préservés, EL.8 force le support. Enfin un bas de
degré au moins q+1 ou un haut de degré au plus q donne un gradient tangent
séparé de zéro ; une perturbation d'ordre q^-1 apporte un gain d'ordre
q^-1, également incompatible avec EC. Aucun défaut n'a été identifié
dans cette relecture interne ; ce constat n'est pas une formalisation
compilée ni une évaluation de priorité.

Les constantes de EC sont explicites mais très grossières ; ES ne fournit
pas ici un seuil minimal. Rien ne classe encore tous les minimiseurs à
l'intérieur des couches générales, ni leurs écarts asymptotiques exacts.
