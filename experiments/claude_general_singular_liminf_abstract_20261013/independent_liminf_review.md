# Contre-revue indépendante — minoration variationnelle abstraite

**Portée.** Relecture mathématique de la Partie A, §§1–8, de `response.md`, à partir des seules hypothèses du `prompt.txt`. Ce document vérifie les identités, normalisations et constantes de la preuve candidate. Il ne formalise rien dans Lean et n’est pas une preuve compilée. La réponse examinée a le SHA-256 `479f11a3fbe02e1b475b7afd6a308a5a92d5f61d588467882a7631e3a448da3e`.

**Avis.** La construction normalisée et la minoration des valeurs d’adhérence finies sont correctes sous les hypothèses abstraites données. Les constantes `K_T` et `G_T` annoncées suffisent. La caractérisation supplémentaire de `S*=+∞` au §7 a un cas de dimension manquant : lorsque `K^⊥={0}`, la sphère de `K^⊥` est vide et on ne peut pas y définir `α`. Ce défaut n’affecte ni la construction des tests ni le théorème central de minoration. Il se corrige par un cas séparé.

## Hypothèses et §0

Le domaine `D={x≥0 : ∑ᵢ x(t,i)^T=1 pour chaque t}` est compact en dimension finie : chaque coordonnée est dans `[0,1]`, et les contraintes sont fermées. Comme `F_A` est continue, `ν(A)` est bien atteint.

Des limites `A_n/q_n→B` et `y_n(t,i)→m^{-1/T}` on obtient terme à terme `W_n(e)/q_n→B_e/m`. En sommant sur `e`, `λ_n/q_n→(∑ₑB_e)/m`. La remarque de cohérence du texte doit expliciter son usage des prémisses : `q_nR_n` borné implique `R_n/q_n→0`; avec la prémisse `λ_n/q_n→1` et `y_n(t,i)^T→1/m`, la définition de `R_n` donne alors les marges `∑_{e_t=i} B_e=1`. Réciproquement, les marges unitaires et la limite de `W_n/q_n` redonnent `λ_n/q_n→1`. Ces deux assertions étant aussi des hypothèses du prompt, elles sont redondantes entre elles compte tenu des autres limites; il ne faut pas les présenter comme déduites conjointement de `q_nR_n` sans mentionner cette dépendance.

## §1 — Test et normalisation

Pour chaque mode, `∑ᵢ y_n(t,i)^T w_n(t,i)=0` exactement, car `∑ᵢy_n(t,i)^T=1`. Comme `y_n(t,i)^T→1/m` et `u` est centré, le terme retranché dans `w_n` tend vers zéro, donc `w_n→u`. La borne `‖w_n‖∞≤2‖u‖∞` donne `η_n≤2‖u‖∞q_n^{-2}`. Pour tout `n` assez grand tel que `q_n²≥2^{T+1}‖u‖∞`, on a `η_n≤2^{-T}≤1/4`; ainsi `1+a_n>0`, `raw_n>0`, `N_n(t)>0`, et la division par `N_n(t)` impose exactement `∑ᵢx_n(t,i)^T=1`. Poser `x_n=y_n` avant ce seuil traite proprement les indices initiaux. La preuve ne requiert que la positivité stricte déjà donnée pour `y_n`.

## §2 — Produit fini du numérateur

L’expansion par sous-ensembles est une identité exacte. Si `|α_t|≤η≤1`, le reste de degré au moins trois est borné par `∑_{k≥3} binom(T,k)η^k≤2^Tη³`; il est nul pour `T=2`. La borne `|∏(1+α_t)-1|≤2^Tη` suit de la même expansion.

La sommation par fibres est exacte. Avec `R_n(t,i)=∑_{e_t=i}W_n(e)-λ_n y_n(t,i)^T`, l’ordre un vaut `ε_n∑w_nR_n`, car sa partie `λ_n∑y_n^Tw_n` s’annule exactement. L’ordre deux est bien `ε_n²M_n`, avec les paires de modes distinctes. On obtient donc l’identité affichée pour `P_n`, ainsi que `|P_n-λ_n|≤2^Tηλ_n`, puisque `W_n≥0` et `∑ₑW_n=λ_n`.

## §3 — Normaliseur et bornes élémentaires

Le binôme donne `N_n(t)^T=1+d_t`: le terme linéaire disparaît par le centrage transformé, `0≤ε_n²σ_n(t)≤η²`, et le reste d’ordre au moins trois est au plus `2^Tη³`. Il en résulte `|d_t|≤2^Tη²≤2^{-T}≤1/4`.

Le lemme sur la racine est valide pour `N>0` et `|d|≤1/4`. En posant `S=∑_{j<T}N^j`, l’identité géométrique `(N-1)S=d` et `S≥1` donnent `|N-1|≤|d|`. De plus

`T-S=-(N-1)∑_{j=1}^{T-1}∑_{k<j}N^k`,

et `N^k≤5/4`, d’où `|T-S|≤(5/8)T(T-1)|d|` puis `|N-1-d/T|≤(5/8)(T-1)d²`. L’identité `1/N=1-(N-1)+(N-1)²/N`, avec `N≥3/4`, donne la borne `|1/N-1+d/T|≤((5/8)(T-1)+4/3)d²≤(T+1)d²` pour `T≥2`.

La décomposition `1/N_n(t)=1-((T-1)/2)ε_n²σ_n(t)+κ_t` est donc correcte. Les majorants

`|κ_t|≤(T+2)2^Tη³`,

`β≤2(T+1)η²≤1`,

et

`|θ_n|≤K_Tη³`, `K_T=T(T+2)2^T+4(T+1)^2`,

suivent de `2^Tη≤1`, de la somme finie des erreurs `κ_t` et de la borne de produit perturbé `2^Tβ²`. Ils sont valables pour `T≥2`; le cas `T=2` a bien `τ_t=0` et une erreur de radical d’ordre `η⁴`.

## §4 — Assemblage et reste

En multipliant `P_n` et `D_n`, l’identité exacte du texte est cohérente : le terme principal `-λ_nε_n²Σ_n` et le crochet regroupent bien `P_n(-ε_n²Σ_n+θ_n)` sans terme manquant. Avec `η≤1`, les bornes précédentes donnent

`G_T=2^T+K_T+2^T(T²/2+K_T)`

et `|E_n|≤G_Tq_n³λ_nη³`. En remplaçant `η≤2‖u‖∞q_n^{-2}`, on retrouve

`|E_n|≤8G_T‖u‖∞³(λ_n/q_n)q_n^{-2}→0`.

La multiplication par `q_n³` produit exactement les trois termes limites de la réponse : `∑w_n·q_nR_n`, le terme de paires pondéré par `W_n/q_n`, et le terme de normalisation `-(λ_n/q_n)((T-1)/2)∑y_n^Tw_n²`.

## §§5–6 — Limite et horizon `T=2`

Les sommes sont finies. Les limites données impliquent `w_n→u`, `q_nR_n→-cδ/m`, `W_n/q_n→B/m`, `y_n^T→1/m` et `λ_n/q_n→1`. Le terme du normaliseur tend donc vers `-(T-1)/(2m)∑u(t,i)²`.

En développant les carrés dans `Q_B`, chaque terme `u(t,i)²` apparaît `T-1` fois, pondéré par la marge unitaire `∑_{e_t=i}B_e=1`. Ainsi

`Q_B(u)=(T-1)∑_{t,i}u(t,i)²-2∑ₑB_e∑_{s<t}u(s,e_s)u(t,e_t)`,

ce qui identifie exactement la limite à `-cδ·u/m-Q_B(u)/(2m)`. Cela n’utilise ni connexité de `B` ni positivité stricte de ses cellules.

Pour `T=2`, la queue du produit de degré au moins trois est vide, et le binôme du normaliseur est exact au degré deux. Les expressions de `Q_B` se réduisent bien à `∑ₑB_e(u(1,e₁)-u(2,e₂))²`; le coefficient `1/2` est celui de la formule générale.

## §7 — Minoration et portée de la caractérisation

Pour chaque test centré fixé `u`, `ν(A_n)≥F_{A_n}(x_n)` et la convergence prouvée donnent, le long de toute sous-suite convergeant vers une valeur finie `ℓ`, `ℓ≥Φ(u)`. En prenant le supremum sur `u`, on obtient exactement `ℓ≥S*`, sans supposer que `S*` est atteint. Si `S*=+∞`, pour chaque `M` on choisit un test avec `Φ(u)>M+1`; sa suite de tests implique que `q_n³(ν(A_n)-λ_n)>M` finalement. Donc cette suite tend vers `+∞`, et les conséquences énumérées dans la réponse suivent.

La caractérisation optionnelle `S*=+∞` ssi il existe `u₀∈K` avec `δ·u₀≠0` est correcte, mais la preuve écrite omet le cas `K^⊥={0}`. Réparation : si `K^⊥≠{0}`, la sphère unité de `K^⊥` est compacte et `Q_B` y est strictement positive, donc son minimum `α` existe et est `>0`; la borne quadratique donnée prouve la finitude lorsque `δ` annule `K`. Si `K^⊥={0}`, alors `K=H`; sous la même hypothèse `δ|_K=0`, on a `δ·u=0` et `Q_B(u)=0` pour tout `u∈H`, donc `Φ(u)=0` et `S*=0`. Le sens direct par homothétie d’un élément de `K` avec `δ·u₀≠0` reste valide.

Ce théorème est une borne inférieure sur les valeurs d’adhérence finies. Quand `S*<∞`, il ne fournit pas de borne supérieure ni ne prouve une limite complète de la suite. Il ne démontre donc pas à lui seul un résultat de limite énergétique IG ou une clôture plus large du problème.

## §8 — Facteur de normalisation

L’application `v↦u=(m/T)v` est une bijection sur l’espace des tests centrés. La linéarité donne `-cδ·u/m=-cδ·v/T`, et l’homogénéité quadratique donne `-Q_B(u)/(2m)=-mQ_B(v)/(2T²)`. La normalisation annoncée est exacte.

## Conclusion de la contre-revue

La preuve des tests normalisés, de leur expansion explicite et du théorème de minoration est mathématiquement solide sous les données du prompt. À corriger dans la rédaction de la caractérisation du §7 : isoler `K^⊥={0}` avant d’introduire `α`. Dans §0, préciser que la redondance des limites masse/marges utilise l’une des deux prémisses explicites pour établir l’autre. La partie B reste une architecture suggérée, non compilée. Cette revue n’établit aucune borne supérieure, limite complète ou résultat IG plus général.
