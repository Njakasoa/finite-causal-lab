# Revue indépendante — centralité et résidu de marge

Date : 13 octobre 2026. Cette revue porte sur les deux modules gelés demandés, leurs hypothèses explicites, les conclusions annoncées et l’absence de stationnarité implicite. Aucun fichier Lean n’a été modifié et aucune compilation n’a été relancée.

## Identité et compilation archivée

- `GeneralTensorEventualCentrality.lean` : SHA-256 `8251cc098992433839766c277f245c50734142e600d18745ade680d88855464d`.
- `GeneralTensorWrongMarginGap.lean` : SHA-256 `a261201a8fa480059ac6b97c4be4c2e5763f999809bd00c61f997401a188106b`.

Les deux snapshots archivés correspondent octet pour octet aux sources relues. Les JSON d’audit indiquent `returncode: 0`, `source_unchanged_during_compilation: true`, compilation Lean avec `-j2 -T4000000` et respectivement 4,63 s et 5,78 s. Les deux journaux ont une taille de zéro octet, conforme à leur SHA-256 vide. C’est une preuve de compilation des snapshots indiqués, pas une validation de fermeture de FCL-071/072.

## GeneralTensorEventualCentrality

Le module contient trois théorèmes :

1. `inverse_cube_small_defect` (lignes 14–40) est une implication algébrique conditionnelle : avec `D ≥ 0`, `D ≤ B`, `V ≤ C/q³`, `c ≤ qδ`, `0 < c ≤ 1`, `q ≥ 1` et `B C < c²q`, elle déduit `D V < δ` et `D V < δ²`. Elle n’obtient pas ces bornes à partir d’un tenseur.
2. `exists_inverse_cube_threshold` (lignes 44–52) prouve qu’à constantes réelles fixes `B,C` et `c > 0`, une borne est vraie pour tout entier naturel assez grand. Elle ne fournit pas de constantes uniformes dépendant des paramètres du problème. La centralité prend `q` comme réel ; le raccord à un paramètre entier doit être fait par l’appelant, par exemple en instanciant `q` par la coercition d’un naturel.
3. `integer_inverse_cube_centrality` (lignes 58–82) conclut à l’égalité des masses des groupes hauts et au support limité aux couches `k` et `k+1`, sous les prémisses suivantes : tenseur à coefficients naturels, groupes hauts de cardinal `r` dans chaque mode, décomposition de masse `a+b`, identité de moment `k a +(k+1)b = T H`, masse de chaque groupe haut au moins `H`, séparation de racine `c ≤ q(z−1)`, borne du dénominateur par `B`, écart norme–évaluation scalaire au plus `C/q³`, et inégalité stricte `B C < c²q`, en plus des bornes de positivité indiquées dans la signature. La preuve passe ensuite par `integer_small_scalar_defect_structure`, dont ces hypothèses structurent le défaut scalaire.

La conclusion ne donne pas l’égalité des marges individuelles, ne choisit pas les groupes hauts, et ne prouve ni la prémisse d’écart `hgap`, ni les constantes `c,C,B`, ni une propriété de maximiseur ou de stationnarité. Les conditions d’interface nécessaires restent donc à établir par un résultat distinct.

## GeneralTensorWrongMarginGap

`weighted_margin_gap_le_tangent` (lignes 13–26) est une identité algébrique avec inégalité de facteur : pour tout `A`, tout `R` et tout potentiel `x` du domaine unitaire, l’écart de marge pondérée est inférieur ou égal au résidu `|modeSlope − R xᵢ^(T−1)|`. Il ne suppose aucune optimalité.

`wrong_margin_tangent_gap` (lignes 31–105) suppose explicitement un tenseur non négatif dont le support est déjà limité aux couches `k,k+1`, des groupes hauts de taille `r`, `k<T`, une borne supérieure `B` sur le dénominateur et une évaluation scalaire `R` située dans l’intervalle `[q+ε, q+1−ε]`. Si une marge est « erronée » au sens indiqué — état bas avec marge au moins `q+1`, ou état haut avec marge au plus `q` — le résidu tangent au potentiel scalaire est au moins `ε/B`.

Cette implication n’établit ni le support central, ni l’intervalle de `R`, ni que le potentiel scalaire maximise le tenseur. Elle ne donne pas non plus, à elle seule, un gain variationnel ou une borne supérieure du résidu. Ces étapes doivent venir d’arguments distincts avant d’en tirer une contradiction pour un maximiseur.

## Audit de stationnarité et portée

Aucune des cinq signatures ne contient une hypothèse de maximiseur, de point critique ou de stationnarité. Le premier lemme de marge est valable pour tout `x` unitaire et `R` arbitraire ; le second choisit `R` comme une simple évaluation au potentiel scalaire. Les corps des deux théorèmes n’appellent pas les résultats de stationnarité/maximisation qui existent dans les modules importés. `modeSlope` est le coefficient algébrique de la coordonnée sélectionnée lorsque les autres modes sont fixés ; il n’implique pas que ce coefficient satisfait l’équation de stationnarité.

Ces modules compilés fournissent donc des composants conditionnels de centralité et de résidu de marge. Ils ne ferment pas FCL-071/072 et ne remplacent pas les obligations manquantes pour relier leurs prémisses à un maximiseur général.
