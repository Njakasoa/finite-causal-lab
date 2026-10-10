# Écart entier : limite quadratique, réalisation et défaut au bord réductible

10 octobre 2026. Boucle seize, base317b5de. Preuve analytique ; aucune
formalisation compilée ni priorité établie. Cette note dépend de GH, EC
et EL, distingue une minoration universelle d'une égalité sous connexité,
et conserve un contre-exemple exact à l'extension naïve de cette égalité.
Aucune expérience numérique n'est utilisée.

## 1. Contrat et notations

Le contrat robuste demeure : une préparation parmi n labels est lue une
seule fois par UN encodeur E dans m états. UN transducteur commun à
TOUTES les préparations et politiques adaptatives reçoit l'action avant
l'émission, puis met à jour son état. L'interface est i+u modulo n, le
temps est externe et les m états comptent toute mémoire persistante.
Aucun registre de préparation, historique ou aléa persistant extérieur
n'est fourni. La forme normale donne un tenseur entier de T partitions ;
sa norme multilinéaire lT est nu(A), son succès optimisé nu(A)^(-T).

Fixer m,T>=2, 0<r<m, l=m-r et n=mq+r. q tend vers l'infini avec ces
paramètres fixés. Poser

    alpha=r/m, k=floor(T alpha), beta=T alpha-k,
    gamma=m(1-beta), a_0=r(k+1-T), b_0=r(T-k),
    a_q=gamma q+a_0, b_q=m beta q+b_0,
    c_0=T alpha(1-alpha),
    V=T² alpha(1-alpha)-beta(1-beta), c=c_0/V.       (IV.1)

Pour q assez grand, les deux couches GH sont k et k+1. EL établit V>0
et q(z_q-1)->c>0, où z_q est le rapport des deux niveaux du maximiseur
GH. Le point commun aux T simplexes en coordonnées probabilistes est

    p*_(q,v)=z_q^(T sigma_v)/(l+r z_q^T),            (IV.2)

où sigma_v vaut0 sur un sommet bas et1 sur un sommet haut. Il tend vers
p0_v=1/m. La valeur GH est lambda_q. L'espace tangent est

    U={h dans R^(mT) : sum_i h_(t,i)=0 pour chaque mode t}.

Les degrés GH de couche k sont affines en q :

    d*_(q,L)=(T-k)a_q/(Tl), d*_(q,R)=k a_q/(Tr),
    b_L=(T-k)gamma/(Tl),    b_R=k gamma/(Tr).         (IV.3)

Soit P le polytope des tenseurs réels B>=0, sur les cellules des couches
k,k+1, dont les degrés de couche k valent b_L ou b_R selon le sommet,
et ceux de couche k+1 valent1-b_L ou1-b_R. Toutes les marges totales de
B valent1 et sa masse vaut m. Si beta=0, la couche k+1 de B est nulle.
Le tenseur B0 uniforme dans chaque couche, de masses gamma et m beta,
est un point rationnel de l'intérieur relatif de P.

Considérer une suite centrale équilibrée A_q, entière ou réelle, avec
marges q/q+1, de masses a_q,b_q, telle que

    degree_k(A_q,v)-d*_(q,v)=delta_v,
    delta indépendant de q,       A_q/q -> B.       (IV.4)

Alors B appartient à P. Dans chaque mode, sum_i delta_(t,i)=0 ; donc
delta appartient à U. Aucune connexité ni proximité entrée par entrée
de A_q avec le tenseur GH uniforme n'est supposée.

## 2. Hessienne et fonction variationnelle

Définir le laplacien L_B par sa forme quadratique

    h^t L_B h=sum_e B_e sum_(v<w dans e)(h_v-h_w)^2,
    H_B=(m/T²)L_B.                                  (IV.5)

Les sommets sont les couples (mode,état). Le graphe de cooccurrence
relie deux sommets lorsqu'une cellule positive de B les contient.
Le noyau de L_B est l'espace des vecteurs constants sur chaque composante
connexe. Tous les sommets ont degré tensoriel1, donc aucun n'est isolé.

L_B préserve U. Sa diagonale vaut T-1 ; en sommant une ligne de blocs
sur les états d'un mode, la contribution d'un autre mode est la somme
des coordonnées de h dans cet autre mode, puisque la somme correspondante
d'une marge à deux indices de B vaut1. Ces sommes s'annulent sur U.

Dans toute composante, le nombre d'états appartenant à un mode est
indépendant du mode : chacun de ces nombres égale la masse des cellules
de B dans cette composante, car les degrés valent1. Ainsi, si le graphe
a plusieurs composantes, U contient une direction non nulle constante
par composante. H_B est donc définie positive sur U si et seulement si
le graphe de B est connexe.

Poser, dans [0,+infini],

    Phi(B,delta)=sup_(h dans U) {
       -(c/T) delta dot h -(1/2) h^t H_B h }.        (IV.6)

Si delta n'est pas orthogonal au noyau de H_B dans U, alors Phi=+infini.
Sinon, avec l'inverse de Moore–Penrose de H_B restreinte à U,

    Phi(B,delta)=c²/(2T²) delta^t (H_B|U)^+ delta.   (IV.7)

Cette écriture peut être remplacée par la résolution du système linéaire
sur l'orthogonal du noyau ; elle n'utilise pas un calcul flottant.
L'orthogonalité équivaut à sum_(v dans C)delta_v=0 dans chaque composante
C. Les directions constantes par composante dans U satisfont en effet
une seule contrainte pondérée par les nombres d'états des composantes,
et sum_v delta_v=0.

## 3. Liminf universel, y compris Hessienne dégénérée

**Lemme IV.1.** Toute suite satisfaisant IV.4 vérifie

    liminf_q q³[nu(A_q)-lambda_q] >= Phi(B,delta).   (IV.8)

Si le second membre est infini, le premier est infini également.
Aucune connexité de B ou de A_q n'est requise.

Écrire G_A(p)=sum_e A_e prod_(v dans e) p_v^(1/T). Les masses de couche
donnent G_(A_q)(p*_q)=lambda_q. EC.12 et EL.14 donnent exactement

    grad G_(A_q)(p*_q)=(lambda_q/T)1+g_q,
    (g_q)_v=(1-z_q) z_q^(k-T sigma_v)delta_v/T,
    q g_q -> -(c/T)delta.                           (IV.9)

Au point uniforme p0, le Hessien négatif de G_B est H_B : la dérivée
seconde d'un monôme est -m/T² sum_(v<w dans e)(h_v-h_w)^2.
Par linéarité dans les coefficients et IV.4,

    -(1/q) Hess G_(A_q)(p*_q) -> H_B.               (IV.10)

Pour chaque h fixé dans U, p*_q+h/q² appartient aux simplexes pour q
assez grand. Taylor sur un compact intérieur fournit

    q³[G_(A_q)(p*_q+h/q²)-lambda_q]
      -> -(c/T)delta dot h -(1/2)h^t H_B h.          (IV.11)

Le reste est uniforme pour h dans un compact : les dérivées troisièmes
de chaque monôme y sont bornées et la masse totale des coefficients
est O(q). Le reste, après multiplication par q³, est donc O(q^-2).
Prendre le liminf du maximum, puis le supremum sur chaque h fixé,
prouve IV.8, même si ce supremum est infini.

## 4. Égalité lorsque la limite est connexe

**Lemme IV.2.** Si le graphe de B est connexe, alors

    q³[nu(A_q)-lambda_q] -> Phi(B,delta).            (IV.12)

La convergence A_q/q->B suffit ; A_q=qB+O(1) n'est pas nécessaire.
Tout maximiseur p_q vérifie

    p_q-p*_q=O(q^-2),
    q²(p_q-p*_q) -> -(c/T)(H_B|U)^(-1)delta.        (IV.13)

Preuve. Sur chaque cellule positive de B, A_q contient au moins epsilon q
copies réelles, pour un epsilon>0 et q assez grand. Les autres cellules
sont non négatives. Les inégalités AM–GM quantitatives EC.14–17 appliquées
au support de B et aux rapports p/p*_q donnent un kappa>0 tel que

    G_(A_q)(p*_q)+grad G_(A_q)(p*_q) dot (p-p*_q)
       -G_(A_q)(p) >= kappa q ||p-p*_q||².           (IV.14)

Cette estimation est GLOBALE sur les simplexes ; elle ne postule pas
qu'un maximiseur est intérieur. Avec g_q=O(q^-1) et G(p_q)>=G(p*_q),

    kappa q ||p_q-p*_q||² <= ||g_q|| ||p_q-p*_q||,

d'où la première assertion IV.13. L'expansion IV.11 est uniforme sur
l'ensemble borné des déplacements obtenus. La forme quadratique limite
est strictement concave sur U, avec maximiseur unique indiqué dans
IV.13. Ses valeurs maximales convergent vers IV.6, ce qui prouve
IV.12 et la seconde assertion IV.13.

## 5. Réalisation entière à profil delta fixé

Le profil delta n'est pas supposé réalisable simplement parce qu'il
satisfait des identités linéaires. On demande explicitement une graine
entière A0, au paramètre q0 dans le régime stabilisé, ayant les marges,
le support et le profil IV.4.

Choisir P0>=1 entier tel que H=P0 B0 soit entier entrée par entrée.
C'est possible puisque B0 est rationnel. Par exemple,

    P0=lcm(M_k,M_(k+1)),
    M_j=binom(T,j)r^j l^(T-j),                       (IV.15)

convient : gamma et m beta sont des entiers. H a chaque marge totale
P0 et chaque degré de couche k égal à P0 b_v. La suite A0+jH réalise
donc le même delta pour tous q=q0+jP0.

**Lemme IV.3.** Pour tout B rationnel de P, il existe une suite entière
sur TOUS les q>=q0 de la classe q0 modulo P0, ayant le même profil delta,
et telle que A_q=qB+O(1).

Choisir un multiple D de P0 tel que DB soit entier. Écrire

    q-q0=jD+tP0,  j>=0, 0<=t<D/P0,
    A_q=A0+jDB+tH.                                  (IV.16)

La non-négativité et l'intégralité sont immédiates. Les degrés et marges
augmentent exactement de (q-q0)b_v et q-q0, donc delta est conservé
dans chaque sommet sans arrondi des contraintes. Enfin

    A_q-qB=A0-q0B+tP0(B0-B)

est borné, car t parcourt un ensemble fini. Si beta=0, la couche
supérieure de B et B0 est nulle ; celle de la graine est conservée,
ce qui traite sa masse constante sans supposer sa positivité à l'ordre q.
Si B est connexe, IV.12 donne la constante exacte de cette réalisation.

## 6. Approche de l'infimum par les limites connexes

Hors du cas T=2,r=m/2, le support de B0 est connexe, par EC/EL.
Pour B dans P et 0<epsilon<1, poser B_epsilon=(1-epsilon)B+epsilon B0.
Le support est connexe et H_(B_epsilon)>=(1-epsilon)H_B. Par IV.6
et changement d'échelle de h,

    Phi(B_epsilon,delta)<=Phi(B,delta)/(1-epsilon)   (IV.17)

lorsque Phi(B,delta) est fini. Phi est semi-continue inférieure en B,
comme supremum de fonctions affines continues. Donc
Phi(B_epsilon,delta)->Phi(B,delta), avec aussi l'interprétation étendue
lorsque la dernière valeur est infinie.

Sur les points connexes, l'inverse de H_B sur U est continu. Le polytope
P étant rationnel avec un point rationnel dans son intérieur relatif,
ses points rationnels de l'intérieur relatif y sont denses. Chaque
B_epsilon peut donc être approché par ces points sans changer sa
valeur Phi à la limite. Ainsi

    inf_(B dans P) Phi(B,delta)
      =inf_(B rationnel, intérieur relatif de P) Phi(B,delta). (IV.18)

Chaque point du second ensemble est réalisable dans toute classe
possédant une graine, par IV.16, avec limite exacte IV.12. Aucune égalité
au bord dégénéré n'est nécessaire pour cette conclusion d'infimum.
Dans le cas excepté T=2,r=m/2, GH est exactement entier pour tout q ;
le profil delta=0 suffit pour l'optimum global, dont l'écart est nul.
On ne déduit pas IV.18 avec « connexe » pour les autres profils de cette
branche exceptionnelle.

## 7. Contre-exemple entier à l'égalité naïve au bord

L'implication « delta orthogonal au noyau => égalité dans IV.8 » est
FAUSSE. Le contre-exemple suivant a une limite réductible et un Phi fini,
mais sa vraie constante est strictement supérieure.

Prendre m=2,T=3,r=1 et q=3t+1, t>=1. Un calendrier binaire est décrit
par les trois multiplicités a_i des cellules ayant un seul indice haut ;
la cellule complémentaire reçoit a_i+1. Si sum_i a_i=q-1, toutes les
marges sont q/q+1. Définir deux composantes :

    A^(1) : a=(t,t,t),
    A^(2) : a=(t+1,t-1,t).                           (IV.19)

A^(1) a les degrés GH exacts et nu(A^(1))=lambda_q. Les deux tenseurs
divisés par q convergent vers B2, qui vaut1/3 dans les six cellules
centrales. Ce support est connexe. Pour A^(2), avec eta=(1,-1,0),

    delta_(i,low)=-eta_i, delta_(i,high)=eta_i,
    ||delta||²=4.

Ici c=3/8. Les marges à deux indices de B2 valent1/3 pour00 et11,
2/3 pour01 et10. Comme sum_i eta_i=0, on a

    L_(B2)delta=(5/3)delta,
    H_(B2)delta=(10/27)delta.

Le lemme IV.2 donne donc

    q³[nu(A^(2))-lambda_q] ->
      (1/2)(1/8)² *4/(10/27)=27/320.               (IV.20)

Former la somme directe A=A^(1) directsum A^(2), de format4^3, avec
deux états bas et deux hauts dans chaque mode. Les composantes utilisent
respectivement les états (bas0,haut2) et (bas1,haut3). Alors m=4,r=2,
n=4q+2, toutes les marges sont q/q+1. La valeur GH à quatre états est
exactement la même lambda_q : les masses de couches et le dénominateur
de son quotient sont tous doublés.

Pour une somme directe de formes non négatives sur les sphères lT,

    nu(A)=max(nu(A^(1)),nu(A^(2))).                 (IV.21)

Appliquer la norme de chaque composante, puis Hölder aux normes
partielles des T arguments, donne cette majoration ; concentrer tous
les arguments sur la meilleure composante donne l'égalité. Par GH et
IV.20, la vraie limite de q³[nu(A)-lambda_q] est donc27/320.

En revanche, pour B=B2 directsum B2, la Hessienne globale vaut(4/9)L_B,
soit le double de la Hessienne binaire sur chaque composante. Le profil
est nul dans la première et vaut delta dans la seconde. Il est
orthogonal au noyau : sa somme dans chaque composante est nulle.
L'optimisation IV.6 donne alors

    Phi(B,0 directsum delta)=27/640 <27/320.         (IV.22)

La direction optimale binaire utilisée ci-dessus est déjà tangente
séparément dans chaque composante ; les directions constantes par
composante sont sans effet sur cette valeur. Au point uniforme global,
le calcul local moyenne les contributions, tandis que la norme peut
allouer toute sa masse à la composante la plus défavorable. Cela réfute
l'égalité naïve même avec entrées entières, profil fixé et orthogonalité
au noyau. Ni le liminf IV.8 ni l'infimum global IV.18 ne sont réfutés.

## 8. Portée

Les résultats établis sont : un liminf quadratique universel ; une
limite exacte pour toute limite connexe ; une réalisation entière à
profil fixé, conditionnelle à une graine ; et l'approche de l'infimum
par des points rationnels connexes hors de l'exception exacte identifiée.
La liste admissible des profils, son optimisation globale et une formule
exacte sur chaque face réductible demandent des arguments distincts.
Le contre-exemple IV.22 est conservé comme limite explicite de la méthode,
sans hypothèse cachée de connexité.

