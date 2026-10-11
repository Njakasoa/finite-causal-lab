# MP45 — obstruction planaire du support médian

Preuve analytique et certificat rationnel exact ; contrôle indépendant
PASS. Aucune formalisation compilée ou nouveauté historique annoncée.
L'interface T3,k1, l'action avant l'observation, les préparations, les
quantificateurs et toutes les mémoires restent ceux de TP39 et de la
question formelle. Aucune extension générale de rationalité n'est prouvée.

## Contrat et domaine défini avant le certificat

Considérer une vraie selle globale avec huit populations entières
strictement positives, c=2l−r>0, h=2r−l>0, motif dur contenu dans
1000/P10 et x=w=X>max(z,u)>0. Poser λ=z/X et ν=u/X.
La cible de MP45.2 est **s=−1, triangle haut**, support doux contenu dans
p10/A<B. Les six colonnes sont les cubes110,101,011 et les lignes10,20,01.
Leurs masses normalisées sont

    2(1−ρS), 2(1−α), 2(α+ρS−1),
    1−αS−ω, ω, αS,
    α=a/l, ρ=b/r, p=1/l, q=1/r,
    αS=α−sp, ρS=ρ+sq, ω=6ρ+3α+2sq−sp−5.

Les masses nulles sont permises. Le domaine nécessaire fermé est celui
de p10/A<B, s=−1, haut, dans `experiments/round39/line_domains.json`.
Il impose les bornes des huit populations entières, les rapports de
tailles, la faisabilité des marges dures et les six masses douces
positives ou nulles. Sa couverture compte six simplexes de dimension
quatre. L'audit géométrique indépendant44 couvre ce domaine. La
relaxation n'affirme pas sa réalisation arithmétique IG.

ST.2 et CO.2 donnent ν≥k(1−λ), k=(l+r)/(3l)>1/2. Pour λ≤ν<1,

    ν≥k(1−λ)≥k(1−ν)>(1−ν)/2, donc ν>1/3.

Ainsi le domaine planaire nécessaire est 0≤λ≤ν et 1/3<ν<1. La
dominance physique et l'ordre strict ne demandent que 0<λ<ν<1.
Les bords λ=0 et λ=ν servent à la preuve par affinité, sans introduire
de nouvelles colonnes actives.

## MP45.1 — six bornes bilinéaires sans inversion

Restreindre les potentiels à x=w et écrire ξ=(y,X,z,u). La face dure
1000 impose h(ξ)=yX−X²+zu=0, d'où

    ξ=X ξhat, ξhat=(1−λν,1,λ,ν).

Soit Ψ0 la restriction de M(θ=η=0) à x=w. Sur ce sous-espace, le
paramètre σ=θ+η disparaît et

    Ψθ=Ψ0−2t1 θ H, h(ξ)=ξᵀHξ, t1=c/3>0.

Avec ψ=Ψ0 ξhat, les rangées y et z de la stationnarité donnent

    Xψy−by=t1 θ X,
    Xψz−bz=t1 θ νX.

Poser β=bz−νby, V=ψz−νψy et Θ=bzψy−byψz. Alors

    XV=β, θ=Θ/(t1 β).

Le dénominateur est strictement positif. En effet by=−2s/3 et
bz=2b(1−g)>0. Pour s=+1 c'est immédiat. Pour s=−1,

    bz−2/3 = 2(3b−1)(r−b)/(3r)>0,
    β=bz−2ν/3>0 pour ν≤1.

Cette reconstruction n'utilise ni Ψ⁻¹, ni D, ni l'équation critique.
Chaque composante de ψ, puis Θ, est bilinéaire en λ,ν. Les six bornes
du paramètre dur sont donc les six formes bilinéaires

    Θ−t1 L β≥0, L∈{0,2ρ+2αS−2,3μ1−4},
    t1 U β−Θ≥0, U∈{2ρ,2αS,3μ1−3}, μ1=2f+g.

Pour les polynômes du certificat, employer Mhat=9pq(p+q)M et
bhat=3pq b. Les mêmes définitions avec un chapeau donnent

    τ=3(p+q)(2q−p)>0,
    X=3(p+q)βhat/Vhat,
    θ=Θhat/(τ βhat).

Il n'y a pas de facteur3(p+q) supplémentaire dans θ. Le constructeur
par comptes de catégories45 et le modèle par différences de paires40
concordent sur les 25 entrées de Mhat et cinq composantes de bhat, pour
les quatre domaines. Les identités planaires et les six formes exactes
sont conservées dans `planar_forms.json`.

## MP45.2 — exclusion du triangle haut avec s=−1

Poser F=Θhat−2αS τ βhat. Un vrai couplage exige θ≤2αS et donc F≤0.
Le facteur p est exactement commun à F. Sur chacun des six simplexes,
les polynômes

    F(λ=0,ν)/p, F(λ=ν,ν)/p

ont des coefficients Bernstein non négatifs après ν=1/3+2Z/3 : degrés
(5,1) au premier bord et (5,2) au second. Il y a 3780 coefficients
au total, dont 2327 positifs et 1453 nuls. Toute face de simplex où les coefficients pertinents
s'annulent est contenue dans p=0, q=0, 2p=q ou 2q=p. Ces lieux sont
exclus par les tailles finies et c,h>0. Pour 0<Z<1, les bases en Z
sont strictement positives, donc les deux polynômes de bord sont
strictement positifs pour tout vrai profil.

À paramètres et ν fixés, F est affine en λ. Pour 0≤λ≤ν,

    F(λ,ν)=(1−λ/ν)F(0,ν)+(λ/ν)F(ν,ν)>0.

Cela contredit F≤0. Il n'existe donc aucune selle globale sous le
contrat de MP45.2. La preuve utilise les masses du vrai couplage et
les rangées de stationnarité, sans division par D, par une masse ou
par Ψ. Les masses nulles et les sous-supports contenus sont inclus.
Une collision λ=ν n'est couverte que si ses colonnes supplémentaires
portent une masse nulle ; la collision active complète reste distincte.

Les trois autres domaines de p10/A<B ne sont pas exclus par ce
certificat. Les signes mixtes de leurs essais sont conservés et ne
prouvent aucune existence physique.

### Sous-supports et complément

Les phases 5,6,7 du catalogue1000/A<B sont contenues dans le support p10.
La phase 5 est déjà exclue par TP39.7 ; MP45.2 exclut en plus les
phases 6 et 7 avec s=−1, triangle haut. Les masses sont celles du vrai
couplage : aucun prix dual égal à p10 et aucune stabilité de la face
dans un voisinage ne sont requis pour les rangées de stationnarité.

Le complément de marques TP39 transforme

    (a,b,s) → (l−a,r−b,−s), triangle haut → triangle bas,
    (I,J,K) → (1−I,1−J,1−K), (n,L) → (2−n,1−L).

Il conserve x,z,u,w,λ,ν et l'ordre A<B, transforme 1000 en 1110 et
le prix en π′=2λ−π. Le support p10 haut/s− devient donc le support
p01 bas/s+ du motif1110. Le contrôleur indépendant de contrat confirme
les supports et ce raccord dans
`experiments/round45/contract_verification.json`.
Le comptage par inclusion de colonnes
`experiments/round45/coverage_after.json` donne quatre nouveaux cas
signés exclus et 36 restants, contre 40 au tour44. Les collisions actives
avec colonnes supplémentaires ne sont pas comptées dans ce catalogue.

## Contrôle et reproduction

Le constructeur reconstruit Ψ0 par produits extérieurs des comptes de
catégories. Le contrôleur emploie le modèle40 par différences de paires,
recalcule les coefficients par une formule combinatoire directe et
inverse la conversion vers les puissances. Il traite les 31 faces
non vides de chaque simplex séparément aux deux bords en λ.

- `python3 experiments/round45_planar/build_forms.py`
- `python3 experiments/round45_planar/high_minus_certificate.py`
- `python3 experiments/round45_planar/check_high_minus.py`

Le contrôleur indépendant est PASS en 2,487 s : 3780 coefficients et dix
mutations rejetées, consignés dans `high_minus_verification.json`.
Le certificat déterministe est `high_minus_certificate.json`. La preuve
n'infère aucune positivité définie de la matrice complète Ψ, ni une
unicité de racine critique.
