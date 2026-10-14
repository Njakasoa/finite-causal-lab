# Portée — raccord GH vers les données du test d'amplitude

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHAmplitudeBridge.lean`.
SHA-256 de la source compilée : `9aff220ed7fadf987cd6b495c2224e28a2f43c790f18d864e8a6672ec171e5aa`.

Le groupe haut `high : Fin T → Fin m → Bool` est fixé, de cardinal `r` **séparément dans chaque mode**. La référence `ghAmplitudePotential` est `rowScalarPotential high` évaluée à la vraie racine construite `finiteGHPositiveRoot`. Pour `m,T≥2`, `0<r<m` et `q→∞`, les lemmes publics prouvent que cette racine tend vers 1, que son dénominateur tend vers `m`, que chaque puissance de coordonnée `yₜᵢ^T` tend vers `1/m`, que chaque produit de mode `∏ₜ yₜ,eₜ` tend vers `1/m`, et que `y` appartient finalement au domaine unité. La convergence de racine et sa pente proviennent des preuves G034, sans racine asymptotique postulée.

À `q≥1`, pour un tenseur naturel `A` de masse `m q+r`, de marges exactement `q/q+1` selon `high`, et de support dans les couches `finiteGHK` et `finiteGHK+1`, `gh_amplitude_high_group_mass` déduit l'incidence haute exacte. `gh_amplitude_layer_masses` en déduit les deux masses GH finies. `gh_amplitude_evaluate_exact` prouve alors

```text
evaluate(integerToReal A, ghAmplitudePotential high q)
  = relaxedMinimum(m,T,q,r).
```

Il n'y a donc pas d'hypothèse cachée sur les masses de couche ou l'évaluation. Cela n'affirme pas que `norm(integerToReal A)=relaxedMinimum`.

L'identité `gh_amplitude_residual_exact` combine `row_layer_tangent_residual_identity`, la stationnarité de la **racine GH**, et `gh_upper_layer_deviation_eq_neg`. Si `δₜᵢ(q)` désigne `centeredLayerDeviation` dans la couche basse, alors le résiduel d'amplitude au potentiel GH vaut exactement

```text
− z^finiteGHK · (z−1) · δₜᵢ(q) /
    ((m−r)+r z^T).
```

Le tenseur naturel n'est pas supposé stationnaire. Sous convergence cellule par cellule `(Aₙ(e):ℝ)/qₙ→B(e)` et convergence de chaque `δₜᵢ(qₙ)→δₜᵢ`, les lemmes publics `gh_amplitude_weighted_limit`, `gh_amplitude_residual_limit` et `gh_amplitude_value_limit` donnent respectivement

```text
weightedTensor(integerToReal Aₙ,yₙ)(e)/qₙ → B(e)/m,
qₙ·amplitudeResidualGeneral(integerToReal Aₙ,yₙ,evaluate Aₙ yₙ)ₜᵢ
  → −scalarRootSlope(m,T,r)·δₜᵢ/m,
evaluate Aₙ yₙ/qₙ → 1.
```

Les hypothèses structurales (masse naturelle, marges et support adjacent) sont éventuelles et explicites. L'indice GH peut varier au début ; sa stabilisation à `q≥2mT` est dérivée pour la limite du facteur `z^finiteGHK`. Aucune stricte positivité des cellules de `B`, connexité du support, borne de Taylor, limite de résiduel oracle ou égalité des valeurs de normes n'est utilisée. Les marges et le support de `B`, le test normalisé et l'énergie IG sont traités dans des modules distincts du lot.

Compilation : seize tentatives `ghbridge_attempt_*` archivées avec copie de source, journal et JSON. Dernière tentative sous le verrou commun : code 0, journal vide, source inchangée durant la compilation, `-j2`, timeout 540 secondes. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucun module G035 gelé, registre, STATE ou goal modifié.
