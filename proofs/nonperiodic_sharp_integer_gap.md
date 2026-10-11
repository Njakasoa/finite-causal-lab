# NP53 — Corps nécessaire et obstruction aux incréments fixes

Tour53, base39f0f14. Preuve analytique ; vérifications exactes ciblées séparées.
Dépendances : D6, IG/CP/PB et les estimations ES/EL. Aucune formalisation
compilée ou priorité historique revendiquée. L'audit primaire est distinct.

## 1. Contrat et notations

Conserver exactement le contrat opérationnel IG : UN encodeur et UN
transducteur communs à toutes les préparations et politiques adaptatives ;
action avant observation, label initial seulement,16états persistants,
horloge externe, aucune graine persistante extérieure gratuite. T=3,
m=16 et r=10 sont fixes ; n=16q+10 VARIE avec q. On travaille dans
q≡7mod45, après stabilisation des deux couches1et2.

Le calendrier de partitions est un tenseur entier A≥0 de format16³,
de masse n, dont le succès optimisé est nu(A)^−3. M_q est le minimum
entier de nu et lambda_q la relaxation GH. D6 donne

    q³(M_q−lambda_q) → C=Gamma E*, Gamma=2025/524288,
    [Q(E*):Q]=6, 3<E*<4.

P est le polytope limite des couplages B≥0, de masse16, à marges totales1,
avec marges de couche1 égales à2/9 en bas,1/15 en haut ; couche2 complémentaire.
Pour tout profil CP delta éventuel de cette classe,45delta est entier.
Poser F(B,delta)=deltaᵀ(L_B|U)^dagger delta lorsque delta est estimable,
et F=+infini sinon. PB et IG donnent F(B,delta)≥E* pour tout tel couple.
Le Laplacien est positif semi-défini ; aucune convexité stricte globale
n'est supposée.

La périodicité étudiée ci-dessous porte sur la CONSTRUCTION EN FONCTION
DE q. Elle ne porte pas sur les trois tours du transducteur et n'impose
aucune croissance de ses16états persistants.

## 2. Le corps des coordonnées d'un optimum contient Q(E*)

**Théorème NP53.1.** Soit delta un profil CP globalement optimal de la classe,
et B un couplage globalement optimal pour ce profil. Si toutes les coordonnées
de B sont algébriques et K=Q(B_e:e∈[16]³), alors

    Q(E*) ⊂ K ; en particulier6 divise[K:Q].

Cela reste vrai lorsque L_B est singulier ou B non invariant. On ne conclut
pas que K a nécessairement degré6 ; il peut être plus grand.

**Preuve.** Prendre la base rationnelle R de U formée des45colonnes
 e_(t,i)−e_(t,16), t=1,2,3 et i=1,…,15. Écrire

    A=RᵀL_BR, c=Rᵀdelta.

Les coefficients de A appartiennent à K et c est rationnel. L'énergie
optimale étant finie, le système Ah=c est compatible. Le rang d'une matrice
sur K et sur son extension réelle est le même : il est déterminé par ses
mineurs non nuls. Une élimination de Gauss SUR K fournit donc une solution
h∈K^45, même si A est singulière. La forme quadratique donne
F(B,delta)=cᵀh=E*, donc E*∈K. Le théorème de la tour donne la divisibilité.
Ni le pseudoinverse comme fonction analytique, ni l'unicité du couplage ou
du potentiel ne sont nécessaires. □

Le même argument place E* dans le corps des coordonnées de B sans hypothèse
d'algébricité ; celle-ci sert seulement à conclure sur un degré fini. Le témoin
D6 atteint la borne minimale : ses masses et son levage uniforme appartiennent
à Q(theta)=Q(E*), et la masse de cube011 permet de retrouver theta.

## 3. Extension explicite des estimations ES/EL aux suites proches

**Lemme NP53.2.** Fixer K0<∞. Pour tout q assez grand, tout tenseur entier
A≥0 de masse16q+10 satisfaisant

    nu(A)−lambda_q ≤ K0/q³

a, après permutations des indices dans chaque mode, les marges q/q+1,
le support dans les couches1et2 et des écarts de degrés de couche delta
bornés indépendamment de q et A. L'optimalité EXACTE de A n'est pas requise.
Le lemme s'applique aussi à une sous-suite quelconque de q.

**Justification des quantificateurs.** Les arguments de
`eventual_integer_structure.md`§3–7 utilisent le mot «minimiseur» pour
obtenir le majorant ci-dessus ; aucune comparaison supplémentaire avec un
autre calendrier n'intervient. Voici les étapes et les inégalités qui
permettent de remplacer ce mot par l'hypothèse du lemme :

1. L'évaluation uniforme suivie de Hölder dans un mode, et
   lambda_q=q+r/m+O(q^−1), bornent Σ_i(d_i−q−r/m)². Les offsets entiers
   d_i−q et les matrices de lissage bistochastiques possibles sont donc
   dans des ensembles finis.
2. Un lissage qui mélangerait bas et hauts contracterait le test GH d'au
   moins const·(z_q−1)², avec q(z_q−1)→cIG>0. Comme lambda_q est d'ordre q,
   cette perte est d'ordre q^−1, incompatible avec K0/q³. Les sommes des
   groupes originaux sont donc lq et r(q+1).
3. Une unité entière hors des couches1et2 coûte au moins const/q² par
   le défaut de sécante GH. Elle est exclue par le même majorant.
4. Une marge individuelle mal assignée produit une dérivée tangentielle
   de taille constante au point GH. La Hessienne est O(q) sur un compact
   intérieur ; une perturbation de taille const/q améliore l'objectif
   d'au moins const/q, contradiction. Les marges sont donc q/q+1.
5. Pour un tenseur ainsi central équilibré, la valeur au point GH est
   exactement lambda_q. Le gradient résiduel vaut
   g_v=(1−z_q)z_q^(1−3sigma_v)delta_v/3. Prendre sa projection
   orthogonale g_U sur U : g n'appartient pas nécessairement à U.
   Comme delta∈U et diag(z_q^(1−3sigma_v))=I+O(q^−1),
   ||g_U||≥c0||delta||/q pour un c0>0 fixé et q assez grand.
   On sait d'abord delta=O(q), donc g_U=O(1). La perturbation
   g_U/(Hq) appartient à U, reste dans les simplexes intérieurs et,
   pour H assez grand, donne un gain ≥||g_U||²/(2Hq).
   Le majorant K0/q³ impose g_U=O(q^−1), donc delta=O(1).
   C'est l'argument EL, sans circularité sur cette borne.

Toutes les constantes peuvent dépendre de K0,m,T,r, qui sont fixés.
Ces étapes ne supposent ni symétrie de A ni connexion de son support.

## 4. Un incrément entier fixe ne peut être asymptotiquement optimal

**Théorème NP53.3.** Prendre q_j=q0+jD avec q0≡7mod45 et D≥1 multiple
de45. Soient A_j des tenseurs entiers non négatifs de format16³ et de
masse16q_j+10, tels que, pour tout j assez grand,

    A_(j+1)=A_j+H, H entier FIXE.

Alors

    liminf_j q_j³[nu(A_j)−lambda_(q_j)] > C.

L'inégalité quantitative uniforme de la section5 donne même une marge
strictement positive explicite dépendant seulement de D. Il n'est pas
nécessaire de supposer initialement les marges équilibrées, la centralité,
un profil fixe, la connexion ou l'optimalité de A_j.

**Preuve.** Après retrait d'un préfixe fini,
A_j=A0+jH=q_jB+K, B=H/D et K constant rationnel. La nonnégativité pour
j→∞ impose H≥0, et les masses donnent ΣH=16D.

Si le liminf est infini, la conclusion est immédiate. Sinon choisir une
sous-suite sur laquelle q_j³(nu−lambda) est borné. NP53.2 s'y applique.
Pour chaque sommet ORIGINAL, la marge de A_j est affine en q_j. Son
appartenance à{q_j,q_j+1} sur une sous-suite infinie force sa pente à1
et son offset à0ou1. Il existe donc une orientation FIXE des bas/hauts,
valable pour tout j ; les permutations variant avec q ne créent aucune
échappatoire.

Chaque entrée extérieure aux deux couches est affine et nulle sur cette
sous-suite infinie, donc identiquement nulle. Dans cette orientation, chaque
écart delta_v des degrés de couche est affine en q_j. Sa borne sur la
sous-suite force sa pente à0 : delta est FIXE. En passant aux pentes,
B possède toutes les marges de P. Ce delta est CP admissible dans la
classe7mod45 par CP.4 ; ses fractions et ses sommes centrées sont celles
des calendriers entiers de la sous-suite.

IG.13, valable même lorsque le Laplacien est singulier, donne

    liminf_j q_j³[nu(A_j)−lambda_(q_j)] ≥ Gamma F(B,delta).

Si F est infini, le liminf est infini. Sinon, B étant rationnel, un système
linéaire rationnel compatible donne F(B,delta) rationnel. PB donne
F(B,delta)≥E*, et l'irrationalité de E* exclut l'égalité. D'où la stricte
inégalité annoncée. On n'a jamais remplacé IG.13 par une égalité sur une
face singulière. □

Une relation A_(q+D)=A_q+H sur toute la classe contient de tels rayons.
Si elle est définie sur tous les q et D n'est pas multiple de45, remplacer
D par ppcm(D,45) et H par son multiple entier. Tout nombre fini de phases
répétées avec des incréments fixes donne également un rayon interdit.

## 5. Borne explicite en dénominateur

Écrire P_E(X)=Σ_(i=0)^6 p_iX^i pour le polynôme minimal entier primitif de
E* affiché dans D6. Définir l'entier positif

    M=Σ_(i=1)^6 i|p_i|5^(i−1),
    epsilon_N=Gamma/[M·2025^6·(4N)^270].

**Théorème NP53.4.** Pour tout B∈P rationnel tel que NB soit entier,
N≥1, et pour tout profil CP delta éventuel de la classe, soit F=+infini,
soit

    F(B,delta)−E* ≥ 1/[M·2025^6·(4N)^270],
    Gamma F(B,delta)−C ≥ epsilon_N > 0.

En particulier, NP53.3 admet la version uniforme

    liminf_j q_j³[nu(A_j)−lambda_(q_j)] ≥ C+epsilon_D.

**Preuve de la hauteur rationnelle.** Dans la base R de NP53.1,
A=K/N avec K entier PSD de taille45, et c=Rᵀdelta∈(1/45)Z^45.
Chaque diagonale de L_B vaut2 ; ses coefficients entre deux sommets
DISTINCTS du même mode valent0. Donc A a diagonale exactement4 et K
exactement4N. Si d=rank(K), choisir un sous-ensemble principal I de taille
d dont K_II est définie positive. La PSD garantit l'existence de I.
La compatibilité permet une solution avec h hors I nul : les colonnes
indexées par I engendrent l'image de K. Pour c_I=d_I/45,

    F=c_Iᵀ A_II^−1 c_I
     = N d_Iᵀ adj(K_II)d_I/[2025 det(K_II)].

Le dénominateur réduit b de F vérifie donc

    b ≤ 2025 det(K_II) ≤ 2025(4N)^d ≤ 2025(4N)^45,

par Hadamard pour une matrice PSD. Le cas de rang0 se lit avec le
déterminant vide1. Aucune borne sur le numérateur de delta n'est nécessaire.

**Séparation algébrique.** PB donne F≥E*. Si F≤5, écrire F=a/b réduit.
L'irréductibilité de P_E de degré6 assure P_E(a/b)≠0, et
b^6P_E(a/b) est un entier non nul. Ainsi |P_E(F)|≥b^−6.
Sur[0,5], |P_E'|≤M. Le théorème des accroissements finis donne

    F−E* ≥ 1/(Mb^6) ≥ 1/[M·2025^6·(4N)^270].

Si F>5, la borne suit de E*<4 et F−E*>1. Le cas F=+infini est immédiat.
Pour le rayon entier, DB=H est entier ; prendre N=D dans IG.13. □

L'exposant270 est une borne de hauteur très grossière, sans prétention
d'optimalité. Le rang d donne l'exposant6d si l'on conserve cette donnée.
Pour une erreur énergétique ≤eta, cette borne exige seulement

    N ≥ (1/[M·2025^6·eta])^(1/270)/4.

Elle ne donne pas de taux en q pour les probabilités d'un noyau fini.

## 6. Obstruction aux descriptions semilinéaires d'optima exacts

Fixer les labels des16états dans chaque mode. Identifier A à ses4096entrées.
Noter G l'ensemble des(q,A)∈N^(4097), avec q≡7mod45, masse16q+10 et
nu(A)=M_q. Un ensemble linéaire est a+Σ_(i=1)^s N g_i ; un ensemble
semilinéaire est une union FINIE de tels ensembles.

**Proposition NP53.5.** G n'est pas semilinéaire. Plus fortement, aucune
partie infinie de G n'est semilinéaire : aucune sélection infinie d'optima
exacts n'admet un graphe semilinéaire dans ces coordonnées.

**Preuve.** Un ensemble semilinéaire infini possède une composante linéaire
avec un générateur non nul(D,H). En fixant les autres coefficients à0,
il contient le rayon(q0,A0)+j(D,H). La masse impose ΣH=16D ; la
nonnégativité des générateurs impose H≥0 et D≥0. Si D=0, alors H=0,
contradiction. Donc D>0, et l'appartenance à la classe impose45|D.
Si ce rayon était dans G, D6 donnerait
q_j³[nu(A_j)−lambda_(q_j)]→C. NP53.3 l'exclut. Enfin G est infini,
car le minimum existe pour chaque q dans l'ensemble fini non vide des
tenseurs entiers de masse16q+10. □

Cette proposition est élémentaire à partir de la définition semilinéaire.
Le théorème classique de Ginsburg–Spanier identifie les ensembles
semilinéaires de N^d aux ensembles définissables dans l'arithmétique
additive de Presburger. Voir *Semigroups, Presburger formulas, and
languages*, Pacific J. Math. 16(2), 1966, §1, théorème 1.3, pp. 288–289,
[texte primaire de l'éditeur](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf),
lu sur ce passage ; l'audit de portée est conservé dans
[literature/round53.md](../literature/round53.md).

**Corollaire NP53.6.** Aucune partie infinie de G n'est définissable dans
(N,+,≤). En particulier, ni G ni le graphe d'une sélection infinie
d'optima exacts ne peuvent être décrits par une formule de Presburger.
La conclusion suit de NP53.5 et de l'équivalence classique citée.
Les formules autorisant des produits entre variables ne relèvent pas
de cette conclusion. Aucune indécidabilité n'est déduite ici.

## 7. Portée opérationnelle et limites

Le succès du calendrier est optimisé sur ses probabilités : le théorème
interdit donc l'atteinte du coefficient C par ces rayons même avec des
probabilités réelles choisies séparément pour chaque q. Pour NP53.3,
la monotonie de x↦x^−3 et M_q/q→1 donnent aussi

    liminf_j q_j^7[M_(q_j)^−3−nu(A_j)^−3] ≥ 3epsilon_D.

Il suffit de comparer nu(A_j) à M_(q_j)+(epsilon_D−eta)/q_j³ puis de
faire eta↓0 ; aucune convergence de l'énergie du rayon n'est requise.

Les suites rationnelles VARIABLES restent permises. IG.18 montre même
que des couplages rationnels intérieurs approchent E* ; leurs dénominateurs
ne restent pas bornés si leurs énergies convergent vers E*. Les tenseurs
A_q/q, toujours rationnels, peuvent converger vers un optimum algébrique.
Une bibliothèque finie de blocs rationnels employés avec des fréquences
non périodiques peut aussi avoir une limite irrationnelle ; elle n'est PAS
exclue par NP53.3. Ce résultat vise l'incrément fixe et les cycles finis,
pas toute méthode par blocs.

Il ne nie ni l'existence d'optima à chaque q, ni leurs probabilités
rationnelles éventuelles, ni des algorithmes exacts avec calcul variable.
Il ne fait pas croître le nombre d'états, ne borne pas la mémoire de
l'algorithme qui construit les partitions et ne concerne pas un horizon
croissant. Les preuves antérieures≤52 restent inchangées.
