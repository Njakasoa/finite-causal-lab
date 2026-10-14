# Contre-revue analytique Sol — proposition abstraite de limsup singulier

13 octobre 2026. Lecture de `response.md` §§1–5, des définitions Lean G034–G037 pertinentes et du témoin rationnel archivé dans ce lot. La consultation Claude s'est terminée (`TERMINAL_OK`, un tour, 778,081 s, outils désactivés) ; sa réponse est un **plan analytique**, non une preuve Lean, un certificat global ou un audit d'antériorité. G037 et le manuscrit 0.14 n'en dépendent pas.

## Résultat de la contre-revue

La phrase du §4 « tout B admissible est déconnecté, ⟨δ,x_K⟩=0, donc Φ(B,δ)<∞ » est **fausse**. L'orthogonalité au vecteur séparant les deux composantes de `B0` ne contrôle pas les composantes supplémentaires d'un couplage admissible `B`.

Témoin exact : `T=2`, `m=4`, `r=2`, les deux premières étiquettes étant hautes dans chaque mode. Prendre `B_HL=B_LH=I₂` et les autres blocs nuls. Toutes les marges valent 1, la masse vaut 4 et chaque degré de couche inférieure vaut 1 : `B` appartient donc à la fibre IG exceptionnelle. Pour tout `q≥16`, le tenseur naturel à lignes

```text
[0, 0, q,   1]
[0, 2, 0, q-1]
[q, 0, 0,   0]
[1,q-1,0,   0]
```

a les marges prescrites `q+1/q`, les seules couches 1 et 2, et le profil GH inférieur `δ=(1,-1,0,0)` dans chacun des deux modes. Il ne s'agit **pas** d'un minimiseur postulé ou prouvé. Le test centré `x₀=(-1,1,0,0)`, `x₁=(0,0,-1,1)` est constant sur chacune des quatre arêtes de `B`, donc `Q_B(x)=0`. Pourtant `⟨δ,x⟩=-2` et `⟨δ,τ*⟩=0`. Comme `c=1/2`, l'objectif de Claude vaut `J_B(n x)=n/2` pour tout `n≥0`, d'où `Φ(B,δ)=+∞`. Le script `check_exceptional_kernel_counterexample.py` et `exceptional_kernel_counterexample.json` vérifient en fractions rationnelles les instances `q=16,17,100,1000000` et l'identité algébrique ; la quantification universelle en `q` n'est pas formalisée en Lean. Il faut retirer le corollaire universel de finitude ou imposer l'orthogonalité de `δ` au **noyau entier** de `Q_B`. La branche optimale exceptionnelle avec `δ=0` et `M_q=λ_q` ne dépend pas de la phrase fautive.

## Arguments réutilisables sous obligations explicites

Le raccord GH du §1 utilise la bonne convention **finie** des degrés : `ghLowerLayerDegree` contient `finiteGHK` et `finiteGHA`, et `centeredLayerDeviation` soustrait cette valeur complète. `gh_amplitude_residual_exact` prouve déjà la forme exacte du résidu avec le même profil. L'alerte A1 de Claude est donc un test de cohérence utile, pas une correction de nos définitions. L'orthogonalité à `τ*` doit être dérivée pour les profils effectivement issus d'un tenseur structuré ; elle n'est pas vraie par définition pour chaque point de la sur-famille finie de réseau.

L'identité du défaut, l'inégalité AM–GM par paire et l'argument des chemins rendent plausible une localisation `O(q⁻²)` de **tout point du sur-niveau** quand le support de `B` est connexe et `A_q-qB` borné. Cette méthode autorise les points de bord et ne suppose pas la stationnarité d'un maximiseur. Le centrage exact est selon `π=y_q^T` ; le passage au sous-espace uniformément centré `U` réclame l'estimation indiquée, jamais une égalité. La proposition donne des constantes intermédiaires, mais `q_Z` provient seulement d'une convergence qualitative, `C_err` et `C_lin` ne sont pas écrits et la preuve du défaut cubique reste à vérifier formellement. Sa borne n'est donc pas encore une inégalité entièrement effective ni compilée.

La régularisation est algébriquement correcte pour `0≤η<1` : `Q_{(1−η)B+ηB0}≥(1−η)Q_B` implique la domination ponctuelle de `J` après homothétie. Pour `Φ(B,δ)<∞`, cette domination et la semi-continuité inférieure donnent `Φ(B_η,δ)→Φ(B,δ)`, sans pseudo-inverse. Pour `Φ=+∞`, seule la semi-continuité fournit la divergence en sens étendu ; on ne doit pas diviser l'infini. L'approximation rationnelle du §3 est valable sur le **système affine rationnel exact** des marges, degrés et zéros imposés, avec `B0` rationnel ; un arrondi cellule par cellule ne conserverait pas ces équations. La domination cellule par cellule après mélange positif est la raison du contrôle énergétique.

La connexité de `B0` hors `T=2,m=2r` repose sur un support de couches explicite, et la coercivité de `Q_B` sur `U` équivaut bien à la connexité pour un tenseur à marges unitaires. À l'exception, `B0` a deux composantes, tandis que le témoin ci-dessus en a quatre : c'est précisément l'écart négligé. Dans le recovery du §5, la formule avec `n mod M` préserve formellement les marges et le profil si `H=P B0` et `K=PM B` sont **naturels**, si la graine a la même orientation, et si le support/couche de chaque terme est correct. Elle donne un offset borné, plus fort que la seule convergence `A_q/q→B`. Le transport des orientations et la densité affine doivent être prouvés avant un énoncé terminal. La famille `Δ(𝒬)` définie au §5 par toutes les graines structurées n'est pas la famille finie uniforme `D` de G037 ; son minimum et l'existence d'un profil optimal exigent une preuve supplémentaire de compacité ou de sous-niveaux finis, sans supposer que toutes les graines minimisent.

En conséquence, cette réponse suggère une route de **limsup pour périodes suffisantes** après correction du cas exceptionnel et formalisation des lemmes de localisation, régularisation, densité, transport et recovery. Elle n'établit ni limsup Lean, ni limite complète par classe, ni période minimale, ni raccord causal général. Le seul résultat expérimental ajouté ici est le contrôle rationnel exact du contre-exemple affiché ; il ne remplace pas un théorème Lean universel.
