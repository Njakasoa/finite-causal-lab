# Revue indépendante de la relaxation générale à marges entières

10 octobre 2026, boucle treize. Revue analytique du fichier
`general_horizon_integer_margins.md` (288 lignes), empreinte SHA-256 :

    f325f03e7ed21cfe28c9aac11bc1140a9ade01a0c831a71f70b378337449a62f

Cette revue porte sur l'intégralité du texte à cette empreinte, ainsi que
sur le contrat et les normalisations invoqués dans
`preparation_robust_encoding.md` et `partition_hypergraph_bridge.md`.
Elle n'est ni une formalisation compilée, ni un certificat expérimental,
ni une nouvelle vérification exhaustive de tous les résultats historiques
auxquels ces deux fichiers renvoient.

**Conclusion : aucune erreur mathématique identifiée dans GH.1–GH.13,
la classification de l'égalité ou la construction entière.** Le résultat
opérationnel exact est limité aux classes où GH.5 est satisfaite. La
précision de convention au premier tour a été apportée et vérifiée en section 6.
La priorité n'est pas établie par cette revue ni par l'audit borné.

## 1. Réduction et minimum scalaire

Les opérations de mélange changent deux marges entières d_i,d_j en
d_i−1,d_j+1 lorsque d_i−d_j>=2. Elles préservent les autres marges et
font décroître strictement la somme des carrés des marges concernées.
Leur terminaison et la forme q/q+1 sont donc justifiées. La contraction
de la norme par une matrice bistochastique agit dans le bon sens : si
B=(P_1 tensor ... tensor P_T)A, l'évaluation de B en x fait intervenir
P_t^t x dans A. Aucune conservation des entrées entières n'est utilisée.

La concavité après passage aux puissances T-ièmes est conjointe sur le
produit des simplexes : chaque monôme est la moyenne géométrique de T
variables, une de chaque mode. Les permutations internes et celles des
modes donnent bien un argument commun à deux niveaux. Le facteur de
normalisation est l+r z^T, sans facteur T ou factorielle supplémentaire.

La droite entre les points k et k+1 est sous la suite z^j sur les indices
ENTIERS, y compris hors de cet intervalle, lorsque z>1. Sa stricte
inégalité ailleurs établit simultanément la borne et la localisation de
tous les supports d'égalité. Pour b=0, les contraintes de masse et de
moyenne éliminent également la couche k+1.

J'ai recalculé la dérivée de GH.3. Son signe est celui de GH.4, dont
la valeur en 1 est Trl. Les coefficients non nuls ont une seule variation
de signe. Si k=0, le facteur z au voisinage de zéro ne crée pas de
racine positive supplémentaire ; b>0 dans ce cas. Si k=T−1, le terme
de plus haut degré restant est négatif puisque a>0. Si b=0, k appartient
à {1,...,T−1}. Ces observations valident l'unicité du maximum intérieur
dans tous les cas annoncés. L'évaluation en 1 puis AM–GM au maximum
positif donnent bien

    n/m < lambda <= l q u^T+r(q+1)v^T
                   = q+1-l u^T < q+1.

## 2. Nécessité sans supposer les marges équilibrées

Le passage crucial de la section 5 est correct et ne repose pas sur
l'affirmation erronée selon laquelle l'égalité de contraction imposerait
P_t=I.

La chaîne d'égalités impose ||P_t^t X||_T=1 pour chaque mode. L'égalité
dans Jensen force chaque colonne de P_t à porter uniquement sur L ou
uniquement sur R. Les sommes de lignes et de colonnes de P_t valent un :
il existe donc exactement l colonnes du premier type et r du second.
Après permutation des indices originaux, P_t est séparé entre ces deux
groupes. Leurs sommes de marges dans A sont alors lq et r(q+1), même si
les marges individuelles ne sont pas encore connues.

Cela suffit pour appliquer directement l'inégalité des deux couches à A.
On obtient le support et les masses a,b avant d'utiliser l'équilibre
individuel. Le tuple X est strictement positif et maximise A, donc les
équations stationnaires par mode sont applicables, même si A est réductible.
Les multiplicateurs valent lambda puisque la contraction du gradient
avec le vecteur du mode redonne F_A(X)=lambda.

Pour un sommet bas, GH.11 donne

    d_k+d_(k+1) <= lambda/z_*^k <= lambda < q+1.

Pour un sommet haut, elle donne

    d_k+d_(k+1) >= lambda z_*^(T-k-1) >= lambda > q.

L'intégralité des marges, suivie des sommes de groupes déjà établies,
impose exactement q et q+1. Les équations pondérée et non pondérée
déterminent ensuite les deux degrés de couche puisque z_*!=1. Le double
comptage justifie les quatre valeurs affichées dans GH.1.

Pour vérifier indépendamment la réciproque, soit Y un tuple admissible.
Les gradients au point positif X donnent, pour chaque sommet v,

    sum_(e contenant v) A_e prod_(w dans e) X_w = lambda X_v^T.

AM–GM sur les T facteurs Y_v/X_v entraîne alors

    F_A(Y) <= (1/T) sum_v (Y_v/X_v)^T
                       sum_(e contenant v) A_e prod_(w dans e) X_w
            = (lambda/T) sum_v Y_v^T = lambda.

La dernière somme vaut T, une unité par mode. Cette vérification confirme
la suffisance sans connexité, irréductibilité ou unicité de Perron.

## 3. Divisibilités et réalisation entière

La nécessité de GH.5 découle des degrés de la couche k, nécessairement
entiers pour un tenseur entier. Les degrés de la couche k+1 sont entiers
par les identités exactes

    ka+(k+1)b = Tr(q+1),
    (T-k)a+(T-k-1)b = Tlq.

La construction suffit pour chaque couche séparément. Les N segments
consécutifs de longueur j dans une suite de résidus modulo T ont des
indices distincts à l'intérieur de chaque segment, puisque j<=T.
La divisibilité T|jN donne exactement jN/T occurrences hautes par mode.
Le nombre d'occurrences basses est (T−j)N/T. Les hypothèses renforcées
Tr|jN et Tl|(T−j)N permettent ensuite la distribution cyclique entre les
r et l états de chaque mode.

Ces distributions indépendantes produisent un T-uplet valide par label :
aucune contrainte supplémentaire ne relie les choix d'états entre modes.
Les cellules répétées sont autorisées et correspondent à des labels
distincts, non à une violation de l'uniformité de l'hypergraphe.
Les cas j=0, j=T et N=0 restent valides. En concaténant les couches,
les degrés totaux sont q/q+1 comme requis.

Si GH.5 échoue, le domaine entier est fini pour n,m,T fixés. La
classification de l'égalité exclut lambda, donc le minimum entier est
strictement supérieur. Cela ne fournit ni sa valeur ni la classification
de ses propres minimiseurs dans les classes obstructives.

## 4. Réalisateur et mémoires

J'ai vérifié les normalisations explicites des poids de labels. En posant
z=z_* et en donnant les poids 1,z aux deux couches, la masse d'un bloc vaut

    W_L = d_(L,k)+z d_(L,k+1) = lambda/z^k,
    W_R = d_(R,k)+z d_(R,k+1) = lambda z^(T-k).

Le rapport est donc z^T. Un label de couche k a le produit
1/(W_L^(T-k)W_R^k)=lambda^(-T). Pour un label de couche k+1, les T
poids z au numérateur compensent le rapport W_R/W_L supplémentaire.
Le produit est encore lambda^(-T).

L'encodeur place le label dans son bloc de la première partition. À
chaque tour, un noyau joint tire un label dans le bloc courant, émet sa
réponse et choisit le bloc suivant de ce label. Le tirage ne nécessite
pas de registre de label persistant supplémentaire : sortie et état
suivant appartiennent au même noyau. L'état après la dernière émission
peut être choisi arbitrairement parmi les m états. Le temps connu
extérieurement permet les partitions différentes selon le tour.

Le même E et les mêmes noyaux sont utilisés pour toutes les préparations
et politiques. La bijection causale de décodage des actions préserve la
TV pour chaque politique déterministe ; conditionner sur les aléas privés
du testeur donne la borne pour les politiques randomisées. La politique
nulle donne la borne adverse. Aucune graine persistante commune gratuite,
mémoire d'historique ou nouveau choix d'encodeur selon la politique n'est
introduit. Une approximation rationnelle positive de z conserve la
normalisation et converge vers les produits exacts réels ; elle ne prouve
pas une atteinte rationnelle de ces produits.

## 5. Comparaison entropique et frontières

À z_0=((q+1)/q)^(1/T), le dénominateur est n/q. La moyenne pondérée
de z_0^k et z_0^(k+1) est strictement supérieure à leur moyenne géométrique
si b>0, puisque a>0. Cette dernière, multipliée par q, vaut exp(h).
Pour b=0, GH.4 donne z_*=z_0 et les deux divisibilités sont automatiques.
Le sens de l'amélioration du succès est correct : lambda augmente la
borne spectrale, donc lambda^(-T) diminue la borne supérieure de succès.

Les frontières exclues par q>=1 et 0<r<m sont distinguées. Si m|n,
la nécessité des marges toutes égales à q pour T>=2 se vérifie aussi
directement : l'évaluation au tuple uniforme donne q ; si c'est le maximum,
la stationnarité positive impose chaque marge égale à q. L'exemple T=1
avec marges (0,2,2) montre correctement pourquoi cette conclusion n'est
pas transposée au seul tour.

## 6. Précision de convention et portée de l'antériorité

Le texte GH décrit y_t=i+u_t modulo n à tous les tours.
`RESEARCH_QUESTION.md` conserve historiquement la première action ignorée,
puis la réponse décalée aux tours suivants. La section 6 de
`preparation_robust_encoding.md` autorise explicitement les deux conventions.
Les quatre lignes ajoutées à GH, section 1, ont été relues : elles précisent
désormais correctement que les certificats décalent tous les tours et que
supprimer seulement le premier décalage conserve la réduction et la valeur.
Le décodage est alors l'identité au premier tour. La précision demandée
est donc apportée ; aucune réserve rédactionnelle ne subsiste sur ce point,
et aucune modification du théorème spectral ou du calendrier n'est nécessaire.

L'audit primaire borné est consigné dans `../literature/round13.md`.
Ben-Shimon–Eisner–Hoory couvre le problème matriciel T=2, y compris
l'équilibrage global à marges entières et les quotients extrémaux.
Courtois–Denuit couvre le minimum d'ordre convexe discret à moyenne fixée.
Ryser/Gale couvre la réalisation des matrices d'incidence concernées ;
la construction cyclique est également élémentaire. Kang–Liu–Shan donne
une borne spectrale par degrés, pas l'énoncé général exact GH audité ici.

Les passages primaires vérifiés ne fournissent pas une couverture précise
de toute la classification GH pour T>=3. Cette observation est limitée
au corpus et aux passages lus : elle ne prouve aucune absence générale
d'antécédent, aucune priorité, et aucune qualification de percée. Les
sources inaccessibles restent non vérifiées.
