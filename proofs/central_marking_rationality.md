# Faces centrales à trois tours : circuits actifs et réduction à une quadrique

Boucle30, base4b17cc4. Construction et preuve Sol6.1Max. Preuves analytiques
et contrôles rationnels séparés ; aucune formalisation compilée ni nouveauté
historique revendiquée. Les seules classes nouvelles calculées sont m7r3q5
et m11r4q26, toutes deux à T3. La rationalité globale générale reste ouverte.

## 1. Contrat et portée

Conserver IG/CP : UN encodeur et transducteur pour toutes préparations et
politiques adaptatives, action avant observation, m états persistants,
horloge externe, label accessible seulement initialement et aucun aléa
persistant extérieur. La cible est le coefficient asymptotique à m,T,r
fixés et q tendant vers l'infini dans une classe CP. Les marges sont
conservées séparément dans les deux couches. PB fournit le profil canonique
global ; un couplage limite n'est pas un noyau opérationnel à q fini.

Ici T3,k1,h_IG=3r−m>0, l=m−r et rfH non entier. Les modes canoniques
forment un groupe A de taille2 et un singleton S. Ordonner leurs catégories
par(L0,L1,H0,H1), avec1=marqué. Supposer d'abord les huit catégories présentes.
Les suppressions de catégories ne créent pas de nouveaux circuits.

Une face centrale restreint chaque couche aux cellules ayant1ou2marqués.
Une localisation optimale sur cette face n'est PAS démontrée en général.
Les résultats ci-dessous s'appliquent à un optimum global dont UN couplage
optimal est central. Pour un problème seulement restreint à la face centrale,
il faut supposer explicitement l'existence d'un potentiel optimal invariant
à contrastes nonnégatifs. L'argument MC du problème complet n'établit pas
cette hypothèse pour le problème restreint.

Utiliser les coordonnées rationnelles des variations de moments de CT29 :

    A:(0,x,y,y+z),        S:(0,u,0,w).                    (CM.1)

Les quatre contrastes sont x,z,u,w. y est la différence entre les deux
contrastes H0/L0. Les constantes par groupe et le contraste commun entre
types sont radicaux de toute variation quadratique. CM.1 sert à ces
variations ; les potentiels énergétiques conservent les jauges de U.
Pour un optimum GLOBAL, MC permet x,z,u,w≥0. Cette propriété n'impose
ni x=u ni z=w, égalités déjà réfutées dans CT29.

## 2. Classification complète des circuits centraux

La couche1 possède dix orbites. Six appartiennent à l'octaèdre binaire
et quatre à un parallélogramme ; l'ordre ci-dessous est celui du certificat,
qui entrelace les deux ensembles.

| i | Compte A | Compte S | somme de potentiel |
|---|---|---|---|
|0|(0,1,0,1)|(1,0,0,0)|x+y+z|
|1|(0,1,1,0)|(0,1,0,0)|x+y+u|
|2|(0,1,1,0)|(1,0,0,0)|x+y|
|3|(0,2,0,0)|(0,0,1,0)|2x|
|4|(1,0,0,1)|(0,1,0,0)|y+z+u|
|5|(1,0,0,1)|(1,0,0,0)|y+z|
|6|(1,0,1,0)|(0,1,0,0)|y+u|
|7|(1,1,0,0)|(0,0,0,1)|x+w|
|8|(1,1,0,0)|(0,0,1,0)|x|
|9|(2,0,0,0)|(0,0,0,1)|w|

La matrice des marges a rang6, donc noyau de dimension4. Ses circuits
minimaux sont exactement douze. Pour établir la complétude, il suffit
d'examiner les sous-ensembles d'au plus7colonnes : tout circuit d'une
matrice de rang6 possède au plus7colonnes. Le checker reconstruit ces
sous-ensembles et leurs noyaux sans importer le constructeur.

Huit circuits ont quatre colonnes et une forme de rang2, égale à2fois
l'un des produits suivants :

    x(z−u), z(x−u), x(y+z−x), x(y+z−w),
    u(x−z), x(y+u−x), x(y+u−w), x(x−w).                 (CM.2)

Les quatre autres ont six colonnes et des formes de rang4, égales à2F_i :

    F1=x(y−x+z+u)−zu,     support(0,1,2,3,4,8),
    F2=x(y+z+u−w)−zu,     support(0,1,2,4,7,9),
    F3=x(y−x)+zu,         support(2,3,4,5,6,8),
    F4=x(y−w)+zu,         support(2,4,5,6,7,9).          (CM.3)

Un produit de deux formes linéaires a rang au plus2 ; ces quatre formes
sont donc irréductibles même sur R. La couche2 est obtenue en échangeant
H/L, soit la substitution(x,y,z,u,w)↦(z,−y,x,w,u), à un signe près.
Elle a aussi huit circuits de rang2 et quatre de rang4.

## 3. Exposition : une domination nécessaire des contrastes

Fixer un potentiel optimal monotone h*. Dans chaque couche, un dual de
transport est inférieur au carré et égal sur toute colonne utilisable
par sa face optimale F. Pour les circuits F1/F2, les quatre colonnes
0,1,2,4 sont tendues. Les deux colonnes restantes de l'octaèdre vérifient

    c5=c2+c4−c1,       écart5=2u(x−z),
    c6=c2+c4−c0,       écart6=2z(x−u).                  (CM.4)

Pour F3/F4, les colonnes2,4,5,6 sont tendues et les mêmes identités donnent
les écarts des colonnes0et1, dans l'ordre inverse. Ces égalités suivent
directement du carré des sommes de CM.1 et sont vérifiées coefficient
par coefficient. Si x,z,u>0, toute activité d'un circuit irréductible de
couche1 impose donc

    x≥max(z,u).                                        (CM.5)

En couche2, la condition symétrique est z≥max(x,w), pour x,z,w>0.
Si un contraste est nul, restreindre d'abord au noyau rationnel de ce
contraste ; les formes concernées dans CM.3 deviennent des produits.

Si deux circuits de familles différentes {F1,F2}/{F3,F4} sont actifs,
les six colonnes de l'octaèdre sont tendues. Les deux écarts de CM.4
s'annulent, donc x=z=u lorsque ces contrastes sont positifs. Après cette
restriction rationnelle, les formes CM.3 se factorisent. Si les deux
formes d'une MÊME famille sont actives, leur différence est x(x−w) :
pour x>0, w=x et elles coïncident sur cet hyperplan rationnel.

Si une forme irréductible survit dans chacune des deux couches, CM.5
et son miroir imposent x=z. Sur cet hyperplan les quatre formes de
couche1 deviennent respectivement

    xy, x(y−w), x(y−x+u), x(y−w+u),

et les formes de couche2 se factorisent aussi.

**Proposition CM.** À un optimum monotone localisé sur la face centrale,
choisir les hyperplans rationnels des contrastes nuls puis les facteurs
nuls des circuits factorisés actifs. Après d'éventuelles restrictions
x=z, x=u, z=w ou x=w décrites ci-dessus, toutes les variations quadratiques
de la face optimale ont une image de dimension au plus1. Si elle est
non nulle et non factorisée, elle est portée par UNE seule couche et
engendrée par une quadrique rationnelle de rang au plus4.

Après CHAQUE hyperplan additionnel, refactoriser les formes restreintes
et choisir de nouveau un facteur nul en h* pour toute forme devenue un
produit. Cette restriction reste rationnelle et contient h* ; elle ne
peut augmenter l'image des variations. L'itération termine puisqu'une
restriction non triviale diminue la dimension de l'espace de potentiels.

Justification du passage des circuits à la face : prendre les colonnes J
utilisables dans F. Une moyenne relative intérieure de F est positive
exactement sur J. Tout circuit de la matrice restreinte à J est une
petite perturbation admissible de ce point, et sa forme s'annule en h*.
Ces circuits engendrent le noyau des marges. Les restrictions précédentes
annulent tous leurs produits actifs ; la seule famille restante contient
au plus deux formes qui coïncident après x=w. La conclusion porte donc
sur TOUTES les différences de coûts de F, pas seulement une base choisie.

**Conséquence rationnelle.** Si x=z, ou si x≥z et x≤u, ou si z≥x et z≤w
au potentiel optimal, la valeur et un point-selle sont rationnels.
En effet tout circuit irréductible actif est alors sur une frontière
x=z, x=u ou z=w où il se factorise. RT, avec choix d'un point critique
rationnel assez proche pour conserver la région active, donne un vrai
potentiel rationnel ; marges et L_Bh=delta donnent ensuite un primal
rationnel par faisabilité linéaire. Les contrastes nuls se traitent
d'abord comme ci-dessus. Ainsi une irrationalité centrale éventuelle
exige x>max(z,u) ou z>max(x,w). Aucune monotonie universelle x≤u,z≤w
n'est déduite de PB ni des deux contrôles de ce lot.

## 4. Une arête irréductible réellement active à un optimum global

Prendre m7,T3,r3,q≡5mod18. Alors fL=2/3,fH=4/9,K4. Les populations
par mode sont A:(1,3,2,1), S:(2,2,1,2). PB donne le profil global canonique.
Le certificat primal/dual complet établit

    h*=(18/49)delta,      E_global=88/49,
    c_IG=18/49,           C_global=14256/823543.          (CM.6)

Dans la couche1, les marges sont

    b=(5/3,5,20/9,10/9 ; 5/3,5/3,5/9,10/9).

Le support(0,1,2,3,4,7,8) porte les poids, dans cet ordre,

    (5/6,25/18,5/6,5/18,5/18,10/9,5/18).

Il a rang6 et un noyau de dimension1, le circuit F1 avec une colonne
commune supplémentaire. Ses poids sont strictement positifs ; il définit
donc une véritable arête du polytope de transport sur CES marges canoniques.
Le certificat calcule les deux extrémités de son intervalle maximal.

Au vrai potentiel global h* de CM.6, les dix colonnes centrales sont
exactement les colonnes dualement tendues ; les quatre autres sont
strictement séparées. Notre arête irréductible est donc une arête de la
face de transport ACTIVE au véritable optimum global. Ce constat réfute
l'application automatique de RT sous sa seule hypothèse « toutes les
arêtes actives se factorisent ». Il ne réfute pas RT après restrictions :
ici x=z=u=w et y0, ce qui fournit précisément des hyperplans rationnels.

Sur les mêmes marges, l'arête est seule exposée au potentiel

    (x,y,z,u,w)=(6/5,1/60,1,11/10,21/20).              (CM.7)

Le dual inférieur au carré a exactement sept égalités et sept écarts
stricts sur les14orbites complètes. Les14sommes de potentiel sont toutes
distinctes. Les quatre contrastes sont strictement positifs. La quadrique
F1=0 est lisse à ce point, car sa dérivée en y vaut x>0. Les écarts stricts
persistent sur un voisinage relatif : la transition de transport est
réellement courbe, même DANS la strate centrale. CM.7 n'est pas annoncé
comme potentiel énergétique optimal de cette classe ; CM.6 l'est.

Le second et dernier contrôle, m11,T3,r4,q≡26mod42, a
fL=8/21,fH=1/3,K4 et populations A:(4,3,3,1), S:(5,2,2,2).
Il donne exactement

    h*=(42/121)delta,     E_global=320/121.

Les deux contrôles sont des atteintes de la borne scalaire AC. Ils
n'établissent pas une atteinte universelle sur les faces centrales.
Leurs couplages étiquetés sont connexes ; les potentiels sont donc uniques
sur U. CP est contrôlé aux graines q59 et q68, supérieures à2mT ; les
degrés voisins sont dans leurs bornes et les périodes valent18 et42.

## 5. Limite algébrique de la réduction à une quadrique

La proposition CM donne une réduction analytique utilisable sans nouvelle
instance. Fixer son espace rationnel W contenant h*. Les autres sommets
du polytope de transport restent strictement séparés près de h*.
Sur W, le dual coïncide donc localement avec le minimum des quadratiques
associées à F. Ce minimum est concave ; h* en est un maximum global.

Lorsque l'image des variations est une droite, les matrices projetées
ont la forme A+theta Q, avec A,Q rationnelles et rank(Q)≤4. Leur paramètre
parcourt un intervalle rationnel : il est une application linéaire
rationnelle du polytope rationnel F. Quotienter par leur noyau commun,
qui est celui d'un point rationnel de relint(F). Ce noyau est rationnel
et orthogonal à delta puisque F contient un couplage primal optimal.
Les matrices intérieures sont alors définies positives. Aux extrémités,
si l'énergie est finie, elle est rationnelle par résolution d'un système
linéaire rationnel, même si la matrice est singulière.

Minimax ramène ainsi la valeur à la minimisation de l'énergie PROJETÉE
sur W, et non à l'inverse du Laplacien complet. Cette énergie projetée
a le même minimum E, puisque le dual local sur W vient d'être montré
globalement maximal par concavité. Après le quotient commun décrit
ci-dessus, elle vaut R(theta)=b'(A+theta Q)^−1b sur cet intervalle.
Une congruence rationnelle
sépare le noyau de Q ; son bloc complémentaire a taille s≤4. Le complément
de Schur est défini positif, et

    R(theta)=gamma+N(theta)/D(theta),
    deg D≤s, deg N≤s−1.

À un minimum intérieur non constant, N'D−ND' est un polynôme rationnel
non nul de degré au plus2s−2≤6. Le paramètre optimal, puis la valeur,
sont donc algébriques de degré au plus6. Si cette dérivée est identiquement
nulle, la valeur est constante et rationnelle. Ce raisonnement traite
aussi les extrémités singulières, sans inverser une matrice hors de son image.

**Corollaire conditionnel.** Sous les hypothèses explicites de §1 et CM,
une énergie centrale est rationnelle ou de degré au plus6. Cela ne prouve
ni une irrationalité ni la localisation centrale universelle. Aucun
solveur pour R(theta) général n'est implémenté ; la réduction et sa borne
sont analytiques, distinctes des deux certificats rationnels de §4.

## 6. Vérification et échecs conservés

build.py reconstruit les deux certificats sans flottants. check.py ne
charge ni constructeur, ni solveur, ni ancien checker. Il énumère les
24circuits, contrôle les56inégalités globales, les marges et L_Bh=delta
sur toutes les cellules étiquetées, les graines CP, la connexité, l'arête
canonique et les identités CM.4. Quatorze mutations contrôlées sont rejetées.

Les deux découvertes Frank–Wolfe sont archivées comme découvertes seulement.
L'essai initial d'exposition ignorait les circuits à6colonnes prolongés
d'une colonne commune : son résultat vide était incomplet, jamais une
impossibilité. Sa correction est documentée dans runs.md. Aucun troisième
cas, grand scan, commit ni modification d'un fichier gelé n'a été fait.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round30_central/reproduce.py
```

Les chemins, empreintes, sorties et limites de temps sont dans le manifeste
et README.md du lot. Les résultats ne modifient pas le contrat opérationnel,
la mémoire comptée ni les quantificateurs d'IG.
