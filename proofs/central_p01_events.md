# Événement p01 et supports contenus — tour41

Les quatre certificats de signe passent le contrôle indépendant depuis
le modèle gelé39, avec 68 mutations rejetées. Les audits indépendants de
géométrie et de conversion combinatoire des coefficients sont PASS.
L'interface,
l'ordre action/observation, les préparations, les quantificateurs et les
mémoires restent exactement ceux de T3,k1 canonique et TP39.

## Domaine nécessaire défini avant les certificats

On considère un vrai point-selle global, huit catégories de populations
entières strictement positives, `c=2l−r>0`, `h=2r−l>0`, support dur
contenu dans 1000/P10, et `x=w>max(z,u)>0`. Écrire `λ=z/x`, `ν=u/x`.
La cible est le support doux p01 du catalogue A>B, avec `ν≤λ` ; une
collision complète ne sera pas assimilée à ce support contenu.

Poser `p=1/l`, `q=1/r`, `α=a/l`, `ρ=b/r`, `αS=α−sp`,
`ρS=ρ+sq`, `s∈{−1,+1}`. Les cellules de ligne douce sont
`(1,0),(0,1),(1,1)`. En triangle bas, les cellules de cube sont
100,110,101, avec masses normalisées

    2(1−α−ρS), 2α, 2ρS.

En triangle haut, elles sont 110,101,011, avec masses

    2(1−ρS), 2(1−α), 2(α+ρS−1).

Poser `ω=4ρ−3+αS` en bas, et
`ω=6ρ+2α+2sq−5+αS` en haut. Les trois masses de ligne sont

    1−αS, αS−ω, ω.

Toutes doivent être positives ou nulles. Ces formules sont les solutions
uniques du système de six marges du catalogue TP39 ; la reconstruction
par différences de paires CL40 les retrouve exactement.

Pour chaque signe et triangle, la relaxation fermée est celle des
domaines `p01/A>B` gelés dans `experiments/round39/line_domains.json` :
`p,q≥0`, `2p≥q`, `2q≥p`, les huit bornes de populations entières,
les neuf comparaisons des bornes du paramètre dur θ, la condition de
triangle et les six masses
douces ci-dessus positives ou nulles. Elle comprend respectivement
64,13,8,27 simplexes pour `(s,triangle)=(−1,bas),(−1,haut),(+1,bas),(+1,haut)`.
Ce sont des relaxations nécessaires, pas des assertions de réalisation CP.

ST.2 et CO.2 donnent, lorsque `ν≤λ`,

    ν≥(p+q)(1−λ)/(3q),
    λ≥(p+q)/(p+4q)>1/3.

La couverture initiale est donc ces quatre domaines multipliés par
`λ∈[1/3,1]`. Toute partition ultérieure devra couvrir cet intervalle,
ou exclure les morceaux retirés par une contrainte nécessaire démontrée.

Si `ω=0`, le support de ligne est contenu dans celui de TP39.7.
Si `αS−ω=0`, il est contenu dans celui de CL40.3. Les deux masses
sont donc strictement positives dans une éventuelle selle restante,
sous les mêmes hypothèses de support dur et de dominance. Ces raccords
de supports seront contrôlés indépendamment avant emploi dans un
certificat de stricte positivité.

## Statut des calculs

`inspect_model.py` reconstruit les quatre modèles par CL40.1–2, inspecte
exactement les facteurs aux extrémités et conserve leurs empreintes.
Cette inspection est algébrique ; elle n'est pas une exclusion.

## CL41.1 — Obstruction d'ordre sur le support p01

Sous les prémisses précédentes, supposer le couplage doux contenu dans
les six colonnes p01 décrites ci-dessus. Alors aucune selle globale ne
vérifie `u≤z`. Les masses nulles sont autorisées ; aucune hypothèse
d'inversibilité ni d'utilisabilité de toutes les colonnes n'est ajoutée.
La collision `u=z` est donc exclue pour ce support contenu, mais la
collision active complète peut comporter une colonne supplémentaire
et reste distincte.

### Modèle exact et absence de division

Pour un vrai couplage fixé `B`, la projection des potentiels est

    Pλ(X,U)=(X,X−λU,λX,U,X),       X=x, U=u.

Employer les normalisations CL40

    Mhat=9pq(p+q)M_B,       bhat=3pq b,
    K=Pλᵀ Mhat Pλ,         d=Pλᵀ bhat,
    D=det K,               (NX,NU)=adj(K)d.

Les six marges douces ont une solution unique sur les six colonnes ;
leurs masses sont précisément celles affichées plus haut, même quand
certaines sont nulles. Sur le support dur1000/P10, les deux paramètres
θ,η disparaissent identiquement de `PλᵀMhat Pλ` par CL40.1. Le `K,d`
du certificat est donc exactement celui du vrai couplage. Aucun prix
dual réel égal à p01, aucun voisinage de stabilité de face et aucune
dérivation de l'énergie ne sont requis.

La stationnarité complète `M_Bv=b` implique

    K(X,U)ᵀ=3(p+q)d.

Multiplier par l'adjugée de K donne, pour tout rang,

    D(U−λX)=3(p+q)(NU−λNX).                 (CL41.1)

Un vrai couplage donne `M_B` positive semi-définie après la projection
orthogonale canonique, donc `K` positive semi-définie et `D≥0`.
L'hypothèse `u≤z=λx` rend le membre gauche inférieur ou égal à zéro.
Le certificat ci-dessous
rend le membre droit strictement positif. C'est une contradiction,
également lorsque `D=0`. Il n'y a aucune division par D, NX ou une masse.

### Certificat continu

Poser `H=NU−λNX`. Le constructeur par différences de paires40 et le
contrôleur par produits extérieurs39 reconstruisent H indépendamment.
Après les normalisations précédentes, H a degré total7 dans
`(α,ρ,p,q)` et degré4 en λ ; aucun facteur `p+q` n'est retiré.

Sur chaque simplex de la couverture nécessaire, écrire ses coordonnées
barycentriques `t0,…,t4`, et `λ=1/3+2Z/3`. Le certificat contient les
empreintes de la conversion exacte

    H = (1/(a b)) Σ c[β,j] Bβ,7(t) Bj,4(Z),
    a>0, b>0, |β|=7, 0≤j≤4.

Les 184800 coefficients entiers sont positifs ou nuls. Il y en a
167892 strictement positifs et 16908 nuls :

| s | triangle | simplexes | coefficients | positifs | nuls |
|---|---|---:|---:|---:|---:|
| −1 | bas | 64 | 105600 | 100678 | 4922 |
| −1 | haut | 13 | 21450 | 17125 | 4325 |
| +1 | bas | 8 | 13200 | 10340 | 2860 |
| +1 | haut | 27 | 44550 | 39749 | 4801 |

Chaque conversion est inversée exactement vers le polynôme en puissances.
Les 31 faces non vides de chaque simplex sont toutes examinées. Pour
`0<Z<1`, une face peut porter un zéro seulement si tous les coefficients
dont le support barycentrique y est contenu sont nuls. Chacune des
60 faces maximales ainsi obtenues est entièrement contenue dans
`p=0`, `q=0`, `2p=q` ou `2q=p`. Ces quatre égalités sont impossibles
pour les vrais profils considérés. À `Z=0`, le même contrôle sur la
tranche `j=0` trouve également 60 faces maximales, toutes exclues de la
même manière. Ainsi H est strictement positif pour tous les vrais profils
et `λ∈[1/3,1)`. Le bord `λ=1` est hors de la dominance stricte.

ST/CO placent toute selle de l'ordre `ν≤λ` dans cet intervalle. La
contradiction CL41.1 ferme donc le support contenu entier, sans résoudre
l'équation critique et sans transformer une recherche bornée en preuve.

### Sous-supports et complément

Les intervalles voisins de p01 dans l'ordre A>B ont les mêmes trois
colonnes de cube et respectivement les lignes `{10,01}` et `{10,11}`.
Ils sont contenus dans le support certifié. La preuve emploie le vrai
couplage fixé, elle couvre donc ces intervalles et tous les autres
sous-supports, même lorsque le vrai prix dual diffère de p01. Les
frontières déjà exclues par TP39 et CL40 sont incluses sans hypothèse
de stricte positivité des six masses douces.

Le complément de marques TP39 transforme

    (α,ρ,s,triangle) → (1−α,1−ρ,−s,triangle opposé),
    (I,J,K) → (1−I,1−J,1−K),
    (n,L) → (2−n,1−L).

Il conserve x,z,u,w,λ,ν et transforme le motif dur1000 en1110,
le support doux p01 en p10. L'exclusion vaut donc aussi sur ce support
complémentaire, masses nulles et rang singulier compris. Aucun complément
automatique vers un autre support doux n'est affirmé.

### Portée

Il s'agit d'une obstruction universelle sur ces supports sous ST/CO et
les hypothèses de populations indiquées, pas d'une preuve de rationalité
globale. Les autres événements, l'ordre `u>z` et les collisions actives
complètes ne sont pas fermés par ce résultat. Aucune nouveauté externe
ni aucune formalisation compilée n'est revendiquée.

## Reproduction et audits

`experiments/round41_central/build.py --all` construit les quatre
certificats depuis les différences de paires CL40.
`check.py --all` reconstruit indépendamment la réduction par produits
extérieurs TP39, puis toutes les identités polynomiales de conversion,
les signes, les facteurs positifs et les faces nulles. Les 68 mutations
contrôlent notamment le domaine, le support, la normalisation physique,
le gap d'ordre, les empreintes des coefficients et les faces nulles.
Le constructeur termine en 13.07 s et le contrôleur en 12.59 s sur cette
exécution ; chaque commande est bornée par une alarme de 530 s.

L'audit parent `experiments/round41/check_domains.py` reconstruit les
contraintes nécessaires depuis les six marges, vérifie tous les sommets
par intersections de quatre hyperplans et couvre chaque polytope par
chaînes de frontières orientées. Son rapport `domain_verification.json`
est PASS : 112 simplexes, 358 faces, 733 chaînes, quatre mutations rejetées.
Ce contrôle est indépendant du triangulateur gelé39.

Le second audit parent `experiments/round41/check_order_gap.py` reconstruit
H depuis le modèle39, puis emploie une conversion combinatoire directe
vers Bernstein, distincte de la conversion du constructeur. Son rapport
`order_gap_verification.json` est PASS pour les 184800 coefficients,
toutes les faces nulles et la tranche de bord `λ=1/3`.

Le manifeste du dossier central inventorie les sources, certificats,
essais, rapports et dépendances gelées. `reproduce.py --all --report ...`
rejoue le contrat et les quatre contrôles indépendants sans modifier
les fichiers gelés, puis rejette trois mutations du manifeste. Les
71 mutations centrales sont distinctes des quatre mutations géométriques
de l'audit parent.
