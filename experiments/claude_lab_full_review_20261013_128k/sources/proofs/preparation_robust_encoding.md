# Plusieurs préparations ponctuelles : encodeur commun et mémoire persistante

10 octobre 2026. Preuve analytique interne ; nouveauté non établie. Les bornes
entropiques et le codage avec aléa commun doivent être comparés à la littérature
sur communication classique et automates probabilistes. Aucun résultat de
ce fichier n'est présenté comme une priorité scientifique établie.

## 1. Définition précise du problème

Fixons n>=1 labels, m>=1 états et T>=1 tours. Pour chaque préparation i,
la source cible émet le mot constant i^T. Un même encodeur stochastique
E(s|i) lit i une seule fois et prépare un des m états. Un même transducteur
possède ensuite les noyaux normalisés Q_t(y,s'|s), dépendants du temps.
Il ne reçoit plus i ni la préparation. L'horloge est externe et le canal
initial E est explicitement compté comme ressource du problème.

Conditionnellement à l'état transmis par E, la loi future du transducteur
est entièrement déterminée par ses noyaux. Ses aléas frais ne sont pas
corrélés à une variable de l'encodeur restée disponible hors de cet état.
En particulier, une graine commune extérieure accessible à E et Q n'est
pas incluse dans ce modèle. La variante qui l'autorise est traitée au §7.

Écrivons

`s_*(n,m,T)=max_(E,Q) min_i Pr_(E,Q)(Y_1=...=Y_T=i | preparation i)`.

Les noyaux E,Q sont choisis une fois pour toutes les préparations. Comme
`TV(delta_(i^T),Law_Q|E(i))=1-Pr_Q(i^T|E(i))`, l'erreur minimax vaut

`epsilon_*(n,m,T)=1-s_*(n,m,T)`.                          (PR.1)

Il n'existe pas de distribution initiale gratuite a_i sur les labels.
La préparation i peut agir uniquement par E(s|i), dans les m états.

De manière équivalente, on peut demander un même E et un même Q pour toutes
les distributions de préparation p. L'état initial est alors
`mu_p(s)=sum_i p_i E(s|i)`, soit l'image E#p ; il dépend de p par ce seul
canal fixé. Ce n'est pas une initialisation identique et indépendante de p.
Par linéarité des lois et convexité de TV,

`max_p TV(sum_i p_i delta_(i^T), sum_i p_i Law_Q|E(i))`
` = max_i TV(delta_(i^T),Law_Q|E(i))`.

La borne supérieure vient de la convexité et l'égalité inverse des
préparations ponctuelles p=delta_i. Les quantificateurs sont donc bien un
couple (E,Q) commun, puis toutes les préparations p, et non un encodeur
réoptimisé pour chaque p.

## 2. Forme normale avec T partitions

**Lemme.** L'optimum peut être recherché parmi des encodeurs déterministes
f_0(i) et des suites de T partitions P_0,...,P_(T-1), chacune en au plus
m blocs. À chaque tour t, l'émission i est tirée selon une loi
b_(t,B)(i) dans le bloc B=P_(t-1)(i). Après cette émission, l'état devient
f_t(i), l'identifiant de son bloc à la coupure suivante. Les succès sont

`R_i=prod_(t=1)^T b_(t,P_(t-1)(i))(i)`.                  (PR.2)

La dernière mise à jour d'état est arbitraire puisqu'aucun tour ne suit.

### Preuve

Pour un Q fixé, le succès de la préparation i est linéaire en la ligne
E(.|i). Choisir un état maximisant Pr_Q(i^T|s) ne peut le diminuer. Les
lignes de E n'ont pas de contrainte de couplage ; on peut donc choisir
simultanément un encodeur déterministe f_0.

Ensuite, fixer une coupure t<T et les noyaux futurs. Pour chaque label i,
choisir un état f_t(i) maximisant la probabilité du suffixe constant
 i^(T-t). Remplacer toutes les transitions portant l'émission i par une
transition vers f_t(i), en conservant leur probabilité totale d'émission.
Cela augmente ou conserve la probabilité du suffixe constant i depuis
chaque état entrant, simultanément pour tous les i. Effectuer ces
redirections en remontant de t=T-1 à t=1. Par récurrence, les probabilités
de chaque mot constant depuis chaque état initial ne diminuent pas.
On peut alors réoptimiser f_0 si nécessaire.

Désormais, sur le mot constant i, l'état avant le tour t est f_(t-1)(i).
Dans chaque ligne d'émission, les labels n'appartenant pas au bloc
f_(t-1)^(-1)(s) ne contribuent donc à aucun des succès pertinents depuis
l'encodeur choisi. Supprimer ces émissions et redistribuer leur masse sur
les labels de ce bloc ne diminue aucun R_i. Une ligne dont le bloc est vide
peut être complétée arbitrairement. Si une ligne avait toute sa masse hors
du bloc, choisir une loi normalisée quelconque dans ce bloc reste une
amélioration des succès qui étaient nuls à cet endroit.

Cela donne (PR.2). Réciproquement, toute suite de partitions et de lois de
bloc se réalise par les m états représentant les blocs du label courant.
L'encodage f_0 utilise la première partition. Il y a bien T partitions,
et non T-1 plus une distribution initiale libre sur les labels.

## 3. Borne entropique et condition exacte d'égalité

Écrivons `n=m*q+r`, avec `0<=r<m`, et posons 0 log 0=0. Définir

`S=(m-r)*q*log(q)+r*(q+1)*log(q+1)`,
`rho=exp(-T*S/n)`.

**Théorème.** Pour tous n,m,T,

`s_*(n,m,T)<=rho`.                                       (PR.3)

Si n<=m, s_*=1. Si n>m et r=0, s_*=q^(-T). Dans ces deux cas la borne
est atteinte pour tout T. Si n>m et 0<r<m, poser L=r(q+1). Alors

`s_*(n,m,T)=rho  si et seulement si  n divise T*L`.        (PR.4)

Si la divisibilité échoue, s_*<rho strictement. (PR.3) seule ne prétend
pas donner l'optimum exact dans ce cas.

### Preuve de la borne et nécessité de l'égalité

Pour une forme normale ayant tous ses succès positifs,

`min_i R_i <= (prod_i R_i)^(1/n)`
` = exp((1/n)*sum_t sum_i log b_(t,P_(t-1)(i))(i))`.

Dans un bloc B de taille k, la somme des probabilités est un, donc
`sum_(i in B) -log b(i)>=k*log k`, avec égalité exactement lorsque la
loi est uniforme. Répartir n labels entre au plus m blocs minimise
sum_B |B| log|B| avec les tailles équilibrées q et q+1. Ainsi la somme
des pertes logarithmiques est au moins T*S, ce qui prouve (PR.3).
Si un succès est nul, la borne est immédiate.

Supposons n>m, r>0 et l'égalité. Tous les succès sont alors égaux, toutes
les partitions sont équilibrées et toutes les émissions utiles sont
uniformes dans leur bloc. Si d_i compte les grands blocs rencontrés par i,

`R_i=q^(-(T-d_i))*(q+1)^(-d_i)`.

Puisque (q+1)/q>1, l'égalité des R_i exige l'égalité de tous les entiers
d_i. Leur somme est T*L. Leur valeur commune T*L/n doit être entière.

L'optimum existe : E et les noyaux Q vivent dans un produit fini de
simplexes compacts, et min_i Pr_Q(i^T|E(i)) est une fonction continue.
L'absence d'égalité dans (PR.3) lorsque la divisibilité échoue implique
ainsi une inégalité stricte pour le maximum, pas seulement la non-atteinte
d'un supremum.

### Construction d'égalité

Si n>m, r>0 et n divise T*L, identifier les labels à Z/nZ. À la partition
t=0,...,T-1, choisir comme grands ensembles les L labels consécutifs

`G_t={t*L,...,(t+1)*L-1} modulo n`.

Les partager en r blocs de taille q+1 et partager leur complément en
m-r blocs de taille q. Dans chaque bloc, émettre uniformément. Encoder i
par son bloc à t=0, puis réactualiser l'état selon le bloc de chaque label
émis dans la partition suivante.

La concaténation des fenêtres parcourt 0,...,TL-1 modulo n. Chaque label
apparaît exactement D=TL/n fois dans les grands ensembles. Tous les succès
valent donc

`rho=q^(-(T-D))*(q+1)^(-D)`.                              (PR.5)

L'encodeur est déterministe et tous les noyaux sont rationnels. Si r=0,
une partition fixe en blocs de taille q suffit. Si n<=m, encoder chaque
label dans un état distinct et le répéter exactement.

## 4. Comparaison avec une mémoire latente fixe

Dans la classe statique, E choisit l'état latent et Q le conserve pendant
tous les tours ; les émissions sont indépendantes conditionnellement à
cet état, mais peuvent dépendre de t. Alors

`s_static(n,m,T)=ceil(n/m)^(-T)`.                         (PR.6)

En effet, l'encodeur peut encore être déterministe. Il répartit les n labels
en au plus m groupes. Pour un groupe de taille k, la moyenne géométrique
des succès est au plus k^(-T), donc au moins un label a un succès inférieur
ou égal à k^(-T). Le plus grand groupe a taille au moins ceil(n/m).
Réciproquement, une partition équilibrée, avec émission uniforme dans
chaque groupe à chaque tour, atteint (PR.6).

Si n>m, 0<r<m et n divise T*r(q+1), (PR.5) est strictement supérieur à
(q+1)^(-T). La mémoire réactualisée améliore alors strictement le pire
succès de toutes les préparations. Si n<=m ou m divise n, les classes ont
la même valeur. Pour les horizons non divisibles, la comparaison exacte
ne découle pas de (PR.3) seule.

## 5. Rationalité et ressources

Les cas d'égalité ont un optimum rationnel explicite. Dans les autres cas,
la densité des noyaux rationnels et la continuité des succès garantissent
que le supremum rationnel est égal au maximum réel ; cela n'affirme ni
l'atteinte rationnelle ni l'irrationalité de l'optimum général.

| Ressource | Convention du modèle principal |
| --- | --- |
| Préparation i | Lue une fois par E, avant les T émissions |
| Canal initial | E(s|i), vers un des m états ; même E pour tous i |
| Mémoire persistante | Un état parmi m, puis mises à jour de Q |
| Horloge | Temps t connu extérieurement, sans accès supplémentaire à i |
| Aléa | Tirages frais de E et Q ; aucune corrélation extérieure conservée |
| Test final | Transcript entier disponible, succès sur le mot i^T |
| Quantificateurs | Un E et un Q fixés, puis pire cas sur toutes préparations |

Le modèle sans encodeur dépendant de i est différent. Une loi Q indépendante
de i attribue aux n mots constants des masses de somme au plus un. Son pire
succès est donc au plus 1/n, soit une erreur au moins 1-1/n. Ce plancher ne
s'applique pas au modèle (PR.1), où le canal E est explicitement disponible.

## 6. Transfert à l'interface contrôlée modulaire

Identifier les labels à Z/nZ. La source préparée en i répond y_t=i+u_t
modulo n, avec éventuellement u_1=0 selon la convention de première lecture.
Après l'encodage E(s|i), le simulateur ne reçoit que les actions courantes,
jamais i. On considère un même E et un même Q contre toutes les préparations
et toutes les politiques adaptatives autorisées.

La politique qui choisit toujours zéro donne la borne inférieure d'erreur
(PR.1), y compris pour des simulateurs contrôlés quelconques. Pour l'atteindre,
prendre un transducteur optimal du problème non contrôlé, faire générer une
proposition z_t puis répondre y_t=z_t+u_t. Les mises à jour internes suivent
le noyau sur z_t, sans état persistant supplémentaire.

Pour toute politique déterministe et toute préparation, cette transformation
est une bijection causale entre le transcript des propositions et celui des
réponses. Elle conserve donc la distance TV à la cible correspondante. Pour
une politique randomisée, conditionner sur ses aléas puis utiliser la convexité
de TV donne la même borne supérieure. Les aléas du testeur sont indépendants
de la source et des tirages privés du simulateur. La politique peut disposer
de l'identité de la préparation : cela ne change ni la bijection conditionnelle
ni la borne obtenue en choisissant la politique nulle.

Ainsi le minimax contrôlé a également valeur 1-s_*, avec un seul simulateur
pour toutes les politiques. Il ne s'agit pas d'un nouvel encodeur choisi
après observation de la politique ou d'une post-sélection des succès.

## 7. Une graine publique gratuite change exactement la valeur

Considérons maintenant une autre classe : une variable commune theta,
indépendante de la préparation, est accessible gratuitement à E et Q pendant
tout l'horizon. Les noyaux peuvent dépendre de theta, qui n'est pas comptée
dans les m états. La préparation ne peut toujours agir que par E(s|i,theta).
Le pire succès est évalué après moyenne sur theta : la préparation i est
choisie sans observer theta, soit le quantificateur `min_i E_theta R_i(theta)`.
Le testeur peut observer theta avant de choisir ses actions, mais ne peut
pas choisir une préparation i(theta) après cette observation. Alors

`s_public(n,m,T)=min(1,m/n)` pour tout T>=1.              (PR.7)

### Borne supérieure

Conditionnellement à theta, pour chaque i,

`Pr(i^T | E(i,theta),theta)<=max_s Pr_Q(i^T | s,theta)`.

Les n mots constants sont disjoints. Par conséquent

`sum_i max_s Pr_Q(i^T|s,theta)`
` <= sum_s sum_i Pr_Q(i^T|s,theta) <= m`.

Moyenner sur theta, puis minorer la moyenne sur i par le minimum sur i,
donne s_public<=m/n. La borne un est automatique.

### Construction

Si m<n, tirer uniformément theta parmi n fenêtres cycliques de m labels.
Encoder chaque label retenu dans un état distinct et faire répéter ce label
par Q, qui interprète les états à l'aide de theta. Encoder les labels non
retenus arbitrairement dans ces états. Un label fixé appartient à la fenêtre
avec probabilité m/n, réussit exactement dans ce cas et échoue sinon. Le
succès de chaque préparation est donc m/n. Si m>=n, stocker tous les labels.

La graine peut être finie et uniforme, et les noyaux rationnels. Elle tient
cependant lieu d'information persistante extérieure : sans elle, les mêmes
m états ne permettraient pas d'interpréter les différentes fenêtres. Cette
construction n'appartient pas au modèle principal.

Par exemple n=3,m=2,T=1 donne succès public 2/3. Sans graine extérieure,
(PR.6) donne le succès exact 1/2 à un tour ; même la borne entropique
2^(-2/3), environ 0,62996, est inférieure à 2/3. Ce contre-exemple montre
pourquoi une mixture gratuite de couples (E,Q) ne doit pas être glissée
dans les quantificateurs du théorème principal.

Si l'adversaire peut au contraire choisir la préparation après avoir observé
theta, le critère devient `E_theta min_i R_i(theta)`. Chaque couple fixé
(E_theta,Q_theta) a un pire succès au plus s_* ; l'aléa public ne peut donc
pas dépasser s_*, et une graine constante atteint s_*. Cette inversion des
quantificateurs rétablit exactement la valeur du modèle principal.
