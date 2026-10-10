# Deux états manquants : extension exacte et frontière suivante

Date : 2026-10-10. Statut : preuve analytique et témoin rationnel ; revue
interne, nouveauté non établie. La preuve conserve les conventions de transducteur à émissions sur
transitions, horloge externe et préparation fixée que `one_missing_state.md`.
Aucun état externe, historique gratuit ou graine persistante non comptée
n'est autorisé.

## 1. Énoncé pour n=m+2

Soient m>=1, n=m+2 et T>=2. La cible D est uniforme sur les n mots constants
de longueur T. Les simulateurs ont au plus m états persistants, des noyaux
`K_t(y,s'|s)` dépendant du temps et une lecture finale illimitée du transcript.
La distance est la TV de la loi complète, sans post-sélection.

Écrivons `N=T-1=m*k+s`, avec `0<=s<m`. Choisissons des comptes r_j égaux à k+1
pour s labels et à k pour les m-s autres. Soit ell le nombre de comptes positifs.
Pour lambda dans (0,2), définissons t_j(lambda) dans (0,1), pour r_j>0, par

`lambda*t_j^(r_j+1)+t_j=1`.

Il existe une unique solution lambda_* dans (0,2) de

`lambda_* + sum_(r_j>0) t_j(lambda_*)^(-r_j)=2+ell`.         (R3.1)

**Théorème.** L'erreur minimale réelle sur tous les transducteurs à m états est

`E_(m+2,m,T)=2/(m+2)-F`,
`F=lambda_* /(m+2) * prod_(r_j>0) (1-t_j(lambda_*))^r_j`.    (R3.2)

Un optimum peut ignorer complètement un label, reproduire exactement la masse
diagonale 1/n de m labels, et reproduire partiellement celle du dernier label.
Cette assertion concerne l'optimum de l'erreur globale, pas une obligation de
préserver toutes les marginales ou tous les labels.

Les noyaux rationnels ont le même infimum par approximation continue. Nous
n'affirmons pas de non-atteinte rationnelle pour tous les paramètres m,T.

## 2. Pourquoi seulement m labels peuvent être pleinement couverts

La domination diagonale de `partition_refresh.md` permet de considérer les
partitions successives et leurs lois d'émission. À émissions futures fixées,
l'optimisation de l'initialisation est un programme linéaire dont un optimum
possède des coordonnées couvertes à 1/n, au plus une coordonnée partiellement
couverte, et les autres nulles.

Supposons que m+1 labels soient couverts à 1/n. À une coupure, ils occupent au
plus m états ; deux labels i,j sont donc dans un même bloc. Leurs rendements
R_i,R_j, c'est-à-dire leurs probabilités de compléter le mot constant après
le premier label, satisfont `R_i+R_j<=1`. Saturer ces deux masses diagonales
exige une masse initiale au moins

`1/(n*R_i)+1/(n*R_j)>=4/n`.

Les m-1 autres labels saturés coûtent chacun au moins 1/n. Le coût initial
total serait donc au moins `(m+3)/n>1`, contradiction. Aucun modèle ne peut
couvrir pleinement plus de m labels.

Un recouvrement strictement supérieur à m/n est néanmoins réalisable : choisir
m labels dont les rendements sont suffisamment proches de 1, puis attribuer
une masse initiale positive à un label supplémentaire de rendement positif.
Une réalisation explicite utilise une paire fixe et m-1 singletons, avec un
biais t<1 suffisamment proche de 1 dans la paire. Les m masses pleines coûtent
alors strictement moins que 1, et le produit rare reste positif.

Ainsi, un optimum a exactement m masses diagonales au plafond 1/n, une masse
strictement intermédiaire et une masse nulle. Le label de diagonale nulle peut
être retiré de tous les noyaux sans dégrader les autres diagonales : supprimer
son poids initial, renormaliser les lois des groupes après sa suppression,
puis redistribuer l'éventuelle masse initiale libérée. Les groupes de masse
nulle admettent une loi normalisée arbitraire sur leurs labels restants.
Un groupe devenu vide est inutilisé. Cela conserve au plus m états.

Nous pouvons donc travailler sur m+1 labels utiles, tout en gardant le plafond
1/n=1/(m+2) imposé par la cible originale.

## 3. Réduction en étoile et budget égal à deux

Raffinons chaque partition des m+1 labels utiles en m groupes : une paire et
m-1 singletons. Normaliser les émissions sur les sous-groupes ne diminue
aucune probabilité utile ; un sous-groupe de masse nulle peut recevoir une loi
arbitraire. Les partitions se raffinent indépendamment à chaque coupure.

Si deux labels pleins partagent une paire, les saturer coûte au moins 4/n.
Les m-2 autres labels pleins coûtent au moins (m-2)/n. Comme n=m+2, le total
vaut déjà 1 : il ne reste aucune masse initiale au label partiel, dont la
diagonale doit pourtant être positive. C'est impossible. Pour m=1, il n'y a
qu'un label plein et l'étoile est immédiate.

Chaque paire relie donc le label partiel, appelé rare, à l'un des m labels
pleins. Écrivons r_j le nombre d'occurrences de la paire rare/j. Comme dans
`one_missing_state.md`, Hölder permet de prendre un même biais t_j à toutes
les occurrences d'une paire, sans dégrader la diagonale. La somme des comptes
vaut N=T-1.

Un label plein j a rendement `t_j^r_j` et reçoit une masse initiale
`a_j=1/(n*t_j^r_j)`. Quand r_j=0, cette masse est 1/n. En posant
`u_j=t_j^(-r_j)-1` pour les comptes positifs, la masse initiale restante vaut

`a_rare=(2-sum_j u_j)/n`.

Le gain de recouvrement au-dessus de m/n est

`F=(2-sum_j u_j)/n * prod_j g_(r_j)(u_j)`,
`g_r(u)=(1-(1+u)^(-1/r))^r`,

avec u_j>=0 et somme au plus 2. Pour les comptes nuls, u_j=0 et le facteur
est absent. Un gain F>=1/n donnerait m+1 labels pleinement couverts, déjà
exclu ; le plafond de la masse rare est donc automatiquement respecté.

## 4. Équilibrage, optimum des biais et construction

La preuve de concavité de `one_missing_state.md`, §4, s'applique en remplaçant
`log(1-sum u)` par `log(2-sum u)`. En détail,

`log g_r(u)=r*log(1-exp(-log(1+u)/r))`

est conjointement concave en (r,u), par perspective d'une fonction concave
croissante et composition avec log(1+u). Pour r=0, le prolongement supérieur
vaut 0 ; y dépenser u>0 ne procure aucun bénéfice. La valeur maximisée en u
est une fonction concave et symétrique des comptes r. Transférer une unité
d'un compte a à un compte b lorsque a>=b+2 revient à prendre une combinaison
convexe du vecteur original et de celui où a,b sont échangés. Ce transfert
ne diminue pas la valeur. Des comptes équilibrés k,k+1 sont donc optimaux.

À comptes fixés, F est continu sur le simplexe compact de budget 2. Il vaut
zéro si l'un des u_j actifs est nul ou si leur somme vaut 2, et il est positif
en des points intérieurs. Tout maximum est intérieur. Poser
`lambda=2-sum u_j` et dériver log F donne

`lambda*t_j^(r_j+1)=1-t_j`.

La définition de lambda fournit (R3.1). Pour chaque compte actif, la racine
t_j(lambda) décroît strictement avec lambda. Ainsi
`G(lambda)=lambda+sum t_j(lambda)^(-r_j)` croît strictement, de la limite ell
en zéro à une valeur strictement supérieure à 2+ell en lambda=2. La solution
est unique. Tout maximum intérieur doit la réaliser, ce qui prouve (R3.2).

Le simulateur utilise les m groupes de la partition courante comme états. Il
émet initialement les m labels pleins avec les masses a_j ci-dessus et le
rare avec `a_rare=lambda_*/n`; le label ignoré a masse nulle. À chaque coupure,
les singletons émettent leur label, et la paire rare/j émet j avec t_j ou le
rare avec 1-t_j. L'état suivant est le groupe de cette émission dans la
partition suivante. Les comptes sont équilibrés ; leur ordre est libre.
Cette réalisation ne conserve aucun registre supplémentaire.

Pour des noyaux rationnels, prendre des biais rationnels légèrement supérieurs
aux biais optimaux, puis les masses initiales `1/(n*t_j^r_j)`, donne des lois
rationnelles admissibles et convergentes. L'erreur converge vers (R3.2).

## 5. Horizons multiples et comparaison avec la mémoire fixe

Lorsque N=mk, k>=1, tous les biais sont égaux à l'unique racine t dans
`[(m/(m+2))^(1/k),1]` de

`(m+2)*t^(k+1)-(m-1)*t-1=0`.

L'équation résulte de `lambda=m+2-m*t^(-k)` et
`lambda*t^(k+1)=1-t`. La monotonie sur l'intervalle et les signes aux
extrémités garantissent l'unicité. Le gain vaut alors

`F=(1-t)^T/(1+(m-1)*t)`.

Pour T=2, une seule paire est utilisée et

`E_(m+2,m,2)=2*(sqrt(3)-1)/(m+2)`.

Cette valeur coïncide avec celle des mélanges de m produits, comme elle doit
le faire avec une seule coupure.

L'optimum latent fixe pour n=m+2, obtenu dans `round2_candidates.md`, vaut

`E_static=(2-(3^(1/T)-1)^T)/(m+2)`.

Il correspond à une unique paire répétée N fois. Pour m>=2,T>=3, scinder ce
compte N en N-1 et 1 et son paramètre u*>0 proportionnellement améliore
strictement le produit des facteurs g, grâce à
`log(1+alpha*u*)>alpha*log(1+u*)` pour 0<alpha<1. Le budget somme u, donc le
facteur 2-somme u, reste inchangé. L'optimum dynamique est donc strictement
meilleur que l'optimum latent fixe dans tous ces cas. Les preuves détaillées
de perspective et de scission sont celles de `one_missing_state.md`, §§4 et 8,
avec le budget 2 ici explicité.

## 6. Cas exact n=4,m=2,T=3 et témoin rationnel

Les comptes sont (1,1). Le biais optimal est

`t=(1+sqrt(17))/8`,
`F=(71-17*sqrt(17))/32`,
`E=(17*sqrt(17)-55)/32`.

Un témoin rationnel utilise t=2/3, avec états 0,1. Les paires des deux premiers
tours indiquent `(observation, état suivant)` :

| Tour et état | Distribution |
| --- | --- |
| 1, état initial | (0,0): 3/8 ; (1,0): 1/4 ; (2,1): 3/8 |
| 2, état 0 | (0,0): 2/3 ; (1,1): 1/3 |
| 2, état 1 | (2,1): 1 |
| 3, état 0 | observation 0 : 1 |
| 3, état 1 | observation 1 : 1/3 ; observation 2 : 2/3 |

Le label 3 est ignoré. Les masses diagonales sont
`(1/4,1/36,1/4,0)`, et la TV contre les quatre mots constants uniformes vaut
exactement **17/36**.

Cette valeur bat déjà l'optimum latent fixe. Avec a=3^(1/3), celui-ci vaut
`(3/4)*(a^2-a)`. Or `36^3=46656<46875=3*25^3`, donc a>36/25. Il s'ensuit

`E_static > (3/4)*((36/25)^2-36/25)=297/625 > 17/36`,

la dernière différence valant `67/22500`. La séparation possède ainsi un
certificat rationnel indépendant des approximations décimales des racines.
Le calcul est aussi archivé dans `experiments/round3/four_symbol_witness.json` ;
`check_four_symbols.py` compare le noyau principal au vérificateur par chemins
du premier jalon. Cette vérification porte sur le témoin, pas sur les lemmes
universels du théorème.

## 7. Transfert contrôlé et limites

Pour l'interface contrôlée `y1=X`, `y_t=X+u_t mod n` aux tours suivants, le
même optimum est obtenu dans l'ordre

`inf_(UN Q à m états) sup_(TOUTES politiques adaptatives) TV(P^pi,Q^pi)`.

Les actions constamment nulles donnent la borne inférieure. La construction
supérieure produit ses propositions avec le transducteur ci-dessus puis les
translate par l'action courante ; pour chaque politique déterministe, le mot
de propositions et le transcript sont reliés par une bijection causale.
La convexité traite les politiques randomisées privées indépendantes. C'est
le transfert (P.2) de `partition_refresh.md`, sans mémoire persistante ajoutée.

L'extension suivante n=m+3 n'est pas établie ici. À T=2, m+1 labels peuvent
déjà être pleinement couverts : une paire reçoit la masse 4/n et émet les deux
labels indépendamment avec probabilités 1/2, tandis que m-1 singletons reçoivent
1/n chacun. Le coût total est `(m+3)/n=1`. Deux autres labels sont ignorés et
l'erreur vaut 2/n, optimum donné par la formule CP. Cela invalide l'argument
«exactement m labels pleins et un strictement partiel» utilisé ci-dessus.
Il ne réfute pas numériquement à lui seul un prolongement de la formule,
qui coïncide avec cette valeur frontière à T=2.

De plus, pour n=m+3, une paire de deux labels parmi m labels pleins ne coûte
plus toute la masse initiale : la borne `(m+2)/n` est strictement inférieure
à 1. L'argument qui impose une étoile cesse donc de fonctionner. La prochaine
question est la structure optimale avec cette marge supplémentaire, et non
une extrapolation sans preuve du théorème présent.
