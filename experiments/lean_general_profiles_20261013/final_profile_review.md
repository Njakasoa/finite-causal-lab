# Contre-revue des six modules Lean — FCL-073

Date : 13 octobre 2026. Revue de portée et de compilation des six sources
actives ci-dessous. Il s'agit d'une note distincte du contrat initial.
Chaque SHA correspond à la source active et à son dernier snapshot réussi :
`source_unchanged_during_compilation=true`, code de retour `0`, journal de
compilation vide. Les compilations ont été ciblées module par module; ce
constat ne remplace pas le rejeu global G034 ni l'audit d'axiomes agrégé.

| Source | SHA-256 | Dernier snapshot réussi |
|---|---|---|
| `GeneralTensorScalarParameters.lean` | `741b1895f0e215705d5bf57b6cb4c83bbd2d396830c6b3791bbb4014c4aeafb5` | `scalar_parameters_attempt_1791905314158168014` |
| `GeneralTensorCenteredProfileLattice.lean` | `9a9f31f23d52df23063f04a43800d709948f0adfd95f3a9a9731928c26abefca` | `lattice_attempt_1791905702942931545` |
| `GeneralTensorFiniteLayerProfiles.lean` | `d2c0c51ff9e75bd46c2d330f27da245798fd2f32fe9d03eebf190b11cd39a082` | `lattice_attempt_1791905723641965282` |
| `GeneralTensorProfileResidualBound.lean` | `99fb3deffdf20eae1d38883b2571ea8f3312ac0be725ce211cb67b18ba8564b8` | `profile_attempt_1791905935632322726` |
| `GeneralTensorLayerDegreeBound.lean` | `9e9fb3e3d5ffac470613e7665832017b7053e171dfb5efdb45a34a3fa0f5ab6d` | `profile_attempt_1791905956833896296` |
| `GeneralTensorInversePowerBounds.lean` | `a9a0906bb68d03e700534be883b594f48b8ad737f169d46251647ad6984abe05` | `inverse_power_attempt_1791906053542710175` |

## Portée exacte

`GeneralTensorScalarParameters` prouve la positivité de `V`, donne sa formule
entière, identifie `g` et `c=g/V`, et calcule les paramètres D6
`V=2`, `g=45/64`, `c=45/128`, `g²/(2V)=2025/16384`. Ce sont des
identités algébriques et une correspondance de paramètres. Le module ne
prouve ni `q(z_q−1)→c`, ni le développement asymptotique de `λ_q`.

`GeneralTensorCenteredProfileLattice` établit le numérateur entier exact
des écarts centrés de degré inférieur et une échelle fixe `T·r·(m−r)`.
L'identité entre les deux couches (écarts opposés) demande le support exact
sur deux couches et les marges exactes. L'identité de somme nulle demande
en plus le nombre `r` de sommets hauts par mode et la masse GH de couche.
Cette échelle est un multiple du dénominateur analytique
`lcm(T(m−r),Tr)`; elle n'est pas annoncée minimale.

`GeneralTensorFiniteLayerProfiles` prouve qu'un ensemble donné de tables
centrées bornées est fini, puis que la table provenant d'un tenseur y
appartient si une borne `hbound` est fournie. À lui seul, ce module ne
fabrique pas cette borne et ne conclut pas à la finitude des tenseurs.

`GeneralTensorProfileResidualBound` construit un pas proportionnel
`κ>0` dépendant des bornes de format. Sous non-négativité, appartenance de
`x` au domaine unitaire, coordonnée `x[t,i]≥η`, valeur à `O(q)`, pente
initiale uniformément bornée et gap `norm A−evaluate A x≤C/q³`, il déduit
`|qg|≤1+4C/κ`. Il ne suppose pas que le tenseur `A` soit stationnaire.

`GeneralTensorLayerDegreeBound` fournit le raccord manquant. Sous structure
deux-couches, sa formule résiduelle exacte relie la pente au degré supérieur.
Avec `B=m·2^T` et `d=1/((T+1)2^T)`, le choix
`D=B(1+4C/κ)/d` borne chaque écart supérieur, uniformément en `q` et en
`A`. La borne préalable sur la pente est `G=2B·2^T`; elle utilise
`z−1<1/q`, `z≤2`, la borne de l'écart du degré supérieur par `q+1` et
l'amplitude minimale `1/B`. La séparation de racine `q(z−1)≥d` vient des
estimations GH importées.

Le théorème `finite_gh_eventual_near_minimizer_layer_degree_bound` applique
ce résultat à tout tenseur entier du domaine complet situé à distance au
plus `C/q³` du minimum relaxé, après avoir dérivé ses orientations hautes,
ses marges `q/q+1`, son support et ses masses de couches du théorème G033.
Les orientations sont indépendantes entre modes. Le degré inférieur est
l'opposé de l'écart supérieur, car leurs sommes sont exactement les mêmes
marges que celles des degrés GH.

Le théorème terminal
`finite_gh_eventual_integer_minimizer_layer_profiles` obtient `C,Q₀` de
`finite_gh_eventual_integer_upper` (G033), puis `D,Q₁` du contrôle des
quasi-minimiseurs; il prend `Q=max(Q₀,Q₁)`. Pour tout `q≥Q` et tout vrai
minimiseur entier du domaine, il produit donc une orientation admissible,
les deux contrôles de degré et l'appartenance de la table centrée à
`centeredLayerProfileFamily m T r D`, une famille finie indépendante de `q`.
Le quantificateur porte sur tous les minimiseurs. Il ne porte pas sur toutes
les tables abstraites de cette boîte finie, et ne borne pas le nombre de
tenseurs réalisant une table. Le cas égal-split `T=2,m=2r` a aussi un
corollaire exact pour tous `q≥1`.

`GeneralTensorInversePowerBounds` prouve, à partir du majorant entier
`0≤M_q−λ_q≤C/q³` et de `q≤λ_q≤M_q`, les deux bornes
`0≤1−(λ_q/M_q)^T≤TC/q⁴` et
`0≤λ_q^(−T)−M_q^(−T)≤TC/q^(T+4)`. Ce résultat porte sur les quantités
algébriques issues des minima tensoriels. L'identification à un succès
causal robuste exige encore le pont opérationnel correspondant.

## Verdict de portée

Les modules `CenteredProfileLattice`, `FiniteLayerProfiles`,
`ProfileResidualBound` et `LayerDegreeBound` ferment le sous-résultat Lean
de finitude uniforme des **profils centrés des minimiseurs** de FCL-073,
avec les quantificateurs complets et les hypothèses ci-dessus. Le module
`InversePowerBounds` ajoute des estimations algébriques pour les déficits
tensoriels. Les six compilations ciblées réussissent sur les snapshots
indiqués; l'intégration et l'audit groupé attendent encore le certificat
G034.

Ce lot ne ferme pas FCL-073 dans son ensemble : l'expansion scalaire,
l'identification des déficits à l'objectif causal et le pont opérationnel
restent des obligations distinctes. Les six premiers modules ne fermaient
pas FCL-075; l'addendum conditionnel ci-dessous apporte une formalisation de
récupération sur une classe entière, mais pas le théorème des deux bornes
limites de FCL-075. La formalisation compilée n'établit pas une nouveauté
historique; l'audit des sources primaires proches reste requis.

## Addendum — limite de racine scalaire GH

La source active `GeneralTensorScalarRootLimit.lean` a le SHA-256
`c5dd2fc2952bb25b925603a6ccf554c8dbae91fe21cfd980f97acca16f7baf7e`.
Le snapshot final `scalar_root_attempt_1791906501487489078` a exactement
cette empreinte, indique `source_unchanged_during_compilation=true`, termine
avec code 0 et a un journal vide. La revue porte sur cette version figée.

Le théorème `finite_gh_root_geometric_identity` donne une identité exacte à
q fini, obtenue de la stationnarité GH et des deux identités d'incidence. En
écrivant `S_T(z)=∑_{j<T}z^j`, `k=finiteGHK` et `b=finiteGHB`, elle est

`T(m−r)r = q(z−1) [T(m−r)r S_T(z) + (b/q)(r z^T(T−k−1) − (m−r)(k+1))]`.

Elle ne suppose pas `k>0` ni un reste supérieur non nul. Pour tout format
fixé `m,T≥2`, `0<r<m` et toute famille indexée par un filtre `l` telle que
`q→atTop`, avec éventuellement `1<z`, stationnarité GH et valeur scalaire
égale au **vrai** `relaxedMinimum`, les lemmes établissent successivement
`z→1`, `b/q→layerRemainder`, et la convergence du crochet vers
`scalarVarianceNumerator m T r`. Cette limite est strictement positive par
`scalar_variance_numerator_pos`; le crochet à q fini est aussi non nul dans
la preuve de division (et sa positivité suit de l'identité exacte et de
`q>0`, `z>1`). La constante du numérateur divisée par cette limite se
simplifie en `scalarRootSlope m T r = scalarFirstDerivative/scalarVariance`.
Le résultat `finite_gh_root_slope_limit` conclut donc
`q(z−1)→scalarRootSlope`, c'est-à-dire la limite de premier ordre du root.

Le résultat terminal ne se limite pas aux familles supposées :
`finiteGHPositiveRoot` choisit, pour chaque `q≥1`, une racine fournie par le
théorème d'existence quantitative G033; son spécificateur prouve `z>1`, la
stationnarité et l'égalité à la vraie valeur relaxée. `finite_gh_positive_root_slope_limit`
donne alors la limite pour **toute** famille `q : ι→ℕ` tendant vers
l'infini, sans exiger que `ι=ℕ`. La valeur choisie à `q=0` n'intervient pas
asymptotiquement.

Cette avancée clôt la limite de racine `q(z_q−1)→g/V` pour les paramètres
fixés, y compris les cas de reste nul. Elle ne prouve aucune expansion de
`λ_q` ou de `M_q`, aucun terme correctif d'ordre `q⁻¹`, aucun déficit de
succès causal et aucun pont opérationnel. Elle ne doit donc pas être
présentée comme la clôture de l'expansion scalaire de FCL-073.

## Addendum — récupération conditionnelle sur toute une classe de résidus

La source active `GeneralTensorIGRecovery.lean` a le SHA-256
`95aca2714488e717b460b3b373f132acd9b31e28ec4d176e170bbc0f64d3f8a2`.
Le snapshot `recovery_attempt_1791907060217142603` concorde, marque la source
inchangée, termine avec code 0 et a un journal vide.

Le théorème terminal `ig_recovery_full_residue_class` suppose explicitement
`q₀≥2mT`, `P₀>0`, `M>0`, une graine naturelle `A₀`, et deux incréments
naturels `H,K`. Les contraintes sur `H,K` ne sont pas omises : masses
`mP₀` et `mP₀M`, toutes les marges égales respectivement à `P₀` et `P₀M`,
support dans les couches centrales, degrés naturels inférieurs égaux aux
pentes GH aux facteurs `P₀` et `P₀M`, et identités cellule par cellule
`H=P₀B₀`, `K=P₀M B`. La graine doit elle-même avoir la bonne masse, les
marges `q₀/q₀+1` selon des groupes `high` de taille `r` dans chaque mode,
et le support central. Ce sont des prémisses de récupération, pas des
objets construits par le module.

Pour chaque `n≥0`, la construction naturelle
`Aₙ=A₀+(n mod M)H+(n div M)K` se trouve exactement à
`qₙ=q₀+P₀n`. Lean vérifie masse et appartenance au domaine entier, marges,
support central et conservation exacte de chaque déviation centrée par
rapport à la graine. L'identité cellule par cellule donne un reste borné
uniformément en `n`; comme `P₀>0`, `qₙ→∞` et donc `Aₙ(e)/qₙ→B(e)` pour
chaque cellule. Les lemmes `ig_recovery_index_mod` et
`ig_recovery_index_of_congruence` montrent que les indices parcourent
**tous** les `q≥q₀` tels que `q≡q₀ (mod P₀)`, pas seulement une sous-suite.
Le lemme de représentation par congruence ne requiert pas `P₀>0`; la
positivité est néanmoins utilisée dans le théorème terminal pour la
convergence de l'indice.

Le cas de reste nul n'est pas exclu : les énoncés principaux n'exigent pas
`layerRemainder>0`. Si le reste est nul et les limites `B₀,B` s'annulent sur
la couche supérieure, les identités d'échelle imposent que `H,K` y soient
nuls et `ig_recovery_zero_upper_layer` prouve que la construction y conserve
exactement les valeurs de `A₀`. Aucun argument ne divise par ce reste.

La portée reste conditionnelle : aucun théorème du module ne construit le
`P₀`, le `M`, la graine `A₀` ou les incréments satisfaisant ces contraintes
à partir de `P`, `D_s` et des profils retenus. La convergence ponctuelle ne
prouve ni l'optimalité asymptotique des récupérateurs ni la borne supérieure
du minimum entier le long de toute classe. La borne inférieure par suites
de minimiseurs et l'égalité intégrale de FCL-075 restent des obligations
distinctes.
