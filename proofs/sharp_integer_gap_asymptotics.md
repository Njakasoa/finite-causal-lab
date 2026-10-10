# Constante exacte de l’écart entier dans toute dimension

10 octobre 2026. Preuve analytique rédigée par spectral_limits, puis relue
intégralement par root, counterexamples et literature, sans erreur identifiée.
Aucun calcul flottant ni formalisation compilée ne remplace la preuve.
La nouveauté reste non établie ; voir `literature/round10.md`. Ce texte utilise
les théorèmes déjà établis dans `eventual_integer_balance.md` et
`integer_gap_asymptotics.md`.

## 1. Théorème

Noter M(n,m) le minimum de la norme opérateur euclidienne sur les matrices
entières non négatives m×m de somme n. Avec les notations ci-dessous,
lambda est l'unique racine positive de `z²−(F−t)z−Dt=0`.

Fixer m et un reste 0<r<m. Les notations stables pour q grand sont

`g=min(r,m−r)`, `l=max(r,m−r)`, `m=g+l`,
`D=q+1` si r<m−r, `D=q` sinon, `F=2q+1−D`,
`t=gD/l`, `eta=gD mod l`.

On travaille sur une progression où eta est constant. Lorsque eta=0,
le résultat connu donne M=lambda exactement. Supposer désormais eta>0 ;
en particulier g<l. Poser

`k=min(eta,l−eta)`, `b=max(eta,l−eta)`, `c=1−g/l`,
`V=eta(l−eta)/l`, `a=k/b`.

Alors la constante est

`C_eta = l eta(l−eta) / [m³(1+c a)]`
`      = l² k b² / [m³(l²−gk)]`.                         (AV.1)

**Théorème.** Sur cette progression,

`q³[M(mq+r,m)−lambda] -> C_eta`.                          (AV.2)

De plus, pour q suffisamment grand, TOUS les minimiseurs ont leurs
sous-degrés croisés dans `{floor(t),ceil(t)}`, sur les deux côtés du
grand groupe. Le seuil de cette nouvelle propriété est ici existentiel.
L'équilibre des marges et le bloc g×g nul ont déjà un seuil explicite
dans la preuve antérieure ; on ne remplace pas ce seuil par une estimation
numérique.

La preuve ne suppose ni la symétrie d'un minimiseur ni que ses entrées
soient à distance bornée de celles d'une unique matrice à blocs constants.
La construction supérieure est symétrique ; la minoration traite toutes
les matrices entières admissibles après la réduction éventuelle prouvée.

## 2. Un lemme de quantification quadratique

Soient 0<s<1, ls entier, et u,v dans `(Z−s)^l`, avec sommes nulles.
Poser

`S=||u||²+||v||²`, `V=l s(1−s)`,
`W=l {2s}(1−{2s})`,

où les accolades désignent la partie fractionnaire. Pour toute matrice
bistochastique P de taille l, on a

`S>=2V`,
`2 uᵀPv >= W−S`.                                        (AV.3)

La première inégalité est la variance entière minimale autour de s.
Pour la seconde, les poids P_ij/l définissent une loi de probabilité,
et `u_i+v_j` appartient à `Z−2s`, avec moyenne nulle. Une variable de
moyenne nulle sur `Z−theta`, 0<=theta<1, satisfait
`E Z²>=theta(1−theta)` : point par point,
`(Z+theta)(Z−(1−theta))>=0`, puis on prend l'espérance.
Ainsi

`sum_ij P_ij (u_i+v_j)² >= W`.

Les marges unitaires de P donnent exactement (AV.3).

Pour 0<=c<1, définir

`f(S)=S²/[2((1+c)S−cW)]`.

Sur S>=2V, cette fonction est strictement croissante. En effet W<=2V
et le signe de sa dérivée est celui de

`(1+c)S−2cW >= 2(1−c)V >0`.

Si `a=min(s,1−s)/max(s,1−s)`, une simplification donne

`f(S)>=f(2V)=V/(1+c a)`.                                 (AV.4)

Ce lemme traite aussi les offsets entiers NON équilibrés ; leur exclusion
n'est donc pas introduite comme hypothèse.

## 3. Sous-suites de minimiseurs et résidu exact

Par le théorème d'équilibre éventuel, tout minimiseur peut s'écrire, après
permutations indépendantes,

```text
       [ 0  X ]
A_q =  [      ],
       [ Y  Z ]
```

avec marges D sur le groupe de taille g et F sur celui de taille l.
Écrire les sous-degrés des lignes de Y et des colonnes de X comme

`t1_l+u`, `t1_l+v`.

Alors u,v appartiennent à `(Z−eta/l)^l`, de sommes nulles. Noter
`w_q=(alpha 1_g,beta 1_l)>0` le vecteur normalisé du quotient relâché,
et `h=alpha−beta`. Les relations déjà prouvées sont

`q²h² -> l²/m³`, `lambda/q ->1`, `M/q ->1`.

Dans la dilation symétrique et le vecteur de référence

`B_q=[[0,A_q],[A_qᵀ,0]]`, `z_q=(w_q,w_q)/sqrt(2)`,

on a exactement

`z_qᵀB_q z_q=lambda`,
`R_q=(B_q−lambda I)z_q=(h/sqrt(2))(0_g,u,0_g,v)`,
`z_qᵀR_q=0`, `||R_q||²=h²S/2`.                          (AV.5)

La majoration antérieure `M−lambda=O(q^−3)` et
`||R_q||²<=M²−lambda²` impliquent S=O(1). Les deux vecteurs u,v sont
donc dans un ensemble FINI, indépendant de q sur la progression choisie.

De toute sous-suite, on peut en extraire une où u,v sont constants et
où Z/q converge. Ses marges valent

`(F−t−u_i)/q`, `(F−t−v_j)/q`,

donc tendent toutes vers `c=1−g/l`. Ainsi

`Z/q -> cP`

pour une matrice bistochastique P. Ici c>0 puisque l'obstruction eta>0
exclut g=l. Aucune vitesse de convergence n'est utilisée, et les blocs
X/q,Y/q ne sont pas supposés constants dans cette minoration.

## 4. Un seul vecteur d'essai suffit pour la minoration générale

Pour un réel fixe tau, appliquer Rayleigh à

`z_q+(tau/q)R_q`.

En utilisant (AV.5), le quotient moins lambda vaut exactement

`[2(tau/q)||R_q||² + (tau²/q²)R_qᵀ(B_q−lambda I)R_q]`
`/ [1+(tau²/q²)||R_q||²]`.

Les premières composantes de R_q sont nulles. Par conséquent

`R_qᵀB_qR_q=h² uᵀZv`.

Sur la sous-suite précédente, on obtient donc

`liminf q³(M−lambda)`
` >= (l²/m³)[tau S−tau²(S−2c uᵀPv)/2]`.

Le coefficient `S−2c uᵀPv` est strictement positif : il est au moins
`(1−c)S`, car P est contractante pour la norme euclidienne. En optimisant
tau, puis en appliquant (AV.3)–(AV.4),

`liminf q³(M−lambda)`
` >= (l²/m³) S²/[2(S−2c uᵀPv)]`
` >= (l²/m³) f(S)`
` >= (l²/m³) V/(1+c a) = C_eta`.                          (AV.6)

Toute sous-suite possède l'extraction utilisée ; la minoration vaut
donc globalement sur la progression. Elle n'utilise pas d'inverse
potentiellement singulier ni un gap spectral transverse uniforme pour
des minimiseurs arbitraires.

## 5. Construction entière atteignant la constante

Construire X de taille g×l par l'arrondi cyclique de
`integer_gap_asymptotics.md`. Ses lignes ont somme D ; ses colonnes ont
sommes floor(t) ou ceil(t). Après permutation, poser

`u_j=c_j−t`,

avec eta entrées hautes `1−eta/l` et l−eta entrées basses `−eta/l`.

Partager le grand groupe en K,J de tailles k,b. K est la plus petite
des deux classes d'offsets ; en cas d'égalité, prendre pour K la classe
haute (de sous-degré ceil(t)). Les degrés restants dans ces classes sont
des entiers constants, notés d_K,d_J :

`d_K=F−c_K`, `d_J=F−c_J`.

Pour q assez grand, `k d_K<=b d_J`. Si k<b, cela suit de
`d_K/q,d_J/q->c>0`. Si k=b, le choix de K assure `d_K<=d_J`.

Arrondir cycliquement une matrice W_q de taille k×b, de lignes d_K,
dont les colonnes w_j valent floor(k d_K/b) ou ceil(k d_K/b).
Définir

```text
        [ 0       W_q                     ]
Z_q =   [                                 ],
        [ W_qᵀ   diag(d_J−w_j : j dans J) ]
```

L'inégalité de masses assure `w_j<=d_J`. Toutes les entrées sont donc
entières non négatives. Les marges de Z_q sont d_K sur K et d_J sur J.
La matrice

`C_q=[[0,X],[Xᵀ,Z_q]]`

a les marges voulues D,F, est symétrique et a somme mq+r.

Elle possède la limite normalisée

```text
          [ 0              J_(g,l)/l ]
C_q/q ->  [                         ] = B_0,
          [ J_(l,g)/l      cP_0      ]
```

où, dans l'ordre K,J,

```text
        [ 0       J_(k,b)/b   ]
P_0 =   [                     ].
        [ J_(b,k)/b  (1−k/b)I ]
```

P_0 est symétrique bistochastique. Puisque `k u_K+b u_J=0`, on vérifie

`P_0 u=−(k/b)u=−a u`.

Le bloc croisé constant annihile u, dont la somme est nulle. Donc

`B_0(0_g,u)=−c a(0_g,u)`.                                (AV.7)

Le quotient à deux groupes de B_0 a valeurs propres 1 et −g/l.
Les modes transverses du premier groupe ont valeur propre 0 ; sur ceux
du second, les valeurs propres ont module au plus c<1. Ainsi la valeur
propre 1 est simple et séparée du reste par un gap positif.

Le vecteur w_q du quotient relâché vérifie exactement

`w_qᵀC_qw_q=lambda`, `(C_q−lambda I)w_q=h(0_g,u)`.

La compression K_q de C_q à w_q orthogonal possède, après division
par q et identification continue des sous-espaces, une limite K_0 dont
le spectre est strictement inférieur à 1. Si mu_q=||C_q||, on a
mu_q/q->1. Le complément de Schur donne pour q grand

`mu_q−lambda=h² (0_g,u)ᵀ(mu_q I−K_q)^−1(0_g,u)`.

Par convergence de la résolvante et (AV.7),

`q³(mu_q−lambda) -> (l²/m³) ||u||²/(1+c a)`
`                  = (l²/m³) V/(1+c a) = C_eta`.           (AV.8)

La matrice C_q est admissible, donc (AV.6) et (AV.8) prouvent (AV.2).
Le rôle de la symétrie et du gap est réservé à cette construction,
dont la limite est explicite ; il n'est pas imposé aux minimiseurs.

## 6. Sous-degrés équilibrés pour tous les minimiseurs éventuels

Supposer qu'une infinité de minimiseurs possèdent au moins un sous-degré
croisé hors de `{floor(t),ceil(t)}`. Après extraction comme précédemment,
u,v et S sont constants, avec S>2V. La stricte croissance de f donne

`liminf q³(M−lambda) >= (l²/m³)f(S) > C_eta`,

ce qui contredit (AV.2). Il n'y a donc qu'un nombre fini de tels q.
Cette conclusion porte sur TOUS les minimiseurs, y compris non symétriques.

## 7. Contrôles et portée

- m=3,g=1,l=2,eta=1 : (AV.1) donne 4/81, exactement la constante
  indépendante des deux familles cubiques déjà classifiées.
- m=4,g=1,l=3,eta=1 ou 2 : constante 9/128.
- m=5,g=2,l=3,eta=1 ou 2 : constante 36/875.

Les deux derniers exemples sont des spécialisations analytiques, pas des
optima finis nouvellement certifiés. Aucun calcul expérimental n'a été
nécessaire à la dérivation. La preuve utilise la relaxation connue et les
résultats de stabilité déjà relus ; la relecture de ce complément a
contrôlé le lemme arithmétique, les extractions, la construction et le
gap de son témoin. La dérivation indépendante à quatre états est conservée
dans `four_state_asymptotics.md`.

Le contrat causal est inchangé : deux émissions, encodeur commun à toutes
les préparations, mêmes noyaux pour toutes les politiques modulaires,
horloge externe et toutes les mémoires persistantes comptées. Le succès
est M^−2. Les constantes du déficit relatif et de
l’écart absolu de succès sont toutes deux 2C_eta, après multiplication
respective par q^4 et q^6. Cela n'annonce pas un gain TV constant ;
l'erreur TV continue de tendre vers un lorsque q croît.


La construction est également asymptotiquement optimale pour l’écart lui-même :
`(||C_q||−lambda)/(M−lambda)->1` sur chaque classe eta>0. Cette conclusion
utilise les deux limites positives (AV.2) et (AV.8) ; elle ne présente pas
C_q comme un minimiseur pour chaque q fini. Les seize matrices et leurs
encadrements rationnels figurent dans `experiments/round10/RESULTS.md`.
