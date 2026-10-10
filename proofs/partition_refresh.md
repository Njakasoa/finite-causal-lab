# Forme normale par partitions successives pour une cible diagonale

10 octobre 2026. Preuve analytique ; revue contradictoire interne, pas de
formalisation compilée. Nouveauté candidate dans le périmètre de l'audit
`literature/round2.md`, sans priorité scientifique établie.

## 1. Modèle, objectif et énoncé

Fixons n>=1 labels, T>=2 lectures et m>=1 états persistants. Une préparation
unique est donnée. Le temps est externe et les noyaux peuvent dépendre de t.
Les noyaux produisent **conjointement** une observation et le prochain état :
`K_t(i,s'|s)`. Il s'agit donc de la convention HMM à émission de transition.
Le budget m ne doit pas être transféré sans conversion aux HMM dont l'émission
est une fonction probabiliste de l'état seul. Aucun accès gratuit aux anciennes
sorties et aucune graine persistante supplémentaire ne sont permis.

La cible est `D_p(i,...,i)=p_i`, nulle ailleurs, avec p une loi quelconque.
Le transcript complet est disponible au test final. Pour toute loi Q,

`TV(D_p,Q)=1-sum_i min(p_i,q_i)`, où `q_i=Q(i,...,i)`.

**Théorème de domination diagonale.** Pour tout HMM Q d'au plus m états, il
existe un HMM Q' d'au plus m états tel que `Q'(i^T)>=Q(i^T)` pour chaque i,
et qui possède la forme suivante :

- le premier label a une loi a ; après l'avoir émis, l'état est `f_1(i)` ;
- pour t=2,...,T, l'état courant s émet suivant une loi `b_t(s,.)` supportée
  dans le bloc `{i:f_(t-1)(i)=s}` ;
- après l'émission i au temps t<T, l'état est `f_t(i)`.

Chaque `f_t:{1,...,n}->{1,...,m}` définit une partition d'au plus m blocs.
Les lignes correspondant à un bloc vide sont arbitraires et normalisées ;
elles sont inaccessibles dans cette construction. L'état final est arbitraire.

Ainsi, un optimum pour toute cible diagonale peut être choisi dans cette
classe. L'état dépend du label courant et du temps, sans dépendre de l'ancien
état. Il ne s'agit pas de supposer a priori une partition des états de Q.
La transformation préserve seulement les garanties diagonales annoncées ;
elle ne prétend pas préserver la loi des autres transcripts.

## 2. Redirection arrière des transitions

Commençons avec n'importe quel Q. Pour un temps t<T, fixons tous les noyaux
strictement futurs. Pour un label i et un état s', notons

`V_(t+1)(s',i)=Pr(i,...,i aux temps t+1,...,T | état après t = s')`.

Choisissons `f_t(i)` parmi les états maximisant cette quantité. Pour chaque
état entrant s, conservons la probabilité d'émettre i,

`b_t(s,i)=sum_(s') K_t(i,s'|s)`,

et remplaçons la ligne par

`K'_t(i,s'|s)=b_t(s,i) * 1[s'=f_t(i)]`.

La contribution de l'émission i suivie uniquement de i passe de
`sum_(s') K_t(i,s'|s)V_(t+1)(s',i)` à
`b_t(s,i) max_(s')V_(t+1)(s',i)`, et ne diminue donc pas. Cette comparaison
vaut pour chaque s et i, y compris les états ou préfixes inaccessibles. Elle
augmente simultanément toutes les probabilités q_i : les termes concernant
des labels différents appartiennent à des sorties différentes du noyau.

Appliquons cette opération pour t=T-1,T-2,...,1. Chaque opération compare le
modèle courant au modèle suivant avec ses noyaux futurs déjà fixés. La
monotonie des q_i se conserve donc par composition. Les contraintes obtenues
aux temps ultérieurs restent satisfaites. Le dernier état peut être fixé à
une constante puisque rien ne le lit. La loi jointe de la première sortie
et du nouvel état est désormais `a_i 1[s'=f_1(i)]` ; l'ancien état initial
peut être remplacé par un état déterministe sans modifier cette loi jointe.

À ce stade, tous les états après émission sont des fonctions f_t du label
émis. Les émissions peuvent encore sortir du bloc courant.

## 3. Élagage des émissions sans contribution diagonale

Au temps t>=2, le chemin diagonal du label i, s'il existe, arrive dans l'état
`f_(t-1)(i)`. Dans toute autre ligne s, la valeur `b_t(s,i)` ne contribue à
**aucune** probabilité d'un mot constant. Enlevons ces valeurs et distribuons
leur masse dans le bloc non vide `{i:f_(t-1)(i)=s}`. Aucune probabilité utile
ne diminue et chaque ligne reste normalisée. Si ce bloc est vide, aucune
trajectoire après t-1 ne peut arriver dans s, car l'état y est toujours dans
l'image de f_(t-1). Une ligne normalisée arbitraire convient.

La forme normale annoncée est atteinte. Pour chaque label,

`q_i = a_i prod_(t=2)^T b_t(f_(t-1)(i),i)`.                 (P.1)

La famille originale est compacte : un produit fini de simplexes décrit
l'initialisation et les noyaux à m états. Sa TV est continue. Un optimum
existe sur les réels. Lui appliquer la domination donne un optimum de la
forme normale. Des états inaccessibles permettent de remplacer «au plus m»
par «exactement m» sans modifier l'optimum.

## 4. Réduction finie et invariance par réordonnancement

Réciproquement, toute suite de partitions et toutes les distributions décrites
au §1 définissent un HMM admissible, en envoyant l'émission i dans f_t(i).
L'optimum HMM vaut donc exactement

`1-max_(partitions,a,b) sum_i min(p_i,a_i prod_(t=2)^T b_t(f_(t-1)(i),i))`.

Il reste une optimisation continue non convexe et un choix fini de partitions.
Cette réduction n'est ni une relaxation ni une affirmation d'efficacité
polynomiale. Elle retire les transitions cachées stochastiques inutiles pour
cette cible précise.

Chaque facteur de (P.1) est associé à un bloc d'une partition. L'ordre des
T-1 partitions n'intervient pas dans les produits diagonaux. Permuter ces
partitions, en emportant les distributions de leurs blocs, définit un autre
HMM admissible avec exactement les mêmes q_i et la même TV à D_p. Les lois
complètes des deux HMM peuvent être différentes.

Plus généralement, supposons qu'un même sous-ensemble non vide B apparaisse
c fois parmi les blocs, avec distributions `r_1,...,r_c` sur B. Posons

`v_i=(prod_(j=1)^c r_j(i))^(1/c)` et `Z=sum_(i in B) v_i<=1`.

L'inégalité est Hölder. Si Z>0, remplacer les c distributions par `r_i=v_i/Z`
augmente chaque produit `prod_j r_j(i)` d'un facteur `Z^(-c)>=1`. Si Z=0,
ces produits sont tous nuls et n'importe quelle loi commune les domine.
On peut donc choisir une seule distribution par **bloc distinct**, répétée
à chacune de ses occurrences, sans perdre d'optimalité. Ce regroupement vaut
même si B apparaît au sein de partitions différentes.

## 5. Saturation de la diagonale après optimisation de l'initialisation

Fixons la suite des partitions et les émissions futures, et écrivons
`k_i=prod_(t=2)^T b_t(f_(t-1)(i),i)`.
La meilleure initialisation maximise `sum_i min(p_i,a_i k_i)` sur le simplexe
des a. Pour `k_i>0`, posons `d_i=min(p_i,a_i k_i)`. Le problème équivaut au
programme linéaire de sac à dos fractionnaire

`max sum_i d_i`, avec `0<=d_i<=p_i`, `sum_(i:k_i>0) d_i/k_i<=1`,

et `d_i=0` si k_i=0. L'aller est immédiat ; au retour, prendre
`a_i=d_i/k_i`, puis distribuer la masse initiale restante arbitrairement,
ne peut diminuer le recouvrement. Les valeurs optimales sont donc égales.
Un sommet optimal du programme a au plus une coordonnée strictement comprise
entre 0 et p_i. Une meilleure solution après redistribution contredirait déjà
l'optimalité du programme.

Il existe ainsi un optimum global HMM dont le recouvrement diagonal comprend
des labels entièrement couverts, des labels ignorés et au plus un label
partiellement couvert. Ce constat ne rend pas convexe l'optimisation des
émissions futures et ne prescrit pas quels labels seront couverts.

## 6. Retour aux interventions adaptatives : égalité minimax exacte

La réduction précédente traite d'abord une interface d'action singleton.
On peut la transférer, avec le même budget mémoire, à une famille contrôlée
explicite. Étiquetons les labels par `Z/nZ`, prenons `U=Y=Z/nZ`, et tirons
une seule fois `X~p`. La source à n états émet X au premier tour (action
ignorée), puis `y_t=X+u_t mod n` à chaque tour ultérieur. L'action est choisie
avant l'observation ; les politiques ne voient que leurs transcripts.

Soit E_HMM(p,m,T) le minimum de TV du problème non contrôlé ci-dessus. Alors

`inf_(UN Q contrôlé, <=m états) sup_(TOUTES politiques pi)
 TV(Law(P|pi),Law(Q|pi)) = E_HMM(p,m,T)`.                 (P.2)

**Borne inférieure.** Fixons toutes les actions à zéro. Tout Q contrôlé devient
un HMM à m états, et les sorties de P sont T copies de X. Son erreur ne peut
être inférieure à E_HMM. Cette politique est admissible dans le supremum.

**Borne supérieure.** Prenons un HMM optimal R à m états. Q exécute ses noyaux
en ignorant les actions pour son évolution cachée. Il émet la proposition z_1
au premier tour, puis `y_t=z_t+u_t mod n`. Cela ne demande aucun registre
supplémentaire : la sortie est calculée dans le noyau du tour courant.

Pour chaque politique déterministe pi, la transformation du mot des
propositions z en transcript est injective et possède l'inverse causal
`z_1=y_1`, `z_t=y_t-u_t mod n`. Les actions successives sont déterminées par
le transcript déjà reconstruit. TV est inchangée par cette bijection sur les
transcripts possibles. La source P correspond à la proposition constante X,
donc chaque politique déterministe a exactement l'erreur `TV(D_p,R)`.

Une politique randomisée est un mélange de politiques déterministes obtenu
en fixant tous ses tirages privés indépendants. La convexité de TV majore
son erreur par la même valeur. Le choix constant d'actions donne l'égalité
pour le supremum. Le même Q convient donc à toutes les politiques, dans
l'ordre des quantificateurs annoncé.

La même preuve s'applique à la classe des mémoires latentes fixes de taille m,
à condition que l'état latent soit effectivement conservé. Il en résulte un
transfert exact des deux optima et de leur séparation, pas seulement d'un
témoin pour une politique choisie.

## 7. Rationalité, portée et questions ouvertes

Pour des paramètres réels, tous les minima mentionnés existent. Les noyaux
rationnels sont denses dans les noyaux stochastiques ; à horizon fini les lois
et la distance adaptative (maximum fini sur les politiques déterministes)
sont continues. Les infima rationnels et les minima réels coïncident, sans
qu'un optimum rationnel soit nécessairement atteint.

Pour un HMM initial rationnel, les redirections arrière et l'élagage peuvent
eux-mêmes être choisis rationnels. La symétrisation géométrique du §4 peut
introduire des racines ; elle constitue une réduction analytique réelle.

Cette forme normale dépend du support particulier de D_p. Rien ne démontre
qu'elle soit valable pour une cible à plusieurs types de mots, ni pour des
HMM stationnaires ou un coût de compteur autonome. Elle ne prouve pas non
plus qu'une collection de factorisations indépendantes aux différentes
coupures admet une réalisation commune au même budget mémoire.

Le premier cas résolu où partitions successives et partition fixe se séparent
est traité dans `dynamic_three_symbol.md`. Les cas arbitraires n,m,T restent
ouverts au-delà des réductions et des classes explicitement résolues.
