# Tous horizons à succès supérieur à un quart : forêts de chemins

10 octobre 2026. Preuve analytique de la boucle onze, relue par root,
counterexamples et three_round_literature ; aucun défaut identifié.
Le théorème extrémal spectral utilisé est connu et attribué ci-dessous.
La classification opérationnelle et son coloriage sont des conséquences
mathématiques à auditer ; aucune nouveauté ni formalisation compilée annoncée.

## 1. Contrat et énoncé

La préparation i appartient à n labels. Un unique canal E(s|i) lit i une
fois et transmet un des m états comptés ; un unique transducteur produit
T observations en actualisant ces mêmes m états. Les noyaux joints sont
normalisés, dépendent du temps externe, et ne relisent ni i ni les anciennes
observations. Aucun aléa commun extérieur ne persiste. Toutes les
préparations p utilisent E#p ; E et les noyaux sont fixés avant p et avant
la politique. Dans l'interface modulaire, l'action u_t précède l'observation
y_t, la source répond i+u_t modulo n, et la politique observe le transcript
complet. La réduction causale de `preparation_robust_encoding.md` donne

    s(n,m,T)=max_(E,Q) min_i Pr_Q(i^T|E(i)), erreur TV=1-s(n,m,T).

Pour T>=2 et n>m>=1, poser d=n-m et D=T*d.

**Théorème SC.1.** Si D<n, poser c=n-D et L=ceil(n/c). Alors

    s(n,m,T)=sigma_L=1/[4*cos(pi/(L+2))^2].                (SC.1)

La valeur est réalisée par des partitions ne contenant que des paires et
des singletons. Leurs incidences forment c chemins dont les nombres de
labels diffèrent d'au plus un. De plus, pour tous T>=2 et n>m,

    s>1/4 si D<n ; s=1/4 si D=n ; s<1/4 si D>n.          (SC.2)

Les cas n<=m donnent s=1 et T=1 donne s=1/ceil(n/m), traités séparément.
Dans SC.1, n>m et T>=2 imposent L>=2. Les valeurs sur le bord D=n sont
rationnelles. Ailleurs les probabilités réelles algébriques peuvent être
approchées par des rationnels sans état persistant supplémentaire.

## 2. Hypergraphe d'incidence et obstruction des cycles

La forme normale déjà démontrée donne T partitions en au plus m blocs,
y compris la partition de l'encodeur. Raffiner chaque partition jusqu'à
exactement m blocs non vides ne diminue aucun succès : sur un sous-bloc,
renormaliser les anciennes probabilités par sa masse, laquelle vaut au
plus un. Une masse nulle se complète arbitrairement et n'affecte pas cette
domination. Il suffit donc de borner les calendriers à exactement m blocs.

Le calendrier devient un hypergraphe H T-parti T-uniforme : ses sommets
sont les T*m blocs temporels et ses n arêtes étiquetées sont les labels.
Chaque label appartient à un bloc par partie. Les poids b(v,i) d'incidence
somment à un à chaque sommet et son succès est R_i=prod_(v in i)b(v,i).
Le graphe biparti d'incidence a T*m+n sommets, T*n liens et aucun isolé.
Des arêtes hypergraphiques parallèles restent des labels distincts.

Supposons que ce graphe d'incidence contienne un cycle simple alternant
j>=2 blocs v_1,...,v_j et j labels i_1,...,i_j. À chacun des j blocs,
les deux poids des labels adjacents ont somme au plus un et produit au
plus 1/4. Tous les autres poids intervenant dans prod_a R_(i_a) sont au
plus un. Les blocs et labels du cycle étant distincts,

    prod_(a=1)^j R_(i_a)<=4^(-j), donc min_i R_i<=1/4.    (SC.3)

Cela traite aussi j=2 et donc les intersections multiples ou les arêtes
parallèles. Un calendrier dont le succès dépasse 1/4 doit avoir une
incidence acyclique, donc une forêt. Son nombre de composantes est alors

    (T*m+n)-T*n=T*m-(T-1)*n=n-T*(n-m)=c.                (SC.4)

Chaque composante contient au moins un label. Si c>0, l'une d'elles
contient au moins L=ceil(n/c) labels. Si c<=0, aucune telle forêt n'existe.

## 3. Antécédent spectral précis et borne optimale

Écrire Lambda(H)=max_(x>=0,sum x_v^T=1) T*sum_i prod_(v in i)x_v.
La correspondance de `partition_hypergraph_bridge.md` donne, pour ce
calendrier, max_b min_i R_i=Lambda(H)^(-T), avec le maximum des rayons
des composantes lorsqu'il y en a plusieurs.

Zhang, Li et Guo, *Uniform hypergraphs with the first two smallest spectral
radii*, arXiv:1808.08590v1 (26 août 2018), théorème 2, p.10 du PDF :
parmi les hypergraphes simples connexes k-uniformes à a arêtes, le chemin
lâche est l'unique minimum du rayon spectral. Leur tenseur d'adjacence a
coefficient 1/(k-1)! (p.2), et leur rayon est donc exactement notre Lambda,
sans facteur supplémentaire. Source primaire consultée :
<https://arxiv.org/pdf/1808.08590>.

Une composante d'incidence acyclique ne possède pas d'arêtes parallèles
et satisfait les hypothèses de ce théorème avec k=T. Pour un chemin lâche
à a arêtes, Lambda^T=4*cos(pi/(a+2))^2. On peut obtenir cette formule par
suppression des feuilles uniformisantes puis par le spectre du chemin
ordinaire ; la construction directe du §4 la vérifie également. Cette
quantité croît strictement avec a>=1. La composante ayant au moins L
labels impose donc s<=sigma_L. Les calendriers cycliques satisfont déjà
s<=1/4<sigma_L. Cela borne toutes les partitions, et donc tous les
transducteurs du contrat, sans supposer des paires au départ.

Le minimum du chemin n'est pas un résultat nouveau du laboratoire.
L'apport à examiner ici est son application à toutes les parties de taille
m, avec calcul exact du nombre de composantes et réalisation temporelle.

## 4. Réalisation à T couleurs et lois explicites

Supposons D<n. Répartir les n labels en c=n-D chaînes disjointes de
tailles a_j dans {floor(n/c),ceil(n/c)}, de somme n. Une chaîne à a
labels contient a-1 jonctions-paires. Le nombre total de jonctions est
n-c=D=T*d. Les ordonner chaîne après chaîne et leur attribuer cycliquement
les couleurs 0,1,...,T-1 sans réinitialiser le compteur entre chaînes.

Deux jonctions adjacentes d'une chaîne sont consécutives dans cet ordre,
donc ont des couleurs distinctes puisque T>=2. Chaque couleur forme un
matching, et chaque couleur apparaît exactement d fois. À la partition
de couleur t, prendre ces d paires et tous les autres labels en singletons.
Le nombre de blocs est d+(n-2d)=n-d=m. Les nombres de singletons sont
non négatifs, car T*d<n et T>=2 impliquent 2d<n. Le graphe des coïncidences
est exactement la forêt de chaînes choisie ; les sommets d'hypergraphe
restants sont des feuilles, d'où c chemins lâches T-uniformes.

Voici des probabilités explicites sans résolution de tenseur. Sur une
chaîne de a>=2 labels numérotés 1,...,a, poser theta=pi/(a+2),
sigma=1/(4*cos(theta)^2) et, sur la jonction {j,j+1}, donner au label j
la probabilité

    p_j=sqrt(sigma)*sin(j*theta)/sin((j+1)*theta), 1<=j<a.

L'autre label reçoit 1-p_j. Ces nombres sont dans (0,1), p_1=sigma,
(1-p_(j-1))*p_j=sigma et 1-p_(a-1)=sigma. Chaque label a donc succès
sigma ; les singletons émettent leur label avec probabilité un. Une
chaîne de taille un a succès un. La valeur sigma est aussi optimale pour
une chaîne : un succès minimal b>sigma imposerait p_1>=b>sigma, puis
p_j>=b/(1-p_(j-1)), strictement au-dessus des valeurs explicites par
récurrence ; le dernier succès 1-p_(a-1) serait alors strictement sous
sigma<b, contradiction. Cela vérifie la formule spectrale du chemin
utilisée au §3. Le pire succès de la forêt est celui de ses plus grandes
chaînes, soit sigma_L.

Les identités se vérifient aussi par la récurrence F_0=F_1=1,
F_(j+1)=F_j-sigma*F_(j-1). En effet,

    F_j=sigma^(j/2)*sin((j+1)*theta)/sin(theta),
    p_j=sigma*F_(j-1)/F_j, F_(a+1)=0.

Encoder un label par son bloc de couleur zéro. Au tour t, émettre selon
la loi de son bloc, puis actualiser l'état au bloc du label émis dans
la couleur suivante. Les derniers états sont arbitraires. Cela utilise
exactement m états à chaque coupure et n'accède plus à la préparation.
Le transfert modulaire des sorties établit la garantie simultanée pour
toutes les politiques adaptatives sans mémoire supplémentaire.

Pour un certificat rationnel, choisir 0<b<=sigma_L, poser p_1=b puis
p_j=b/(1-p_(j-1)) sur chaque chaîne. Les probabilités sont rationnelles,
les labels intérieurs et le premier ont succès b, et le dernier a succès
au moins b. Par récurrence et monotonie, chaque p_j(b) est inférieur
ou égal au p_j(sigma_a) explicite, donc reste dans (0,1) ; le dernier
succès est supérieur ou égal à sigma_a>=b. Aucune approximation flottante ne constitue
la preuve du résultat réel ; elle n'est pas nécessaire à cette construction.

## 5. Frontière D=n et stricte séparation au-delà

Si D=n, on a n=T*d. Pour T>=3, répartir les labels en d cycles disjoints
de longueur T et colorer les arêtes de chaque cycle par les T couleurs,
une fois chacune. Pour T=2, utiliser d paires et deux occurrences de
chaque paire, de couleurs différentes. Chaque couleur est un matching
de d paires, donc donne encore exactement m=n-d blocs. Tous les labels
rencontrent deux paires ; les probabilités 1/2 donnent R_i=1/4. SC.3–4
interdisent un succès plus grand, donc s=1/4.

Pour tout entier k>=1,

    k*log(k)>=2*(k-1)*log(2),

avec égalité exactement pour k=1 ou k=2. Pour k>=2, cela suit de la
croissance de k*log(k)/(k-1), dont la dérivée vaut
(k-1-log(k))/(k-1)^2>0 ; k=1 se traite séparément. La borne géométrique
sur les probabilités dans chaque bloc donne donc, pour T partitions
raffinées à m blocs,

    s<=exp[-sum_(t,B) |B|*log|B| / n]
      <=2^[-2*T*(n-m)/n]=2^(-2D/n).                    (SC.5)

Si D>n, cette borne est strictement inférieure à 1/4. Cela termine SC.2.
Elle ne donne pas l'optimum exact dans le régime D>n.

## 6. Réduction auxiliaire valable au-delà du seuil

Un bloc B de taille k, avec loi (p_i), admet une domination par k-1
collisions de paires. Choisir un centre c dans B. Pour chaque i!=c,
créer la paire {c,i}, avec probabilités p_i pour i et 1-p_i pour c.
Tous les labels autres que c conservent leur facteur p_i. Le centre
reçoit prod_(i!=c)(1-p_i)>=1-sum_(i!=c)p_i=p_c, par l'inégalité de
l'union (ou récurrence). Les singletons ne nécessitent aucune collision.

Appliquer cela à toutes les partitions raffinées à m blocs produit
exactement D=T(n-m) paires successives, chaque fois complétées de
singletons. Ce calendrier possède n-1 états et D tours. Il domine les
succès label par label du calendrier initial, d'où

    s(n,m,T)<=s(n,n-1,T(n-m)) pour n>m, T>=1.             (SC.6)

Cette comparaison change à la fois la mémoire et l'horizon ; elle ne
prétend pas réaliser les paires supplémentaires dans le budget initial.
Le coloriage du §4 fournit précisément cette réalisation dans le régime
D<n,T>=2. La borne SC.6 reste valide lorsque D>=n ; aucune égalité générale
n'est annoncée dans ce régime. Pour D=1, le membre de droite relève du
cas à un seul tour, sans difficulté.

## 7. Nombre exact d'états sous une tolérance d'erreur donnée

Fixer T>=2, n>=1 et 0<=epsilon<3/4. Définir l'entier fini

    K_e=max{a>=1 : sigma_a>=1-epsilon}.

La suite sigma_a décroît strictement de sigma_1=1 vers 1/4 ; cette
définition conserve les cas d'égalité, sans arrondi trigonométrique.
Le nombre minimal d'états permettant une erreur TV au plus epsilon,
avec un même encodeur et modèle contre toutes préparations et politiques,
est exactement

    m_min(n,T,epsilon)
      =ceil(((T-1)*n+ceil(n/K_e))/T).                    (SC.7)

En effet, la condition s>=1-epsilon>1/4 impose soit m>=n, soit D<n.
Dans ce dernier régime, SC.1 et la monotonie donnent ceil(n/c)<=K_e,
équivalent à c>=ceil(n/K_e). Remplacer c=T*m-(T-1)*n puis prendre le
plus petit entier m donne SC.7. Ce nombre est compris entre un et n ;
le cas m=n, où s=1, est ainsi inclus. Lorsque K_e=1, la formule donne n.

Exemples exacts : n=100,T=10,epsilon=2/3 donne K_e=4 et m_min=93 ;
pour epsilon=1/2, K_e=2 et m_min=95. Pour epsilon<1/2, K_e=1 et il
faut n états.

Au bord epsilon=3/4, la trichotomie SC.2 donne s>=1/4 exactement quand
T(n-m)<=n (ou m>=n, déjà inclus dans cette inégalité). Par conséquent,

    m_min(n,T,3/4)=ceil((T-1)*n/T).                      (SC.8)

La construction rationnelle du §5 réalise le bord lorsque D=n ; lorsque
D<n, les chemins réalisent strictement mieux. Aucune formule complète
n'est annoncée pour epsilon>3/4.

SC.7–8 définissent d'abord le minimum sur les noyaux réels, comme s dans
le contrat. Pour epsilon rationnel dans [0,3/4], ces nombres d'états sont
aussi suffisants avec des noyaux rationnels : dans le régime strictement
souscritique prendre b=1-epsilon<=sigma_L dans la récurrence du §4, et
au bord D=n utiliser les biais 1/2. Les labels isolés restent déterministes.
La nécessité suit de la borne réelle. Pour une tolérance irrationnelle
exactement égale à 1-sigma_L, ce texte ne promet pas l'atteinte de l'optimum
par des noyaux rationnels ; la densité assure seulement l'approximation.

## 8. Exemples et limites

- T=2 retrouve la formule connue du dépôt dans n<2m, puisque c=2m-n.
- n=m+1,T=3 : n=4 donne 1/3 ; n=5 donne (3-sqrt(5))/2 ;
  n>=6 donne 1/2. Le cas n=3 se trouve à la frontière et donne 1/4.
- T=3,n=7,m=5 : d=2,c=1,L=7, donc s=1/[4*cos(pi/9)^2].
- T=4,n=9,m=7 : d=2,c=1,L=9, donc s=1/[4*cos(pi/11)^2].
- Lorsque n/c est entier, tout calendrier raffiné optimal a ses c
  composantes de taille exactement L ; par l'unicité du théorème spectral,
  chacune est un chemin lâche. Cette conclusion vise les calendriers
  raffinés optimaux, sans déclarer unique le transducteur ou ses noyaux.

SC.1 est une preuve analytique reposant sur un théorème primaire explicite,
la forme normale et les calculs ci-dessus. Aucune grille de probabilités,
aucune optimisation flottante et aucune recherche finie n'est utilisée
pour affirmer sa portée universelle. SC.1 ne classe pas les valeurs
strictement sous 1/4, et ne démontre aucune nouveauté bibliographique.
