# IC76 — supports doux indépendants, prix scalaire et pinceau dur

Statut : preuve analytique contre-lue favorablement par la racine ; contrôle
rationnel indépendant PASS. Aucun optimum causal nouveau ni irrationalité IG établi. Aucun
audit primaire externe, nouveauté historique ou formalisation compilée
revendiqué. Cette réduction ne ferme pas les154étiquettes restantes.

## Contrat, profils et quantificateurs

Conserver IG/CP/PB à T=3,k=1 : un encodeur et un transducteur communs à
toutes les préparations et politiques adaptatives, action avant observation,
label seulement initial, m états persistants, horloge externe et aucune
graine persistante gratuite. Fixer m,T,r et la classe CP avant la limite.
Les couplages ci-dessous sont limites ; aucun noyau optimal à q fini n'est
annoncé. On fixe ensuite UN profil canonique A2/S1 rationnel :

    nA=(l−a0,a0,r−b0,b0),
    nS=(l−a0+s,a0−s,r−b0−s,b0+s), s=±1,
    c=2l−r>0, h=2r−l>0.

Toutes les huit populations sont positives. Poser α=a0/l, ρ=b0/r,
αS=(a0−s)/l, ρS=(b0+s)/r, p=1/l, q=1/r. Les charges sont la liste
commune δ=(−f,1−f,−g,1−g), f=(a0−s/3)/l, g=(b0+s/3)/r.

Les coordonnées brutes sont v=(x,y,z,u,w), A=(0,x,y,y+z), S=(0,u,0,w).
On impose hard1000 strict : x>max(z,u)>0 et w>0, une seule paire dure
utilisable(εh,Lh), et les quatre cubes100,010,001,011 utilisables. La
quadrique dure est

    xy+zu−εh x²−Lh xw=0.                                  (1)

Les six motifs de lignes de SP51 sont conservés. Si εh≠Lh, w=x expose
une seconde paire dure et doit être raccordé à TP50 ; on ne le traite
pas comme une ligne absente. Les contrastes z et u restent indépendants.

## 1. Inventaire exact et quatre incompatibilités de marges

Depuis les cellules SC51, la matrice de marges douce a pour colonnes

    cube(i,j,k) : (1,0,j,k,0,i),
    ligne(n,L) : (0,1,0,0,L,n),
    cible b2=(2,1,2α,2ρS,αS,4ρ).

Il existe55supports indépendants de cinq colonnes et103de six colonnes.
Les55conservent une équation de compatibilité de profil et UNE direction
libre dans les six prix duaux ; les103ont un prix unique. Le rang5 n'est
jamais remplacé par le rang6. L'indépendance fixe uniquement les masses
douces, rationnelles à profil rationnel compatible.

Chaque support possède un des triangles JK={00,10,01} ou{10,01,11}, et
au moins un minimiseur dans chacune des deux lignes L=0,1. Les55ont
exactement un cube par fibre JK et une colonne par ligne. Parmi les103,
49ont une fibre cube complète et54une paire de ligne. Les cartes0et15
imposentρ=0 ;14et29imposentρ=1. Elles sont incompatibles avec les huit
populations positives. Les154autres ne sont pas exclues par ce constat.

Les masses de fibres et de lignes sont respectivement

    triangle bas : q00=2−2α−2ρS, q10=2α, q01=2ρS,
    triangle haut : q10=2−2ρS, q01=2−2α, q11=2α+2ρS−2,
    lignes : b0=1−αS, b1=αS.

En rang5, le momentΣi q+Σn b=4ρ est la compatibilité restante. En rang6,
le même moment répartit de façon unique la masse de la seule fibre ou
paire doublée. Les masses nulles sont conservées.

## 2. Toutes les inégalités duales douces deviennent linéaires

Les coûts bruts du carré sont

    Ccube(i,j,k)=(y+jx+iz+kw)²,
    Cligne(n,L)=(2y+nz+Lu)².

Le prix partagéπ est celui du moment i+n. Écrire

    π=z²+2zy+2zζ.

Comme z>0, une colonne cubeI=0 est minimisante exactement siζ≤jx+kw,
et I=1 exactement siζ≥jx+kw. Une colonne de ligne n est minimisante
exactement sous les conditions suivantes :

    n=0 : ζ≤y+Lu,
    n=1 : y+Lu≤ζ≤y+z+Lu,
    n=2 : ζ≥y+z+Lu.                                       (2)

Ces conditions résultent des différences de coûts consécutifs, égales à
2z(y+nz+Lu−ζ), et de la stricte convexité discrète en n.

On rassemble les formes linéaires de borne inférieure dans L(v) et celles
de borne supérieure dans U(v). Il existe un même prixζ pour toutes les
colonnes choisies exactement si

    ℓ(v)≤u(v) pour chaque ℓ∈L et u∈U.                     (3)

En rang6 la fibre ou paire complète impose une égalitéζ=ℓ(v)=u(v).
En rang5, l'intervalle[maxL,minU] conserve explicitement le prix libre.
On ne choisit jamais arbitrairementζ=0.

Il reste à vérifier le quatrième sommet JK, pas seulement les colonnes
choisies. Après minimisation sur I, son coût devient

    H(J,K)=(y+Jx+Kw)²+2z min(0,Jx+Kw−ζ).

La différence croisée est2xw−2z d(ζ), où0≤d≤min(x,w), par les quatre
intervalles des seuils0,x,w,x+w. Elle est donc au moins

    2w(x−z)>0.                                           (4)

Interpoler H sur le triangle choisi donne un plan inférieur strict au
quatrième sommet. Les deux lignes L=0,1 donnent leurs deux constantes
affines en L. Avec le prixπ partagé, on obtient ainsi un dual inférieur
valide sur TOUTES les14colonnes. Réciproquement, tout dual tendu sur le
support choisi impose les conditions(2). Ceci prouve l'équivalence de
(3) avec l'exposition douce complète, sous hard1000 strict.

Les égalités en(3), notamment z=u, peuvent exposer des colonnes
additionnelles. Elles ne sont pas supprimées : le contrôle restitue
toutes les colonnes tendues. Une branche double relève de DL65 sous ses
propres hypothèses ; une inclusion de supports ne transfère pas seule
une exclusion.

## 3. Un seul paramètre primal dur, de rang exactement quatre

Ancrer θ à la masse du cube011. La solution des marges dures est
bH+θdH, avec

    dH=(1,−1,−1,1,1,−1,0)

dans l'ordre100,010,001,011,(εh,Lh),(εh+1,Lh),(other,1−Lh).
La positivité donne l'intervalle rationnel fermé I=[θmin,θmax] ; tous
les cas d'égalité sont gardés. La variation du carré est exactement

    ΣdH,e(raw_sum_e(v))²=2(xy+zu−εh x²−Lh xw).            (5)

Le mineur principal(x,y,z,u) de la matrice de(5) a déterminant1. Son rang
est4, avec noyau engendré par(0,Lh,0,0,1). Déplacer seulement les deux
lignes de la paire donne une différence de deux carrés de rang≤2, mais
viole le moment partagé I+n de−1. Cette piste rang2 n'est pas admissible.

Après projection physique, les variations de marges annulent les termes
de projection. Ainsi la matrice énergétique prend la forme

    Mhat(θ)=Mhat0+θD, rankD=4,
    Mhat(θ)v=B, v'Dv=0,                                  (6)

avec Mhat=9pq(p+q)Mphysical, B=3(p+q)C. La définition exacte de Mhat0,
D et B est reconstruite dans model.py par moments d'orbites, puis
comparée dans check_reduction.py à l'énergie primaire
ΣβΣ_(i<j)(h_i−h_j)² et au termeΣnδh. Aucun numérateur PB brut n'est utilisé.

La projection n'est pas omise. Pour un v quelconque, poser

    dA=(a0x+ry+b0z)/(l+r), dS=((a0−s)u+(b0+s)w)/(l+r),
    τ=[2y+2ρz+ρS w−2dA−dS]/(3l).

Les potentiels physiques sont

    A=(−dA+τr,x−dA+τr,y−dA−τl,y+z−dA−τl),
    S=(−dS+τr,u−dS+τr,−dS−τl,w−dS−τl).

Ils sont centrés par mode et orthogonaux au contraste commun de types.
Les coûts réduits sont préservés en transformant aussi les prix par le
décalage de somme propre à chaque couche. PB75 est alors une conséquence
de stationnarité complète et des coûts réduits ; aucune nouvelle équation
PB indépendante n'est ajoutée ici.

## 4. Réduction univariée, convexité stricte et limites

Sur tout intervalle où Mhat(θ) est définie positive, écrire

    v(θ)=Mhat(θ)^−1 B,
    Ehat(θ)=B'Mhat(θ)^−1B.

Alors

    Ehat'(θ)=−v'Dv,
    Ehat''(θ)=2(Dv)'Mhat(θ)^−1(Dv)≥0.                   (7)

Le résidu v'Dv est donc décroissant. Si Dv s'annule en un point, le même
v résout Mhat(θ)v=B pour tous lesθ ; l'énergie est constante sur tout
l'intervalle PD. Sinon Ehat est strictement convexe partout. Dans la
branche x>0, (Dv)_y=−3(p+q)(2q−p)x≠0 : le cas plat est impossible et
il existe AU PLUS une racine stationnaire intérieure par profil/support.

L'inventaire de158étiquettes, et les154survivantes de la section1, ne
garantissent aucune utilisabilité dure pour un profil quelconque. La
connexion suivante est CONDITIONNELLE à cette utilisabilité des quatre
cubes, de la paire et du singleton ; elle n'est pas une propriété uniforme
des154cartes. Si une colonne est forcée nulle ou I est dégénéré, l'obligation
reste séparée. On peut aussi supposer directement Mhat définie positive.

Sous cette condition, l'utilisabilité des sept colonnes donne, par moyenne de transports
témoins, un θ intérieur rendant toutes ces masses positives. Les cubes
100et010 relient les quatre catégories A aux catégories S basses ;001
relie S_L1 ; la paire et la ligne singleton relient les deux catégories
S hautes. L'invariance entre les deux A et l'uniformité dans chaque
catégorie connectent tous les états étiquetés. L'énergie primaire ne
s'annule que sur les constantes. La projection injective en dimension5
donne donc Mhat(θ) PD sur I° dans cette branche. Aux extrémités, seule la
positivité semi-définie est garantie.

Poser D0(θ)=detMhat(θ), et n_i(θ) les numérateurs de Cramer. Le rang4
donne degD0≤4 et degn_i≤4. Avec N=ΣB_i n_i, les racines stationnaires
intérieures satisfont

    P(θ)=N'D0−ND0'=0, degP≤6.                             (8)

Le terme de degré7 s'annule automatiquement. Les identités polynomiales
Mhat n=D0 B et P=−ΣDij n_i n_j sont vérifiées directement par le checker.
Toutes les conditions de branche et les inégalités(3) deviennent des
signes de combinaisons linéaires des n_i, de degré≤4, puisque D0>0.
Il ne reste donc AUCUNE recherche de grille angulaire pour un profil
rationnel fixé : isoler l'unique éventuelle racine de(8), puis contrôler
ces signes, les masses et les deux duals.

Si une telle racine admissible existe, θ,v, les masses dures et les
potentiels physiques sont dans Q(θ), de degré≤6. Les masses douces sont
rationnelles. Le prix libre rang5 peut se choisir dans le même corps par
un point de son intervalle, puis tous les prix duaux aussi. Ceci ne force
pas θ rationnel et ne modifie ni la borne universelle32 ni le degré global
maximal certifié6.

Si une extrémité est singulière, tester d'abord B⊥kerMhat. Une violation
interdit la stationnarité. Sinon résoudre rationnellement v=v0+Kξ et
garder la quadrique et les inégalités linéaires enξ ; l'inverse de(7) n'y
est pas appliqué. Si I se réduit à un point ou si une colonne dure n'est
plus utilisable, les hypothèses de connexion doivent être revérifiées.
La présente réduction ne supprime aucun de ces cas.

## 5. Séparation des obligations

Un profil entier ne suffit pas à CP. Pour c=2l−r, une classeQ doit vérifier

    2cQ≡2r+3a0−s (mod3l),
    cQ≡r+3b0+s (mod3r).

Cela vient des fractions de2(cQ−r)/(3l) et(cQ−r)/(3r), respectivementf etg.
Les bornes de degrés entiers et une graine CP sont encore à contrôler.
Un point satisfaisant seulement(6) n'est pas forcément exposé ; un point
exposé et stationnaire avec masses valides donne un point-selle pour le
profil fixé par dualité, mais la portée globale sur les profils utilise
encore le théorème PB. Une recherche bornée de profils n'est jamais une
exclusion uniforme. Aucune réalisation de154supports ni fermeture du
raccord global n'est conclue par l'inventaire ou le présent lemme.

## 6. Diagnostic CP conservé et témoin local vérifié

Un seul lot borné a énuméré832profilsCP de taille m≤18. Le premier profil
marginal trouvé par carte fournit113cartes et153pinceaux ;41cartes n'ont
pas de profil trouvé dans ce domaine fini. Les153pinceaux donnent99sans
racine intérieure et54racines rejetées exactement,48parx−z≤0 et6parw≤0.
Aucun candidat causal admissible. Ces absences ne sont pas des exclusions
uniformes ; les extrémités singulières n'ont pas été cherchées par ce lot.

Le compteur de cartes de la première sortie était erroné (158clés d'un
defaultdict, dont des listes vides). Code et sortie initiaux sont conservés.
La correction à113ne modifie AUCUN des153records exacts, comparés intégralement.

Le compagnon `local_obstruction.md` isole la carte19, rang5, profil
(l,r,a0,b0,s)=(5,6,2,3,+), classeQ≡4mod45 et graineCP49. Ses masses douces
sont rationnelles positives ; une racineθ intérieure et le potentiel
complètement stationnaire sont irrationnels, par certificat modulo19 et
(Dv)_y≠0. Les huit résidus catégoriels primaires sont vérifiés exactement.
Cependantx<z : le dual dur et la branche hard1000 strict échouent. C'est
un contre-exemple LOCAL à un raccourci de rationalité, aucune réalisation
IG ni optimum global irrationnel. L'irréductibilité du polynôme sextique
n'est pas déduite de l'absence de racine modulo19.

Reproduction, Python standard seul et plafond540s par lancement :

    python3 -B -m experiments.round76_independent.check_inventory --output /tmp/ic76_inventory
    python3 -B -m experiments.round76_independent.check_reduction --output /tmp/ic76_reduction
    python3 -B -m experiments.round76_independent.check_local_obstruction --output /tmp/lo76

Les trois interfaces acceptent fichier ou dossier et y dirigent toutes les
écritures. Sorties canoniques : inventory_verification.json (PASS0.248s),
reduction_verification.json (PASS3.669s), local_obstruction_verification.json
(PASSlocal0.020s). Le diagnosticcp_search.json dure2.524s et garde son
statut BOUNDED_EXACT_DIAGNOSTIC. Aucune formalisation compilée ou priorité
historique n'est revendiquée.
