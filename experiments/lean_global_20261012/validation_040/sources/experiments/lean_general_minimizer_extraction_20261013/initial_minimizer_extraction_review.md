# Revue initiale G037 — extraction des vrais minimiseurs

Revue statique de la portée, du plan G036 et de l’interface `GeneralTensorMinimizerExtractionData`. Aucun module n’a été compilé par cette revue; aucun vérificateur global, registre, `STATE.md`, preuve antérieure ou goal n’a été modifié.

## Baseline et objectif du lot

Le baseline G037 `experiments/lean_general_minimizer_extraction_20261013/baseline.json` a pour SHA-256 `594aa0289047fcb50c90636dee6a13675329dbe97089ba79a9a5cd5c5351e97c`; son instantané `registry_before.json` a pour SHA-256 `839299226220706b14b31afa7bca54694390623722f7c8cd1eba82cb9d34c27e`. Il référence G036 (`081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9`), avec 735 entrées antérieures, 395 modules et 2538 déclarations auditées conservés, 24 artefacts manuscrits et 110 artefacts de vérification préservés. Le baseline consigne le goal actif, `goal_complete=false` et aucune publication externe.

La cible annoncée est une extraction sous-suite depuis toute suite divergente de vrais minimiseurs naturels de masse `m*q+r`, puis la borne inférieure IG sur le cluster extrait. Elle ne demande ni l’existence d’une limite complète par classe ni la fermeture intégrale de FCL-075. Le plan de référence est `experiments/lean_general_singular_liminf_20261013/notes/next_global_extraction_plan.md`.

## Contrat mathématique et quantificateurs

Pour un format fixé `m,T≥2`, `0<r<m`, prendre `q : ℕ → ℕ` avec `Tendsto q atTop atTop` et une suite arbitraire `A : ℕ → IntegerTensor m T` telle que, éventuellement, chaque `A n` appartient au domaine entier de masse `m*q n+r` et atteint le vrai minimum. Aucune orientation `high`, aucun profil `δ`, aucun tenseur limite `B` et aucune valeur de cluster ne sont fournis en hypothèse. Les hypothèses éventuelles suffisent, car le filtre `atTop` ignore les premiers indices.

Le terminal visé doit construire des constantes `C,D≥0`, une orientation `high : Fin T → Fin m → Bool` fixe sur la sous-suite (mais choisie séparément dans chaque mode), un profil `δ` fixe appartenant à la famille finie G034, un tenseur limite `B`, une valeur réelle `L` et `φ : ℕ → ℕ` strictement croissante. Il doit fournir sur `φ` la structure GH exacte, l’égalité du profil centré à `δ`, les limites cellule par cellule `A (φ n)/q (φ n) → B` et la limite du gap `q(φ n)^3 (norm(real(A(φ n)))−relaxedMinimum(...)) → L`, avec `0≤L≤C`. La divergence `q(φ n)→∞` suit de `hq.comp hφ.tendsto_atTop`; l’exposer explicitement peut simplifier la composition avec G036.

Les deux bornes compactes ont des sources distinctes. La constante `C` vient de la borne inverse-cubique uniforme de G033 : `0≤integerMinimum−relaxedMinimum≤C/q³` pour `q≥Q`; après multiplication par `q³`, le vrai gap du minimum appartient à `[0,C]`. L’égalité `norm(real A)=integerMinimum` est nécessaire pour convertir ce gap en celui de la suite choisie. Pour chaque cellule, le domaine donne `A e≤m*q+r`; avec `r<m` et `q≥1`, cela implique `0≤(A e)/q≤2m`, sans support ou marges équilibrées. La constante `D` et la finitude de la famille de profils viennent de G034 pour tous les vrais minimiseurs assez grands, pas d’une hypothèse de profil de la suite.

La composition naturelle est de stabiliser d’abord le couple fini `(high,δ)` par G034, puis d’extraire par compacité le couple `(B,L)` sur `[0,2m]^(Fin T×Fin m×Fin T) × [0,C]`. Si `φ₀` est l’extraction du profil et `φ₁` celle de la compacité, `φ=φ₀∘φ₁` est strictement croissante; le profil et l’orientation restent exactement constants. La convergence des coordonnées vient des projections continues. L’atteinte du minimum à chaque indice peut être construite séparément par `integer_minimum_attained` et choix classique si un corollaire existentiel le requiert; il ne faut pas postuler une famille de minimiseurs sans cette justification.

## Interfaces consultées et raccord G036

La nouvelle structure `GeneralTensorMinimizerExtractionData.lean` définit `ghMinimizerStructure` (cardinalités hautes par mode, marges `q/q+1`, support sur les deux couches GH), le tenseur normalisé et le gap minimum échelonné. `ghIGLimitFeasible` réunit les contraintes fermées de `B` : cellules non négatives, masse `m`, marges unitaires, support central et degrés de couche inférieure. Cette définition ne contient pas à elle seule le centrage de `δ` ni la borne énergétique; ceux-ci doivent être dérivés par les résultats G036, sans être présentés comme postulés.

Les API déjà présentes et utiles sont `finite_gh_eventual_integer_minimizers`, `centered_layer_profile_family_finite`, `gh_limit_tensor_lower_degrees`, `gh_limit_profile_centered_of_structure`, `gh_limit_tensor_mass` et `gh_singular_ig_finite_cluster_bound`. Après extraction, la stabilité de `finiteGHK` pour `q→∞` convertit le support indexé par `finiteGHK m T r q` en support sur `layerIndex m T r`. La non-négativité et les marges de `B` viennent respectivement du domaine et des limites de marges naturelles; la masse `m` suit des marges complètes. Les degrés inférieurs sont dérivés de la limite du profil centré et de la limite GH. Le théorème de cluster G036 peut alors donner `igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ L`.

Le snapshot compilé de `GeneralTensorMinimizerExtractionData.lean` porte SHA-256 `29a39f2e720ee840aad062d58c82c55af959ccf74636c16f0ab199a8a46eec1d`, identique au module source actif au moment de la lecture. Son JSON d’essai indique `returncode=0`, source inchangée et journal vide; aucune recompilation n’a été lancée ici. Les sources de compactness/orientation visibles pendant le développement ont été examinées comme interfaces provisoires, sans les prendre pour une validation globale G037.

## Précautions de portée

- L’orientation peut varier avant extraction et doit seulement être fixée après une sous-suite; elle reste indépendante entre les modes. N’imposer ni groupe haut identique entre modes, ni permutation canonique.
- Ne pas exiger que les deux couches GH soient non vides : le cas de reste supérieur nul est inclus.
- `q→∞` rend les dénominateurs positifs éventuellement; la définition du quotient ne doit pas introduire une hypothèse `q≥1` sur les premiers indices.
- La compacité donne au moins une sous-suite avec un cluster fini `L∈[0,C]`; elle ne prouve pas que tous les clusters sont égaux, ni une limite complète, ni à elle seule un liminf global. Les graines par classe, le transport général, la régularisation, l’atteinte et la borne supérieure restent des obligations séparées.
- La famille de profils centrés finie de G034 est uniforme en `q`, mais n’est pas l’ensemble des profils effectivement réalisables dans chaque classe de congruence. Ne pas la décrire comme une classification exacte ou une réalisation CP.

Conclusion initiale : le plan d’extraction est mathématiquement cohérent dans sa portée sous-suite. Les interfaces nécessaires séparent proprement stabilisation finie du profil, compacité de `B,L` et raccord énergétique G036. La clôture de FCL-075 intégral et le goal restent ouverts.
