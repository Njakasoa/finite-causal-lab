# Portée locale — estimations de la racine GH

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHRootEstimates.lean`.
Compilation Lean locale réussie avec `-j2`, `-T4000000`, sous verrou global ;
dernier essai archivé :
`root_estimates_attempt_1791899370207960598_DegreeSix_GeneralTensorGHRootEstimates.{lean,log,json}`.
Source SHA-256 :
`9b807e23f717c62d1c84f5347397910badd8afdcf0fe795664550f22e5e39f53` ;
journal vide, code retour 0. Les essais diagnostiques antérieurs restent archivés.
Aucun `sorry`, axiome ajouté, `admit` ou `native_decide`.

Sous `m,T≥2`, `q≥1` et `0<r<m`, le théorème public
`DegreeSix.GeneralTensor.finite_gh_quantitative_root` fournit une vraie
racine `z>1` de GH.4 pour les masses euclidiennes finies, et prouve
simultanément

- `relaxedMinimum m T q r = finiteGHScalar m T r q z` ;
- `z < 1 + 1/(q:ℝ)` ;
- `1 / (((T:ℝ)+1)*(2:ℝ)^T) ≤ (q:ℝ)*(z-1)` ;
- `relaxedMinimum m T q r ≤ (q:ℝ) + (r:ℝ)/(m:ℝ) +
  ((T:ℝ)+2*(T:ℝ)^2*(2:ℝ)^T)/(q:ℝ)`.

La constante du dernier terme est volontairement plus large que
`T+2^(T+1)`. Elle suit d'une majoration quadratique des puissances
`z^j` sur `[1,2]`, entièrement démontrée par récurrence. Les identités
d'incidence exactes et les deux équations coordonnées de GH.4 donnent
la borne supérieure, y compris `k=0`; la séparation inférieure repose
sur l'égalité du polynôme à la racine et les sommes exactes des marges.
Le cas `b=0` n'est pas exclu. La borne sur la valeur passe par le vrai
minimum tensoriel déjà établi dans G030, sans supposer de symétrie ou
de support pour tous les concurrents.

Ces estimations concernent la relaxation réelle à marges naturelles.
Elles ne prouvent pas à elles seules la stabilité FCL072, la
classification de quasi-minimiseurs, ni un énoncé causal opérationnel.
Le raccord avec les défauts quantitatifs et les variations admissibles
reste une obligation distincte. La nouveauté historique n'est pas
établie en l'absence d'audit des textes primaires voisins.
