# FCL-073 — portée de la première limite de racine scalaire GH

Module nouveau : `formal/degree_six/DegreeSix/GeneralTensorScalarRootLimit.lean`.
SHA-256 final : `c5dd2fc2952bb25b925603a6ccf554c8dbae91fe21cfd980f97acca16f7baf7e`.

Le module établit dans Lean l'identité géométrique exacte de la stationnarité GH à échelle finie :

`T (m-r) r = q (z-1) [T (m-r) r S_T(z) + (b/q) (r z^T (T-k-1) - (m-r)(k+1))]`,

où `S_T(z)=∑_{j<T}z^j`, `k=finiteGHK` et `b=finiteGHB`. Les deux identités d'incidence finie fournissent l'élimination des masses. Aucun passage à la limite n'est utilisé dans cette égalité ; les cas d'indice extrême et de reste supérieur nul sont inclus.

Pour `m≥2`, `T≥2`, `0<r<m`, le module formalise ensuite que toute famille de racines positives de stationnarité atteignant la **vraie valeur** `relaxedMinimum` le long d'une suite `q→∞` satisfait `q(z_q−1)→scalarRootSlope m T r`. La borne `1<z_q<1+1/q` est dérivée des résultats G033 existants avec la valeur vraie, puis `finiteGHK=layerIndex` et `b/q→layerRemainder` sont dérivés explicitement à partir du seuil `q≥2mT`. Le crochet converge vers `scalarVarianceNumerator m T r>0`, par l'identité de division euclidienne. La division finale est donc justifiée. `finiteGHPositiveRoot` choisit les racines dont G033 prouve l'existence et `finite_gh_positive_root_slope_limit` donne le résultat directement pour ce choix, quelle que soit la suite divergente d'échelles entières. La valeur à `q=0` est arbitraire et hors du régime asymptotique.

La preuve est une formalisation compilée de la première limite scalaire ; elle n'établit aucune expansion de λ, aucune convergence de potentiel ni un pont causal opérationnel général. Elle n'utilise ni borne de profil, ni stationnarité d'un minimiseur tensoriel général. La stationnarité explicitement hypothésée pour une famille arbitraire de racines et la valeur relaxée vraie sont remplacées par le témoin construit dans le théorème terminal.

Compilation : `flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_profiles_20261013/compile.py DegreeSix.GeneralTensorScalarRootLimit --tag scalar_root`. Treize tentatives archivées (sept échecs de développement et six succès), chacune avec instantané source, journal et JSON ; dernier essai code 0, journal vide, source inchangée pendant la compilation. Aucun `sorry`, `admit`, `axiom` ou `native_decide` dans le module. Aucun ancien module ni registre partagé n'a été modifié pour ce lot.
