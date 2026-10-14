# Portée — expansion d'un produit fini de modes

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorFiniteProductExpansion.lean`.
SHA-256 de la source compilée : `8d2608604f69f6e8ad763b680e0497955a30254c1e5882cffbffe67ef7584dde`.

Pour toute famille réelle `v : Fin T → ℝ`, sans hypothèse de signe ni de taille, le théorème `amplitude_product_second_order_exact` prouve l'identité exacte

```text
∏ₜ (1+vₜ) = 1 + ∑ₜ vₜ + ((∑ₜ vₜ)²−∑ₜ vₜ²)/2 + amplitudeProductRemainder(v).
```

Les lemmes d'insertion `amplitude_pair_insert` et `amplitude_remainder_insert` établissent l'identité pour un ensemble fini arbitraire. Si `0≤η≤1` et `|vₜ|≤η` pour tous les modes, `amplitude_product_cubic_bound` donne la borne explicite

```text
|amplitudeProductRemainder(v)| ≤ (T+1)² 4^T η³.
```

La constante est volontairement grossière et uniforme ; l'identité est valable pour `T=0,1` aussi. La preuve est une induction sur le produit fini, avec une majoration de la paire et du reste à chaque insertion. Elle n'invoque ni série de Taylor ni reste asymptotique présupposé.

Compilation : huit tentatives `product_attempt_*` archivées avec copie de source, journal et JSON. Dernière tentative : code 0, journal vide, source inchangée durant la compilation, `-j2`, timeout 540 secondes, verrou partagé. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`.

Ce module ne fournit aucune limite tensorielle à lui seul ; son reste cubique est employé dans `GeneralTensorAmplitudeRawLimit.lean`.
