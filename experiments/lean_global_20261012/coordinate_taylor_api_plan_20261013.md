# API locale pour Taylor après le raccord des coordonnées

13 octobre 2026. Lecture des sources mathlib épinglées pendant le rejeu gelé des coordonnées. Préparation uniquement ; aucune preuve Lean supplémentaire n’est annoncée et aucune source Lean/Python gelée n’est modifiée.

## Régularité

Mathlib/Analysis/SpecialFunctions/Pow/Deriv.lean fournit `ContDiffAt.rpow_const_of_ne` et `ContDiffOn.rpow_const_of_ne`. Ces résultats s’appliquent à tout ordre de régularité autorisé, avec la non-annulation explicite de la base. Sur l’ouvert positif, la projection d’une coordonnée est régulière et non nulle. Le produit fini des trois puissances, puis la composition avec `cellProjection` et la somme pondérée, doivent donner la régularité de `probabilityObjective A`.

Pour s(u)=p₀+u·d, d=p₁−p₀, la régularité de la restriction scalaire G_A∘s découle de la régularité ambiante et de celle de l’application affine. Sur un segment dont les coordonnées restent au moins a>0, les hypothèses de non-annulation sont démontrées, extrémités comprises. L’ordre peut être choisi3, ou infini puis abaissé à3.

## Dérivées de la restriction

Mathlib/Analysis/Calculus/Deriv/Comp.lean fournit `HasFDerivAt.comp_hasDerivAt`. La restriction affine a dérivée d. Les champs compilés `probabilityFirst`, `probabilitySecond` et `probabilityThird` donnent les trois dérivées successives de la restriction, évaluées respectivement sur d, sur d,d et sur d,d,d.

Pour dériver les évaluations des champs opératoriels, employer soit la composition avec l’application linéaire continue d’évaluation, soit `HasDerivAt.clm_apply` dans Deriv/Mul.lean avec une direction constante de dérivée nulle. Identifier aussi les itérées ordinaires `iteratedDeriv` aux dérivées explicites, par égalités locales sur la préimage ouverte du domaine positif. Un champ seulement défini avec les coefficients attendus ne suffit pas.

## Reste de Lagrange avec facteur1/6

Mathlib/Analysis/Calculus/Taylor.lean fournit `taylor_mean_remainder_lagrange_iteratedDeriv`. Pour f:ℝ→ℝ, x₀≠x et `ContDiffOn ℝ (n+1) f (uIcc x₀ x)`, il donne un point intérieur x' tel que

    f(x)−taylorWithinEval(f,n,uIcc x₀ x,x₀,x)
      = iteratedDeriv(n+1,f,x')·(x−x₀)^(n+1)/(n+1)!.

Choisir n=2, x₀=0 et x=1. Ce résultat utilise directement la troisième dérivée ordinaire au point intérieur ; il permet le facteur1/6, contrairement à la borne prudente `taylor_mean_remainder_bound` avec le dénominateur2! relevée dans la préparation antérieure. Aucun facteur n’est accepté avant compilation du raccord.

Pour développer le polynôme à la base0, utiliser `taylorWithinEval_succ` et `taylorWithinEval_zero`. Mathlib/Analysis/Calculus/IteratedDeriv/Defs.lean fournit `iteratedDerivWithin_eq_iteratedDeriv`, sous `UniqueDiffOn`, `ContDiffAt` et appartenance au domaine. La régularité ambiante de f en0 et `uniqueDiffOn_uIcc` permettent d’identifier les coefficients au bord de l’intervalle des paramètres. Cela ne revendique aucune dérivée à une coordonnée probabiliste nulle : tout le segment reste dans l’ouvert positif.

La norme troisième déjà compilée donne alors la cible

    |G_A(p₁)−G_A(p₀)−DG_A(p₀)[d]−D²G_A(p₀)[d,d]/2|
      ≤ (5·masse(A)/(3a³))·‖d‖³,

pour A≥0 et les deux extrémités dans les simplexes avec a≤p_ri≤1. Le passage d’une norme opératorielle emboîtée à sa valeur sur d,d,d doit être prouvé par trois applications de `le_opNorm`, puis simplifié.

## Raccords effectifs et asymptotiques

Prouver la convexité du domaine probabiliste et de ses bornes coordonnées. Raccorder ensuite les vrais maximiseurs par la localisation déjà compilée et les essais p*+q⁻²h par leur centrage et leur positivité finale. Les hypothèses de minorant central nécessaires à la localisation restent distinctes des hypothèses de singularité admises dans les limites hessiennes et les essais.

Les constantes du gradient −15/128 et de la hessienne −16/9 permettent, après contrôle du reste et changement de direction h=−135u/2048 avec u centré dans chaque mode, de retrouver la cible énergétique γ(2·dot(δ,u)−quadratic(B,u)), γ=2025/524288. Conserver explicitement les couches éventuellement non négatives et centrales, leurs marges, la convergence du paramètre naturel, des cellules normalisées et des erreurs de première couche. Cette cible et son raccord de Taylor restent ouverts jusqu’à compilation propre et rejeu. La voie polynomiale antérieure de la vraie limite D6 et du degré six est conservée.
