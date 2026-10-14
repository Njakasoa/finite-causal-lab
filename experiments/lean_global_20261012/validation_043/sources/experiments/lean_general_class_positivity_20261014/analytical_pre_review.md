# Pré-revue analytique indépendante — énergie IG et limites de classe

Date : 14 octobre 2026. Revue en lecture seule des définitions locales, du jalon G039 et des tentatives du lot. Aucun fichier Lean ou script n’a été compilé ou modifié par cette revue. Le lot indique que `GeneralTensorIGEnergyPositivity.lean` est déjà compilé ; les nouveaux raccords restent à vérifier par compilation avant toute intégration.

## Positivité stricte de l’énergie

La proposition est correcte sous les hypothèses affichées : `m > 0`, `T > 0`, `B_e ≥ 0` pour toute cellule, profil centré δ, et `c > 0`. Dans les coordonnées d’amplitude, posez `S = ⟨δ,δ⟩ > 0`, `Q = Q_B(δ) ≥ 0` et `a = cS/(Q+1) > 0`. Le test `u = -aδ` reste centré et donne

\[
J(u)=\frac{acS-a^2Q/2}{m}
     =\frac{a^2(1+Q/2)}{m}>0,
\]

car `a(Q+1) = cS`. Le supremum étendu est donc strictement positif, qu’il soit fini ou égal à `+∞`. Pour `δ = 0`, chaque terme objectif est non positif par `Q_B(u) ≥ 0`, tandis que le test nul vaut zéro ; l’énergie vaut exactement zéro. On obtient ainsi l’équivalence annoncée sans hypothèse de connexité, de cellules strictement positives, d’inversibilité, ni de finitude.

Les hypothèses de signe comptent. Si `c = 0`, l’énergie est zéro pour tout δ lorsque `B ≥ 0`, donc l’équivalence échoue. Si l’on retire `B ≥ 0`, un poids négatif peut rendre `Q_B(u) < 0` et l’énergie du profil nul positive ou infinie. Enfin, énergie strictement positive ne signifie pas énergie finie : `B = 0`, `δ ≠ 0` centrée et `c > 0` donne une direction linéaire non bornée.

Le coefficient réellement utilisé par les minima GH est admissible : `scalar_root_slope_pos` donne `c > 0` lorsque `m,T ≥ 2` et `0 < r < m`. Une graine de classe doit toutefois fournir le centrage exact de δ. Il ne faut pas le déduire de la seule appartenance à `centeredLayerProfileFamily` : cette famille est construite comme l’image de numérateurs entiers bornés. Le centrage vient du témoin naturel de `ghClassSeedProfile`, de ses marges et de son support sur les deux couches adjacentes, qui fixent la masse de la couche inférieure à `finiteGHA`; appliquer ensuite `centered_layer_deviation_sum_zero`.

## Minimum variationnel nul dans une classe

Pour `m,T ≥ 2`, `0 < r < m`, une période `P > 0` et un résidu `s < P`, le critère proposé est correct si « vraie graine de profil nul » signifie `ghClassSeedProfile ... high (fun _ _ => 0)` avec le témoin naturel prévu par cette définition.

* Si une telle graine existe, `gh_class_seed_high_sizes` donne le nombre de labels hauts par mode. La construction canonique orientée fournit alors un `B₀` dans la fibre IG. L’énergie du profil nul est zéro ; la non-négativité de l’infimum donne un minimum de classe nul.
* Réciproquement, l’atteinte et la finitude du minimum G037/G039 fournissent un vrai couple ensemencé `(high,δ)` et un `B` faisable dont l’énergie égale le minimum. La structure de la graine donne le centrage, la faisabilité donne `B ≥ 0`, et la pente scalaire est positive. Si le minimum vaut zéro, le lemme de positivité force alors `δ = 0`.

L’atteinte est indispensable à cette implication à partir d’un infimum nul ; la positivité point par point seule ne suffit pas. La référence canonique est nécessaire pour la direction directe afin de ne pas traiter artificiellement les fibres vides. G039 garantit déjà une classe réellement ensemencée, un minimum fini et atteint pour chacun des résidus admissibles. L’équivalence elle-même reste une conséquence analytique tant qu’elle n’est pas compilée.

## Transfert des déficits inverse-puissance

Écrivons `λ_q = relaxedMinimum(m,T,q,r)`, `M_q = integerMinimum(m,T,q,r)` et `G_q = q³(M_q−λ_q)`. G032 fournit, pour `q ≥ 1`, `q < λ_q ≤ M_q`, ainsi que les bornes d’ordre `q⁻⁴` et `q⁻(T+4)` sous l’hypothèse de gap `M_q−λ_q ≤ C/q³`, avec `C ≥ 0`. G035/G039 fournit en plus les rapports `λ_q/q → 1`, `M_q/q → 1`, et, le long de toute suite divergente finalement dans le résidu `s mod P`, `G_q → C_s ≥ 0`.

Les factorisations du brouillon `GeneralTensorInversePowerLimits` sont exactes, avec dénominateurs positifs :

\[
q^4\bigl(1-(\lambda_q/M_q)^T\bigr)
=G_q\,(q/M_q)\sum_{j=0}^{T-1}(\lambda_q/M_q)^j,
\]
\[
q^{T+4}(\lambda_q^{-T}-M_q^{-T})
=(q/\lambda_q)^T\,q^4\bigl(1-(\lambda_q/M_q)^T\bigr).
\]

À `T` fixé, les facteurs multiplicatifs tendent respectivement vers `1` et `T`, puis vers `1`, donc les deux limites valent `T C_s`. La preuve ne divise pas par `M_q−λ_q` et couvre sans changement le cas `C_s = 0`, y compris `M_q = λ_q`. G032 seul ne donne que des majorations : la convergence et la constante `T C_s` nécessitent le raccord au vrai écart de classe de G039. Le résultat est tensoriel ; aucune identité de succès causal n’en découle sans le pont causal général.

## Verdict

Je ne trouve pas de contre-exemple aux trois affirmations sous ces hypothèses et quantificateurs. Les points de vigilance sont la dérivation du centrage depuis une vraie graine, l’utilisation explicite de l’atteinte et de la fibre canonique pour le critère de classe, et les dénominateurs positifs pour le transfert inverse-puissance. Cette pré-revue analytique ne remplace pas la compilation Lean des nouveaux lemmes ni leur audit de dépendances.
