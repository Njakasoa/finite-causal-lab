# FCL-073 — portée de la vitesse de la racine GH

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHRootSecondOrderBound.lean`.
SHA-256 final : `5a095ca82fbfdc107a260f9163a9682512451e1258a1bce2dd7181b4ed2e92f4`.

Pour chaque format fixé `m,T≥2`, `0<r<m`, chaque entier `q≥2mT` et toute vraie racine `z>1` satisfaisant explicitement la stationnarité GH et `finiteGHScalar m T r q z = relaxedMinimum m T q r`, le théorème compilé `finite_gh_root_scaled_error_bound` prouve

```text
|q(z−1) − scalarRootSlope m T r| ≤ 3m T³ 2^T / q.
```

Le wrapper `finite_gh_positive_root_scaled_error_bound` applique la même estimation à `finiteGHPositiveRoot`, construit dans le module antérieur depuis `finite_gh_quantitative_root`. Aucune racine ni stationnarité tensorielle générale n'est postulée dans ce wrapper.

La preuve compile également des bornes publiques de puissances sur `[1,2]`, y compris `0≤z^T−1−T(z−1)≤T²2^T(z−1)²`, le renforcement entier `m≤scalarVarianceNumerator m T r`, l'identité de pente déduite de `Tr=km+h`, et l'identité stationnaire exacte (A) `finite_gh_root_linear_identity`. Cette dernière est obtenue de `finite_gh_root_geometric_identity` et de la masse affine `b=hq+r(T−k)` ; elle ne passe pas par un lemme privé G033. Les trois termes de (A) sont bornés séparément avant division par le numérateur positif. Le seuil `q≥2mT` est celui de la stabilisation de l'indice et de la masse, jamais une hypothèse cachée.

Les cas `h=0`, `k=0`, `k=T−1` et la branche `T=2,m=2r` entrent dans ces quantificateurs. Le module ne prouve pas encore l'expansion de `relaxedMinimum` ni de λ tensoriel ; cette partie B est un module neuf distinct. Il n'utilise ni borne de profil, ni hypothèse de connexité, ni stationnarité de minimiseurs entiers.

Compilation exécutée sous verrou partagé :

```bash
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_scalar_second_order_20261013/compile.py DegreeSix.GeneralTensorGHRootSecondOrderBound --tag rootrate
```

Neuf tentatives `rootrate_attempt_*` archivées avec instantané source, journal et JSON : cinq échecs de développement, quatre succès. Dernier essai : code 0, journal vide, source inchangée pendant la compilation, limite 540 secondes et `-j2`. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucun module G033/G034, registre, STATE ou goal modifié par ce lot.
