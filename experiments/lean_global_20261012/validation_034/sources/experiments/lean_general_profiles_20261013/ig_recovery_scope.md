# FCL-075 — portée de la récupération IG.16/IV.16 conditionnelle

Le module `DegreeSix.GeneralTensorIGRecovery` formalise une construction
**conditionnelle**, sur la classe entière `qₙ = q₀ + P₀*n`, pour `m,T≥2`,
`0<r<m`, `q₀≥2*m*T`, `P₀>0` et `M>0`. La période longue est `D=P₀*M` et
le témoin naturel est

`Aₙ = A₀ + (n % M)*H + (n / M)*K`.

La graine `A₀ : IntegerTensor m T` et les incréments naturels `H,K` sont
**hypothèses explicites** du théorème `ig_recovery_full_residue_class`.
La graine a masse `m*q₀+r`, marges `q₀+1` sur les sommets hauts et `q₀`
ailleurs, et support dans les couches centrales `k,k+1`. Les groupes hauts
sont indépendamment orientés selon le mode et ont chacun cardinal `r`.
L'incrément `H` a masse `m*P₀`, toutes marges `P₀`, support central et vrais
degrés naturels de couche basse égaux à `P₀` fois la pente GH. `K` a les
mêmes propriétés à l'échelle `D`. Les identités cellule par cellule
`H=P₀*B₀` et `K=D*B` sont également supposées.

Sous ces prémisses, Lean prouve pour **tout** `n` : appartenance de `Aₙ`
au domaine entier à `qₙ`, vraies marges `qₙ/qₙ+1`, support central, et
égalité exacte de chaque écart de degré centré avec celui de la graine
`A₀`. L'identité exacte

`Aₙ(e) - qₙ*B(e) = A₀(e) - q₀*B(e) + (n % M)*P₀*(B₀(e)-B(e))`

donne une borne uniforme en `n`, puis la convergence cellule par cellule
`Aₙ(e)/qₙ → B(e)` lorsque `n→∞`. `ig_recovery_index_mod` et
`ig_recovery_index_of_congruence` prouvent que cette énumération parcourt
tous les `q≥q₀` du résidu modulo `P₀` (l'existence du paramètre `n` est
même prouvée sans employer `P₀>0`). Le théorème de limite est formulé sur
`n`; aucun changement de filtre implicite sur les autres entiers n'est
revendiqué.

Si `layerRemainder m T r=0` et si `B₀,B` sont nuls sur la couche supérieure,
`ig_recovery_zero_upper_layer` établit séparément
`Aₙ(e)=A₀(e)` pour chaque cellule de cette couche : la construction
n'introduit pas de masse supérieure proportionnelle à `q`.

Le module ne construit pas encore la période canonique, les incréments
canoniques `H,K`, ni la graine appropriée à partir d'une famille de
minimiseurs. Il ne prouve donc pas la récupération inconditionnelle ni la
clôture de FCL-075. La convergence prouvée est ponctuelle sur les cellules,
pas une assertion d'optimalité de `Aₙ`.

Compilation locale : Lean 4.34.1, `lake env lean -j2 -T4000000`, verrou
`/tmp/finite_causal_lab_lean.lock`, timeout 540 secondes. Dernier snapshot
`recovery_attempt_1791907060217142603_DegreeSix_GeneralTensorIGRecovery.lean`,
SHA-256 `95aca2714488e717b460b3b373f132acd9b31e28ec4d176e170bbc0f64d3f8a2` ;
code de retour 0, journal vide, zéro avertissement. Les tentatives
précédentes, y compris l'échec de raccord des casts, sont archivées avec
leurs JSON et journaux dans ce répertoire. Cette formalisation ne statue
pas sur la nouveauté historique ; l'audit des textes primaires reste ouvert.
