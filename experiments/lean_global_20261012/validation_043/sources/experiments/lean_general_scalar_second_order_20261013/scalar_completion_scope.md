# Portée — expansion scalaire GH de second ordre

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHScalarCompletion.lean`.
SHA-256 final : `2e779eb6f8af40ca8d3ad33783afabb8c5e2679199866abb4e3cc96d3e950c86`.

Pour `m,T≥2`, `0<r<m` et `q≥2mT`, l'identité compilée `scalar_stable_parabola_complete_square` est

```text
P(y)/m² − scalarMeanCorrection = −V/(2m²)·(y−scalarRootSlope)²,
```

avec `P=scalarStableParabola` et `V=scalarVarianceNumerator>0`. La borne de racine déjà compilée `|q(z−1)−scalarRootSlope|≤3mT³2^T/q` et `V≤m²T²` donnent dans `scalar_stable_parabola_error_of_root_rate` une perte au plus `(9/2)m²T⁸4^T/q³` pour le terme `P(y)/(m²q)`. Le module importé `GeneralTensorGHScalarSecondOrderBound` fournit le quotient uniforme avec erreur `14T⁴4^T/q²` sur `0≤y≤1`.

`finite_gh_relaxed_second_order_bound_of_root` conserve une vraie racine `z>1`, la stationnarité GH et l'égalité `finiteGHScalar(z)=relaxedMinimum` comme hypothèses **explicites**. Il dérive `z<1+1/q`, pose `y=q(z−1)∈[0,1]`, puis additionne les erreurs. La somme `14+9/2<19` donne

```text
|relaxedMinimum(m,T,q,r) − q − r/m − scalarMeanCorrection(m,T,r)/q|
  ≤ 19m²T⁸4^T/q².
```

Le théorème terminal `finite_gh_relaxed_second_order_bound` construit sa racine par `finiteGHPositiveRoot` et `finite_gh_positive_root_spec` : aucune racine, stationnarité tensorielle, borne de profil, connexité ou hypothèse asymptotique n'est demandée à son appelant. Les cas `h=0`, `k=0`, `k=T−1` et `T=2,m=2r` restent inclus. La valeur est le vrai minimum sur tous les tenseurs réels admissibles ; aucune expansion tensorielle générale ni interprétation causale n'est déduite ici.

Compilation : sept tentatives `completion_attempt_*` archivées (quatre succès, trois échecs de développement), sous `flock`, `compile.py`, `-j2`, timeout 540 secondes. Le dernier essai a code 0, journal vide, source inchangée durant la compilation et empreinte ci-dessus. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucun fichier gelé G033/G034, registre, STATE ou goal modifié.
