# Boucle 11 — horizons supérieurs et hypergraphes peu denses

Audit ciblé du 10 octobre 2026. Recherche et lectures bornées ; trois textes
primaires comparés. Aucun contact ni publication. Le statut de nouveauté
reste **non établi**. Le précédent tour constitue un progrès vérifié ; cette
recherche précise l’attribution du prochain résultat, sans redéfinir l’objectif.

## 1. Objet exact et conventions

Le contrat préparé conserve un encodeur E commun, T noyaux communs à toutes
les préparations et politiques modulaires, m états avant et après chaque
émission, une horloge externe, aucune graine persistante extérieure. L’action
précède l’observation. La forme normale déjà prouvée donne T partitions des
n labels. Les blocs temporels sont les sommets d’un hypergraphe T-parti,
chaque label une hyperarête indexée. Chaque part contient au plus m sommets ;
les arêtes répétées sont permises et comptées.

La convention du laboratoire est

    R_T(H) = max T sum_e prod_(v in e) x_v,  x>=0, sum_v x_v^T=1.

À calendrier fixé, le succès robuste est R_T(H)^(-T). Cette identification
spectrale est déjà attribuée à l’étiquetage alpha-normal dans
[round6.md](round6.md), §§8–9, et
[partition_hypergraph_bridge.md](../proofs/partition_hypergraph_bridge.md).
Le nouvel audit concerne le minimum sur les calendriers.

## 2. Trois textes proches : couverture et limites

**Zhang–Li–Guo, 2018/2020.** Jianbin Zhang, Jianping Li et Haiyan Guo,
*Uniform hypergraphs with the first two smallest spectral radii*,
[arXiv:1808.08590v1](https://arxiv.org/pdf/1808.08590), 26 août 2018 ;
[publication 2020](https://www.sciencedirect.com/science/article/pii/S0024379520300835).
Lus : conventions pp.1–2, lemmes 4–5 et preuve du lemme 4 pp.3–5,
énoncés principaux pp.5 et 10, traitement des deux/trois arêtes pp.9–10.
Le théorème 2 établit que le chemin lâche est l’unique minimum parmi les
hypergraphes uniformes connexes sans arêtes répétées, à nombre d’arêtes fixé.
La normalisation du tenseur est exactement R_T. Le lemme 5 conserve la
puissance du rayon lorsqu’une feuille est retirée de chaque arête.
Ces résultats couvrent le calcul et la comparaison des composantes chemins.
Ni le nombre de sommets de chaque part, ni la déconnexion, ni le modèle
opérationnel ne sont des hypothèses de leur théorème. La preuve complète du
classement du second minimum n’a pas été auditée ici.

**Lu–Man, 2014/2016.** Linyuan Lu et Shoudong Man,
*Connected Hypergraphs with Small Spectral Radius*,
[arXiv:1402.5402v3](https://arxiv.org/pdf/1402.5402v3), 7 mars 2014 ;
Linear Algebra and its Applications 509 (2016), 206–227.
Relecture : définitions pp.1–3 ; preuve de classification, cas 1–2 p.13 ;
réduction, lemme 8 et corollaire 1 p.16. Leur rayon vaut (T−1)!R_T.
Ils classifient les composantes sous le seuil R_T^T=4. En dimension trois,
la preuve exclut d’abord deux arêtes se rencontrant deux fois, puis les
cycles, avant l’analyse des arbres. Leur mot « simple » signifie linéaire
(intersections de taille au plus un), pas seulement sans répétition.
Le lemme 8 explique la suppression des feuilles ; la réduction peut créer
un multihypergraphe. Ces passages fournissent les outils antérieurs ; ils
ne posent pas l’optimisation multipartite à capacité m. Ne pas citer le
classement comme preuve d’unicité de toutes les unions optimales.

**Cha–Liu–Shan, 2026.** Hangxi Cha, Xiaoqi Liu et Haiying Shan,
*Uniform Hypergraphs with alpha-Spectral Radius at Most That of a Loose
Cycle*, [arXiv:2609.24024v1](https://arxiv.org/html/2609.24024v1),
21 septembre 2026. PDF initialement inaccessible par l’outil, HTML obtenu.
Lus : §1, §3 lemmes 3.1–3.4 et leurs preuves disponibles, §4.1 théorèmes
4.4–4.5 et preuves. Le paramètre alpha porte sur le tenseur
alpha D+(1−alpha)A ; il ne désigne pas la probabilité de succès des
étiquetages du laboratoire. L’article étend la classification au paramètre
alpha positif et attribue explicitement le cas adjacency à Lu–Man.
Le théorème 4.4 requiert une inégalité pour **tous** alpha, donc ne peut
être invoqué depuis sa seule validité à alpha=0. Les passages lus ne
traitent ni capacités des parts ni simulateurs. Ils n’ajoutent pas un
antécédent direct du problème combinatoire contraint.

## 3. Déductions proposées à l’équipe — applications, pas découvertes spectrales

Cette section contient le raisonnement interne transmis pendant l’audit.
Elle ne prétend pas recopier un théorème multipartite des sources.

Fixer n>m et T>=2, puis poser

    c = Tm−(T−1)n = n−T(n−m) > 0,
    L = ceil(n/c).

Une forêt T-uniforme ayant n arêtes et v sommets a exactement
v−(T−1)n composantes, sommets isolés compris. Si v<=Tm, elle possède
au plus c composantes, donc l’une contient au moins L arêtes. Le minimum
connexe connu impose à cette composante le rayon d’un chemin lâche d’au
moins L arêtes. La suppression répétée des feuilles ramène sa puissance
R_T^T au carré du rayon d’un chemin ordinaire à L arêtes, soit

    4 cos²(pi/(L+2)).

Le point initialement à vérifier était l’exclusion de tous les calendriers
cycliques, y compris intersections multiples et arêtes répétées. La preuve
reçue le résout directement : choisir un cycle d’incidence alternant j
blocs et j labels distincts. Dans chaque bloc, les deux poids du cycle
ont somme au plus un, donc produit au plus 1/4. Multiplier les j succès
et majorer les facteurs restants par un donne un produit au plus 4^(-j),
donc un succès minimal au plus 1/4. Même un bloc de taille trois ou plus
est couvert ; la preuve ne restreint pas les concurrents aux paires et
n’invoque pas la classification complète de Lu–Man.

La réalisation des parts se fait explicitement. Prendre c chemins dont les
longueurs d’arêtes diffèrent d’au plus un et totalisent n. Ils comportent
exactement n−c=T(n−m) jonctions. Concaténer les listes de jonctions de ces
chemins et les colorier périodiquement 1,…,T. Deux jonctions consécutives
dans un chemin ont des couleurs distinctes. Compléter chaque arête avec
des feuilles neuves dans ses couleurs manquantes. Chaque couleur intervient
n−m fois parmi les jonctions ; fusionner ces occurrences entre arêtes
ramène son nombre de sommets de n à m. Cela réalise exactement les
capacités de toutes les parts, même lorsque les extrémités des chemins
n’ont pas des tailles identiques.

Cette vérification transforme les théorèmes spectraux antérieurs en la
formule

    s_*(n,m,T) = 1/[4 cos²(pi/(ceil(n/[n−T(n−m)])+2))]

dans le régime c>0, avec la justification globale du paragraphe précédent.
Elle est compatible avec la formule déjà établie à T=2. À n=m+1,T=3,
elle donne 1/3 pour m=3, (3−sqrt(5))/2 pour m=4 et 1/2 pour m>=5.

Le même comptage donne le seuil opérationnel s_*>1/4 exactement quand
T(n−m)<n. Au seuil d’égalité, n=T(n−m) est divisible par T : un cycle
lâche avec couleurs de jonctions périodiques réalise les parts m et le
succès 1/4. Complément transmis par l’agent de construction puis vérifié
ici : si D=T(n−m), l’inégalité élémentaire

    k log(k) >= 2(k−1)log(2),  k entier >=1,

et le produit des succès conditionnels donnent s_*<=2^(-2D/n). Ainsi
D>n implique strictement s_*<1/4, sans classer les cas d’égalité spectraux.
Ce raisonnement est interne ; sa nouveauté n’est pas présumée. L’expression
éventuelle « budget de collisions » désigne simplement D dans ce contexte,
pas un nouveau concept établi par l’audit.

Pour un seuil de succès 1−epsilon>1/4, poser

    K = max {L>=1 : 1/[4cos²(pi/(L+2))] >= 1−epsilon}.

L’inversion de la formule faible densité donne le nombre minimal d’états

    ceil(((T−1)n+ceil(n/K))/T).

Ce corollaire explicite les quantificateurs mémoire–précision pour
0<=epsilon<3/4 et T>=2. Il dépend de la preuve globale faible densité, et
ne transforme ni la méthode spectrale ni son seuil classique en nouveauté.

## 4. Recherche bornée et qualification scientifique

Requêtes exécutées : « uniform multipartite hypergraph minimum spectral
radius fixed number vertices edges minimum » ; « uniform hypergraphs
minimum spectral radius maximum degree 2 loose path Lu Man » ;
« multipartite minimum spectral radius hypergraphs » ; « hypergraph minimum
spectral radius number of vertices and edges » ; « hypergraph multipartite
smallest spectral » ; « partite spectral radius minimum hypergraph edges » ;
une recherche sur « finite memory repeated worst-case classical state
discrimination ». Les hits de revue n’ont pas été utilisés comme preuves.
Les résultats relatifs au rayon d’une matrice de 2-section, au rayon Z,
ou à un maximum spectral ne couvrent pas automatiquement R_T.

La recherche n’a pas identifié un énoncé primaire couvrant simultanément
les tailles des parts, les multiplicités et l’optimisation robuste du
simulateur. C’est un constat limité, pas une preuve de nouveauté. Pour la
faible densité, le contenu spectral décisif est déjà connu ; le résultat
du laboratoire doit être présenté comme une application avec preuve de
faisabilité multipartite et transfert opérationnel. Une formule étendue
à T>=3 est un progrès de couverture du modèle, mais ce seul corollaire ne
justifie pas l’appellation « percée majeure ».

Aucune expérience ni formalisation compilée n’est revendiquée ici. Les
lectures et déductions sont séparées ; les sources obtenues par une voie
alternative ne sont plus signalées globalement comme inaccessibles.

## 5. Relecture indépendante du texte mathématique

Fichier relu intégralement après gel par son auteur :
`proofs/sparse_memory_threshold.md`, §§1–8, SC.1–SC.7. Revue bornée,
sans recherche ou code supplémentaires. Aucune erreur mathématique
identifiée. Le titre initial « sous le seuil d’un quart » a été signalé
comme ambigu : le régime traite un succès supérieur à 1/4.

Le raffinement à m blocs conserve la domination label par label, y compris
les masses nulles. Le cycle d’incidence SC.3 donne une exclusion directe
de tous les concurrents cycliques ; aucun théorème pour hypergraphes sans
multiplicité n’est appliqué avant d’avoir obtenu une forêt. Les nombres
de sommets et liens impliquent exactement c composantes, toutes contenant
un label. Le recours au théorème 2 de Zhang–Li–Guo est donc à sa portée.

Le compteur de couleurs ne se réinitialise pas entre chaînes, ce qui
assure les d occurrences de chaque couleur ; les jonctions adjacentes
ont des couleurs distinctes. Les identités des p_j trigonométriques et
des F_j ont été contrôlées, ainsi que les dénominateurs positifs pour la
construction rationnelle b<sigma_L. L’argument de récurrence borne aussi
le dernier label de chaque chaîne.

Les cycles au seuil incluent correctement T=2 via deux occurrences de la
même paire. La dérivée dans SC.5 a le bon signe et la borne géométrique
donne une inégalité stricte lorsque D>n. SC.6 modifie explicitement mémoire
et horizon, sans prétendre simuler toutes les paires dans les ressources
d’origine. SC.7 conserve les égalités de tolérance via sigma_a>=1−epsilon ;
les deux plafonds suivent de ceil(n/c)<=K équivalent à c>=ceil(n/K).
Les cas n=1, m=n, K=1 et epsilon=1/2 sont cohérents. La caractérisation
des calendriers raffinés lorsque n/c est entier suit bien de l’unicité
du minimum connexe et du comptage, sans unicité du transducteur.

Cette revue confirme la cohérence du transfert opérationnel et des
corollaires, sans requalifier leur priorité. Le théorème spectral utilisé
demeure un antécédent couvrant, et sa preuve entière n’a pas été remplacée
par une formalisation ou une vérification machine indépendante.
