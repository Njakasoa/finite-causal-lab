# DG54 — Borne algébrique explicite à tout horizon

Tour54, base df5e4f8. Projet de preuve soumis à contre-revue ; non encore
inscrit au registre. Preuve analytique, pas de formalisation compilée.
La borne générique utilisée est classique ; priorité spécifique non établie.

## 1. Contrat et énoncé

Conserver le contrat IG/CP/PB : UN encodeur et UN transducteur pour TOUTES
les préparations et politiques adaptatives ; action avant observation,
label seulement initial, m états persistants, horloge externe et aucune
graine persistante gratuite. Fixer m,T≥2 et 0<r<m ; q tend vers l'infini
sur une classe CP. Tous les horizons finis admissibles sont couverts, mais
T ne varie pas avec q dans une même limite.

**Théorème candidat DG54.** Toute constante asymptotique globale IG de ce
contrat est algébrique sur Q de degré au plus64, indépendamment de m,T,r
et de la classe CP. Aucun optimum à q fini ni témoin de coordonnées de
degré≤64 n'est affirmé ici. La borne64 n'est pas annoncée optimale.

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
fixées. M(B) est rationnelle affine en B, PSD, et le couplage B0 des
preuves IG/UD est défini positif sur U dans le régime non exceptionnel.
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
est une quadratique rationnelle de degré≤2 et F est coercive. Pour k≥1,
sa valeur minimum v est algébrique de degré au plus

    D_(k+1)=max_(1≤j≤k+1) 2^j binom(k,j−1).

La preuve n'utilise pas la convexité des f_i ; coercivité et continuité
assurent l'existence d'un minimiseur. Les perturbations ci-dessous ne
sont pas nécessairement convexes.

## 4. Compactification et un unique chemin rationnel générique

Écrire x=(y,t)∈R^n, n=k+1, et g_i(x)=t−f_i(y). L'épigraphe est défini
par g_i≥0 et l'objectif est ell_0(x)=t. Choisir un minimiseur y* et un
rayon rationnel R assez grand pour que x*=(y*,v) soit strictement dans
la boule ||x||<R. Ajouter g_(s+1)=R²−||x||²≥0. Cela conserve la valeur v.
Les points (y*,v+eta), eta>0 assez petit, satisfont TOUTES les contraintes
strictement et tendent vers x*.

Dans l'espace des coefficients de s+1 quadratiques et d'un objectif
linéaire, choisir un jeu rationnel a1 générique. Il est choisi simultanément
pour chaque sous-ensemble de contraintes :
- au plus n contraintes ont un zéro commun ;
- tout sous-ensemble de j≤n contraintes définit une intersection lisse,
  et ses gradients sont indépendants à chaque zéro affine ;
- son lieu critique pour l'objectif linéaire est fini et satisfait le
  comptage générique de Nie–Ranestad ; l'objectif est non constant.

Il existe un ouvert de Zariski non vide pour ces conditions : chaque
condition est générique, il n'y a qu'un nombre fini de sous-ensembles,
et l'espace des coefficients est irréductible. Les coefficients rationnels
sont denses. Considérer UN chemin a(epsilon)=a0+epsilon(a1−a0), où a0
représente les données compactifiées originales. Puisque epsilon=1 est
bon, chaque polynôme d'exception restreint à cette droite est non nul.
Il n'y a donc qu'un ensemble FINI de valeurs exceptionnelles d'epsilon.
Sur Q(epsilon), tous les systèmes considérés sont génériques au sens
requis. Les dénominateurs de la spécialisation algébrique ajouteront au
besoin d'autres valeurs exceptionnelles, toujours en nombre fini.

La partie quadratique de la contrainte de boule est −I à epsilon=0.
Pour epsilon>0 assez petit elle reste≤−I/2 ; ses termes linéaire et
constant sont uniformément bornés. Tous les ensembles faisables K_epsilon
restent donc dans une boule fixe. Un point (y*,v+eta0) strictement faisable
le reste pour epsilon assez petit : K_epsilon est non vide, fermé, compact.
L'objectif linéaire perturbé ell_epsilon y atteint un minimum v_epsilon.

## 5. Convergence de la valeur sans hypothèse de stabilité des minimiseurs

Pour chaque eta>0 assez petit, le point (y*,v+eta) est strictement faisable
pour les données originales. Pour epsilon suffisamment petit (dépendant
de eta), il reste faisable perturbé. Donc limsup v_epsilon≤v+eta,
puis limsup v_epsilon≤v.

Inversement, toute sous-suite de minimiseurs x_epsilon possède par bornitude
une sous-suite convergente vers x0. Les contraintes convergent uniformément
sur cette boule, donc g_i(x0)≥0. L'objectif tend vers la coordonnée t0,
qui est≥v. Il s'ensuit liminf v_epsilon≥v, donc v_epsilon→v.
Aucune unicité, stricte convexité ni non-dégénérescence à epsilon=0 n'est
requise. La compacité obtenue par la boule perturbée est essentielle.

## 6. Annihilateur sur Q(epsilon), puis spécialisation

Hors de l'ensemble fini exceptionnel, choisir un minimiseur. Son ensemble
actif S a une cardinalité j≤n ; ses gradients indépendants donnent les
conditions KKT. Comme l'objectif linéaire est non constant, j≥1.
Nie–Ranestad donne au système critique de cet ensemble actif le nombre

    N_j=2^j D_(n−j)(0,1,...,1)=2^j binom(n−1,j−1),

où le D à plusieurs arguments est le polynôme homogène symétrique complet,
pas la notation D_n du maximum définie au lemme. La formule compte les
points critiques complexes, pas seulement les valeurs d'une coordonnée.

Pour chaque S, travailler sur K=Q(epsilon). L'algèbre finie réduite des
points critiques a dimension au plus N_j sur K ; les multiplicateurs
sont uniques par indépendance des gradients. La multiplication par la
fonction linéaire ell_epsilon possède un polynôme caractéristique unitaire
en Z de degré au plus N_j. Cayley–Hamilton donne un annihilateur de
TOUTES ses valeurs critiques, avec coefficients dans Q(epsilon).
Après exclusion des zéros des dénominateurs et des mauvaises spécialisations,
cette identité s'applique aux minimiseurs réels de l'ensemble actif S.
La finitude des exceptions peut aussi se voir en spécialisant une base
de Gröbner et ses identités après inversion d'un unique polynôme non nul.

Prendre une suite epsilon→0 évitant les exceptions. Le nombre de S étant
fini, UN ensemble S revient sur une sous-suite infinie. Il n'est pas
nécessaire de multiplier les annihilateurs de tous les ensembles actifs.
Soit A(epsilon,Z)∈Q[epsilon,Z] l'annihilateur de cet ensemble après
élimination des dénominateurs. Diviser tous ses coefficients par leur
plus grande puissance commune d'epsilon. Alors A(0,Z) est NON NUL et
son degré en Z reste≤N_j. Sur la sous-suite, A(epsilon,v_epsilon)=0.
La convergence v_epsilon→v donne A(0,v)=0. Il ne peut donc s'agir d'une
constante non nulle. Ceci prouve le lemme.

Ce passage ne s'appuie PAS sur la fausse assertion que toute limite de
nombres algébriques de degré borné possède un degré borné. L'annihilateur
sur un MÊME corps Q(epsilon) et sa spécialisation non nulle sont essentiels.

## 7. Borne numérique et retour au contrat IG

Pour n=1,2,3,4,5, les maxima de la formule sont respectivement
2,4,8,24,64. Le cas k=0 est traité directement comme rationnel.

Pour n=5, la liste est 2,16,48,64,32, donc le maximum est64.
Pour n≤4, les maxima sont≤64 également. Le lemme fournit deg(rho)≤64.
L'inversion rho↦1/rho et le facteur rationnel IG c²/(2m) n'augmentent
pas le degré. Les cas nuls sont rationnels. Cela donne DG54 sous ses
hypothèses, sans dépendance de la borne au nombre de sommets de Pcal.

La borne concerne la VALEUR. Elle ne fournit ni un calendrier exact à
q fini, ni un algorithme exécuté, ni le degré commun d'un potentiel et
d'un couplage optimal. D6 montre déjà une borne inférieure6 pour toute
borne universelle ; il ne démontre pas que64 est atteignable.
