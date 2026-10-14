# Portée — limite du test d'amplitude brut

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorAmplitudeRawLimit.lean`.
SHA-256 de la source compilée : `ae3a78457fc783c07b7d2820fcfd7bf6cd00676f5f764fbab0d671bd3e3d9bb1`.

Le lemme `amplitude_raw_gain_exact` développe exactement le gain du test brut au pas `amplitudeTestStep q=1/q²`, sous le seul centrage pondéré `∑ᵢ yₜᵢ^T wₜᵢ=0` pour chaque mode. Il sépare le produit linéaire avec le résiduel d'amplitude, le terme de paires pondéré et le reste cubique construit dans le module de produit fini. `amplitude_raw_gain_scaled_exact` donne l'identité après multiplication par `q³` pour `q>0`.

Sous `A≥0`, `y∈unitDomain`, une borne uniforme `|wₜᵢ|≤W` avec `W≥0`, et `amplitudeTestStep q·W≤1`, `amplitude_raw_remainder_bound` prouve

```text
|R_q| ≤ evaluate(A,y) · (T+1)² 4^T · (W/q²)³.
```

La positivité des poids provient de `weighted_tensor_nonnegative`. Le lemme `amplitude_eventually_bounded_of_pointwise` construit un tel `W` à partir de la convergence ponctuelle sur l'ensemble fini des modes et labels. `amplitude_raw_scaled_remainder_tends_zero` utilise en plus `q→∞` et `evaluate(A,y)/q→value` pour prouver la vraie limite `q³ R_q→0` ; aucune borne de Taylor n'est postulée.

Le théorème terminal `amplitude_raw_scaled_limit`, pour un filtre quelconque, suppose explicitement :

- `q→∞`, `A≥0` et `y∈unitDomain` finalement ;
- le centrage pondéré ci-dessus finalement ;
- `weightedTensor(A,y)/q→D` cellule par cellule ;
- `q·amplitudeResidualGeneral(A,y,evaluate(A,y))→g` coordonnée par coordonnée ;
- `w→u` coordonnée par coordonnée et `evaluate(A,y)/q→value`.

Il conclut la limite réelle

```text
q³ [evaluate(A,rawAmplitudeTestGeneral(q,y,w))−evaluate(A,y)]
  → amplitudeDotGeneral(g,u)+amplitudePairGeneral(D,u).
```

Les hypothèses de convergence sont des données explicites du théorème, pas des conclusions cachées de G035. Aucune connexité du support, borne inférieure cellule par cellule, stationnarité GH, normalisation du test ou formule de liminf tensoriel général n'est déduite dans ce module. Le test normalisé et son transfert sont un autre module du lot.

Compilation : onze tentatives `raw_attempt_*` archivées avec copie de source, journal et JSON. Dernière tentative : code 0, journal vide, source inchangée durant la compilation, `-j2`, timeout 540 secondes, verrou partagé. Aucun `sorry`, `admit`, axiome nouveau ou `native_decide`. Aucun fichier gelé G035, registre, STATE ou goal modifié par ce lot.
