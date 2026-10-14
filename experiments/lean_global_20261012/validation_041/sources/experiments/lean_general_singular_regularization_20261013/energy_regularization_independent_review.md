# Revue indépendante — mélange et énergie IG singulière

Date : 13 octobre 2026. Cette revue porte sur les quatre modules Lean stabilisés `GeneralTensorIGFeasibleMix`, `GeneralTensorIGEnergyDomination`, `GeneralTensorIGSingularRegularization` et `GeneralTensorExceptionalKernelCounterexample`. Les sources actives ont été comparées aux derniers rapports d'essai rc0; les quatre rapportent `source_unchanged_during_compilation = true`, leurs SHA correspondent aux sources actives, et leurs journaux sont vides. Aucune compilation n'a été lancée pour cette revue.

## Énoncés revus

Dans les coordonnées physiques, l'objectif formalisé est

```text
J_{B,δ,c}(x) = -(c/T) · amplitudeDotGeneral(δ,x)
                 - (m/(2T²)) · amplitudeGraphGeneral(B,x),
Φ(B,δ,c) = sup { J_{B,δ,c}(x) : amplitudeCenteredGeneral(x) } ∈ EReal.
```

La forme de graphe est le demi-total ordonné des coûts de paires; chaque coût est une somme de carrés. Ainsi `amplitude_graph_nonneg` donne `Q_B₀(x) ≥ 0` si `B₀ ≥ 0` cellule par cellule. La linéarité et `amplitude_graph_mix` donnent exactement

```text
Q_{(1-η)B+ηB₀}(x) = (1-η)Q_B(x) + ηQ_{B₀}(x).
```

Les constantes de l'objectif physique sont cohérentes : pour `a > 0`, la partie linéaire vérifie `dot(δ,a*x)=a dot(δ,x)` et la forme quadratique `Q_B(a*x)=a²Q_B(x)`. L'hypothèse ponctuelle `a Q_B(x) ≤ Q_C(x)` implique donc exactement

```text
J_C(x) ≤ J_B(a*x)/a.
```

L'homothétie préserve le sous-espace des tests centrés. Sous un majorant réel explicite `Φ(B,δ,c) ≤ L`, `ig_energy_quadratic_domination_bound` conclut `Φ(C,δ,c) ≤ L/a`; la preuve ne divise pas une valeur `EReal` par `a`. Pour le mélange, `a = 1−η > 0` et `Q_B₀ ≥ 0` fournissent le majorant exact `L/(1−η)`. Les hypothèses `m > 0` et `T > 0` écartent les dénominateurs nuls.

Lorsque `η → 0`, la convergence coordonnée du mélange et la semi-continuité inférieure du supremum donnent la borne inférieure de limite. Si `Φ(B,δ,c) = L ∈ ℝ`, l'inégalité `Φ(B_η,δ,c) ≤ L/(1−η)`, valable éventuellement lorsque `0 ≤ η < 1`, donne la borne supérieure et donc la convergence vers `L`. Si l'énergie vaut `+∞`, la semi-continuité seule donne convergence vers `+∞`. Le cas inférieur `−∞` est exclu par le test nul, pour `m,T > 0`. Le résultat `gh_ig_feasible_regularization` ajoute la faisabilité éventuelle dans une même fibre fermée, avec mêmes `high`, `r`, `m`, `T`, et référence `B₀` faisable.

Ces résultats n'exigent ni connexité, ni inversibilité, ni coercivité, ni atteinte du supremum. La portée est l'énergie étendue du problème réel : aucune approximation rationnelle, graine entière de récupération, convergence de minimum entier, ni `limsup` n'en découle.

## Contre-exemple exceptionnel

`exceptional_finiteness_counterexample` construit exactement le cas `T=2,m=4,r=2,q=16`. `A16_domain`, `A16_structure` et `A16_profile` donnent un témoin naturel GH structuré dont le profil est `δ`; le module ne prétend pas que ce témoin minimise la norme. Le couplage réel `B` est cellule-par-cellule non négatif et IG-faisable. La pente réelle calculée est `scalarRootSlope 4 2 2 = 1/2`. Un test centré `x` satisfait `amplitudeDotGeneral δ x = -2` et `Q_B(x)=0`, d'où une valeur objective arbitrairement grande en multipliant `x`, et donc énergie `+∞`. Le module distingue aussi `componentKernel` de `uniformHighContrast`; `componentKernel` est centré, de coût nul pour ce `B`, et orthogonal à `δ`. Ces conclusions portent sur le couplage singulier construit et ne formalisent pas à elles seules le noyau du `B₀` canonique.

Le raccord au `B₀` canonique relève du module séparé `GeneralTensorExceptionalCanonicalKernel`; ne pas attribuer ses conclusions à ce contre-exemple seul. Pour `T=2,m=2r`, le support canonique est lui-même déconnecté : le mélange avec `B₀` ne prouve pas en général coercivité ou finitude, particulièrement si seul un noyau grossier a été testé. Une finitude réelle exige que la partie linéaire s'annule sur tout le noyau de la forme quadratique concernée.

## Portée et statut

Les quatre preuves examinées justifient le résultat de régularisation dans les hypothèses décrites. La faisabilité convexe est conditionnelle à deux points du même sous-ensemble IG; la borne d'énergie suppose une référence non négative et un majorant réel lorsque le point de départ a une énergie finie. Le résultat exceptionnel est un témoin exact, pas un théorème sur tous `q`, pas une séquence de minimiseurs et pas un contre-exemple à la possibilité d'une finitude sur une autre composante/classe.

L'orientation fixe et le transport sous permutations indépendantes doivent préserver toutes les contraintes et les profils; ils ne créent pas de graine pour un profil abstrait sans témoin entier structuré. Aucune des preuves ici ne clôt le `limsup`/la limite IG générale, la récupération universelle, les conséquences causales de FCL-073 ou la classe complète de FCL-075. Le goal intégral, FCL-073 et FCL-075 restent ouverts; aucune nouveauté bibliographique n'est revendiquée.

## Empreintes vérifiées

| Module | SHA source active | Essai final rc0 aligné |
|---|---|---|
| `GeneralTensorIGFeasibleMix` | `4ae0233c6e90be7908582bbbb2f2239e872a5d8bbf980028e866518d5a67596d` | `feasible_mix_attempt_1791922962360658456_DegreeSix_GeneralTensorIGFeasibleMix.json`, journal vide |
| `GeneralTensorIGSingularRegularization` | `9c715badbfce8e69b995bf9f0832a60bf8ab8a1e18c99b529c1eedd635e9729d` | `singular_regularization_attempt_1791923286235345497_DegreeSix_GeneralTensorIGSingularRegularization.json`, journal vide |
| `GeneralTensorIGEnergyDomination` | `e3cf1a5f016bd6839e1e96c98f760b33987d50ea9e0ba06425da14a1e7c1f37d` | `domination_attempt_1791922713553315817_DegreeSix_GeneralTensorIGEnergyDomination.json`, journal vide |
| `GeneralTensorExceptionalKernelCounterexample` | `1a7db09b8e4b87fcaa68a5ed096e77e1c3ce53bed1db1406f84c9a54338b1b78` | `exceptional_kernel_attempt_1791922876914675518_DegreeSix_GeneralTensorExceptionalKernelCounterexample.json`, journal vide |
