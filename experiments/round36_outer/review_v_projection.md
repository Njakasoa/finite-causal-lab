# Note analytique — projection rare/rare sur y=0

Cette note répond à la formule Woodbury transmise par root après fermeture
HO. Aucun calcul de nouvelle classe et aucun scan n’ont été effectués.
Elle ne prouve pas que l’équation manquante en y est réalisable dans V.

Sur la face rare/rare sans co-occurrence, restreindre au sous-espace y=0.
Dans l’ordre des contrastes (x,z,u,w), poser

    G=diag(2a,2b,a−s,b+s),
    U=(a,b,−(a−s),−(b+s)),
    V=(−2ra,2lb,−r(a−s),l(b+s)).

Le carré de la somme des potentiels bruts est affine dans les indicatrices
marquées, puisque chaque cellule en possède au plus une. Les marges
donnent donc exactement

    M4=2G−(2/m)UUᵀ−2m VVᵀ/(9l²r²),
    b4=(2a(1−f),2b(1−g),(a−s)(1−f),(b+s)(1−g)).

La partie diagonale donne les contrastes de base
(1−f,1−g,1−f,1−g)/2. Le système Woodbury écrit par root est correct :

    A0 C1+2ms C2=2s(g−f),
    m²s C1+3lr B0 C2=3mlr(g−f)(1−f−g),
    A0=2m−3K, B0=3lr−m(rf+lg), K=lf+rg,
    D=3lr A0 B0−2m³s².

En effet,

    Uᵀ(2G)⁻¹U=3K/4,
    Uᵀ(2G)⁻¹V=−ms/2,
    Vᵀ(2G)⁻¹V=(3lr/2)(rf+lg),
    Uᵀ(2G)⁻¹b4=s(g−f)/2,
    Vᵀ(2G)⁻¹b4=(3lr/2)(g−f)(1−f−g).

Ces identités se développent directement avec a=lf+s/3,b=rg−s/3.
Les numérateurs de C1,C2 transmis par root suivent par Cramer.

## Absence universelle de singularité de M4 dans ce régime

Supposer les huit catégories positives et μ1,μ2≤1. Alors f+g≤2/3,
et k1,h,c>0 donnent1/3<r/m<2/3. Par conséquent

    K/m≤4/9, (rf+lg)/m≤4/9, lr≥2m²/9,
    A0≥2m/3, B0≥2m²/9.

Les deux signes s=±1 et la positivité des quatre catégories de S et de A
imposent l,r≥3, donc m≥6. Dès lors

    D≥8m⁵/81−2m³=(2m³/81)(4m²−81)>0.

Pour rendre le passage à la matrice symétrique explicite, le complément
de Woodbury dans la forme I−C^(1/2)[U,V]ᵀ(2G)⁻¹[U,V]C^(1/2) possède
les diagonales A0/(2m),B0/(3lr) et le déterminant

    D/(18ml²r²)>0.

Il est donc défini positif. La factorisation de Schur donne M4≻0.
Ainsi le point critique restreint à y=0 existe, est unique et rationnel
pour TOUTES ces marges, indépendamment des exemples finis.

Ce résultat ne prouve ni la positivité de ses contrastes, ni la possibilité
de satisfaire l’équation complète en y avec les paramètres de V. Ces deux
conditions restent nécessaires à la construction d’un point-selle global.
Une rationalité universelle rare/rare ne découle pas de cette note seule.
