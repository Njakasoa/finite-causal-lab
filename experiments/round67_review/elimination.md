# Cinq équations, deux masses : réduction exacte pour56±/57+

Statut : dérivation analytique, identités symboliques contrôlées et
contre-revue root favorable. La réduction seule n'exclut aucun cas ;
le certificat séparé contrôlé dans ce dossier exclut56±/57+.

On reprend IG/CP/PB à T=3, huit catégories présentes, hard strict1000,
hard00 et les supports SC51 numérotés56 ou57. Les conventions d'interface,
de préparation, d'observation et de mémoire sont celles du contrat du dépôt ;
on ne change ici que la représentation du potentiel et des deux transports.
Les deux couches gardent leurs masses indépendantes. Les masses nulles et
les matrices énergétiques singulières restent admises.

## 1. Variables et masses réellement libres

On pose α=a0/l, ρ=b0/r, p=1/l, q=1/r, S=p+q,
αS=α−s p, ρS=ρ+s q, s∈{−1,+1}. Le potentiel brut est

    X V,  V=(1,−a²,a,a,t),  a=z/X=u/X,  t=w/X.

Les bornes nécessaires déjà établies donnent X>0, 1/2≤a<1 et t≥1/2.
On écrit c=3pq b5 et M=9pqS M_physique. Les cinq équations sont donc

    X M V=3S c.

Les paramètres θ et φ désignent des masses, et non des coordonnées RREF
arbitraires : θ=hard cube011 et φ=soft ligne20. Posons
Q=2−2ρ−2αS et ν=4α−Q. Dans l'ordre indiqué, les sept masses hard sont

| Colonne | Masse |
|---|---:|
| cube100 | Q+θ |
| cube010 | 2ρ−θ |
| cube001 | 2αS−θ |
| cube011 | θ |
| ligne00 | 1−ρS−ν+θ |
| ligne10 | ν−θ |
| ligne01 | ρS |

Les masses soft sont les suivantes. Les directions en φ sont les mêmes
pour56 et57 : (0,0,0,+1,−1,−1,+1).

| Colonne56 | Masse56 | Colonne57 | Masse57 |
|---|---:|---|---:|
| cube001 | 2ρS | cube001 | 2−2α |
| cube010 | 2α | cube010 | 2−2ρS |
| cube100 | 2−2α−2ρS | cube011 | −2+2α+2ρS |
| ligne01 | 3−2α−4ρ−2ρS+φ | ligne01 | 1−4ρ+φ |
| ligne10 | 1−αS−φ | ligne10 | 1−αS−φ |
| ligne11 | −3+2α+4ρ+αS+2ρS−φ | ligne11 | −1+4ρ+αS−φ |
| ligne20 | φ | ligne20 | φ |

Ces formules résolvent exactement les six marges de chaque couche.
Le signe57− est déjà exclu par les marges au jalon66 ; ses formules restent
algébriquement valides mais ne lui rendent pas un domaine physique.

## 2. Deux directions normales, trois équations de compatibilité

Écrivons M=M0+θ Dh+φ Ds, où M0 correspond exactement à θ=φ=0.
Avec H=3S(2q−p)>0 et J=3S(2p−q)>0, les sommes catégorielles donnent

    Dh V=H(a²,−1,−a,−a,0),
    Ds V=J(0,0,−a,+a,0).

En effet, la direction hard a pour variation quadratique
−2H(xy+zu), la direction soft −2J z(z−u). Sur la surface utilisée,
leurs gradients sont normaux à V, Va=(0,−2a,1,1,0) et Vt=(0,0,0,0,1).
Le mineur des lignes y,z des deux directions vaut aHJ>0. Leur rang est
donc exactement2, et leur annulateur est exactement
span(V,Va,Vt), de dimension3.

Ainsi l'élimination des deux masses, sans leurs contraintes de signe,
donne seulement les équations radiale et tangentielles déjà attendues.
On ne peut pas obtenir une quatrième égalité indépendante de cette seule
élimination. Cette conclusion n'utilise ni positivité stricte des masses
ni inversibilité de M.

## 3. L'équation w fixe l'échelle et les deux masses

Posons r=M0 V. Les deux directions ont leur composante w nulle. Or

    c_w=p ρS [3(1−ρ)−s q]>0.

Pour s+, ρ≤1−2q donne le crochet≥5q ; pour s−, ρ≤1−q donne le
crochet≥4q. Les populations positives donnent également ρS>0.
L'équation w impose donc r_w>0 et

    X=3S c_w/r_w.

Les équations y et u−z donnent ensuite, sans déterminant de M,

    Nh=c_w r_y−c_y r_w,       θ=Nh/(H c_w),
    Ns=r_w(c_u−c_z)−c_w(r_u−r_z),  φ=Ns/(2aJ c_w).

Tous ces dénominateurs sont strictement positifs sur le domaine physique.
Dans le code, les quatorze masses m=m0+dθ ou m=m0+dφ sont donc représentées
par des numérateurs nécessaires non négatifs :

    hard : H c_w m0+d Nh,
    soft : 2aJ c_w m0+d Ns.

Un dénominateur commun facultatif est Dm=2aHJ c_w. Les champs
`reduced_numerator` et `denominator` conservent les versions plus petites ;
le champ `numerator` utilise Dm. Les contraintes θ≥0 et φ≥0 seules ne
remplacent pas les douze autres masses.

Les bornes X≤1/2, z=u=aX≤1/2 et w=tX≤1/2 deviennent respectivement

    r_w−6S c_w≥0,  r_w−6S a c_w≥0,  r_w−6S t c_w≥0.

Elles sont nécessaires indépendamment du signe des masses reconstruites.

## 4. Compatibilité exacte et relation avec Ga,Gt

Avec W=r_w c−c_w r, les équations restantes après la reconstruction
des masses sont exactement

    T0=W_x+a² W_y=0,
    Ta=W_z+W_u−2a W_y=0.

L'identité vectorielle, vérifiée coefficient par coefficient, est

    2aHJ W−2aJ Nh(Dh V)−H Ns(Ds V)
      =(2aHJ T0,0,aHJ Ta,aHJ Ta,0).

Ceci prouve aussi la réciproque algébrique : avec r_w>0, T0=Ta=0 et
les deux masses reconstruites, les cinq équations projetées sont vérifiées.
Cette réciproque ne prétend pas vérifier l'exposition complète, la
réalisation CP ou l'optimalité globale.

Si A=VᵀM0V et B=cᵀV, posons

    Tr=r_w B−c_w A=T0+a Ta,
    Ta=r_w B_a−c_w A_a/2.

Les directions annihilent également les dérivées a,t de la forme
quadratique sur la surface, donc A_a=2Vaᵀr et A_t=2r_w. Les identités

    Gt=−2Tr,
    c_w Ga−B_a Gt=2B Ta

sont exactes pour Ga=2B_a A−B A_a et Gt=2B_t A−B A_t.

Ici B>0 sur tout le domaine physique, pas seulement aux points PSD
stationnaires. Pour s+, toutes les contributions à
B=c_x−a²c_y+a(c_z+c_u)+t c_w sont positives. Pour s−, c_x,c_u,c_w>0 et

    c_z−2pq a=2p[(1−ρ)(3ρ−q)+q(1−a)]>0.

Comme c_y=2pq, cela donne encore B>0. Par conséquent Ga=Gt=0 équivaut
à Tr=Ta=0 sur le domaine considéré. Le système complet peut renforcer
les anciennes relaxations seulement par les signes des masses, de r_w
et des bornes d'échelle ; aucune égalité nouvelle n'a été perdue.

## 5. Portée et contrôle

Le module `full_stationarity.py` reconstruit M0,Dh,Ds depuis les catégories
et normalise les deux ancres réelles θ/φ. Il ne choisit aucun couplage
unique ni inverse de matrice énergétique. Les faces de masses nulles et
les singularités de M sont donc conservées ; les frontières non physiques
p=0, q=0, 2p−q=0 ou 2q−p=0 ne sont pas utilisées pour diviser.

La borne CO plus fine testée par root,

    3q t≤2a(p+q)+2q−p,

figure dans l'interface comme `co_upper`, sans présumer qu'elle suffise.
L'échec des séparateurs précédents ne constitue pas une preuve
d'existence de point stationnaire, ni une obstruction à un séparateur
plus fort. Le certificat complet de `check_certificate.py` exclut ensuite
les cartes56±/57+ sous ces hypothèses. La couverture générale H0∪H1
reste ouverte.
