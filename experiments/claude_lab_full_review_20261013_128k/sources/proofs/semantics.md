# Sémantique, calcul exact et règles de transformation

Ces arguments sont des preuves mathématiques examinables, non des preuves Lean
compilées. Les règles de métrique, de couplage et de clôture par contexte sont
des outils connus ; aucune originalité fondationnelle n'est revendiquée.
Notations et interfaces : `RESEARCH_QUESTION.md`.

## Politiques randomisées et programmation dynamique

Fixons les deux modèles et une politique utilisant une bande aléatoire privée
R indépendante de l'hypothèse et du système. Pour chaque r, la politique est
une fonction déterministe des histoires. Ses lois sous P et Q sont mélangées
avec les mêmes poids de r. La convexité de TV donne
`TV(∫P_r dmu,∫Q_r dmu)<=∫TV(P_r,Q_r)dmu<=max_r TV(P_r,Q_r)`.
Les alphabets et l'horizon étant finis, seules un nombre fini de politiques
déterministes distinctes existent. Le supremum est donc leur maximum.
Cela reste vrai si la bande est incluse dans le transcript du testeur.
Cela ne permet pas de mélanger les simulateurs Q en conservant gratuitement
la graine choisissant leur comportement futur : cette graine serait une mémoire.

À une histoire commune h de longueur t, soient alpha et beta les vecteurs de
masses jointes `(h,état)` sous P et Q. Ce sont des sous-probabilités : ne pas
les normaliser. Définissons F_t pour la contribution optimale des descendants :

    F_T(alpha,beta) = |sum(alpha)-sum(beta)|/2
    F_t(alpha,beta) = max_u sum_y F_(t+1)(alpha K^P_(t+1,u,y),
                                        beta K^Q_(t+1,u,y)).

Justification par induction rétrograde : les feuilles contribuent exactement
à TV. À une histoire, une seule action est choisie avant de voir y ; ensuite
chaque observation autorise une continuation indépendante. Les choix de
continuation sur deux histoires distinctes n'imposent aucune compatibilité
supplémentaire à une politique à historique complet. Cela justifie le max-somme,
et non somme-max. Une branche de masse nulle des deux côtés contribue zéro.
Le résultat est `F_0(rho_P,rho_Q)`.

Le générateur mémorise les vecteurs et extrait un témoin. Le vérificateur
`certificates/verify.py` ne l'importe pas : il énumère l'arbre complet
actions/observations et recalcule aux feuilles les sommes sur chemins cachés.
Il calcule aussi la valeur du témoin par une traversée séparée. Les tests du
noyau comparent encore à l'énumération de toutes les politiques sur de petits
horizons. Ces voies partagent la sémantique mathématique mais pas le code de
propagation ; elles ne constituent pas une validation externe.

## Le contrôle obligatoire

Pour a→a, b→c, c→b, C(a)=C(b)=0, C(c)=1, les préparations a et b ont la même
observation initiale 0. Au prochain pas, la loi est respectivement delta_0
et delta_1. Un prédicteur initialisé par ce seul 0 produit UNE loi Bernoulli(q).
Ses erreurs sont q et 1-q. Leur maximum est au moins 1/2 et le prédicteur
équitable atteint cette valeur. Cela vaut aussi avec une randomisation privée
de l'initialisation, puisqu'elle produit encore une seule loi marginale.
Un label distinguant a et b permet deux prédictions distinctes et erreur zéro.
La borne 1/2 est celle d'un pas ; elle n'est pas extrapolée sans preuve à la
loi de plusieurs sorties successives d'un prédicteur sans mémoire.

## Conditions locales utilisables

Une partition C est un lumping exact si, pour tout t,u,y,z' et tous s,s~ dans
le même bloc, `sum_(C(s')=z') K_t(y,s'|s,u)` est la même. Cela définit un noyau
quotient. Avec préparation poussée par C, induction sur les transcripts donne
égalité de toutes leurs lois, même pour actions adaptatives. Le code vérifie
effectivement ces égalités ; une partition donnée n'est pas supposée valide.

Version approchée suffisante : fixons des epsilon_t dans [0,1]. Pour chaque t,s,u, la TV entre la loi de
`(y,C(s'))` et `L_t(y,z'|C(s),u)` est <=epsilon_t. Partant d'états reliés et
avec préparations couplées sans erreur, couplons ces sorties par couplage maximal
tant que leurs transcripts et blocs concordent. La politique prend la même
action sur chaque branche concordante. À chaque pas, la probabilité
conditionnelle de conserver cette concordance est >=1-epsilon_t. Donc

    Delta_T(P,Q) <= 1-prod_t(1-epsilon_t) <= sum_t epsilon_t.

Une erreur initiale eta dans [0,1] donne `1-(1-eta)prod_t(1-epsilon_t)`.
Toute borne brute supérieure à 1 est tronquée à 1 avant cette formule.
C'est une condition suffisante universelle sur les états concernés, pas une
caractérisation de toute abstraction. C'est un contrôle classique de couplage,
à comparer à Bian–Abate et Haesaert–Soudjani–Abate dans la matrice ; aucune
nouveauté n'est attribuée à cette borne.

## Petit langage typé

Syntaxe : `Model(I,S,rho,K)`, `Adapter(I<-J,A,a0,F,G)`, et `Wrap(A,P)`.
I=(U,Y,T) est l'interface interne et J=(V,W,T) l'interface externe.
Un adaptateur causal à a états choisit `u_t` à partir de son état, t et v_t ;
après avoir reçu y_t, il émet w_t et met à jour son état. Les noyaux F,G
sont normalisés. Une étape externe consomme exactement une étape interne.
Il n'accède pas à l'état caché de P. Sa préparation et son aléa sont indépendants
de celui de P. Les états de Wrap sont des paires, donc au plus a*|S| états.
Des adaptateurs successifs de tailles a,b utilisent au plus a*b états ;
la borne sur leurs bits s'additionne. Cette borne supérieure ne prétend pas
être toujours minimale. Les tables de paramètres et l'horloge sont comptées à part.

Gamma contient les interfaces, préparations, horizons, classes de politiques,
bornes de mémoire et hypothèses d'indépendance. Le jugement
`Gamma |- P ≈_(epsilon,T,all) Q` signifie exactement `Delta_T(P,Q)<=epsilon`
pour CHAQUE paire de préparations explicitement autorisée. La représentation
et les tailles de mémoire des deux objets font partie de Gamma.

Règles prouvées :

1. Identité : `P ≈_(0,T,all) P`, par égalité des lois.
2. Symétrie pour interfaces et préparations communes : TV est symétrique.
3. Substitutions successives : de P≈_epsilon Q et Q≈_eta R déduire
   `P≈_min(1,epsilon+eta) R`. Pour chaque politique commune, appliquer la
   triangulaire de TV puis prendre le supremum. La garantie intermédiaire doit
   concerner LE MÊME Q et les mêmes préparations, pas des simulateurs choisis
   séparément par expérience.
4. Changement d'interface par UN adaptateur commun A :
   `Wrap(A,P)≈_epsilon Wrap(A,Q)`. Fixer les bandes aléatoires du testeur externe
   et de A. Ils induisent une politique interne admissible et une fonction
   déterministe envoyant le transcript interne vers le transcript externe.
   La contraction de TV par cette fonction donne epsilon. Mélanger les bandes
   indépendantes préserve la borne. Les ressources passent de (|S|,a) à a|S|.
5. Simulations avec interfaces différentes : écrire `P≈_epsilon Wrap(A,Q)`
   à l'interface de P. La transformation `Q --A--> P` est orientée ; ne pas
   l'appeler une distance symétrique entre interfaces différentes. Pour
   `Q≈_eta Wrap(B,R)`, les règles 3 et 4 donnent
   `P≈_(epsilon+eta) Wrap(A,Wrap(B,R))`, avec mémoire a*b*|S_R|.

Ces règles ne concernent pas une concaténation temporelle de blocs arbitrairement
corrélés. Aucune règle générale de composition parallèle n'est introduite ici.
Il faudrait préciser indépendance des préparations, interface d'entrelacement
et budgets avant une telle extension.

## Règle fausse et correction

Remplacer `all` par des mots d'actions fixés à l'avance invalide la règle 4
pour un adaptateur qui utilise les observations pour choisir l'action suivante.
Les défis de `proofs/adaptivity.md` ont `Delta_ol=d^(1-T)` mais `Delta_all=1`.
L'adaptateur qui mémorise le dernier défi et y répond (d états de sélection)
obtient une séparation parfaite. Il n'est pas permis d'appeler cela une
violation de la contraction de TV : le contexte a changé la classe de tests.
Correction : utiliser la classe adaptative fermée par ces adaptateurs, ou
facturer explicitement le facteur de conversion de classes démontré dans cette preuve.

## Post-sélection

Si P et Q ont TV delta et si un événement E a masses p>0 et q>0, alors
`TV(P(.|E),Q(.|E)) <= min(1,delta/max(p,q))`.
Preuve : supposons q>=p. Soit A inclus dans E avec
`a=P(A|E)>=b=Q(A|E)` réalisant l'écart conditionnel. L'événement E\A donne
`delta >= q(1-b)-p(1-a) = q(a-b)+(q-p)(1-a) >= q(a-b)`.
L'autre ordre est symétrique. Une positivité uniforme p,q>=alpha donne
delta/alpha ; une masse nulle rend un conditionnement non défini.

Exemple rationnel : masse commune 1-eta sur «hors E», et masses eta sur deux
issues distinctes de E. TV non conditionnée=eta, TV conditionnée=1. Sans
borne inférieure sur la probabilité de E, pas de garantie conditionnelle
uniforme issue d'une petite erreur non conditionnée.
