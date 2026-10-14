# Résidu GH et majoration conditionnelle de la norme — portée Lean

Le module `DegreeSix.GeneralTensorGHResidualNormBound` est compilé sans diagnostic, source SHA-256 `50d62bbba0c600ea921c462d4c377e10f92bccfdb8a01fff38a6c49a2588887f`. Essai terminal : `residual_norm_attempt_1791901117241763519_DegreeSix_GeneralTensorGHResidualNormBound`, avec source, journal vide et JSON conservés. Tous les essais intermédiaires, y compris l'échec de typage corrigé, ont leurs triplets archivés. Compilation locale sous verrou partagé, `-j2`, limite de 540 secondes.

La partie sans hypothèse de graphe est compilée : `scalar_residual_identity` exprime exactement le gradient résiduel du tenseur A en fonction de la différence des marges de sa couche supérieure avec celles d'une référence C, lorsque les marges totales coïncident. La stationnarité est déduite pour C de `evaluate C y = norm C`, et n'est pas imposée à A. `layer_margin_error_le_card`, `scalar_residual_abs_le_inv_q` et `scalar_residual_square_le_inv_q_sq` donnent respectivement la borne cellule-vers-marge, le résidu `O(1/q)` et sa somme carrée `O(1/q²)` sous `1<z≤1+1/q`, support central et proximité cellule par cellule `|A_e-C_e|≤K`. Les constantes explicites sont `2^T |Cell| K/q` par coordonnée et `(Tm)(2^T |Cell| K/q)^2` pour le carré total.

`two_layer_masses_eq_of_margins` et `scalar_evaluate_eq_of_margins` montrent que des marges totales égales et un même support à deux couches imposent les mêmes masses de couche, puis la même évaluation au potentiel scalaire. `finite_gh_constant_scalar_maximizer` en déduit `evaluate C (scalarPotential high z)=norm C` à partir de la définition exacte `C=constantTwoLayer`, de `norm C=relaxedMinimum` et de l'égalité `relaxedMinimum=finiteGHScalar z`. Cette dernière égalité et le choix de z restent des hypothèses explicites de ce théorème ; les résultats de racine et de maximum scalaire sont disponibles dans les modules GH antérieurs.

`finite_gh_constant_rounding_norm_bound` raccorde une référence constante C et un tenseur naturel A à marges individuelles `q/q+1`, support dans les couches `k,k+1` et erreur cellulaire ≤K, pour `m,T≥2`, `q≥1`, `0<r<m`, `1<z≤1+1/q`. Sous une borne de rapports de potentiels `B>0` et **une hypothèse explicite de graphe**

`(8 B T²) γ · squaredDisplacement(x,y) ≤ weightedPowerPairEnergy(A,y,x)` pour tout potentiel admissible x, avec `γ>0`, `G>0` et `γ≥q/G`, il conclut

`norm(integerToReal A) ≤ relaxedMinimum + (Tm)(2^T |Cell| K)^2 G/(4q³)`.

Le module ne prouve ni cette hypothèse de graphe, ni une valeur uniforme de B, γ ou G, ni l'ensemble de FCL-071/072. Il ne déclare donc pas un défaut `O(q^{-3})` inconditionnel. Le raccord avec les bornes d'activité et de Poincaré est une obligation distincte. Les cas `b=0`, `k=0` et `k=T-1` ne sont pas exclus par les énoncés, sous leurs hypothèses affichées.
