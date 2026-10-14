# Maximum scalaire GH — portée du module compilé

Le fichier nouveau `formal/degree_six/DegreeSix/GeneralTensorGHScalarMaximum.lean` est figé à l'empreinte SHA-256 `3f0152a0092ed0adf6447f931de0665cc4465c73ba280adb7f39cc0bf12fac59`. Il importe les modules gelés `GeneralTensorGHMasses` (`854bb26fe459923c2d76498c2c83ed5fddc609612aaeba6c2d834e4591b4bc36`), `GeneralTensorGHFiniteMasses`, et, transitivement, `GeneralTensorGHRoot` (`7aa1756f5cd70658e8dee69cd6aa85b98faadd16c3da29fd467e854c16ae5754`) et la référence scalaire réelle. Aucun de ces fichiers n'a été modifié ici.

Le quotient défini est exactement

\[
 Q_{T,k,l,r,a,b}(z)=\frac{a z^k+b z^{k+1}}{l+r z^T},
 \qquad z>0,
\]

avec `T k l r a b : ℕ` et valeurs réelles. `gh_scalar_maximizer_stationary` suppose seulement `0<l`, `0<z` et `∀w:ℝ, 0<w → Q(w)≤Q(z)`. Il conclut `ghStationarity T k l r a b z = 0`. La preuve produit les vraies dérivées du numérateur et du dénominateur, applique la règle du quotient sous `l+r z^T>0`, puis `IsLocalMax.hasDerivAt_eq_zero` sur l'ouvert `z>0`. L'identité algébrique vérifiée par Lean est `z (N'D-ND') = z^k ghStationarity(T,k,l,r,a,b,z)`. Elle évite de diviser par `z^(k-1)` et comprend donc `k=0`; elle reste valide pour `k=T-1` et `b=0`.

`gh_scalar_unique_maximizer` suppose `2≤T`, `k<T`, `0<l`, `0<r`, `0<a`, et `0<ghStationarity T k l r a b 1`. Il conclut

```lean
∃! z : ℝ, 0 < z ∧
  ∀ w : ℝ, 0 < w →
    ghScalarQuotient T k l r a b w ≤ ghScalarQuotient T k l r a b z
```

La racine `z>1` vient du théorème compilé `gh_root_exists_gt_one`. Une partition concrète de `l+r` états, avec `r` états hauts, permet d'appliquer `exists_gh_reference_norm` : son vrai tenseur CP réel a une norme égale à `Q(z)` et certifie `Q(w)≤Q(z)` pour **tout** `w>0`. Tout autre maximiseur positif satisfait GH.4 par dérivation, et `gh_root_unique_positive` l'identifie à `z`. Les masses `a,b` sont naturelles ; aucune positivité de `b` n'est requise. Aucune hypothèse de maximiseur ou de racine n'est introduite dans la conclusion d'existence.

Le wrapper `finite_gh_unique_scalar_maximizer` fixe `k=finiteGHK m T r q`, `l=m-r`, `a=finiteGHA m T r q`, `b=finiteGHB m T r q`. Sa seule signature d'entrée est `2≤m`, `2≤T`, `1≤q`, `0<r`, `r<m`. Il conclut l'existence et l'unicité d'un `z>0` maximisant `ghScalarQuotient` sur **tous** les `w>0`. Il tire `k<T` de `finite_gh_k_lt`, `0<a` de `finite_gh_a_pos`, et le signe strict `F(1)>0` de l'identité finie `finite_gh_stationarity_one` ; aucune de ces trois propriétés n'est supposée par le wrapper. Le cas `b=0` reste inclus.

Le module certifie l'optimisation de cette famille scalaire à deux couches, y compris les cas limites mentionnés. Le module frère compilé `GeneralTensorGHMinimum` identifie le vrai minimum **relaxé** GH, sur tous les tenseurs réels admissibles à marges entières, à ce maximum scalaire pour `q≥1` ; ce résultat n'est pas réaffirmé comme théorème dans le présent module pour éviter une dépendance inverse. La limite de l'écart **entier** IG général reste ouverte, tout comme les bornes strictes `q<λ<q+1` et FCL071/072 dans leur totalité. `T=1` et les partitions sans états bas ou hauts sont hors des hypothèses.

Chaque essai a été archivé en source, journal et JSON sous le préfixe `gh_scalar_attempt_*_DegreeSix_GeneralTensorGHScalarMaximum`. Huit compilations ont été lancées, dont cinq échecs de mise au point et trois succès ; la dernière est la validation de référence : `gh_scalar_attempt_1791888357366649719_DegreeSix_GeneralTensorGHScalarMaximum.json`, retour 0 en 3,573 s, journal vide SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, source inchangée pendant la compilation. Commande :

```bash
flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_20261013/compile.py DegreeSix.GeneralTensorGHScalarMaximum --tag gh_scalar
```

Le helper a lancé `lake env lean -j2 -T4000000` depuis `formal/degree_six`, avec délai maximal 540 s. Aucun `sorry`, `admit` ou nouvel axiome n'apparaît dans la source. Aucun réseau, commit ou fichier antérieur n'a été modifié pour ce jalon.
