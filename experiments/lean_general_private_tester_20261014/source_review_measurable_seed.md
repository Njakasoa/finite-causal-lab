# Revue scientifique partielle — graine mesurable et lois observables intégrées

Date : 14 octobre 2026  
Relectrice : Luna Max  
Statut : examen du source disponible pendant sa compilation finale par le parent; revue non globale, compilation non relancée par Luna.

## Sources inspectées

- `formal/degree_six/DegreeSix/FiniteMeasureDistribution.lean` — SHA-256 `232417a40c025dcb8f143179ee8d3b0abd5864f9330761c989623aeb6138a396`.
- `formal/degree_six/DegreeSix/FiniteDistributionMeasure.lean` — SHA-256 `7707faec6a97cd44976f69ee6aae0970f06e03a8aaad42984339f3dfa360badf`.
- `formal/degree_six/DegreeSix/GeneralCausalMeasurableTester.lean` — SHA-256 au moment de la lecture `3b5466c1302cbce934e212ae4313672c908b719643f46ecb53359e769b2e3805`; source annoncé en compilation finale par le parent.
- Dépendances conceptuelles relues : `GeneralCausalTableRealization.lean`, `GeneralCausalModel.lean` et `CausalFiniteProbability.lean`.

## Pushforward fini et intégrabilité

`finitePushforward μ f hf` définit la masse d’une table `d` par la mesure réelle de sa fibre `f ⁻¹' {d}`. Les hypothèses portent sur une mesure de probabilité `μ`, une application mesurable `f` et un ensemble fini `D` à singletons mesurables. La normalisation est dérivée par partition en fibres; les poids ne sont pas fournis librement.

Pour une famille `K d : Distribution X`, la fonction intégrée `ω ↦ K (f ω) x` est mesurable parce que son image est finie. Son intégrabilité est démontrée à partir de `0 ≤ K d x ≤ 1`; la borne supérieure suit de la normalisation de chaque loi conditionnelle. Le théorème `integral_finite_law_eq_mixture` identifie alors l’intégrale avec le bind de la vraie loi pushforward et de `K`. `integratedFiniteLaw` utilise cette intégrale comme définition de ses poids et dérive non-négativité et normalisation. Ainsi la preuve d’égalité au mélange ne substitue pas un alias de mélange à la définition intégrale.

Le module inverse `FiniteDistributionMeasure` représente toute distribution finie comme une somme de masses de Dirac pondérées. Il vérifie la probabilité, les masses des singletons et l’identité de pushforward par l’identité; l’intégration de `K` récupère alors le bind initial. Cette construction établit la compatibilité entre le cas fini et le formalisme par mesure.

## Testeur mesurable à graine privée

`MeasurableTester` est une graine probabilisée abstraite `Ω` qui produit une table contingente complète. Chaque coordonnée action/histoire est mesurable; le lemme `measurable_tester_table_measurable` en déduit la mesurabilité de la table entière. La graine ne prend en argument ni label de préparation ni état de machine.

Les lois `measurableSeedPrefixLaw`, `measurableSeedTranscriptLaw` et `measurableSeedPreparationLaw` sont définies comme intégrales des vraies lois causales conditionnelles à la table choisie : respectivement `prefixLaw`, `transcriptLaw` et `preparationLaw` pour `deterministicPolicy d`. Elles ne sont pas définies par une mesure jointe sur `Ω × paths`; elles donnent les marginales observables (et histoire/état pour les préfixes) après intégration du seed. L’égalité avec le mélange fini est ensuite prouvée via `integrated_finite_law_mixture` et la loi pushforward réellement induite par `τ.decision`.

La politique `measurableSeedPolicy` dépend seulement de `μ`, `τ` et du témoin de repli `a0`. `measurable_seed_prefix_eq_behavioral`, `measurable_seed_transcript_eq_behavioral`, `measurable_seed_preparation_eq_behavioral` et `exists_measurable_seed_common_policy` montrent qu’elle convient simultanément pour tous les simulateurs `M`, labels `i`, préfixes et lois de préparation `ρ` du type fixé. La borne d’erreur de préparation est ensuite transportée à cette même politique comportementale.

## Limites et statut

- La construction formalise une graine initiale qui détermine une table complète, et les lois observables obtenues après intégration de cette graine. Elle ne définit pas de dynamique générale pour une mémoire privée mise à jour; cette extension reste ouverte.
- La représentation intégrée suffit pour les marginales d’histoire/état spécifiées ici. Aucun résultat n’est revendiqué sur une mesure jointe complète `Ω × paths`.
- Cette source ne ferme pas à elle seule Task B, les extrema sur toutes les lois mesurables ni la représentation terminale conjointe dont l’audit continue séparément.
- L’indépendance opérationnelle est encodée par la même mesure `μ` et la même table `τ` utilisées dans l’intégrale, sans arguments `M`, `i` ou `ρ`; le résultat couvre donc ce modèle de graine indépendante, pas une graine corrélée au simulateur ou à la préparation.
- Je n’ai pas exécuté Lean. Les deux modules de traduction mesure/distribution ont les empreintes annoncées; la compilation finale du module `GeneralCausalMeasurableTester` est en cours selon le parent. Aucun résultat de nouveauté ou d’antériorité n’est conclu.

## Conclusion provisoire

Les sources établissent une réduction rigoureuse d’une graine initiale mesurable à sa vraie loi finie de tables, puis à une politique comportementale commune. L’intégrabilité et la normalisation de la loi intégrée sont dérivées des lois conditionnelles normalisées et bornées. Pour le périmètre limité aux lois observables après intégration (et aux lois conjointes préfixe/état), la distinction entre loi jointe réelle et alias fini est respectée. La revue globale attend la fin de Task B et des résultats sur extrema mesurables et loi terminale conjointe.
