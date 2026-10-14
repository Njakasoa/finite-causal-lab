# Audit de portée du goal FCL-073 / FCL-075 — Sol

Date : 14 octobre 2026. Audit documentaire en lecture seule, sans nouvelle preuve, compilation, consultation Claude ni rejeu. Seul ce rapport est écrit. Les références ci-dessous désignent les sources Lean inspectées et les reçus existants ; le présent audit n'est pas une nouvelle validation Lean.

**Conclusion : je ne trouve pas d'obligation mathématique indispensable encore manquante dans les statements originaux de FCL-073 et FCL-075, sous leur contrat fixé.** Les bornes et profils de FCL-073, l'expansion scalaire, la limite IG générale par classe, les supports singuliers, la récupération suffisante au limsup et les conséquences opérationnelles sont effectivement couverts par G034–G042. Les variantes T=0/1, autres interfaces et mémoire privée mise à jour ne doivent pas maintenir ce périmètre original ouvert. Si la clôture veut en plus identifier explicitement les constantes de classe générales à la constante historique D6, un petit corollaire par unicité des limites reste à empaqueter dans Lean ; il ne demande pas le dictionnaire complet des énergies et profils.

## 1. Périmètre original retenu

Le goal transmis est : « achever FCL-073 : bornes uniformes de degrés de tous minimiseurs entiers, famille finie de profils centrés avec développement scalaire ; poursuivre FCL-075 : limite IG générale par classe y compris singulier/récupération/raccords D6-général-opérationnels nécessaires ».

Les champs `statement` et `hypotheses` de `reports/claims.json`, entrées **FCL-073** et **FCL-075**, concordent avec `proofs/eventual_integer_structure.md`, corollaires **ES.3–ES.4**, et `proofs/integer_gap_limit.md`, **IG.1–IG.18**. Ils fixent **m,T≥2, 0<r<m avant q→∞**, la norme multilinéaire lT sur cellules naturelles et la relaxation GH avec marges entières. Le contrat causal original est l'interface **i+u modulo n**, un encodeur et un transducteur communs à toutes préparations et politiques adaptatives, action avant observation, horloge externe, toute mémoire persistante du simulateur comprise dans ses m états. Les probabilités optimales sont réelles, avec approximants rationnels ; l'atteinte rationnelle générale n'est pas demandée.

FCL-073 demande : degrés des deux couches uniformément proches de GH pour tous les vrais minimiseurs, famille finie de profils centrés indépendante de q, expansion `M_q=q+r/m+g²/(2Vq)+O(q⁻²)`, et déficits du vrai succès optimisé aux ordres `q⁻⁴` et `q⁻(T+4)`.

FCL-075 demande : une période explicite suffisante, une liste finie de profils effectivement ensemencés dans chaque classe, l'identification de `q³(M_q−λ_q)` au minimum de l'énergie IG étendue, son atteinte finie, le critère des classes nulles/strictes, et les deux limites opérationnelles `T C_s`. Ni période minimale, ni limite unique sans restriction de classe, ni classification des optima à petit q n'y figurent.

Les listes de statuts ajoutées plus tard dans le registre et les résumés récents de README/STATE/RESEARCH_QUESTION regroupent des questions plus larges sous « intégraux restent ouverts ». Cette étiquette générale ne constitue pas, à elle seule, la preuve qu'une conclusion du statement original manque encore.

## 2. Correspondance avec les vrais énoncés compilés

Tous les noms sans autre préfixe dans cette table appartiennent à `DegreeSix.GeneralTensor`, sauf ceux indiqués dans `DegreeSix.GeneralCausal`.

| Obligation du périmètre initial | Énoncé exact inspecté | Résultat et limites |
| --- | --- | --- |
| Tous les minimiseurs, degrés des deux couches et famille finie | `finite_gh_eventual_integer_minimizer_layer_profiles`, `GeneralTensorLayerDegreeBound.lean:570`, G034 | Un même D et Q précèdent q et **tout** A du vrai domaine atteignant `integerMinimum`. L'orientation, les marges q/q+1, le support, les masses et les deux écarts de degrés sont des conclusions. `centered_layer_profile_family_finite` donne la finitude indépendante de q ; aucune finitude des tenseurs par profil n'est affirmée. |
| Développement scalaire du vrai minimum entier | `finite_gh_eventual_integer_second_order_bound`, `GeneralTensorGHIntegerSecondOrderBound.lean:50`, G035 | Borne explicite en q⁻² autour de `scalarSecondOrderCenter`, pour tous q assez grands. Les concurrents initiaux ne sont ni centraux ni équilibrés par hypothèse. `finite_gh_integer_second_order_scaled_limit` donne aussi le coefficient limite. |
| Identification de g,V,c | `scalar_variance_fraction_formula`, `scalar_first_derivative_fraction_formula`, `scalar_root_slope_pos`, `GeneralTensorScalarParameters.lean`, G034 ; développement G035 | Les paramètres compilés correspondent à V, g et c=g/V, avec V>0 et vraie racine GH construite. |
| Vrais succès et minimax communs, interface originale | `GeneralCausal.modular_success_spectral_formula`, `modular_minimax_spectral_formula`, `modular_minimax_eq_one_sub_success`, `modular_minimax_uniform_attainment`, `GeneralCausalModularContract.lean`, G041 | Le vrai succès vaut `1/integerMinimum^T` et le vrai minimax vaut un moins cette valeur. Une machine d'état `Fin m` sert toutes préparations et toutes politiques comportementales adaptatives. L'action zéro fournit la neutralité dans l'interface modulaire originale ; cette hypothèse n'est donc pas ajoutée au contrat initial. |
| Déficits uniformes de FCL-073 | `GeneralCausal.modular_eventual_inverse_power_deficit_bounds`, `GeneralCausalAsymptoticBounds.lean:13`, G041 | Un même K,Q couvre **tous** q≥Q, sans restriction de classe, pour les vrais déficits opérationnels relatif et absolu. |
| Récupération entière suffisante pour IG | `ig_uniform_oriented_rational_recovery`, `GeneralTensorIGOrientedRecovery.lean:137`, G038 | P>0 choisi avant taille, orientation, graine et cible rationnelle ; profil exact, toutes tailles de la classe, convergence cellulaire et offset uniforme. `igCanonicalPeriod` et l'incrément naturel sont construits, pas postulés. |
| Cibles réelles et faces singulières | `gh_ig_rational_density_sequence`, `GeneralTensorIGRationalDensity.lean:92`, et `GeneralTensorIGRationalEnergy`, `GeneralTensorIGPositiveApproximation`, G039 ; régularisation G038 | Densité dans la vraie fibre, équations et zéros conservés, énergie EReal convergente, puis cibles rationnelles positives sur le support dominant. La récupération directe d'une cible irrationnelle isolée n'est pas nécessaire au limsup : cette densité et les concurrents rationnels arbitrairement proches ferment l'obligation originale. |
| Liminf, limsup et vraie limite de classe | `gh_global_class_variational_limit`, `GeneralTensorGHClassLimit.lean:200`, G039 ; `gh_global_class_asymptotics`, `GeneralTensorGHClassAsymptotics.lean:22`, G040 | D uniforme, famille finie, P commun avant toutes classes ; minimum variationnel fini, atteint, et convergence pour **toute suite divergente finalement dans la classe**. Extraction depuis les vrais minimiseurs et graines effectives sont dérivées dans G037. L'exception matricielle T=2,m=2r est incluse. |
| Énergie IG exactement demandée et singularités | `igProfileObjectiveGeneral`, `GeneralTensorAmplitudeEnergy.lean:19` ; `igProfileEnergyGeneral`, `GeneralTensorIGEnergyCoordinates.lean:12` ; `ig_profile_energy_pseudo_inverse_dichotomy`, `GeneralTensorIGPseudoInverseEnergy.lean:64`, G036/G040 | Le supremum porte sur les vrais potentiels centrés séparément par mode et vaut `−c δ·x/T−m Q_B(x)/(2T²)`. La formule `c² δᵀ L_B† δ/(2m)` est prouvée sous le noyau **entier** ; sinon l'énergie vaut +∞. Les équations de Penrose sont compilées. |
| Classes nulles et strictement positives | `gh_global_class_asymptotics`, G040, issu de `GeneralTensorGHClassPositivity` et `GeneralTensorGHClassZeroRecovery` | C≥0, critère des deux divisibilités GH à une taille de la classe, strictement positif en leur absence, et C=0 exactement lorsque les minima sont égaux à toutes tailles assez grandes de la classe. |
| Raccord général vers opérationnel avec les mêmes données | `GeneralCausal.gh_modular_global_class_asymptotics`, `GeneralCausalClassLimits.lean:37`, G041 | Les **mêmes D, famille, P et C** donnent le gap normique et les deux déficits du vrai succès, avec limites `T*C`. Il ne s'agit pas de constantes redéfinies après changement de modèle. |
| Préparations mixtes et approximants rationnels | `GeneralCausal.preparation_worst_case_eq_point`, `GeneralCausalPreparationMinimax.lean:32`, G041 ; `exists_rational_machine_near_spectral_optimum`, `rational_minimax_eq_real`, `GeneralCausalRationalMinimax.lean`, G042 | Toutes les lois de préparation sont déjà couvertes. Une machine rationnelle exactement normalisée ε-optimale commune est construite ; aucune atteinte rationnelle n'est utilisée. |

La formule de `ghClassVariationalMinimum` (`GeneralTensorGHClassVariationalData.lean`) optimise les paires **orientation/profil possédant une vraie graine** et tous B de `ghIGLimitFeasible`, avec infimum EReal. Le terminal prouve qu'il est réellement atteint et fini. La restriction aux profils ensemencés n'est donc pas une prémisse cachée de réalisabilité, et B impose bien les degrés limites de chaque couche, pas seulement les marges totales.

## 3. Ce qui demeure indispensable et ce qui ne l'est pas

Dans le sens littéral des deux statements du registre, **aucune conclusion mathématique manquante n'a été identifiée**. Le certificat le plus récent déjà disponible lors de cet audit est G042 ; les certificats G034–G042 sont présents et annoncent PASS. Le certificat global `validation_043/verification.json` n'était pas encore présent lors de la lecture. L'inventaire local G043 porte `ROOT_ACCEPTED_COMPILED_G043_INVENTORY` et les huit modules de preuve ont des reçus propres, mais je ne les qualifie pas encore de certificat global G043.

Les obligations suivantes sont distinctes du goal borné :

- **Histoire du laboratoire** : constante et seuil précis historiques EC.1 de FCL-071, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées, catalogue des supports et audit primaire d'antériorité. FCL-073/075 utilisent un majorant inverse-cubique valable et un seuil construit ; ils ne nécessitent pas de rétablir le même nombre C ou le même seuil Q du texte historique FCL-071. L'antériorité demeure nécessaire pour toute revendication de nouveauté, pas pour la validité interne des énoncés compilés.
- **Variantes ajoutées ensuite** : identité spectrale T=0/1, interfaces non modulaires sans action neutre, autres alphabets d'observation pour le théorème spectral, horizon croissant, révélation ou partage de la graine, graine corrélée au label, mémoire privée mise à jour par fonctions ou noyaux. Ces domaines dépassent les hypothèses initiales. Une représentation générale de mémoire privée reste réellement ouverte ; elle ne peut pas être déduite de la seule définition d'un testeur contingent mesurable.
- **Extensions déjà obtenues** : padding et budget k≤m, rationalisation causale, graines initiales finies G042 ; représentation mutuelle tables/comportemental, graines mesurables contingentes et minimax rationnel de budget G043 en cours de gel. Elles renforcent le résultat mais ne sont pas nécessaires pour sa portée initiale. Le budget zéro et les types vides ne sont pas des obstacles au domaine m≥2, r>0.
- **Renforcements non promis** : période minimale, égalité des C_s de classes arbitraires, unique limite sans classe, valeurs exactes de M_q à petit q, atteinte rationnelle générale, récupération directe de chaque cible irrationnelle sans régularisation. Leur absence ne contredit pas FCL-073/075.

Nuance sur la période : le statement FCL-075 du registre demande **l'existence d'une période explicite suffisante**, ce que les constructeurs compilés fournissent. Le texte analytique IG définit également une période particulière par la formule **IG.1**, et une liste particulière par **IG.2** utilisant la constante EC.1. Les théorèmes compilés emploient une période suffisante éventuellement raffinée et une autre borne finie D ; ils ne doivent pas être présentés comme une identification exacte à ces témoins historiques. Prouver la limite pour **la période précise IG.1** avec **la liste précise IG.2** serait une obligation supplémentaire si cette version était explicitement choisie. Une limite sur une période raffinée ne descend pas automatiquement à une période plus grossière sans égalité des constantes des sous-classes. Cette exigence précise ne figure pas dans le goal transmis ni dans le statement existentiel du registre.

## 4. Le raccord D6 effectivement nécessaire

Les raccords suivants sont déjà compilés en G041 :

- `GeneralTensor.d6_integer_minimum_identification q` (`GeneralTensorD6Identification.lean:101`) et `d6_relaxed_minimum_identification q` (`:157`) identifient **les deux vrais minima pour tout q naturel**, via la bijection des cellules et du domaine indépendant l3. Aucun profil, support ou seuil ne leur est imposé.
- `GeneralCausal.d6_minimax_identification q` (`GeneralCausalD6Bridge.lean:68`) identifie les vrais infimums sur les domaines de machines en bijection, et les erreurs/transcripts correspondants sont identifiés.
- `d6_scalar_slope_identification` (`GeneralTensorD6Identification.lean:197`) donne `scalarRootSlope 16 3 10 = 45/128` ; `d6_energy_gamma_normalization` (`:202`) donne `c²/32 = Coupling.gamma`.
- La référence scalaire historique ne remplace le vrai relaxé qu'avec son seuil `q≥6`, dans `d6_relaxed_minimum_eq_scalar_reference`. Ce seuil n'est pas nécessaire aux deux identités de minima et est automatique sur une suite q→∞.

Le dictionnaire complet qui identifierait, pour **chaque** ancien couplage et profil, l'énergie `Coupling.energy` à `igProfileEnergyGeneral`, ainsi que les listes/graines historiques à toutes les listes générales, n'a pas été trouvé parmi les sources inspectées. Il serait utile pour réutiliser des certificats à profil fixé, mais **il n'est pas nécessaire pour prouver FCL-075 général ni pour transférer la valeur de la constante D6**. Les vrais minima communs fournissent un raccord plus petit.

### Les deux limites exactes à comparer

1. **Limite générale** : `DegreeSix.GeneralTensor.gh_global_class_asymptotics`, spécialisé à **m=16,T=3,r=10**. Il choisit D puis un P>0 et, pour chaque s<P, un C réel tel que

   `∀ q : ℕ→ℕ, q→∞, (q_n % P = s finalement) → q_n³[integerMinimum 16 3 q_n 10 − relaxedMinimum 16 3 q_n 10] → C`.

   Le même C satisfait `ghClassVariationalMinimum 16 3 10 P s D = (C : EReal)` et est réalisé par une vraie graine et un couplage IG. La période **P est le témoin du terminal**, pas le nombre 45 et pas une période déclarée minimale.

2. **Limite historique D6** : `DegreeSix.Tensor.integer_minimum_gap_sequence_limit`, `IntegerMinimumLimit.lean:30`. Pour θ dans l'intervalle isolant `Ioo lower upper` avec `thetaPoly.aeval θ=0`, il donne, pour **toute suite** q_n→∞ finalement congrue à **7 modulo 45**,

   `q_n³[Tensor.integerMinimum q_n − Tensor.relaxedMinimum q_n] → Coupling.gamma * Coupling.pencilEnergy θ`.

   La version filtre exacte est `DegreeSix.Tensor.d6_integer_minimum_gap_limit`, `IntegerMinimumLimit.lean:47`, sur `Coupling.residueFilter 45 7 = atTop ⊓ principal {q | q%45=7}`. `d6_actual_minimum_degree_six_limit` (`:70`) attache déjà le degré algébrique six à cette constante historique et à la limite des vrais minima.

Le facteur à conserver est

`gamma = 2025/524288 = (45/128)²/(2*16)`.

La constante générale est donc **γ·pencilEnergy θ**, et non `pencilEnergy θ` seule. Les deux déficits opérationnels à T=3 ont pour coefficient **3γ·pencilEnergy θ**. Il n'y a pas de changement d'échelle de q : les identités de minima valent pour le même q.

### Le plus petit corollaire Lean encore à empaqueter

Pour les données D,P,C_s retournées par le terminal général spécialisé, et pour toute classe s<P **qui rencontre la classe historique**, prouver :

```text
(∃ q₀ : ℕ, q₀ % P = s ∧ q₀ % 45 = 7)
  → C_s = Coupling.gamma * Coupling.pencilEnergy θ,
```

puis, au besoin, l'égalité EReal du `ghClassVariationalMinimum` à cette constante. Un témoin q₀ suffit : la suite explicite **q_n=q₀+(45*P)*n** tend vers l'infini et reste dans les deux classes. Les deux identités de minima rendent les fonctions de gap égales terme à terme ; l'unicité de la limite réelle donne l'égalité. On peut remplacer 45P par `lcm P 45`, mais ce raffinement n'est pas requis et aucune résolution CRT n'est nécessaire si l'on garde le témoin d'intersection comme hypothèse.

Ce corollaire ne doit pas affirmer l'égalité pour les classes générales qui ne rencontrent pas q≡7 mod45. Il ne prouve pas l'égalité des constantes de toutes les classes et ne donne pas une période minimale. Sur une période commune raffinée, il identifie exactement les sous-classes concernées par le théorème historique D6.

Je n'ai pas trouvé un énoncé déjà empaqueté de ce corollaire ; son raisonnement est ici une analyse de dépendances, **pas une nouvelle preuve Lean compilée**. Si « raccords D6 nécessaires » inclut une ligne formelle explicitant l'égalité des constantes historiques et générales, c'est le petit complément restant à faire après certification G043. Il n'est pas nécessaire de rouvrir toute la construction IG ou de construire d'abord le dictionnaire complet des profils/énergies.

## 5. Recommandation de clôture bornée

Après le gel/certificat G043, distinguer la clôture du **périmètre original FCL-073/075** de l'ouverture durable du laboratoire. Une dernière tâche courte peut compiler le corollaire D6 ci-dessus si l'on veut que le raccord des constantes soit explicite dans la livraison. Les variantes d'interface/horizon/mémoire et les questions arithmétiques ou historiques doivent garder leurs statuts propres, sans être transformées rétroactivement en conditions de réussite du goal borné.

La réserve documentaire sur les témoins historiques IG.1/IG.2 doit rester explicite. Les résultats ont leurs témoins construits et les bons quantificateurs ; l'audit n'autorise ni leur identification à des témoins historiques distincts sans preuve, ni une revendication de nouveauté. Aucun statut du goal ou du registre n'est modifié par ce rapport.
