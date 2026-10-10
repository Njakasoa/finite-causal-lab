# Mémoire latente fixe et mémoire mise à jour : théorème de structure et séparation

Date : 2026-10-10. Statut : preuves analytiques de cette session ; audit
d'antériorité en cours. Aucune percée majeure ni nouveauté scientifique n'est
revendiquée. Les cas à une composante recoupent les résultats de distance aux
lois produit déjà identifiés par le laboratoire. La portée à plusieurs
composantes et la séparation quantitative ci-dessous doivent être auditées.

## 1. Deux classes de mémoire, une interface précise

La source émet T copies du même label X parmi n labels. Il n'y a pas d'action
(interface d'action singleton). L'observateur lit le transcript entier
`(Y1,...,YT)`. Pour une préparation fixée de loi p, la loi cible est le tenseur
diagonal `D_p(i,...,i)=p_i`, nul ailleurs. Nous utilisons la TV non conditionnée.
Le temps est connu gratuitement ; sa description ne fait pas partie du nombre
d'états persistants. Les tirages frais ne partagent pas de graine externe
persistante non comptée.

Deux classes distinctes sont comparées :

1. **Mémoire latente fixe de taille m.** Choisir une variable H à m valeurs une
   fois, la conserver sans changement et, conditionnellement à H, émettre
   indépendamment les T observations avec des distributions dépendant du temps.
   Les lois obtenues sont exactement les mélanges d'au plus m lois produit,
   soit les tenseurs de rang CP non négatif au plus m. Le tirage de H et sa
   conservation font partie des m états ; aucun label supplémentaire n'est gratuit.
2. **Mémoire mise à jour de taille m.** Un transducteur à m états, avec noyaux
   `K_t(y,s'|s)`, peut changer d'état après chaque observation. C'est un HMM
   fini dépendant du temps. Cette classe contient la précédente, mais un tel
   HMM peut avoir un rang CP non négatif supérieur à m.

Le coût m mesure les états persistants, pas la complexité des paramètres. La
lecture finale du transcript est illimitée. L'expérience présente n'a pas
d'adaptation d'actions : elle isole la mémoire temporelle de la source.

## 2. Théorème : une partition suffit pour approcher une cible diagonale

**Énoncé.** Pour toute loi p sur n labels, T>=2 et m>=1, il existe une loi Q
minimisant `TV(D_p,Q)` parmi les mélanges d'au plus m produits, de la forme

`Q = sum_(s=1)^m w_s r_s tensor ... tensor r_s`,

avec T facteurs identiques r_s dans chaque terme et des supports r_s disjoints.
Certains labels peuvent être absents de tous ces supports. Les composantes de
poids nul sont permises. Ainsi, les distributions conditionnelles dépendant du
temps et les composantes à supports qui se chevauchent ne procurent aucun
avantage pour cet objectif précis. Cette conclusion ne porte pas sur les HMM
qui mettent leur état à jour.

### Preuve par arrondi des supports

Prenons une factorisation non négative quelconque

`Q(i1,...,iT)=sum_s prod_(t=1)^T a_(s,t)(i_t)`.

Il n'est pas nécessaire que chaque facteur soit normalisé. Puisque Q est une
loi, sa masse totale est `sum_s prod_t sum_i a_(s,t)(i)=1`. Posons

`v_(i,s) = (prod_t a_(s,t)(i))^(1/T)`.

La masse diagonale est `Q(i,...,i)=sum_s v_(i,s)^T`. Hölder donne, pour chaque
composante s,

`(sum_i v_(i,s))^T <= prod_t sum_i a_(s,t)(i)`.

Donc le coût `F(v)=sum_s (sum_i v_(i,s))^T` est au plus 1. Le recouvrement avec
la cible vaut `O=sum_i min(p_i, sum_s v_(i,s)^T)`.

Si nécessaire, réduisons la longueur de chaque ligne v_i par multiplication
scalaire afin que `sum_s v_(i,s)^T=d_i=min(p_i,Q(i,...,i))`. Cela ne peut
augmenter F et préserve exactement le recouvrement O=sum_i d_i.

Fixons maintenant une ligne v_i, de norme `r=(sum_s v_(i,s)^T)^(1/T)`, et
posons `w_s=sum_(j!=i) v_(j,s)`. Choisissons s0 minimisant w_s. Remplacer v_i
par `r e_(s0)` ne peut augmenter F. En effet, les termes extrêmes de
l'expansion binomiale sont identiques. Pour chaque k=1,...,T-1,

`sum_s w_s^(T-k) v_(i,s)^k`
` >= (min_s w_s)^(T-k) sum_s v_(i,s)^k`
` >= (min_s w_s)^(T-k) r^k`.

La dernière inégalité est `||v_i||_k>=||v_i||_T` pour un vecteur non négatif.
Ce sont exactement les termes croisés du coût après remplacement. L'argument
reste valide lorsque r=0 ou certains w_s sont nuls.

Appliquons ce remplacement successivement aux n lignes, en recalculant w à
chaque fois. Les longueurs des lignes restent inchangées, donc les d_i aussi,
et le coût ne croît jamais. Chaque label est désormais affecté à un seul axe
s, c'est-à-dire à un seul bloc de partition. Soit v' le résultat. Le tenseur
symétrique `Q0=sum_s (v'_s)^(tensor T)` a masse `c=F(v')<=1` et diagonale d.
Si c>0, `Q'=Q0/c` est une loi de la forme annoncée, ses composantes ont des
supports disjoints et sa diagonale est au moins d. Son recouvrement avec D_p
est donc au moins celui de Q. Si c=0, le recouvrement initial est nul et
n'importe quelle loi admissible le domine.

Enfin, la classe des mélanges de m produits est compacte : c'est l'image
continue du produit des simplexes des poids et des mT distributions. La TV
est continue. Un optimum existe ; lui appliquer la transformation précédente
fournit un optimum à supports disjoints. Aucune hypothèse de convexité de la
classe de rang borné n'a été utilisée.

## 3. Formule explicite pour la cible uniforme

Supposons `p_i=1/n`. Définissons pour K>=0

`q=floor(K/m), r=K-m*q`,
`C_(m,T)(K)=(m-r)*q^T+r*(q+1)^T`.

C'est le coût minimal de K unités entières réparties dans m blocs, obtenu en
équilibrant les nombres d'unités. Soit K le plus grand entier de {0,...,n}
tel que `C_(m,T)(K)<=n`.

- Si K=n, l'erreur optimale est 0.
- Sinon, posons `q=floor(K/m)` et
  `x=(q^T+n-C_(m,T)(K))^(1/T)-q`.
  Alors `0<=x<1` et l'erreur optimale parmi les mémoires latentes fixes est

`E_(n,m,T) = 1 - (K+x^T)/n`.                              (R2.1)

Un optimum utilise K labels dont la masse diagonale vaut 1/n, au plus un label
supplémentaire de masse diagonale x^T/n, et ignore les autres. Les K labels
pleins sont répartis le plus également possible ; le label partiel appartient
à un bloc contenant q labels pleins. Les supports ne doivent donc pas en
général recouvrir tous les labels.

### Réduction scalaire exacte

Après le théorème précédent et le plafonnement de la diagonale, écrivons
`r_i=(n*d_i)^(1/T)`, avec `0<=r_i<=1`. L'optimisation du recouvrement devient

`max (1/n)*sum_i r_i^T`, sous `sum_s (sum_(i in block_s) r_i)^T<=n`.          (R2.2)

Toute loi fournit un point admissible de même recouvrement. Réciproquement,
un point admissible donne un tenseur sous-normalisé à supports disjoints ; sa
normalisation ne diminue pas le recouvrement. Les optima sont donc égaux.

À somme fixée dans un bloc, la convexité de u^T sur [0,1] permet de maximiser
la somme des puissances en remplissant les coordonnées à 1, puis au plus une
coordonnée partielle. Cela peut se démontrer en transférant de la masse de la
plus petite des deux coordonnées strictement intermédiaires vers la plus
grande jusqu'à atteindre 0 ou 1. Le nombre de labels disponibles ne croît pas.

Notons k_s le nombre de coordonnées pleines et x_s dans [0,1] l'éventuelle
coordonnée partielle d'un bloc. À k_s fixés, posons `z_s=(k_s+x_s)^T`. La
contribution variable à l'objectif est

`f_(k_s)(z_s)=(z_s^(1/T)-k_s)^T`.

Cette fonction est convexe sur `[k_s^T,(k_s+1)^T]` : pour z>0,

`f'_k(z)=(1-k*z^(-1/T))^(T-1)`,

qui est croissante ; pour k=0, f_0(z)=z. Si un bloc n'a pas de place pour un
label partiel, son intervalle est réduit à un point. L'ensemble admissible
est une boîte intersectée avec `sum_s z_s<=n`. Une fonction convexe continue
y atteint son maximum en un sommet, où au plus une coordonnée z_s est
strictement entre ses bornes. En reclassant les bornes supérieures comme
labels pleins, il existe donc un optimum avec **un seul label partiel au total**.

Si un tel optimum contient L<K labels pleins, son recouvrement est au plus
`(L+1)/n<=K/n`, valeur réalisable avec les K labels pleins. Nous pouvons donc
choisir un optimum ayant exactement K labels pleins et au plus un partiel.

Pour une valeur x dans [0,1) du partiel, le coût minimal se trouve en répartissant
les K unités entières le plus également possible et en plaçant x dans un bloc
ayant q unités. Voici une justification de l'équilibrage : si deux charges
réelles diffèrent de plus de 1, déplacer une unité entière de la plus chargée
vers la moins chargée diminue strictement la somme des puissances, par
convexité. Une charge maximale de ce type possède bien une unité entière à
déplacer. À la fin, les blocs entiers ont q ou q+1 unités, et le bloc
fractionnaire en a q ; placer le fractionnaire dans un bloc plus chargé
permettrait encore un transfert améliorant. Le coût minimal est donc

`C_(m,T)(K) + (q+x)^T - q^T`.

Saturer le budget n donne x dans (R2.1). La maximalité de K impose
`n<C_(m,T)(K+1)=C_(m,T)(K)+(q+1)^T-q^T`, donc x<1. Si K=n, m>=n et une
composante ponctuelle par label suffit. Cela achève la preuve.

## 4. Contrôles et contre-exemple à une partition équilibrée de tous les labels

Pour n=3,m=2,T=2, K=2,q=1,C=2 et x=sqrt(2)-1. Ainsi

`E_(3,2,2)=2*(sqrt(2)-1)/3`.

Un bloc singleton reçoit un label, et le second bloc possède une diagonale
`(1/3,(sqrt(2)-1)^2/3)`. Une réalisation non normalisée de ce second bloc est
`v v^T`, avec `v=(1,sqrt(2)-1)/sqrt(3)` ; sa masse vaut 2/3. Le singleton a
masse 1/3, de sorte que la loi totale est normalisée.

Pour n=4,m=2,T=2, une partition naïve en deux paires équiprobables donne l'erreur
`sqrt(2)-1`. La vraie formule donne

`E_(4,2,2)=(sqrt(3)-1)/2 < sqrt(2)-1`.

Elle emploie un singleton, une paire et un label ignoré, avec diagonale
`(1/4,1/4,(sqrt(3)-1)^2/4,0)`. «Une partition suffit» n'implique donc ni
«chaque label est conservé» ni «les poids de tous les blocs sont égaux».

## 5. Séparation certifiée : mettre à jour deux états bat toute mémoire latente fixe à deux états

Prenons n=3,T=3 et la cible uniforme sur les mots 000,111,222. La formule
(R2.1), avec K=2,q=1,x=2^(1/3)-1, donne la borne optimale pour toute mémoire
latente fixe de taille deux :

`E_static = 2^(2/3)-2^(1/3)`.

Considérons maintenant un HMM à deux états 0 et 1, horloge externe et
préparation initiale unique. Les paires ci-dessous sont `(observation, nouvel état)`.

| Tour et état courant | Distribution |
| --- | --- |
| 1, état initial | (0,0): 4/9 ; (1,0): 1/9 ; (2,1): 4/9 |
| 2, état 0 | (0,0): 3/4 ; (1,1): 1/4 |
| 2, état 1 | (2,1): 1 |
| 3, état 0 | observation 0 : 1 |
| 3, état 1 | observation 1 : 1/4 ; observation 2 : 3/4 |

Les états finaux peuvent être fixés arbitrairement. Tous les noyaux sont
rationnels et normalisés. Les masses diagonales sont exactement

`Q(000)=1/3, Q(111)=1/144, Q(222)=1/3`.

Le recouvrement avec la cible vaut 97/144, donc

`TV(D,Q)=47/144 < E_static`.                              (R2.3)

La comparaison stricte a un certificat purement rationnel. Avec a=2^(1/3),
`34^3=39304 < 39366=2*27^3`, donc `a>34/27>1/2`. Comme u^2-u est croissante
sur [1/2,+infini),

`a^2-a > (34/27)^2-34/27 = 238/729 > 47/144`,

la dernière différence valant exactement `1/11664`.

Cette borne compare le témoin à **l'optimum global** de tous les mélanges de
deux produits, pas seulement à une partition particulière ou à une grille de
paramètres. Le HMM peut modifier les ambiguïtés qu'il représente : après le
premier tour, les labels 0 et 1 utilisent l'état 0 ; après le second, les labels
1 et 2 peuvent utiliser l'état 1. Aucune variable latente fixe à deux valeurs
ne reproduit cet avantage pour la distance considérée.

L'optimum sur tous les HMM à deux états n'est pas déterminé ici. Le témoin donne
une borne supérieure de 47/144 ; l'optimum statique donne une séparation, pas
une borne inférieure HMM. De même, cet exemple n'établit pas que des contraintes
de rang à chaque coupure suffisent ou non à une réalisation HMM commune : une
réalisation HMM est explicitement fournie. Il ne faut pas confondre ces questions.

## 6. Audit contradictoire et portée à conserver

- Les produits symétriques à supports disjoints résultent d'une transformation
  prouvée ; ils ne sont pas supposés a priori. La masse finale est normalisée
  par division par c, sans ajouter une composante susceptible de dépasser m.
- Le cas m>=n est exact. Des composantes ou labels de masse nulle sont autorisés.
  Toutes les comparaisons sont non conditionnées et ne post-sélectionnent aucun
  événement rare.
- Les racines algébriques donnent des optima réels. Une implémentation exacte
  à paramètres rationnels doit annoncer un témoin ou une approximation ; le
  HMM de (R2.3) est entièrement rationnel.
- La mémoire latente fixe et la mémoire HMM sont deux classes différentes.
  Aucun théorème de partition n'est transféré à la seconde : (R2.3) réfute
  précisément ce transfert.
- Les tables temporelles et l'enregistreur final ne sont pas compris dans les
  deux états persistants. Aucune graine cachée ne conserve gratuitement X.
- La séparation de classes peut être connue dans la littérature HMM, chaînes
  de tenseurs, mélanges de produits et communications probabilistes. La valeur
  scientifique candidate est l'énoncé exact et sa borne optimale explicite ;
  son originalité reste à établir dans les sources primaires proches.
