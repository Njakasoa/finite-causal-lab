# Répétition uniforme avec exactement un état de mémoire manquant

Date : 2026-10-10. Statut : théorème analytique de cette session, avec revue
interne ; originalité non établie. La formule couvre le cas n=m+1 pour tous
les horizons finis. Elle ne détermine pas l'optimum pour tous les couples n,m.
Les assertions de nouveauté restent soumises à l'audit primaire du laboratoire.

## 1. Modèle et énoncé

Soient m>=1, n=m+1 et T>=2. La source choisit X uniforme sur n labels et émet
T copies de X. La préparation est fixée, l'interface d'action est singleton,
et l'observateur lit le transcript entier. La cible est la loi diagonale D.
Un simulateur Q est un transducteur classique à au plus m états persistants,
avec noyaux dépendant du temps `K_t(y,s'|s)` : ce sont des émissions sur les
transitions. L'horloge est externe. Aucun historique ou aléa persistant
supplémentaire n'est accessible gratuitement aux noyaux. Nous optimisons la
TV non conditionnée de la loi complète.

Notons N=T-1. Écrivons `N=m*k+s`, avec `0<=s<m`. Formons un vecteur de comptes
r comportant s entrées k+1 et m-s entrées k. Soit `ell=min(m,N)` le nombre
strictement positif de ces comptes.

Pour chaque lambda dans (0,1) et chaque r_j>0, soit t_j(lambda) l'unique racine
t dans (0,1) de

`lambda*t^(r_j+1)+t=1`.

Il existe une unique valeur lambda_* dans (0,1) vérifiant

`lambda_* + sum_(r_j>0) t_j(lambda_*)^(-r_j) = 1+ell`.       (OMS.1)

**Théorème.** Le minimum réel sur tous les simulateurs à m états est

`E_(m+1,m,T) = 1/(m+1) - F`,
`F = lambda_* /(m+1) * prod_(r_j>0) (1-t_j(lambda_*))^r_j`.   (OMS.2)

Un seul simulateur réalise cette borne pour l'interface fixée ; il n'est pas
choisi après l'expérience. La construction et la preuve de la borne
inférieure figurent ci-dessous. Le minimum est strictement inférieur à
1/(m+1) pour tout T fini. Les noyaux rationnels ont le même infimum par
densité et continuité ; aucune irrationalité générale ni non-atteinte
rationnelle générale n'est affirmée ici.

Si N=mk, les comptes sont tous égaux et t_j=t, où t est l'unique racine dans
`[(m/(m+1))^(1/k),1]` de

`(m+1)*t^(k+1)-(m-1)*t-1=0`.

Alors la formule devient

`E_(m+1,m,m*k+1)=1/(m+1) - (1-t)^T/(1+(m-1)*t)`.           (OMS.3)

Dans cette spécialisation k>=1. Pour T=1, un état suffit à émettre une loi
quelconque et l'erreur vaut zéro ; ce cas est séparé de la construction.

## 2. Réduction à des partitions successives

La normalisation causale prouvée dans `partition_refresh.md` s'applique : on
peut choisir un optimum dont l'état après l'émission d'un label i au tour t
est `f_t(i)`. Les émissions depuis l'état s au tour t+1 sont supportées par le
groupe `{i:f_t(i)=s}`. La masse diagonale d'un label est donc

`q_i = a_i * prod_(t=2)^T b_(t,f_(t-1)(i))(i)`,

avec a loi initiale et b une loi sur chaque groupe. Cette réduction ne suppose
pas les partitions avant l'optimisation : elle domine composante par composante
la diagonale de chaque transducteur arbitraire.

Rappel de sa justification : en parcourant les temps à rebours, on conserve
la probabilité totale de chaque émission i depuis chaque état, mais on envoie
son état suivant vers celui maximisant la probabilité du suffixe constant i.
Tous les mots constants deviennent au moins aussi probables. Une fois les
états post-émission déterministes, toute émission depuis un état ne contenant
pas son label dans le groupe précédent ne contribue à aucun mot constant ;
on peut la redistribuer sur les labels de ce groupe. Les groupes vides ont
des noyaux arbitraires et ne contribuent pas à la diagonale.

Chaque partition peut ensuite être raffinée jusqu'à avoir exactement m=n-1
groupes : une paire et m-1 singletons. Lorsqu'un groupe est scindé, normaliser
sa loi d'émission sur chaque sous-groupe ne diminue aucune probabilité utile.
Si un sous-groupe recevait une masse nulle, une loi normalisée quelconque
sur celui-ci domine ses anciennes probabilités, toutes nulles.
Les partitions de coupures différentes se raffinent indépendamment, car les
états sont les identifiants des groupes de la coupure courante et les noyaux
peuvent dépendre du temps. Cette opération reste dans m états.

Ainsi, à chaque coupure, une seule paire de labels peut rester confondue.
L'ordre des coupures n'affecte pas les produits définissant q_i, même si les
lois complètes hors diagonale peuvent changer.

## 3. Les paires doivent former une étoile

Fixons les noyaux des tours 2,...,T, et écrivons `q_i=a_i R_i`, avec
`0<=R_i<=1`. Optimiser le recouvrement `sum_i min(1/n,a_i R_i)` en a est un
programme linéaire de sac à dos fractionnaire après le changement
`z_i=min(1/n,a_i R_i)` :

`max sum_i z_i`, sous `0<=z_i<=1/n`, `sum_(R_i>0) z_i/R_i<=1`.

Les coordonnées associées à R_i=0 sont nulles. Un sommet optimal possède au
plus une coordonnée strictement intermédiaire entre 0 et 1/n.

Un modèle à m états peut déjà donner un recouvrement strictement supérieur à
m/n : conserver exactement m-1 labels dans des singletons et appliquer au
couple restant une approximation indépendante ayant un recouvrement
strictement supérieur à celui d'un unique label, comme dans `memory_minimax.md`.
Un recouvrement égal à 1 est impossible : à une coupure, les deux labels
de sa paire ont des rendements de somme au plus 1 ; saturer leurs deux
plafonds coûte au moins 4/n, et saturer les n-2 autres coûte au moins
(n-2)/n, soit un total supérieur à 1. Par conséquent, un optimum global a
exactement m coordonnées au plafond 1/n et une coordonnée strictement entre
0 et 1/n, que nous appelons le label rare. Le terme
«rare» désigne sa petite masse diagonale sous Q ; X reste uniforme sous D.

Deux labels pleins ne peuvent appartenir à la même paire à une coupure.
S'ils le faisaient, leurs rendements satisferaient `R_i+R_j<=1`, car les deux
probabilités à cette coupure somment à 1 et les autres facteurs sont au plus 1.
Saturer ces deux coordonnées consommerait au moins

`1/(n*R_i)+1/(n*R_j)>=4/n`

de la masse initiale. Les m-2 autres coordonnées pleines consommeraient au
moins (m-2)/n. Le total serait au moins `(m+2)/(m+1)>1`, impossible.

Toutes les paires sont donc constituées du label rare et de l'un des m labels
pleins : elles forment une étoile. Pour m=1, cette conclusion est immédiate,
car il n'existe qu'une paire. Soit r_j le nombre d'occurrences de la paire
reliant le rare au label plein j ; `sum_j r_j=N`.

Pour les r_j occurrences d'une paire, les probabilités données au label plein
peuvent être remplacées par une même valeur t_j. En effet, si ces probabilités
sont p_1,...,p_r, posons

`A=(prod_h p_h)^(1/r)`, `B=(prod_h (1-p_h))^(1/r)`.

Hölder donne A+B<=1. Remplacer toutes les occurrences par `t=A/(A+B)` augmente
ou préserve les deux produits utiles. Quand A+B=0, les deux produits sont
nuls et une valeur arbitraire ne les diminue pas. Ainsi le même biais t_j
à chaque occurrence de cette paire suffit.

Les rendements sont désormais

`R_j=t_j^r_j` pour chaque label plein,
`R_rare=prod_j (1-t_j)^r_j`.

Quand r_j=0, le rendement plein vaut 1 et ce facteur rare est absent. Saturer
les m coordonnées pleines impose `a_j=1/(n*R_j)`. La masse initiale restante
est attribuée au label rare. Nous devons donc maximiser

`F = (1-(1/n)*sum_j t_j^(-r_j)) * prod_j (1-t_j)^r_j`,        (OMS.4)

avec la convention `t_j^0=1` et des paramètres admissibles rendant le premier
facteur non négatif. Le recouvrement total est m/n+F.

## 4. Preuve que les comptes optimaux sont équilibrés

Pour r_j>0, posons `u_j=t_j^(-r_j)-1`. Pour r_j=0, le coût utile est u_j=0.
Alors `u_j>=0`, `sum_j u_j<=1`, et

`F=(1-sum_j u_j)/n * prod_j g_(r_j)(u_j)`,
`g_r(u)=(1-(1+u)^(-1/r))^r`, pour r>0.

Pour comparer des comptes réels, prolongeons `log g_0(u)=0` pour tout u>=0.
Ce prolongement n'ajoute pas d'avantage à un compte nul : y dépenser un u>0
réduit strictement le facteur `1-sum u` sans augmenter aucun autre facteur,
donc un optimum utilise u=0 pour chaque compte nul.

La fonction `h(x)=log(1-exp(-x))` est croissante et concave sur x>0. Sa
perspective `H(r,L)=r*h(L/r)` est conjointement concave en r>0,L>0, et
croissante en L. Puisque `L(u)=log(1+u)` est concave,

`log g_r(u)=H(r,log(1+u))`

est conjointement concave en (r,u). Le prolongement à r=0 décrit ci-dessus
est son prolongement supérieur fermé ; pour r>0,u=0, la valeur est -infini.
On peut aussi vérifier les inégalités aux frontières par limite depuis des
paramètres strictement positifs.

Par conséquent,

`log(1-sum u_j)-log n + sum_j log g_(r_j)(u_j)`

est conjointement concave en r,u sur `sum r_j=N`, `u_j>=0`, `sum u_j<1`.
Sa valeur maximisée en u est une fonction V(r) concave et symétrique des comptes.
Pour justifier la concavité de cette maximisation, prendre des paramètres u
arbitrairement proches de l'optimum pour deux comptes, puis les mélanger : le
domaine de u est convexe, et la concavité jointe fournit l'inégalité voulue.
La symétrie vient de la permutation des labels pleins.

Si deux comptes entiers valent a et b avec a>=b+2, le vecteur où ils deviennent
a-1 et b+1 est une combinaison convexe du vecteur initial et du vecteur avec
ces deux coordonnées échangées. Les deux extrémités ont la même valeur V ;
la concavité montre que ce transfert ne diminue pas V. En répétant, on atteint
un vecteur dont les coordonnées diffèrent d'au plus 1. Ainsi les comptes
k et k+1 décrits dans l'énoncé réalisent l'optimum global.

Cette étape compare les performances réellement optimisées ; elle ne suppose
pas que tous les biais t_j soient égaux lorsque les comptes sont différents.

## 5. Optimisation des biais et unicité de l'équation scalaire

Fixons les comptes équilibrés, et ne gardons que les ell comptes positifs.
Le domaine `u_j>=0`, `sum u_j<=1` est compact. Le produit F est continu, vaut
zéro si l'un des u_j actifs est nul ou si leur somme vaut 1, et est strictement
positif en certains points intérieurs. Un maximum est donc intérieur.

Posons `lambda=1-sum u_j`. La dérivée de log F par rapport à u_j donne

`-1/lambda + t_j^(r_j+1)/(1-t_j)=0`.

D'où `lambda*t_j^(r_j+1)+t_j=1`. En utilisant
`u_j=t_j^(-r_j)-1`, la définition de lambda donne exactement (OMS.1).

Pour lambda>0 fixé, la fonction `lambda*t^(r+1)+t` est strictement croissante
en t, de 0 à 1+lambda. Elle possède une unique racine de valeur 1 dans (0,1).
Cette racine t(lambda) diminue strictement avec lambda. La fonction

`G(lambda)=lambda+sum_(r_j>0) t_j(lambda)^(-r_j)`

est donc strictement croissante. Sa limite en 0 est ell. En lambda=1, chacun
des termes inverses est strictement supérieur à 1, donc G(1)>1+ell. Il existe
une unique solution de G(lambda)=1+ell dans (0,1). Tout maximum intérieur
satisfait cette équation, donc le point ainsi défini est l'unique optimum des
biais pour les comptes fixés. La formule (OMS.2) suit.

## 6. Construction du simulateur et borne rationnelle

Choisir n labels, un rare et m pleins. À chaque coupure, utiliser une paire
rare/plein j, avec les comptes équilibrés prescrits ; l'ordre peut être fixé
arbitrairement. Les autres labels sont des singletons. Il y a exactement m
groupes à chaque coupure, utilisés comme m états persistants.

Au premier tour, émettre le plein j avec probabilité
`a_j=1/(n*t_j^r_j)` (ou 1/n pour r_j=0), et le rare avec la masse restante
`a_rare=lambda_*/n`. Après chaque émission, stocker le groupe du label dans la
partition de la coupure courante. Au tour suivant, un singleton émet son label
certainement ; une paire rare/plein j émet le plein avec probabilité t_j et le
rare avec 1-t_j. Mettre ensuite l'état à jour selon la partition suivante.

Les noyaux sont normalisés et n'utilisent que l'état courant, le temps et un
tirage frais. Les diagonales pleines valent exactement 1/n ; la diagonale rare
vaut F. La TV est donc `1/n-F`, ce qui atteint la borne inférieure démontrée.

Des approximations rationnelles des biais optimaux peuvent être choisies dans
le domaine admissible. Par exemple, prendre des t_j rationnels légèrement
supérieurs aux valeurs optimales diminue les masses initiales pleines et
laisse une masse rare positive. Les quantités a_j sont alors rationnelles,
ainsi que tous les noyaux. Par continuité, leur erreur tend vers (OMS.2).
Cela établit l'égalité des infima réel et rationnel, sans affirmer que la valeur
optimale serait toujours irrationnelle.

## 7. Horizons multiples, contrôles et limites

Quand N=mk, la symétrie et l'unicité imposent un biais commun t. Les équations
`lambda=n-m*t^(-k)` et `lambda*t^(k+1)=1-t` donnent

`n*t^(k+1)-(m-1)*t-1=0`.

Sur l'intervalle `[(m/n)^(1/k),1]`, le membre de gauche est strictement
croissant ; il est négatif à l'extrémité gauche et positif à droite. La racine
est donc unique. Enfin,

`F=lambda/n*(1-t)^(mk)=(1-t)^T/(n*t^(k+1))`
`                         =(1-t)^T/(1+(m-1)*t)`,

ce qui prouve (OMS.3).

Contrôles exacts :

- m=1,n=2 : toutes les coupures utilisent la même paire ; t=2^(-1/T) et
  `E=1/2-(1-2^(-1/T))^T`, conforme au premier jalon.
- T=2, tout m : une seule paire est utilisée, donc la mémoire mise à jour ne
  procure pas encore de classe supplémentaire ;
  `E=2*(sqrt(2)-1)/(m+1)`.
- m=2,n=3,T=3 : t=(1+sqrt(13))/6 et
  `E=(13*sqrt(13)-41)/18`, conforme à `dynamic_three_symbol.md`.
- Plus généralement T=3 et m>=2 : seules deux paires sont actives, avec les
  mêmes biais que le cas m=2. L'erreur vaut
  `(13*sqrt(13)-41)/(6*(m+1))`, strictement inférieure à celle de toute mémoire
  latente fixe de taille m pour cette cible. Cette comparaison suit de la
  séparation à trois labels, simplement multipliée par 3/(m+1).

La preuve établit une erreur positive à m=n-1 états, alors que n états gardent
le label exactement. Elle n'impose pas une borne sur la taille de la
représentation des paramètres algébriques ni sur une horloge interne. Elle
ne concerne pas des politiques disposant d'une observation d'état caché,
une mémoire externe gratuite ou une classe modifiée par post-sélection.
L'absence d'actions dans cette famille doit rester explicite : elle sépare
les classes de mémoire temporelle, sans prétendre résoudre tout problème
contrôlé ou quantique.

## 8. Avantage strict de la mise à jour dès deux états et trois tours

Pour la même cible, l'optimum des mémoires latentes fixes à m valeurs est

`E_static=(1-(2^(1/T)-1)^T)/(m+1)`,

par `round2_candidates.md`. Sa réalisation optimale est une paire fixe et
m-1 singletons : dans la réduction en étoile, ses comptes valent
`r=(N,0,...,0)`. Le paramètre optimal utile u* de cette paire appartient à
(0,1), car son gain F est strictement positif et s'annule aux extrémités.

Supposons m>=2 et T>=3, donc N>=2. Posons alpha=1/N. Scindons le compte N en
N-1 et 1, et le paramètre u* en `(1-alpha)*u*` et `alpha*u*`. La somme des
paramètres u, donc le facteur `1-sum u`, reste identique. Pour 0<beta<1 et
u*>0, la concavité stricte du logarithme donne

`log(1+beta*u*) > beta*log(1+u*)`.

La perspective H est strictement croissante en son second argument et
homogène de degré un. Par conséquent,

`log g_(beta*N)(beta*u*)`
` = H(beta*N,log(1+beta*u*))`
` > H(beta*N,beta*log(1+u*))`
` = beta*log g_N(u*)`.

Appliquer ceci à beta=alpha et beta=1-alpha montre que le produit des deux
nouveaux facteurs g est strictement supérieur au facteur initial. Le nouveau
simulateur a donc un gain F strictement plus grand et une erreur strictement
plus petite que l'optimum statique. L'optimisation des biais puis l'équilibrage
des comptes ne peuvent que renforcer cette inégalité.

Ainsi, dans la famille n=m+1, la mémoire mise à jour bat strictement toute
mémoire latente fixe de même taille pour **chaque m>=2 et T>=3**. Pour m=1,
les deux classes coïncident. Pour T=2, une seule coupure est présente et leurs
optima sont égaux ; pour T=1 ils sont nuls. Cette séparation est une comparaison
avec l'optimum global de la classe statique, non avec une heuristique de
partition particulière.

## 9. Corollaire contrôlé avec toutes les expériences adaptatives

Le transfert exact (P.2) de `partition_refresh.md` donne une version contrôlée
sans mémoire supplémentaire. Identifier les n labels à Z/nZ. La source émet
X au premier tour, puis `y_t=X+u_t mod n` ; chaque action précède son observation.
Les politiques connaissent leurs actions et leurs observations antérieures,
mais pas X autrement que par cette interface. La préparation uniforme est
fixée. Alors la valeur (OMS.2) est aussi exactement

`inf_(UN simulateur Q à m états) sup_(TOUTES politiques causales pi)`
`    TV(Law(P|pi),Law(Q|pi))`.

La borne inférieure utilise les actions constamment nulles. Pour la borne
supérieure, le simulateur optimal construit ci-dessus génère une proposition
z_t puis émet `z_t+u_t mod n`, en ignorant u_t dans l'évolution de son état.
Pour chaque politique déterministe, le transcript et le mot des propositions
sont reliés par une bijection causale, puisque `z_t=y_t-u_t mod n` aux tours
ultérieurs. La TV ne change donc pas. Fixer l'aléa privé indépendant des
politiques randomisées puis utiliser la convexité fournit la même garantie.
Le même simulateur et la même initialisation conviennent à toutes les politiques.

Ce corollaire transforme l'optimum de mémoire temporelle en une garantie
uniforme adaptative pour une interface d'interventions réversibles explicite.
Il ne permet pas de remplacer ces interventions par un menu physique
arbitraire sans nouvelle preuve.
