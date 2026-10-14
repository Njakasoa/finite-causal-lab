# Domaine GH réel et équilibrage des marges — portée compilée

13 octobre 2026. Travail local sur `GeneralTensorRelaxedDomain.lean` et
`GeneralTensorMarginBalancing.lean`, dans le namespace
`DegreeSix.GeneralTensor`. La norme est exactement `GeneralTensor.norm`,
supremum sur `unitDomain m T` de la forme multilinéaire à `T` vecteurs
indépendants, bords inclus. Aucun objectif diagonal n'est substitué.

## Domaine et minimum

`mass A = ∑ e, A e`. `integerDomain m T q r` fixe la masse naturelle
`m*q+r`. `relaxedDomain m T q r` exige les **entrées réelles non négatives**,
la même masse et, pour chaque mode/état, une marge `GeneralTensor.margin`
égale au cast d'un naturel. Le témoin fini `Fin (m*q+r+1)` ne restreint pas
la relaxation : `relaxed_iff_integer_margins` prouve l'équivalence exacte
avec `∃ d : ℕ`, par la borne marge ≤ masse. `cast_integer_mem_relaxed`
prouve l'inclusion du domaine entier ; un tenseur concentré en une cellule
rend le domaine non vide pour `0<m`.

`relaxed_domain_closed`, `relaxed_domain_compact`, `norm_continuous` et
`relaxed_minimum_attained` prouvent que le vrai infimum est atteint pour
`0<m` et `0<T`, sans marges présupposées équilibrées. La continuité de la
norme suit du majorant Lipschitz par la somme des différences absolues des
cellules ; la preuve utilise le véritable maximiseur sur le domaine fermé.
Elle accepte les tenseurs signés pour la continuité, tandis que la
relaxation impose `A_e≥0`. Les résultats de base valent aussi pour `q=0` ;
l'énoncé analytique GH.1 considère `T≥2`, `q≥1` et `0<r<m`.

## Mélange et descente

`exists_natural_margin_table` extrait une table
`D : (Fin T × Fin m) → ℕ` de toute entrée de la relaxation.
`cellRelabel`, `permuteTensor`, `relabelPotential` et `norm_permute`
établissent l'invariance de la **vraie norme** sous des permutations
indépendantes des états de chaque mode. `norm_mix_le` puis
`norm_permute_mix_le` établissent la contraction par un mélange convexe.

Pour `D(t,i)≥D(t,j)+2`, `margin_transfer_mix` utilise précisément la
transposition des états `i,j` dans le mode `t` et le poids réel
`1/(D(t,i)-D(t,j))`. `margin_certificate_transfer` prouve que le tenseur
mélangé reste non négatif, a la même masse, garde toutes ses marges
naturelles, réalise les nouvelles marges `D(t,i)-1,D(t,j)+1`, et n'a pas
une norme plus grande. Il s'agit de l'action d'une matrice bistochastique
réelle sur un seul mode, même si les cellules devenues fractionnaires ne
sont plus dans le domaine entier.

`exists_balanced_tensor` itère ces transferts par la descente strictement
terminante de `DegreeSix.Blocks.exists_balanced_moves`. Pour `0<r<m`,
`balanced_degrees_levels` et `balanced_degrees_high_count` déduisent de la
masse exacte que chaque mode a exactement `m-r` marges `q` et `r` marges
`q+1`. Enfin `balanced_relaxed_minimum_attained` donne **un** minimiseur
réel avec ces marges, à la valeur de `relaxedMinimum m T q r`.

Cette dernière conclusion est existentielle. Elle ne classe pas tous les
minimiseurs, ne prouve pas encore la formule scalaire GH.3 ni l'unicité de
la racine de GH.4, et ne traite pas la réalisation entière de GH.5. Ces
obligations doivent rester distinctes des deux modules compilés ici.

## Validation et provenance

Les deux compilations finales ont code retour zéro, journaux vides et
snapshots de source concordants, avec `lake env lean -j2 -T4000000 -o`,
timeout 540 s et verrou externe
`flock -w 45 /tmp/finite_causal_lab_lean.lock` :

| Module | SHA-256 de la source | Essai final |
|---|---|---|
| `GeneralTensorRelaxedDomain.lean` | `f8996404b0f139f312c8445bd40a6444d3c6b69a1c6c3aa8bab3699b64cc120f` | `relaxed_attempt_1791886745417298377_DegreeSix_GeneralTensorRelaxedDomain.json` |
| `GeneralTensorMarginBalancing.lean` | `7df72abf444f0ba31aee6ce3c19976a45b9bf45c2db2a3d4e6602079460bb46b` | `margin_attempt_1791887017404861541_DegreeSix_GeneralTensorMarginBalancing.json` |

Deux essais du domaine et six essais de l'équilibrage ont chacun leur
source `.lean`, journal `.log` et métadonnées `.json` archivés dans ce
dossier ; quatre de ces huit essais ont échoué pendant la mise au point.
Aucun `sorry`, `admit`, `native_decide` ni axiome nouveau ne figure dans
les deux sources. Le présent lot ne comporte ni audit de priorité sur les
textes primaires, ni publication, ni commit ; toute nouveauté demeure
non établie.
