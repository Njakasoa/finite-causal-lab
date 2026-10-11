# DG54 — Borne algébrique explicite à tout horizon

Tour54, base df5e4f8. Preuve analytique contre-relue par Sol6.1Max.
Pas de formalisation compilée.
La borne générique utilisée est classique ; priorité spécifique non établie.

## 1. Contrat et énoncé

Conserver le contrat IG/CP/PB : UN encodeur et UN transducteur pour TOUTES
les préparations et politiques adaptatives ; action avant observation,
label seulement initial, m états persistants, horloge externe et aucune
graine persistante gratuite. Fixer m,T≥2 et 0<r<m ; q tend vers l'infini
sur une classe CP. Tous les horizons finis admissibles sont couverts, mais
T ne varie pas avec q dans une même limite.

**Théorème DG54.** Toute constante asymptotique globale IG de ce
contrat est algébrique sur Q de degré au plus32, indépendamment de m,T,r
et de la classe CP. Aucun optimum à q fini ni témoin de coordonnées de
degré≤32 n'est affirmé ici. La borne32 n'est pas annoncée optimale.

Dépendances internes : PB (profil canonique global), UD (dualité atteinte),
CS§2 (espace rationnel de dimension≤5), IG (facteur rationnel vers la limite).
Dépendance externe : Nie–Ranestad, *Algebraic degree of polynomial
optimization*, arXiv:0802.1233v1, proposition2.1, théorème2.2 et corollaire2.5.
Leur théorème générique ne sera PAS appliqué directement à des données
dégénérées : les sections4–6 justifient ce passage séparément.

## 2. L'énergie comme réciproque d'un minimax quadratique

PB puis le moyennage UD autorisent au plus deux groupes de modes, chacun
avec au plus quatre catégories. Omettre les catégories vides. CS élimine
les jauges modales et la direction propre commune de type, orthogonale
à la charge. Une base rationnelle P de l'espace W restant donne

    d=dim W=v−g−1≤5,
    b=Pᵀdelta, M(B)=PᵀL_B P,
    E=max_(x∈R^d) [2bᵀx−Q(x)], Q(x)=max_(B∈Pcal) xᵀM(B)x.

On utilise ici P comme matrice de relèvement aux sommets étiquetés ; les
multiplicités K des coordonnées catégorielles sont donc incluses. Dans
une représentation comprimée, b et M portent explicitement ces poids.
Pcal est le polytope rationnel compact des couplages invariants à marges
fixées. M dépend linéairement de B avec coefficients rationnels ; M(B) est PSD
et est rationnelle aux sommets rationnels. Le couplage B0 des
preuves IG/UD vérifie L_(B0)|U défini positif dans le régime non exceptionnel,
donc M(B0) est définie positive dans les coordonnées W.
Ainsi Q(x)≥a||x||² pour un a>0. C'est une maximum fini de formes
quadratiques PSD rationnelles, en prenant les sommets rationnels de Pcal.

Le cas T=2,r=m/2 est déjà nul. Si d=0 ou b=0, la formule donne E=0.
Sinon poser

    rho=min_(bᵀy=1) Q(y)>0.

La coercivité assure l'atteinte. Pour bᵀx=s≠0, y=x/s est admissible et
Q(x)=s²Q(y)≥s²rho ; pour s=0 l'objectif est≤0. Donc
2bᵀx−Q(x)≤2s−rho s²≤1/rho. Pour un minimiseur y*, x=y*/rho atteint
1/rho. D'où E=1/rho exactement.

La contrainte bᵀy=1 possède une paramétrisation affine rationnelle de
dimension k=d−1≤4. Ses quadratiques restreintes f_i sont rationnelles
convexes, et F=max_i f_i est coercive sur R^k. Il suffit donc de borner
le degré de la valeur minimum d'un tel maximum fini. Pour k=0, cette
valeur est le maximum de nombres rationnels ; elle est rationnelle.

## 3. Lemme de degré pour un maximum de quadratiques

**Lemme Q54.** Soit F=max_(1≤i≤s) f_i sur R^k, où s est fini, chaque f_i
est un polynôme rationnel de degré au plus2 et F est coercive. Sa valeur minimum
v est algébrique de degré au plus

    D_k=max_(0≤a≤k) 2^a binom(k,a).

La convexité individuelle n'est pas nécessaire : seule la coercivité du
maximum est utilisée. Les cas k=0 ou s=1 sont inclus, avec degré un
lorsqu'ils s'y réduisent.

## 4. Un unique chemin rationnel générique

Choisir simultanément des quadratiques h_1,...,h_s à coefficients rationnels,
toutes de Hessienne définie positive, génériques pour chaque ensemble actif
S non vide. Pour S={i0,...,ia}, les données de l'optimisation avec égalités
sont

    objectif h_i0 ; contraintes h_i1−h_i0,...,h_ia−h_i0.

Le passage des a+1 quadratiques aux données ci-dessus est une transformation
linéaire inversible de leurs espaces de coefficients. Les conditions
génériques de Nie–Ranestad (lissité des égalités, indépendance des gradients,
lieu critique fini, comptage des solutions) s'appliquent donc sur un ouvert
de Zariski non vide pour chaque S avec a≤k. Pour a>k, demander l'absence
de zéro commun des différences ; il suffit de le demander à a=k+1.

L'intersection de ces ouverts finis est dense, et rencontre l'ouvert
EUCLIDIEN non vide où toutes les Hessiennes sont définies positives. Elle
contient des données rationnelles. Fixer de telles h_i une fois pour toutes,
et poser f_i,epsilon=(1−epsilon)f_i+epsilon h_i, 0<epsilon≤1.
Les quadratiques intermédiaires ne sont pas déclarées convexes dans le
lemme général. À epsilon=1 toutes les conditions génériques sont
satisfaites ; sur cette droite chaque polynôme d'exception est non nul.
Il n'y a qu'un nombre fini de paramètres exceptionnels. Sur Q(epsilon),
les systèmes sont donc génériques au sens requis.

## 5. Coercivité uniforme et convergence des valeurs

Les h_i, définies positives, ont chacune un minimum fini. Fixer C≥0 avec
h_i(y)≥−C pour tous i,y. Pour l'indice réalisant F(y),

    F_epsilon(y)=max_i f_i,epsilon(y) ≥(1−epsilon)F(y)−epsilon C.

Ainsi F_epsilon est coercive pour 0<epsilon<1 et atteint son minimum
v_epsilon. Un point fixé y0 borne supérieurement v_epsilon uniformément
pour epsilon→0. L'inégalité précédente borne donc F(y_epsilon) pour tout
minimiseur y_epsilon ; la coercivité de F place tous ces minimiseurs dans
un même compact pour epsilon≤1/2.

Les quadratiques et leurs maxima convergent uniformément vers les données
originales sur ce compact. Évaluer en un minimiseur y* de F donne
limsup v_epsilon≤v ; tout point d'accumulation des y_epsilon donne
liminf v_epsilon≥v. Ainsi v_epsilon→v. Aucune unicité des minimiseurs
originaux ni qualification des contraintes originales n'est requise.

## 6. Éliminer l'épigraphe avant le comptage du degré

Hors des paramètres exceptionnels, choisir un minimiseur y_epsilon et
l'ensemble S={i0,...,ia} de TOUTES les quadratiques qui y atteignent le
maximum. La généricité assure a≤k et l'indépendance des gradients des
différences f_ij,epsilon−f_i0,epsilon à leur zéro commun.

Dans un voisinage du minimiseur, les contraintes inactives restent
strictement sous la valeur commune des contraintes actives, par continuité.
Sur la variété où toutes les différences actives sont nulles, F_epsilon
coïncide donc localement avec f_i0,epsilon. Le point y_epsilon est un
minimum local de cette quadratique sous ces a égalités. La qualification
précédente donne les conditions KKT du problème avec égalités.

Le théorème2.2 de Nie–Ranestad, avec n=k, objectif de degré2 et a contraintes
de degré2, compte

    N_a=2^a D_(k−a)(1,...,1)=2^a binom(k,a)

points critiques complexes, où le D à plusieurs arguments est le polynôme
homogène symétrique complet en a+1 arguments. Pour a=0, la stationnarité
d'une quadratique générique est un système linéaire, avec un point critique.
Pour a=k, les k égalités ont 2^k zéros génériques et des multiplicateurs
uniques. La valeur objectif, bien que QUADRATIQUE, est une fonction de
l'algèbre finie des points critiques ; son degré ne dépasse pas le nombre
de points. On ne multiplie pas cette borne par deux.

Pour chaque S, sur K=Q(epsilon), prendre l'algèbre finie réduite des points
critiques, de dimension N_a. La multiplication par f_i0,epsilon est un
endomorphisme K-linéaire. Son polynôme caractéristique unitaire annihile
chaque valeur critique, par Cayley–Hamilton, et a degré N_a en Z.
L'identité se spécialise hors d'un ensemble fini de paramètres : une base
de Gröbner et ses identités se spécialisent après inversion d'un polynôme
non nul. Cette exclusion est ajoutée aux exceptions précédentes pour tous
les S, qui sont en nombre fini.

Choisir une suite epsilon→0 évitant ces exceptions. UN ensemble actif S
revient sur une sous-suite infinie. Son annihilateur devient, après
élimination des dénominateurs, A(epsilon,Z)∈Q[epsilon,Z]. Diviser tous
les coefficients par leur plus grande puissance commune d'epsilon ;
alors A(0,Z) est NON NUL, de degré≤N_a. Les identités
A(epsilon,v_epsilon)=0 sur la sous-suite et v_epsilon→v impliquent
A(0,v)=0. Ce polynôme n'est donc pas une constante non nulle.
Cela prouve Q54, cas dégénérés originaux compris.

Ni la multiplication des annihilateurs de tous les ensembles actifs,
ni la fausse assertion sur les limites de nombres algébriques de degré
borné ne sont utilisées. Le même corps Q(epsilon), la sélection d'un S
récurrent et la spécialisation non nulle sont indispensables.

## 7. Borne numérique et retour au contrat IG

Pour k=0,1,2,3,4, les maxima D_k sont respectivement1,2,4,12,32.
Pour k=4, les valeurs par a=0,1,2,3,4 sont1,8,24,32,16.
Comme la réduction IG a k=d−1≤4, deg(rho)≤32. L'inversion rho↦1/rho
et le facteur rationnel IG c²/(2m) n'augmentent pas le degré. Les cas
nuls sont rationnels, ce qui prouve DG54 sous ses hypothèses.

La borne ne dépend ni du nombre de sommets de Pcal ni de l'horizon T.
Elle ne fournit ni un calendrier exact à q fini, ni un algorithme exécuté,
ni le degré commun d'un potentiel et d'un couplage optimal. D6 montre
une borne inférieure6 pour toute borne universelle ; il ne démontre pas
que32 est atteignable. La borne six spécifique à trois tours reste plus
fine dans son domaine ; DG54 couvre aussi tous les autres horizons.

## 8. Historique de la réduction et attribution

La première piste gardait l'épigraphe et une boule générique et donnait64.
Elle est conservée dans experiments/round54/degree64_intermediate.md.
Éliminer la coordonnée de valeur AVANT de compter les systèmes critiques
permet de rester à k variables avec objectif quadratique et a=j−1
contraintes. Le choix de quadratiques cibles bornées inférieurement conserve la coercivité
uniforme du maximum ; aucune boule supplémentaire n'est nécessaire.
La coercivité du maximum suffit même sans convexité individuelle dans Q54.
Le comptage algébrique est celui, classique, de Nie–Ranestad. La contribution
candidate est son raccord universel au problème IG via PB/UD/CS et la
justification explicite des dégénérescences ; aucune priorité revendiquée.
