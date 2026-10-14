# Gain variationnel général près d'un test intérieur

13 octobre 2026. Nouveau module [GeneralTensorNearStationarity.lean](../../formal/degree_six/DegreeSix/GeneralTensorNearStationarity.lean), SHA-256 `ceea133c2823709b6e563c6b6fc3afc05b19850ebd1ff6399be532f6df84f9e2`. Compilation locale `near_stationarity_attempt_1791896068355894358_DegreeSix_GeneralTensorNearStationarity.{lean,log,json}` : code retour 0, journal vide, 10,039 s, Lean `-j2`, verrou global. Chaque essai antérieur, y compris les échecs, conserve sa source, son journal et son JSON dans ce dossier. Le module n'appartient pas encore au certificat intégral G032 ; aucun statut de registre ni affirmation historique n'est modifié ici.

Le module prouve `power_increment_quadratic` pour les puissances naturelles sur `0≤x≤1`, `0≤x+δ≤2`, avec δ de signe quelconque. Il en déduit `variation_root_quadratic` pour la vraie renormalisation ℓ_T d'un seul mode : si `x∈unitDomain`, `0<x(t,i)+δ` et `δ≤1`, alors

```
variationRoot x t i δ ≤
  1 + x(t,i)^(T-1) * δ + 4^(T+1) * δ².
```

Le reste quadratique est **démontré** pour la vraie racine `variationRoot` ; ce n'est pas une hypothèse de Hessienne. Les deux lemmes `positive_tangent_norm_gain` et `negative_tangent_norm_gain` évaluent les vraies variations normalisées `normalizedVariation`, avec cellule augmentée ou diminuée et coordonnée encore positive. Aucun maximum, équilibre des marges, support en couches ou connexité n'est supposé.

L'interface finale `DegreeSix.GeneralTensor.tangent_norm_gain_inv_q` fonctionne pour `m,T>0`, `q≥1`, un tenseur réel non négatif `A` et un test `x∈unitDomain`. Poser `F=evaluate A x`, `S=modeSlope A x t i` et `C=4^(T+1)`. Si des constantes réelles `B,g,c` vérifient `g,c>0`, `F≤Bq`, `g≤|S−F x(t,i)^(T−1)|`, `c<x(t,i)`, `c≤1/2`, `C c≤1/2` et `B C c≤g/4`, Lean prouve

```
F + g*c/(4*q) ≤ norm A.
```

Ainsi un défaut tangent uniforme donne un gain de l'ordre `q⁻¹` sur la **vraie norme**. Le choix d'un `c>0` indépendant de `q` se fait à partir d'un minorant intérieur de `x(t,i)`, de `B`, de `g` et de `T`; le théorème expose ces quatre vérifications au lieu d'en masquer la dépendance. Le cas où le défaut est négatif utilise un déplacement `−c/q`; le cas positif utilise `+c/q`.

Pour FCL-072, ce résultat fournit uniquement la dernière étape variationnelle. Il reste à dériver, pour **tout** minimiseur entier et sans hypothèse initiale de balance/support, les sommes hautes exactes, le support `k/k+1`, puis, lorsqu'une marge individuelle est incorrecte, un minorant uniforme `g` de l'expression ci-dessus pour au moins une coordonnée du test `rowScalarPotential` ; il faut aussi démontrer `F≤Bq` et une borne intérieure uniforme. La contradiction finale compare ce gain `Ω(q⁻¹)` au concurrent FCL-071 de défaut `O(q⁻³)`. Aucun de ces ponts propres à FCL-072 n'est affirmé par le présent module.
