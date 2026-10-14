# Stationnarité des coordonnées du vrai maximum tensoriel

Source figée : `formal/degree_six/DegreeSix/GeneralTensorPositiveStationarity.lean`, SHA-256 `8fb9cc3966a6d66465825c1587014a3b72d261bfcdc6865683700ca470760b36`.

Le théorème compilé `DegreeSix.GeneralTensor.positive_maximizer_weighted_margins` prend `0 < m`, `0 < T`, un tenseur réel `A : RealTensor m T`, son hypothèse de non-négativité `∀ e, 0 ≤ A e`, une amplitude `x : Potential m T` dans le vrai domaine `unitDomain m T`, sa stricte positivité `∀ t i, 0 < x t i`, et l'atteinte `evaluate A x = norm A`. Il conclut simultanément, pour **chaque** `t : Fin T` et `i : Fin m`,

\[
\operatorname{margin}(\operatorname{weightedTensor}(A,x))_{t,i}
 = \operatorname{norm}(A)\,x_{t,i}^{T}.
\]

L'ordre de la cellule est celui de `Cell m T = Fin T → Fin m`; les `T` modes sont indépendants. `weightedTensor A x` vaut exactement `A e * ∏ t, x t (e t)`. `norm A` est le vrai supremum de `evaluate A` sur `unitDomain m T`, avec atteinte et borne issues de `GeneralTensorNorm`. La non-négativité de `A` figure dans l'interface demandée, mais le calcul local n'en a pas besoin : la stationnarité vaut également pour un tenseur réel signé dès qu'une amplitude strictement positive atteint ce maximum. Aucun rang, connectivité ou profil scalaire GH n'est supposé.

La preuve modifie uniquement `x t i` par un réel `δ`, puis renormalise uniquement la ligne `t` par la racine `T`-ième de `1 - x_{t,i}^T + (x_{t,i}+δ)^T`. Pour `δ > -x_{t,i}`, cette racine est positive et la nouvelle amplitude appartient à `unitDomain`. La valeur tensorielle devient exactement le quotient de la forme affine `evaluate A x + δ * modeSlope A x t i` par cette racine. Le quotient a un maximum local intérieur en `δ=0`; sa dérivée compilée y donne `modeSlope A x t i = norm A * x_{t,i}^{T-1}`. L'identité de produit sur les modes autres que `t` donne ensuite `margin (weightedTensor A x) t i = x_{t,i} * modeSlope A x t i`, d'où la formule. Cette variation traite aussi `T=1` et `m=1` lorsque les hypothèses sont satisfaites ; le régime IG général utilise `T≥2` ailleurs.

Compilation finale sous verrou commun : `flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_minimizers_20261013/compile.py DegreeSix.GeneralTensorPositiveStationarity --tag stationarity`. L'essai final `stationarity_attempt_1791890237090980125_DegreeSix_GeneralTensorPositiveStationarity.{lean,log,json}` a `returncode=0`, 4,33 s, source inchangée durant la compilation et log vide (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Les six essais antérieurs, dont les compilations partielles et erreurs de tactiques, sont chacun conservés sous le même préfixe `stationarity_attempt_*` avec source, log et JSON distincts. Le fichier ne contient ni `sorry`, ni `admit`, ni axiome ajouté.

Portée exacte : équations **nécessaires** pour un maximum du vrai quotient tensoriel en un point entièrement positif. La preuve ne classe pas tous les maximiseurs, ne traite pas les équations de Karush–Kuhn–Tucker au bord (`x t i=0`), ne prouve pas que tout minimiseur équilibré est strictement positif et ne ferme pas à elle seule la limite de l'écart entier IG général.
