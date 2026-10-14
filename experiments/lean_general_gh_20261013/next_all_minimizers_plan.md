# Plan analytique pour tous les minimiseurs GH.1

13 octobre 2026. Note préparatoire, **non compilée**. Aucun énoncé de
classification n'est ajouté au certificat G030. Le texte analytique consulté
est `proofs/general_horizon_integer_margins.md`, surtout les sections 4–6.
La voie ci-dessous utilise directement le test scalaire formalisé en G030 ;
elle n'a pas encore été vérifiée en Lean ni auditée comme nouvelle preuve
analytique autonome.

## Domaine et cible

Fixer `m,T ≥ 2`, `q ≥ 1`, `0 < r < m`, `n=mq+r`, `H=r(q+1)`,
`ℓ=m-r`, `k=⌊TH/n⌋`, `b=TH mod n`, `a=n-b`. Poser
`λ=relaxedMinimum m T q r` et prendre la racine `z>1` de GH.4 fournie par
`finite_gh_relaxed_minimum`. Un candidat `A : RealTensor m T` appartient à
`relaxedDomain m T q r` : ses cellules sont réelles non négatives, sa masse
est `n` et **chacune** de ses marges à un indice est naturelle. Les partitions
hautes doivent être indépendantes entre modes :
`high : Fin T → Fin m → Bool`, avec `highSize (high t)=r` pour tout `t`.

La cible est l'équivalence entre `A` minimiseur du domaine relaxé et
l'existence d'une telle partition vérifiant simultanément : marges `q` sur
les indices bas et `q+1` sur les hauts ; support dans les couches `k,k+1`
comptées par `rowHighCount high` ; masses de couches `a,b` ; et, à **chaque**
sommet de **chaque** mode, les degrés de couche suivants :

| sommet | couche `k` | couche `k+1` |
|---|---:|---:|
| bas | `(T-k)a/(Tℓ)` | `(T-k-1)b/(Tℓ)` |
| haut | `ka/(Tr)` | `(k+1)b/(Tr)` |

Les quotients sont réels. Cette cible n'impose ni symétrie, ni connexité,
ni unicité du tenseur. Elle ne porte pas sur la minimisation entière GH.5.

## Chaîne de nécessité à tester

1. `exists_high_subset` de `GeneralTensorScalarLower.lean` choisit, pour
   chaque mode, `r` marges naturelles dont la somme `S_t` est au moins `H`.
   Les choix sont indépendants. Poser `j(e)=rowHighCount high e`,
   `M=∑_e A_e j(e)=∑_t S_t`, `D=ℓ+r z^T` et
   `Δ=z^(k+1)-z^k>0`. Les identités G030 `a+b=n` et
   `ka+(k+1)b=TH` donnent la chaîne explicite

   ```text
   D λ = a z^k+b z^(k+1)
       = n z^k+(TH-k n)Δ
       ≤ n z^k+(M-k n)Δ
       = ∑_e A_e layerChordAt z k (j(e))
       ≤ ∑_e A_e z^(j(e))
       ≤ D norm A.
   ```

   La dernière inégalité est `row_scalar_test_le_norm`. Si `A` atteint le
   minimum G030, `norm A=λ` et toutes les inégalités sont des égalités.
   Comme `Δ>0`, `M=TH`. Chaque `S_t≥H`, donc **chaque** `S_t=H` ; les
   groupes bas totalisent `n-H=ℓq` dans chaque mode. Ce raisonnement n'a
   besoin ni du lissage bistochastique ni d'une hypothèse d'équilibre.

2. La sécante doit être rendue **strictement** inférieure à `z^j` pour
   `z>1` et `j∉{k,k+1}`. `power_chord_lower` en G030 ne fournit que `≤`.
   Une preuve envisageable compare les différences consécutives
   `z^(j+1)-z^j=z^j(z-1)`, strictement croissantes en `j`, de part et
   d'autre de `k`. L'égalité de la somme, avec `A_e≥0`, force alors
   `A_e=0` hors des couches `k,k+1`. Masse totale `n` et moment `TH`
   donnent ensuite les masses exactes `a,b`. Définir de nouveaux objets
   `rowLayerMass` et `rowLayerMargin` pour `high` dépendant du mode ; les
   `layerMass`/`layerMargin` existants utilisent un même `high : Fin m → Bool`
   dans tous les modes.

3. La fonction `X=rowScalarPotential high z` est admissible et strictement
   positive (`row_scalar_mem`, positivité de `scalarRoot`). L'égalité du test
   donne `evaluate A X=norm A=λ`. Il manque un lemme nécessaire de
   stationnarité **coordonnée** pour un maximiseur intérieur de la vraie
   norme multilinéaire :

   ```text
   ∀ t i, margin (weightedTensor A X) t i = λ * (X t i)^T.
   ```

   C'est l'obligation analytique/formelle la plus importante. Elle peut
   venir d'une variation d'une seule coordonnée suivie d'une normalisation
   `ℓ_T`, ou d'une stationnarité sur le simplexe des puissances. La
   stationnarité actuellement compilée dans `GHScalarMaximum.lean` concerne
   seulement le **paramètre scalaire** `z` ; elle ne fournit pas cette
   identité pour les `mT` coordonnées indépendantes de `A`. Il faut
   traiter les coordonnées de `X` strictement positives et éviter une
   dérivation au bord.

4. En décomposant la marge pondérée par les deux couches et en annulant
   `D`, l'identité précédente devient, pour le degré de couche `d_k,d_{k+1}`
   d'un sommet bas ou haut :

   ```text
   bas  : λ = z^k (d_k+z d_{k+1}),
   haut : λ z^(T-k) = d_k+z d_{k+1}.
   ```

   La forme pondérée évite tout exposant négatif quand `k=0`. Il faut
   prouver séparément `q<λ<q+1`, absent des API G030 examinées. La borne
   basse suit de `λ≥finiteGHScalar ... 1=n/m>q`. Pour la borne haute,
   appliquer `product_le_average_powers` et `margin_power_test` au témoin
   CP équilibré G030, évalué en son potentiel positif `X` :
   `λ≤ℓ q u^T+r(q+1)v^T=q+1-ℓ u^T<q+1`, où
   `u=1/D^(1/T)` et `v=zu`.

5. Par positivité et `z>1`, l'équation basse implique que la marge entière
   `d=d_k+d_{k+1}` satisfait `d≤λ<q+1`, donc `d≤q`. L'équation haute et
   `k<T` donnent `d≥λ z^(T-k-1)≥λ>q`, donc `d≥q+1`. Les sommes déjà
   obtenues, `ℓq` et `r(q+1)` dans **chaque** mode, forcent alors toutes
   les marges individuelles à être exactement `q/q+1`. La partition
   haute devient ainsi identifiable par les marges, sans supposer une
   orientation canonique préalable.

6. Dans un même groupe bas ou haut, `d_k+d_{k+1}` et le membre pondéré
   des équations ci-dessus sont constants, même entre modes. Puisque
   `z≠1`, les deux degrés sont constants. Le double comptage des
   incidences dans les couches de masses `a,b` fournit les quatre
   quotients du tableau. Cela achève seulement la direction de nécessité.

## Réciproque et dépendances formelles

Pour un `A` vérifiant les conditions du tableau, le potentiel ligne par
ligne `X` réalise `evaluate A X=λ` à partir des masses `a,b`. Les quatre
degrés, les identités `a+b=n`, `ka+(k+1)b=TH` et GH.4 doivent donner la
marge pondérée **égale** à `λ(X t i)^T` pour tout `t,i`. Le théorème compilé
`weighted_norm_eq` de `GeneralTensorScalarReference.lean` conclurait
`norm A=λ`, donc `A` minimise. Il reste à formaliser la version par modes
de `weighted_margin_two_layers`, puisque celle de G030 suppose un même
groupe haut dans chaque mode.

Réutilisations compilées : `relaxed_iff_integer_margins`, `sum_margins`,
`exists_high_subset`, `row_high_moment`, `row_scalar_test_le_norm`,
`power_chord_lower`, `weighted_chord_lower`, `row_scalar_mem`,
`weighted_norm_eq`, `finite_gh_mass_sum`, `finite_gh_high_incidence`,
`finite_gh_cp_reference`, `finite_gh_relaxed_minimum`,
`finite_gh_unique_scalar_maximizer`. Nouveaux lemmes indispensables :
sécante stricte ; décomposition de la chaîne avec ses **conditions
d'égalité** ; masses et marges des couches par mode ; stationnarité
coordonnée nécessaire ; bornes strictes `q<λ<q+1` ; identités de degrés
pondérés ; double comptage et certificat réciproque. `weighted_chord_lower`
seul ne conserve pas les deux égalités intermédiaires nécessaires.

Cas limites à garder dans tous les énoncés : `b=0` (couche supérieure vide,
et `1≤k<T` par `0<H<n`) ; `k=0` (alors `b>0`, aucun exposant `k-1` ne doit
apparaître) ; `k=T-1` (la couche `k+1=T` est entièrement haute et son
degré bas vaut zéro). `ℓ,r>0` assurent les dénominateurs non nuls.
L'argument ne doit jamais remplacer la norme multilinéaire par un maximum
diagonal présumé, ni supposer un groupe haut identique dans tous les modes.

Cette note propose une voie. Elle n'établit pas encore la classification
de tous les minimiseurs, GH.5 pour les tenseurs entiers, les limites de
l'écart entier ou les conclusions opérationnelles générales hors D6.
