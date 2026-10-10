# FD — Circuits complets à trois tours et degré algébrique au plus six

Boucle33. Preuve root, construite à partir de la revue Claude33 corrigée.
Relecture analytique intégrale Sol6.1Max favorable ; contrôles exacts séparés. Aucune nouveauté
historique ni formalisation compilée annoncée.

## 1. Contrat, hypothèses et conclusion

Conserver le contrat IG/CP : UN encodeur et transducteur pour toutes les
préparations et politiques adaptatives, action avant observation, m états
persistants, horloge externe, label accessible initialement seulement,
sans aléa extérieur persistant. Le résultat concerne le coefficient limite
à m,T,r fixés et q dans une classe CP ; aucun noyau optimal à q fini n'est
construit ici.

Supposer T=3,k=1,h=3r−m>0 et rfH non entier. PB donne un profil global
canonique A2/S1. Alors l'énergie globale E et le coefficient C=c_IG²E/(2m)
sont algébriques de degré au plus SIX sur Q. Aucune localisation sur V,
aucun ordre faible entre les contrastes de A et S ne sont supposés.
Cette borne ne prouve pas une irrationalité ; la rationalité universelle
reste ouverte. Les autres régimes ne sont pas nécessaires à cet énoncé.

Plus précisément, soit p* un potentiel optimal invariant. En coordonnées
rationnelles des variations de moments,

    A=(0,x,y,y+z), S=(0,u,0,w).

Les constantes par mode et le contraste commun de type sont radicaux des
variations. Le véritable espace énergétique U et le terme linéaire δ·p
sont conservés ; ces cinq coordonnées ne remplacent pas les jauges de U.
MC donne x,z,u,w≥0 pour les contrastes présents.

Si les deux implications suivantes valent en p*, E, un potentiel optimal
et un couplage optimal sont rationnels ; tous les couplages optimaux forment
un polytope rationnel :

    x,z,u>0 ⇒ x≤max(z,u),
    z,x,w>0 ⇒ z≤max(x,w).                         (FD.1)

Ce critère est suffisant seulement. COX a une valeur rationnelle malgré
l'échec de sa deuxième implication.

## 2. Transport complet : cube et deux lignes

Pour une cellule e, P_e est la somme des trois produits deux à deux des
potentiels. À marges fixées, minimiser ΣB_eP_e équivaut à minimiser le carré
de la somme des potentiels, donc à maximiser p'L_Bp. Les transports de la
face active du dual énergétique sont les MINIMISEURS de ce coût par couche.

En couche1, les14colonnes se décomposent en :

- huit colonnes avec S bas, indices(I,J,K)∈{0,1}³ indiquant les marques
  respectives de A bas, A haut, S bas ;
- six colonnes avec S haut, indices(n,L)∈{0,1,2}×{0,1}, n étant le nombre
  de A bas marqués et L la marque de S haut.

Les fonctions de marges sont respectivement c_l+πI+κJ+ρK et c_h+πn+θL.
Le rang vaut6. Après soustraction de termes de marges et absorption de xyI,
les coûts sont

    f(I,J,K)=xz IJ+xu IK+zu JK,
    g(n,L)=x²[n=2]−xy n+xw nL.                   (FD.2)

Un dual de transport inférieur aux coûts donne des coûts réduits r≥0,
nuls sur toutes les colonnes utilisables dans sa face optimale F. Ainsi

    r(1,J,K)−r(0,J,K)=xz J+xu K−π,
    r(0,L)+r(2,L)−2r(1,L)=x².                  (FD.3)

Une colonne I=1 tendue impose t_JK≤π ; une colonne I=0 tendue impose
 t_JK≥π, où t_JK=xzJ+xuK. Une fibre complète impose π=t_JK.
Si x>0, deux colonnes tendues d'une même ligne L doivent être consécutives ;
la paire(0,2) rendrait le coût réduit intermédiaire strictement négatif.

## 3. Classification complète corrigée

Il existe exactement115circuits minimaux par couche, non103. La revue
Claude a omis12circuits mixtes de parité. Le certificat les conserve tous.

| Famille | Nombre | Rang de la forme de moments |
|---|---:|---:|
| Cube, quatre points coplanaires |12|2|
| Cube, cinq points |8|3|
| Deux lignes |11|deux de rang1, neuf de rang2|
| Mixtes, fibre complète et paire de ligne |24|2|
| Mixtes, tétraèdre et paire de ligne |60|4|

Les12circuits plans du cube sont ses six faces et ses six plans diagonaux ;
leurs formes sont des produits rationnels. Les huit circuits à cinq points
sont les quatre sommets d'une parité et un sommet de l'autre. Leurs formes
sont, à signe et facteur rationnel non nul près,

    xz+xu+zu, xz+xu−zu, xz−xu+zu, −xz+xu+zu.

Les11circuits de lignes sont les deux triples à L fixé et les neuf paires
de deux points sur chacune des lignes. Ils ont un facteur x. Les24circuits
mixtes à fibre complète ont également un facteur x.

Pour les autres circuits mixtes, prendre un point par fibre(J,K), de motif
(I00,I10,I01,I11). Poser

    D=I00−I10−I01+I11≠0,
    a=I11−I10, b=I11−I01,
    β=(zu+a xz+b xu)/D.

Il y a D≠0 pour DIX motifs parmi16, dont les deux motifs de parité D=±2.
Chaque motif se combine avec deux valeurs de L et trois paires n0<n1,
d'où60circuits. Avec ε=([n1=2]−[n0=2])/(n1−n0), leur forme normalisée est

    Φ=β+x(y−wL−εx),    ε∈{0,1,1/2}.             (FD.4)

La forme ΣD_e(sum_e p)² est un multiple rationnel non nul de Φ.

Complétude : la projection de la partie cube d'une dépendance mixte doit
annuler total,J,K et avoir un moment I non nul. Une dépendance minimale
est soit une fibre complète, soit un point dans chacune des quatre fibres,
avec le damier comme coefficients projetés. Une dépendance de trois points
distincts de la grille carrée est impossible. Si une fibre complète est
présente avec d'autres points, elle et une paire de ligne donnent déjà
une dépendance de support strictement plus petit. Côté lignes, annuler
total et L avec moment n non nul demande une paire à L fixé ; tout support
plus grand contient déjà une telle paire, ou un circuit de lignes pur.
Les cas purs du cube et des lignes s'énumèrent comme ci-dessus.
Le contrôle exact énumère indépendamment tous les supports de taille≤7,
borne exhaustive pour une matrice de rang6, et vérifie leurs moments.

## 4. Circuits réellement exposables

Un circuit à cinq sommets du cube contient une fibre complète. Les autres
sommets et FD.3 forcent xz=xu=0. Pour le vérifier dans les huit cas, la
fibre complète est à t=0,xz,xu ou xz+xu ; chacun des deux écarts voisins
impose respectivement l'annulation de xz et xu, par nonnégativité. Par
exemple la parité paire complétée par100 donne π=0 ;110et101 imposent
xz≤0 et xu≤0. La parité impaire complétée par011 donne π=xz+xu ;010et001
imposent xu≤0 et xz≤0. L'équation de circuit impose ensuite zu=0.
Au moins deux parmi x,z,u sont donc nuls. Restreindre à leurs hyperplans
rationnels annule la forme de ce circuit.

Considérer un circuit mixte FD.4 avec x,z,u>0. Le seuil t de FD.3 est
strictement croissant dans J et K. Le motif I est donc décroissant pour
l'ordre produit. Parmi les dix motifs D≠0, seuls1000et1110 peuvent rester.
En particulier les deux motifs de parité omis dans la revue sont exclus.
L'interpolation affine sur les quatre points tendus impose π=β. Ainsi :

    1000 : β=zu≤min(xz,xu),
    1110 : β=xz+xu−zu≥max(xz,xu).

Dans les deux cas,

    x≥max(z,u).                                   (FD.5)

À x=z ou x=u, ces formes sont des produits rationnels. Si x,z ou u est
nul, toutes les formes FD.4, y compris les motifs exclus dans le cas
strictement positif, sont également des produits rationnels. Une paire
non consécutive impose x=0 et est donc traitée.

La couche2 est l'image par l'échange formel des types, substitution
(x,y,z,u,w)↦(z,−y,x,w,u). Il s'agit d'une identité des variations de moments,
non d'une assertion sur une autre classe arithmétique q. Elle impose
z≥max(x,w) pour un circuit irréductible exposé à contrastes positifs.

## 5. Une seule quadrique après restrictions rationnelles

Choisir d'abord les hyperplans rationnels des contrastes nuls en p*, puis
les égalités x=z,x=u,z=w vraies en p*. Tous les circuits qui deviennent
produits sont annulés en choisissant un facteur nul en p*. Sous FD.1, cela
annule toutes les variations. Le mécanisme de densité RC.1 donne alors un
potentiel optimal rationnel et le polytope rationnel de tous les optima.

Sans FD.1, une forme irréductible peut survivre en couche1 seulement si

    x>max(z,u), z,u>0.                             (FD.6)

Une survivance en couche2 demanderait z>max(x,w),x,w>0. Les deux sont
incompatibles. Dans la couche éventuellement dure1, la présence d'un
circuit FD.4 impose l'un des deux tétraèdres1000ou1110. En FD.6, π est
strictement entre0 et min(xz,xu), ou entre max(xz,xu) et xz+xu,
respectivement. Chacune des quatre colonnes opposées a donc un écart
strict : le support cube de la face est EXACTEMENT ce tétraèdre.

Le support de lignes contient au plus une paire consécutive par L.
Une paire donne la seule forme Φ. Si deux paires sont présentes, de
paramètres ε0,ε1∈{0,1}, leurs deux équations donnent

    w=(ε0−ε1)x.

Comme w≥0 et x>0, cela impose w=0 ou w=x (le cas négatif est impossible).
Sur cet hyperplan rationnel, les deux formes coïncident. Les autres circuits
sur ces colonnes sont des circuits de lignes, déjà factorisés. Aucun autre
circuit mixte ne peut apparaître : une fibre complète serait incompatible
avec les écarts stricts, et le tétraèdre est fixé. La couche douce est
traitée par les facteurs nuls comme précédemment.

Après chaque restriction, refactoriser les formes et annuler par un facteur
nul toutes celles qui deviennent des produits. Une restriction non triviale
diminue la dimension, donc l'opération termine. L'image des variations ne
peut augmenter. Il reste un sous-espace rationnel W contenant p*, sur
lequel TOUTES les différences de matrices de F engendrent un espace de
dimension≤1, porté, si non nul, par une quadrique Q de rang≤4.

Le passage des circuits aux variations complètes ne demande pas que les
arêtes de F soient connues : un point relatif intérieur de F est positif
exactement sur ses colonnes utilisables. Les circuits de cette sous-matrice
sont des perturbations réalisables de ce point et engendrent son noyau.
Leurs équations sont nulles en p*, et la classification précédente couvre
chacun de ces circuits. Les inégalités hors de F restent quadratiques ;
nous ne prétendons PAS que toutes les conditions restantes soient linéaires.

## 6. Passage au degré six

Il y a un nombre fini de sommets du transport. Ceux hors de F ont un écart
strict en p*. Le dual, restreint à W près de p*, coïncide donc avec le
minimum des quadratiques f(B,p)=2δ·p−p'L_Bp pour B∈F. Ce minimum est concave ;
son maximum local en p* est global, de valeur E. Si toutes les différences
s'annulent sur W, RC.1 conclut à la rationalité.

Sinon les matrices projetées sur W sont A+θQ avec A,Q rationnelles et
rank(Q)≤4. L'image du polytope rationnel F par cette coordonnée rationnelle
est un intervalle rationnel compact. Le point-selle global donne directement
(sans échange de limites)

    E=min_θ sup_(p∈W) [2δ·p−p'(A+θQ)p].             (FD.7)

En effet, f(B,p*)=E pour tout B∈F, donc chaque supremum projeté est≥E.
Un primal global B*∈F satisfait la stationnarité complète en p*, donc
également sur W ; son supremum projeté vaut E. Ces deux inégalités prouvent
FD.7, même si des matrices sont singulières.

Quotienter par le noyau commun des matrices, égal au noyau d'un point
rationnel relatif intérieur de F. Ce noyau est rationnel. Il est orthogonal
à la projection de δ, puisque F contient un primal global optimal et que
sa stationnarité fournit cette orthogonalité. Toutes les matrices
intérieures sont alors définies positives. Une extrémité singulière a
soit une énergie infinie, soit une énergie rationnelle par résolution
linéaire rationnelle ; dans ce dernier cas, une valeur minimale en cette
extrémité est rationnelle.

À l'intérieur, une congruence rationnelle sépare ker(Q) et un bloc de
taille s=rank(Q)≤4. Le bloc constant sur ker(Q) est défini positif ; son
complément de Schur donne

    R(θ)=γ+N(θ)/D(θ), deg D≤s, deg N≤s−1.

À un minimum intérieur non constant, le paramètre est racine d'un
polynôme rationnel non nul N'D−ND', de degré≤2s−2≤6. E=R(θ) appartient
au même corps et a donc degré≤6. Si cette dérivée est identiquement nulle,
R est constante et rationnelle. La multiplication par c_IG²/(2m) conserve
la borne de degré du coefficient C. Cet argument est celui de CM§5,
appliqué maintenant à la face complète, dont §5 établit la réduction
sans hypothèse de localisation.

## 7. Catégories absentes et limites

Si A a au plus trois catégories occupées, RC.2 donne directement la
rationalité, sans autre argument. Sinon A a ses quatre catégories. Si
une catégorie de S manque, supprimer ses colonnes ; aucun nouveau circuit
minimal n'est créé. Attribuer formellement à la catégorie absente le même
potentiel qu'à l'autre catégorie de son type donne u=0 ou w=0. Cette
coordonnée auxiliaire ne prétend pas être un contraste physique observé.
Tout circuit conservé est l'un des circuits classés ; toutes les colonnes
comparées dans FD.3 pour son exclusion emploient seulement les catégories
présentes dans ce circuit. Les arguments restent donc valides. Les deux
types ont des populations positives dans le régime IG annoncé.

Les preuves PB, MC, RC et CM sont des dépendances analytiques antérieures.
Les115circuits par couche sont un contrôle fini exact de la classification,
non une preuve expérimentale de la borne pour toutes les marges. Aucun
solveur général pour FD.7 n'est implémenté. Ni irrationalité globale,
ni localisation sur V, ni percée majeure externe ne sont établies ici.
