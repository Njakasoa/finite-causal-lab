# Audit ciblé — coût diagonal, dual entropique et partitions équilibrées

Date : 2026-10-10. Audit borné ; sources primaires, sans revendication de
nouveauté. Fichier propre à l'agent littérature. Les calculs ci-dessous sont
des dérivations internes ; une source générale est explicitement distinguée
d'un antécédent du problème exact.

## 1. Résultat de l'audit

Le sous-problème à partitions fixées est exactement un programme géométrique
standard. Son dual en entropies conditionnelles, la concavité de ce dual et
les certificats par dualité faible relèvent d'outils connus. Ils ne doivent
pas être présentés comme de nouvelles méthodes d'optimisation.

L'application à la domination diagonale des transducteurs finis dépend de la
forme normale interne de `proofs/partition_refresh.md`. Les sources proches
consultées ne fournissent pas, dans les passages effectivement lus, cette
réduction universelle avec les mêmes quantificateurs, ni la caractérisation
TV globale qui en découle. Cette constatation limitée n'établit aucune priorité.

La borne uniforme possède une condition d'égalité plus fine que « N multiple
de K ». Elle résulte d'un calendrier équilibrant le nombre de passages de
chaque label dans les grands blocs. Une preuve directe est donnée ci-dessous ;
son statut bibliographique reste non établi.

## 2. Le coût : formulation et sens opérationnel

Fixons N=T−1 partitions P_1,…,P_N d'un ensemble A de K labels, chacune en au
plus m blocs. Pour une prescription d_i>0 sur A, définissons

`C_P(d) = min_b Σ_i d_i / Π_(t=1)^N b_(t,B_t(i))(i)`,

où chaque b_(t,B) est une loi sur B. Les labels d_i=0 peuvent être supprimés
avant ce calcul ; les blocs vides sont ensuite supprimés. Le cas d=0 a coût 0.

À émissions futures fixées, le poids initial minimal affecté au label i est
`a_i=d_i/Π_t b_t(i)`. C_P(d) est donc la masse initiale minimale d'une
réalisation à masse initiale non normalisée des diagonales prescrites. Pour un générateur
normalisé, `C_P(d)≤1` équivaut à la possibilité de **dominer** ces diagonales :
la masse restante peut être ajoutée à l'initialisation. Cela ne prouve pas
une réalisation normalisée ayant exactement toutes les diagonales d_i.
La domination suffit pour l'objectif TV `1−Σ_i min(p_i,q_i)`.

Pour mettre le problème en forme GP standard, remplacer les normalisations
par `Σ_(i∈B) b_(t,B)(i)≤1`, avec b strictement positif. L'objectif décroît
dans chaque variable utile ; les contraintes sont saturées à l'optimum.
L'objectif est un posynôme à exposants négatifs. Une égalité posynomiale
arbitraire n'est pas une contrainte GP standard : ce remplacement est utile.

L'objectif est également convexe directement en b : chaque terme est
log-convexe, donc convexe. Le minimum est atteint à l'intérieur relatif des
simplexes utiles, puisque d_i>0 et qu'annuler une probabilité utile fait
diverger son terme. Le changement `z=log b` donne la formulation convexe GP
usuelle, strictement admissible avec les contraintes ≤1.

## 3. Dual exact et récupération des émissions

Tous les logarithmes sont naturels et `0 log 0=0`. Pour π∈Δ(A), soit
P_t#π la loi du bloc contenant le label. Alors

`log C_P(d) = max_π [ Σ_i π_i log d_i + T H(π) − Σ_t H(P_t#π) ]`

`             = max_π [ Σ_i π_i log d_i + H(π) + Σ_t H_π(I | P_t(I)) ].`  (D)

Dérivation. Appliquer la représentation variationnelle de log-sum-exp à
`z_i=log d_i−Σ_t log b_t(i)`. Le terme associé à π est

`Σ_i π_i log d_i + H(π) − Σ_t Σ_i π_i log b_t(i)`.

Minimiser la dernière somme sur chaque simplexe donne l'entropie
conditionnelle et `b_(t,B)(i)=π_i/π(B)`. La dualité forte du GP justifie
l'égalité des valeurs. On peut également vérifier directement un point
selle par les conditions de premier ordre. Le dual est concave, car une
entropie conditionnelle est concave en la loi jointe ; la différence
`T H(π)−Σ H(P_t#π)` ne doit pas être déclarée concave sans cet argument.

À l'optimum, les relations utiles pour un certificat primal-dual sont

`b_(t,B)(i)=π_i/π(B)`,
`π_i = [d_i/Π_t b_t(i)] / C_P(d)`,
`d_i = C_P(d) π_i^T / Π_t π(B_t(i))`.

Toute loi π, même non optimale, fournit une borne inférieure exp(D). Toute
famille b admissible fournit une borne supérieure. Leur rapprochement peut
certifier un calcul numérique ; la seule sortie d'un solveur reste distincte
d'un certificat exact.

Conséquences immédiates : l'ordre des partitions ne joue aucun rôle ; deux
occurrences du même bloc peuvent employer la même loi ; les multiplicités
entières des partitions suffisent. Si une unique partition est répétée N
fois, on retrouve

`C_P(d)=Σ_(B∈P) (Σ_(i∈B) d_i^(1/T))^T`.

Le cas d'un seul bloc est précisément la contrainte de complétion diagonale
de rang un étudiée par Kubjas–Rosen (référence ci-dessous).

Attention à la variable optimisée : C_P est homogène de degré un et
**concave en d**, comme infimum de fonctions linéaires en d. Le domaine
`C_P(d)≤1` n'est généralement pas convexe. Exemple : pour un seul bloc à
deux labels et T=2, les prescriptions (1,0) et (0,1) sont admissibles mais
(1/2,1/2) coûte 2. Le GP interne ne convexifie pas l'optimisation HMM globale.

## 4. Uniformité : borne et condition exacte d'égalité

Supposons d_i=c>0 sur K labels. Le choix dual uniforme donne

`C_P(c·1) ≥ c K exp[(1/K) Σ_t Σ_(B∈P_t) |B| log|B|]`.

Si K≤m, les singletons donnent exactement cK. Supposons désormais K>m.
Écrivons K=mq+r avec 0≤r<m, et posons

`S=(m−r) q log q + r(q+1) log(q+1)`,
`A_(K,m,N)=K exp(NS/K)`.

La convexité stricte de x log x montre que toute partition minimisant la
somme des coûts emploie m blocs, de tailles q ou q+1. Ainsi, pour toutes
les suites de partitions,

`C_P(c·1) ≥ c A_(K,m,N)`.

Cette borne est atteinte si et seulement si un calendrier de partitions
équilibrées fait passer chaque label le même nombre de fois dans les blocs
de taille q+1. Pour 0<r<m, cela équivaut à la condition entière

`K divise N r(q+1)`.                                              (E)

Nécessité : l'égalité dans la borne duale uniforme impose des émissions
uniformes dans chaque bloc et des termes `d_i/Π_t b_t(i)` égaux. Pour des
tailles q,q+1, cela impose à chaque label exactement
`D=N r(q+1)/K` passages dans les grands blocs. Toutes les partitions doivent
être équilibrées pour atteindre la borne globale. L'atteinte des minima et
le nombre fini de calendriers excluent une égalité seulement limite.

Suffisance constructive : poser L=r(q+1), avec 0<L<K. Écrire successivement
les labels modulo K sur une ligne de NL positions. Pour t=0,…,N−1, prendre
les L positions de rang tL à (t+1)L−1 : elles forment un ensemble de L labels
distincts. Si K divise NL, chaque label apparaît D fois. Subdiviser cet
ensemble en r blocs de taille q+1 et son complément en m−r blocs de taille q.
Émettre uniformément dans chaque bloc. Tous les rendements sont égaux à
`exp(−NS/K)`, et l'initialisation constante réalise le coût cA.

Si r=0, la borne est atteinte pour tout N. La construction par toutes les K
rotations d'une partition est un cas suffisant plus simple lorsque K divise N.
Il s'agit d'un équilibrage d'incidences à un point ; aucune propriété de
design équilibré à deux points n'est requise. Pour la cible uniforme sur n
labels, K masses pleines ont c=1/n : lorsque (E) vaut, leur seuil exact est
`A_(K,m,N)≤n`. Ce seuil ne fixe pas à lui seul la masse partielle optimale.

## 5. Passage fini au problème global et certificats rationnels

Sous la forme normale et le lemme interne d'initialisation avec au plus une
coordonnée partielle, définir C_*(d) comme le minimum des C_P(d) sur les
histogrammes entiers de partitions, de somme N. Il y en a un nombre fini.
Pour la cible uniforme à n labels, prendre K maximal avec
`C_*(1^K)≤n`, puis θ maximal dans [0,1] avec
`C_*(1^K,θ)≤n`. Si K=n, l'erreur est nulle ; sinon elle est
`1−(K+θ)/n`. Les zéros sont supprimés avant le calcul de capacité.

Cette caractérisation comporte une recherche combinatoire extérieure, des
GP intérieurs et une recherche monotone en θ. Elle n'est ni une formule
fermée générale, ni une garantie de complexité polynomiale. En particulier,
une relaxation à des multiplicités réelles est un problème distinct ; son
réalisateur temporel entier doit encore être construit.

Le certificat rationnel proposé par le parent est algébriquement cohérent.
Pour d_i>0 rationnels, π_i=a_i/L avec a_i entiers non négatifs de somme L,
et A_B=Σ_(i∈B)a_i, l'exponentielle de L fois l'objectif dual vaut

`R = [ (Π_i d_i^a_i) L^L Π_(P,B) A_B^(c_P A_B) ] / Π_i a_i^(T a_i)`.

Les facteurs 0^0 sont interprétés comme 1. Ainsi R>n^L certifie C_P(d)>n
en arithmétique rationnelle exacte. C_*(d)>n est équivalent à l'existence
d'un tel témoin pour **chaque** histogramme : nécessité par dualité forte,
continuité et densité rationnelle avec marge stricte ; suffisance par dualité
faible. Aucune borne uniforme sur L n'est obtenue. À égalité C_*=n, ce
certificat strict ne tranche pas. La finitude de la famille d'histogrammes
ne transforme pas une seule vérification locale en certificat global.

## 6. Antécédents : textes et profondeur vérifiée

**Boyd–Vandenberghe, 2004, _Convex Optimization_.**
[PDF des auteurs](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf).
Lecture directe des pages imprimées 89–94, 160–163, 235–239, 254 et 256 :
§3.2.6 perspectives, exemple 3.19 entropie normalisée, exemple 3.25 conjugaison
log-sum-exp/entropie, §4.5 GP, preuve de dualité forte sous Slater,
§5.7.1 exemples 5.5 et surtout **5.7**, dual d'un GP à inégalités.
L'exemple 5.7 est une source précise pour (D) après spécialisation des
matrices d'exposants ; le livre n'énonce pas notre problème de mémoire.
Ne pas citer « théorème 5.7 » : il s'agit d'un exemple.

**Boyd, Kim, Vandenberghe, Hassibi, 2007.** _A tutorial on geometric
programming_, Optimization and Engineering 8:67–127,
[DOI 10.1007/s11081-007-9001-7](https://doi.org/10.1007/s11081-007-9001-7),
[PDF auteur](https://web.stanford.edu/~boyd/papers/pdf/gp_tutorial.pdf).
Publié en ligne le 10 avril 2007. §§2.1–2.2 et 2.5 lus : formulation
posynomiale et transformation logarithmique. L'article dit explicitement
ne pas développer la théorie détaillée de dualité ; il ne remplace donc pas
l'exemple 5.7 du livre pour la justification du dual.

**Amir Globerson, Tommi Jaakkola, 2007.** _Approximate inference using
conditional entropy decompositions_, AISTATS, PMLR 2:130–138.
[Notice primaire](https://proceedings.mlr.press/v2/globerson07a.html),
[texte intégral](https://proceedings.mlr.press/v2/globerson07a/globerson07a.pdf).
Lus §§2–5, équations (3)–(9), formulation GP, et appendice A : sommes
pondérées d'entropies conditionnelles, dualité GP, mélange d'ordres
d'élimination et preuve de concavité par convexité jointe de KL. C'est un
antécédent direct de la **technique** entropique et de ses pondérations.
Leurs variables sont des pseudo-marginales de modèles graphiques et leur
objectif borne une fonction de partition. Cela n'est pas une projection TV
de tenseur diagonal ni une contrainte de nombre d'états du générateur.

**Kubjas–Rosen, arXiv:1407.3254v2, 28 avril 2016** (v1 : 11 juillet 2014),
_Matrix Completion for the Independence Model_.
[Version précise](https://arxiv.org/pdf/1407.3254v2).
Théorèmes 2.2 et 4.1, déjà lus avec leurs preuves : critère diagonal
`Σ_i d_i^(1/T)≤1` pour la complétion probabiliste de rang un. Il recouvre le
cas m=1 du coût. Le passage à des partitions variables dans le temps et à
plusieurs états n'est pas fourni par ces théorèmes. Les exemples de rang
supérieur de §4.3 ne sont pas un théorème d'optimum TV général.

**Yang et al., 2023**, _Provably superior accuracy in quantum stochastic
modeling_, PRA 108, 022411, [DOI](https://doi.org/10.1103/PhysRevA.108.022411),
[texte primaire institutionnel](https://scholars.cityu.edu.hk/ws/portalfiles/portal/175182276/166097151.pdf).
La lecture détaillée antérieure couvre §II–IV et appendice F, notamment
lemmes 6–7, lemme 9 et théorème 2. La fusion d'états causaux et, pour un
processus d'ordre de Markov κ, une mise à jour déterminée par le dernier
mot de longueur κ sont de vrais précurseurs structurels. Toutefois la
classe optimise des modèles unifilaires avec encodage du passé, pour une
divergence KL stationnaire. On ne peut citer ces lemmes comme preuve d'une
domination diagonale de tout noyau joint fini, avec horloge externe et TV
de loi complète. Le mécanisme de reset n'est donc pas à présenter comme
une idée sans précédent.

**Wu–Noé, 2010**, _Probability Distance Based Compression of Hidden Markov
Models_, [DOI](https://doi.org/10.1137/090774161),
[PDF auteur](https://publications.imp.fu-berlin.de/786/2/Stochastic_Compression_7.pdf).
§2.2, remarque 2.1, définition 3.1 et théorème 3.1(1)–(2) lus antérieurement :
HMM homogène à émissions d'état ; distance locale d'opérateurs avec R ;
borne `2 TV(loi de longueur t)≤||π1−Rπ2||1+t D_TV`. C'est un antécédent
du cadre de compression sous TV, mais l'optimisation porte sur une borne
calculable, pas l'optimum TV diagonal exact. Aucun usage ici de la direction
3 du théorème, non vérifiée dans l'audit.

## 7. Portée de la revue et suites utiles

Les preuves internes `one_missing_state.md` et `round3_notes.md` ont été
relues sous l'angle des conventions et des outils : perspective concave,
équilibrage des comptes, puis budget de masse initiale. Ce ne sont pas des
sources d'antériorité. Le pivot n=m+2 utilise encore une étoile car une paire
de deux labels pleins consomme tout le budget ; cet argument cesse de
fonctionner à n=m+3. Le coût C_P permet précisément d'examiner ce régime
sans supposer une structure en étoile.

Les recherches ciblées supplémentaires ont porté sur « geometric programming
conditional entropy partition », « diagonal nonnegative rank total variation
approximation », « hidden Markov balanced total variation approximation »,
et « balanced partitions cyclic entropy ». Elles ont conduit au texte
Globerson–Jaakkola, pas à un théorème exact couvrant (E) dans ce modèle.
Les occurrences de « total variation » au sens régularisation spatiale ont
été écartées. Aucun relevé exhaustif des designs combinatoires n'a été tenté.

Le PDF Chiang–Boyd 2004, _Geometric Programming Duals of Channel Capacity
and Rate Distortion_, a été retrouvé à
https://web.stanford.edu/~boyd/papers/pdf/gp_chan_cap.pdf mais son ouverture
web a expiré ; seuls la notice et des extraits ont été vus. Il n'est pas
utilisé ici pour une attribution de théorème. Les références historiques
du GP citées par les livres ne sont pas présentées comme lues.

Prochaine cible raisonnable : certifier des histogrammes optimaux dans les
cas où (E) échoue, et la capacité `(1^K,θ)` où l'uniformité du dual ne suffit
plus. L'existence d'un GP fini apporte un moyen de vérification ; elle ne
remplace pas cette analyse structurelle et ne constitue pas, seule, une
percée ni une preuve de nouveauté.

## 8. Audit supplémentaire : réduction aux sMPS et seuil exact

Audit borné supplémentaire du 2026-10-10, limité à trois textes primaires.
`proofs/entropy_capacity.md` a été lu intégralement : capacité C_dyn,
condition d'égalité arithmétique, puis optimum TV pour n=A. La recherche
visait une réduction couvrant ces résultats, pas une liste de ressemblances.

### 8.1 Trois textes effectivement examinés

**Kristan Temme et Frank Verstraete, 2010**, _Stochastic Matrix Product
States_, PRL 104, 210502, publié le 28 mai 2010,
[DOI](https://doi.org/10.1103/PhysRevLett.104.210502),
[arXiv:1003.2545v3](https://arxiv.org/pdf/1003.2545v3).
La v1 est du 12 mars 2010 et la v3 du 20 juin 2010 ; la date « October 26,
2018 » imprimée par le PDF ne doit pas devenir la date d'antériorité.
Lus définitions 1–2, équations (3)–(7), lemmes 1–2 et leurs preuves, pp.1–3.
Ils relient représentation non négative, coût entropique d'une variable
commune et troncature des liens. Le lemme 2 garantit
`||p−p_m||_1≤2 Σ_t ε_t(m)` pour une forme normale donnée. Juste après, ils
signalent que cette même représentation doit servir toutes les coupures,
sans garantie d'optimalité simultanée. C'est un antécédent explicite du
problème de compatibilité multi-coupures. Le lemme fournit une construction
approchée, pas une borne inférieure optimale de domination diagonale.

**T. H. Johnson, S. R. Clark et D. Jaksch, 2010**, _Dynamical simulations
of classical stochastic systems using matrix product states_, PRE 82,
036702, [DOI](https://doi.org/10.1103/PhysRevE.82.036702),
[arXiv:1006.2639v1, 14 juin 2010](https://arxiv.org/pdf/1006.2639v1).
Lus §II.B, équations (4)–(7), les développements de troncature NMF/SVD,
appendice B et le calcul d'accumulation d'erreur de l'appendice C.
La factorisation non négative d'une coupure est interprétée comme un mélange
de deux distributions conditionnelles. Les garanties sont des majorations
d'erreur de troncature ; l'optimalité SVD (7) concerne la norme L2 et le
rang ordinaire, sans contrainte de positivité des facteurs. Elle ne donne
donc pas l'optimum TV du modèle présent. Le texte distingue aussi vecteurs
intermédiaires non normalisés et lois finales : une borne L1 ne doit pas
être reprise comme une TV sans contrôler normalisation et facteur 1/2.

**Xun Tang, Rajat Dwaraknath et Lexing Ying**, _Variational inference and
density estimation with non-negative tensor train_,
[arXiv:2507.21519v1, 29 juillet 2025](https://arxiv.org/pdf/2507.21519v1).
La [notice SIAM](https://doi.org/10.1137/25M1783345) indique SISC 48(4),
A2002–A2026, publication en ligne le 27 juillet 2026 ; le texte lu est la
prépublication v1. Lus définition (1.1), objectif (1.2), §2.2, équation
(2.15), énoncé et début de preuve du théorème 3.4. Les noyaux NTT sont bien
non négatifs, mais l'ajustement optimise une erreur de Frobenius avec
barrières logarithmiques. Le théorème 3.4 garantit faisabilité, descente et
convergence locale d'un pas de Newton sur un composant. Il ne certifie ni
optimum global en TV, ni seuil diagonal, ni calendrier de partitions.
Les expériences et toute la preuve de convergence n'ont pas été auditées.

### 8.2 Réduction exacte des classes, puis test de couverture du théorème

Une réduction de modèles est disponible : un tenseur à facteurs TT tous
non négatifs et dimensions de liens ≤m devient un transducteur joint avec
≤m états, après normalisation. Pour le vérifier directement, noter
`h_t(s)` la masse totale des suffixes depuis le lien s et définir

`K_t(i,s'|s)=G_t(s,i,s') h_t(s') / h_(t−1)(s)`

sur les états où h_(t−1)>0. La somme sur i,s' vaut 1 par la récurrence des
suffixes. Les états de suffixe nul sont inutilisés. Le produit télescope,
et la masse totale initiale est le facteur de normalisation. La réciproque
est le produit direct des matrices des noyaux. Cette dérivation ne
nécessite ni homogénéité temporelle ni augmentation du nombre d'états.
Elle fait des sMPS/NTT non négatifs des antécédents pertinents de la même
classe ; elle ne produit pas le théorème de capacité.

La tentative de déduire le résultat du lemme de troncature de Temme–Verstraete
échoue concrètement. Pour D uniforme sur n mots constants, sa représentation
exacte canonique conserve le label parmi n possibilités à chaque lien.
Garder les mêmes m labels à tous les liens, puis normaliser, donne une TV
de `1−m/n`. Appliquer directement la garantie publiée donne seulement
`TV≤N(1−m/n)` (bornée trivialement ensuite par 1). Pour n=8,m=3,N=2,
ces deux nombres sont respectivement 5/8 et 5/4, alors que le calendrier
de `entropy_capacity.md` atteint l'optimum 1/2. Le résultat interne demande
donc une autre étape que cette troncature : changer les groupements de
labels selon la coupure tout en bornant globalement la masse nécessaire.

La borne d'information mutuelle par le coût d'une variable commune, ou le
rang non négatif de chaque matrice obtenue en coupant le tenseur, ne donne
pas à elle seule la condition `K | N r(q+1)`. Cette condition encode
l'égalité simultanée des rendements des K labels. Dans les trois textes
lus, aucune étape identifiée ne fournit cette égalité combinatoire ni son
critère nécessaire et suffisant. Cela exclut les réductions testées ici,
pas toute conséquence possible de leur cadre ou de publications non lues.

Le passage de la capacité à la TV exacte lorsque n=A utilise en outre le
lemme d'initialisation avec au plus une masse partielle et l'épuisement du
budget par K masses pleines. Ce passage a été vérifié dans la preuve
interne ; ce n'est pas une conséquence directe des majorations d'erreur
ci-dessus. Aucun défaut de quantificateurs ou de normalisation n'a été
repéré dans ce passage pendant cet audit limité.

### 8.3 Conclusion bornée de comparaison

La formulation comme chaîne de facteurs positifs et la difficulté de
compatibilité entre coupures sont anciennes et doivent être créditées.
Le calendrier cyclique est un équilibrage élémentaire d'incidences ; sa
construction seule ne justifie pas une revendication forte. La contribution
candidate à comparer reste l'ensemble : domination diagonale universelle,
coût inférieur atteint exactement sous la condition arithmétique, puis
optimum TV global et séparation d'avec les mélanges statiques.

Cette lecture de trois textes n'a pas trouvé de réduction couvrant cet
ensemble. Elle ne permet ni d'affirmer sa nouveauté, ni d'exclure un
antécédent dans la théorie des automates probabilistes ou des protocoles
séquentiels. Aucun quatrième texte n'a été ajouté pour étendre artificiellement
l'audit ; les références de corrélation commune déjà examinées dans
`round2.md` restent des comparaisons complémentaires, sans nouvelle lecture.

## 9. Revue interne du complément asymptotique

Revue bornée du 2026-10-10 de `proofs/capacity_asymptotics.md` et
`proofs/long_horizon_star.md`, lus intégralement. Ces développements sont
postérieurs à l'audit bibliographique ci-dessus. Cette section vérifie des
arguments mathématiques ; elle n'ajoute aucune source et n'établit aucune
nouveauté. Les résultats restent conditionnés à la forme normale et au
lemme d'initialisation déjà employés dans les autres preuves.

**Capacité hors divisibilité.** La construction cyclique donne bien j labels
à D+1 passages dans les grands blocs et K−j à D passages. Le coût B et la
borne `B/A≤2/(e log 2)` sont cohérents ; la dérivée affichée en a et le
maximum en θ sont corrects. Les cas K≤m et m divisant K sont traités
séparément et ne demandent pas de diviser par h=0.

La preuve `C_dyn/A→1` utilise réellement la connexité, contrairement à un
simple calendrier périodique quelconque. On peut choisir une partition
équilibrée comportant {0,1} dans un bloc dès que K>m. Ses translations
relient les labels par un cycle. L'identité du Hessien donne alors une
forme strictement négative sur l'espace tangent intérieur. L'unicité du
maximum uniforme s'étend au bord par le segment reliant un éventuel autre
maximum à la loi uniforme. Compacité, nombre fini de restes et courbure
locale justifient ensuite le `O_(K,m)(1/N)` ; aucune uniformité en K,m n'en
découle. Les conséquences TV normalisent le coût par n et utilisent le
lemme de masse partielle ; le texte ne confond pas coût et distance.

**Réduction éventuelle en étoile.** La borne interdisant m+1 diagonales
pleines, l'existence d'un gain rare positif, puis le raffinement en une paire
et m−1 singletons sont compatibles. Le budget des logarithmes des rendements
pleins est B=m log(n/m), et chaque rencontre entre deux labels pleins coûte
au moins log 4. La comparaison avec un témoin en étoile exclut donc chaque
J≥1 à horizon assez long, sur un ensemble fini de J possibles. La borne
inférieure grossière du témoin (LH.8) a été recalculée et est valide pour
les horizons indiqués, en imposant aussi (LH.3) lorsque F_w est interprété
comme gain TV sans troncature supplémentaire.

Une précision nécessaire au déroulement du critère fini a été signalée puis
ajoutée par le parent dans §3 : F>0 implique
`Σ_i 1/R_i<n`, donc `Π_i R_i>(m/n)^m`. Cela donne `4^J m^m<n^m` même si
L=N−J=0. Par conséquent J≤J_max est établi avant que N>J_max assure L>0.
L'ajout a été relu ; il ferme le cas limite J=N, c_J=1 sans modifier
l'énoncé. Aucune autre obstruction n'a été trouvée pendant cette revue.

La concavité par perspective de `r log(1−exp(−log(1+u)/r))`, son
prolongement aux comptes nuls, et la maximisation partielle sur u justifient
l'équilibrage des comptes. Pour N≥m, tous les comptes équilibrés sont
positifs. La dérivation de (LH.10) possède les bons signes ; son membre de
gauche croît de m à une valeur supérieure à n, ce qui donne l'unicité de λ.
Le cas m=1 ne requiert aucune exclusion de paires de labels pleins.

**Préfacteur.** La stationnarité (LH.12) a été redérivée directement :

`∂_(x_i) log F = −exp(x_i)/(nα) + 1/(exp(x_i/r_i)−1) = 0`.

Avec n,m fixés et r_i=N/m+O(1), le développement relatif
`exp(x_i/r_i)−1=(x_i/r_i)(1+O(1/N))` est uniforme pour
`0<x_i≤log n`. On obtient d'abord α=O(1/N). Le budget
`Σ_i exp(x_i)=n+O(1/N)>m` impose qu'au moins un x_i reste minoré par une
constante positive. Les équations de stationnarité comparent ensuite les
`x_i exp(x_i)` à un facteur 1+O(1/N) près. La monotonie de x exp x donne
des différences O(1/N), puis le budget fixe leur valeur commune à
`b=log(n/m)` à O(1/N) près. Substituer dans la stationnarité fournit
`α=b/N+O(1/N²)`, avec le coefficient annoncé.

Les développements pondérés du texte sont également cohérents :
`Σ r_i δ_i=−Nα+O(1/N)` et
`Σ r_i log r_i=N log(N/m)+O(1/N)`. Ils expliquent respectivement le
facteur exp(−1) et l'absence d'un préfacteur dépendant du reste N modulo m.
Le terme linéaire de `log(1−exp(−z))` donne exp(−B/2). On retrouve donc
`F_N ~ b exp(−1−B/2) (B/N)^N / N`.

Contrôle numérique indépendant, sans fichier de test ajouté : calcul en
arithmétique décimale à 60–70 chiffres des racines exactes de l'étoile, en
échelle logarithmique, pour (n,m)=(2,1),(5,1),(3,2),(5,2),(8,3), avec
N croissant jusqu'à 2402. Le rapport F/préfacteur tend vers 1 dans ces
échantillons, y compris pour les restes non nuls. Par exemple il vaut
environ 0,999741406 pour (3,2,1601) et 1,000144145 pour (8,3,2402).
Ces calculs contrôlent des constantes ; ils ne prouvent ni l'optimalité
globale ni une assertion uniforme sur les paramètres. Le cas m=1 est aussi
compatible avec la formule fermée déjà établie.

Statut : arguments examinés cohérents après la précision du cas L=0 ;
pas de formalisation mécanique ni de nouvelle vérification d'antériorité
pour ce complément. Son qualificatif scientifique doit rester « résultat
interne, nouveauté non établie ».
