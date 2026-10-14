# Revue indépendante — positivité des classes et limites de puissances inverses

Date : 14 octobre 2026. Revue locale, en lecture seule des sources Lean terminales et de leurs journaux archivés. Aucune compilation n’a été relancée. Les seuls fichiers créés par cette revue sont le présent rapport et `class_positivity_inverse_power_review_inventory.json` dans ce lot.

## Verdict

Les quatre sources terminales sont cohérentes avec les énoncés annoncés et leurs signatures ne cachent ni seed de minimisation ni valeur minimale postulée. Le critère de valeur nulle des classes est bien une équivalence arithmétique sans hypothèse `0 < P` ni `s < P`; il autorise donc les classes vides, dont l’infimum étendu vaut `⊤`. Ce résultat reste distinct de G039, qui construit une période positive et établit la finitude et l’atteinte pour chacun des résidus valides.

Les limites inverses sont obtenues à partir du véritable écart entier-relaxé et des rapports de minima. Elles acceptent une constante nulle et ne divisent jamais par cet écart. Les dénominateurs des deux expressions sont strictement positifs à partir de la taille `q ≥ 1`; pour une suite divergente, cette condition est éventuelle et suffit aux limites. Je ne relève pas de contre-exemple interne aux hypothèses et conclusions de ces quatre modules. Cette revue ne constitue pas un audit complet de tous leurs modules importés, ni une conclusion de nouveauté mathématique.

## Énergie IG

Dans `formal/degree_six/DegreeSix/GeneralTensorIGEnergyPositivity.lean`, les six théorèmes couvrent la positivité de `δ·δ`, l’énergie nulle pour le profil nul, la construction d’un test positif, puis `E(B,δ,c)>0` et `E(B,δ,c)=0 ↔ δ=0`. Les hypothèses essentielles sont visibles : `m,T>0`, `B(e)≥0`, profil centré et `c>0`; la positivité stricte demande en plus `δ≠0`.

La preuve de positivité construit un potentiel centré proportionnel à `−δ`, avec facteur `a=c‖δ‖²/(Q+1)` où `Q` est l’énergie quadratique du graphe et `Q≥0`. Le dénominateur `Q+1` est strictement positif. Le test donne une valeur strictement positive sans supposer l’inversibilité du graphe, une connectivité du support, des cellules strictement positives, une énergie finie ou un potentiel maximisant. L’énergie est à valeurs étendues : la conclusion `0<E` comprend donc aussi le cas `+∞`.

## Critère nul des classes GH

Le module `formal/degree_six/DegreeSix/GeneralTensorGHClassPositivity.lean` contient treize théorèmes. Le seed `ghClassSeedProfile` est une donnée réelle : profil dans la famille centrée bornée, taille naturelle `q≥2*m*T`, congruence `q % P=s`, tenseur entier dans `integerDomain`, structure GH et égalité du profil avec le déviation centrée. La structure `ghMinimizerStructure` ne contient pas l’égalité de norme avec le minimum relaxé; le lemme `gh_structured_zero_profile_relaxed_minimizer` la déduit lorsque le profil centré est nul.

Sous `m≥2`, `T≥2`, `0<r<m`, `D≥0`, le théorème `gh_class_variational_eq_zero_iff_integer_criterion` énonce exactement :

`ghClassVariationalMinimum m T r P s D = 0 ↔ ∃ q, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q`.

`finiteGHIntegerCriterion` signifie les deux divisibilités exactes :

- `T*r ∣ finiteGHK m T r q * finiteGHA m T r q` ;
- `T*(m-r) ∣ (T-finiteGHK m T r q) * finiteGHA m T r q`.

Ni le critère ni ce théorème n’ajoutent `0<P` ou `s<P`. Si aucun `q` satisfait les conditions, aucun seed n’existe; les lemmes d’infimum vide et de positivité étendue donnent alors une valeur `⊤` ou, plus généralement, `0 < ghClassVariationalMinimum`. La formulation inclut donc les classes arithmétiques vides sans leur attribuer un minimiseur artificiel.

Le sens direct passe par l’atteinte de l’infimum lorsqu’il est égal à zéro, puis par l’équivalence de positivité de l’énergie IG. Le sens réciproque construit le tenseur naturel du profil GH et transporte une référence canonique faisable dans le noyau IG; le profil nul a alors énergie nulle. La caractérisation arithmétique utilise ensuite la nécessité des divisibilités pour une atteinte entière et leur suffisance par construction. Aucun seed, minimiseur d’énergie ou égalité des minima n’est admis comme prémisse cachée. L’hypothèse `D≥0` est toutefois nécessaire dans la réduction arithmétique, afin que le profil nul appartienne à la famille bornée.

G039 est une affirmation plus forte et séparée : `gh_global_class_variational_limit` construit `D`, une famille finie et `P>0` avant tous les résidus, puis fournit seed faisable, valeur finie atteinte et convergence pour chaque `s<P`. Il ne faut pas lire les hypothèses globales `P>0, s<P` de G039 comme des prémisses du critère nul général, ni conclure de ce dernier que les classes valides de G039 sont toutes de valeur nulle.

## Limites de puissances inverses

`formal/degree_six/DegreeSix/GeneralTensorInversePowerLimits.lean` introduit deux définitions et huit théorèmes. Avec `L=relaxedMinimum` et `M=integerMinimum`, les quantités sont `q⁴(1−(L/M)^T)` et `q^(T+4)(1/L^T−1/M^T)`. Les deux identités de factorisation exposent leurs conditions de dénominateur : `M≠0` pour la première, et `L≠0 ∧ M≠0` pour la seconde. La factorisation relative reste valable à `L=M`, donc le cas d’écart nul ne crée pas de singularité.

Le transfert générique suppose `q→∞`, `L/q→1`, `M/q→1`, une positivité éventuelle de `L` et `M`, et la limite de l’écart réellement mis à l’échelle `q³(M−L)→C`. Il en déduit les deux limites vers `T*C`. Aucun `C>0` n’est exigé, et aucun quotient par `M−L` n’apparaît. Le théorème concret pour les minima tensoriels dérive les deux rapports de premier ordre des développements G035, et la positivité éventuelle des minima du seuil `q≥1` et du fait `0<L≤M`.

Le théorème `gh_global_class_variational_inverse_power_limits` du module de conséquences obtient ensuite la limite de l’écart dans G039 pour toute suite divergente finalement de résidu `s mod P`; il passe cette preuve au transfert générique. Sa conclusion ne suppose pas une convergence d’écart ajoutée par l’utilisateur. Elle reste tensorielle et n’établit aucun pont général vers un succès causal.

Les divisions présentes dans les définitions réelles sont totales dans Lean même aux petits indices, mais les arguments de factorisation n’y sont utilisés qu’éventuellement après établissement de `0<L≤M`; les indices initiaux n’affectent pas la limite. Pour le théorème concret, `T≥2`; le transfert abstrait permet aussi `T=0`. Aucun résultat ici ne dit que `L=M` finalement. La limite des rapports `L/M→1` et la convergence de l’écart mise à l’échelle ne justifient pas cette égalité éventuelle; l’extension annoncée dans un autre module reste hors de cette revue.

## Compilation, empreintes et portée

Les JSON finaux de tentative indiquent un code retour `0`, `source_unchanged_during_compilation=true` et une empreinte de source identique à celle du fichier actif pour chacun des quatre modules. Les journaux terminaux sont vides, cohérents avec zéro avertissement. Des tentatives antérieures, conservées dans le lot, ont échoué ou émis des avertissements; le JSON d’inventaire distingue ces essais des quatre instantanés terminaux. Un contrôle textuel n’a trouvé ni `sorry`, ni `admit`, ni `axiom`, ni `unsafe` dans les quatre sources ciblées.

Le dossier Claude abstrait déjà existant, comprenant huit artefacts, est inventorié par empreintes dans le JSON séparé; sa revue Luna préexistante est conservée. Les sources du noyau IG encore en cours, l’intégration au registre/STATE, une recherche de priorité bibliographique et la revendication globale de résolution ne sont pas auditées ici. Aucune nouveauté n’est déclarée établie.
