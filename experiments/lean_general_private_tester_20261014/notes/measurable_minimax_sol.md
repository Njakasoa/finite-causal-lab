# Vrai minimax sur les graines mesurables — Sol

Date : 14 octobre 2026. Nouvelle charge après la compilation de Task A. Les sources `GeneralCausalPolicyFactorization.lean` et `GeneralCausalTableRealization.lean` sont restées inchangées. Le module `FiniteMeasureDistribution.lean` de root est seulement importé. Aucun fichier préexistant, goal, registre, état ou manuscrit modifié par ce sous-agent ; aucun commit, push ou publication.

## Mesure finie construite

`FiniteDistributionMeasure.lean` définit, pour toute `ν : Distribution D` sur un type fini mesurable,

```text
distributionMeasure ν = ∑ d, ENNReal.ofReal (ν d) • Measure.dirac d.
```

L'instance `distributionMeasure_isProbabilityMeasure` prouve sa masse totale un depuis la non-négativité et la normalisation de `ν`. Avec des singletons mesurables, les masses des singletons valent exactement `ν d` après passage au réel. Le théorème `finitePushforward_distributionMeasure` donne le pushforward de l'identité exactement égal à `ν` ; `integratedFiniteLaw_distributionMeasure` donne les véritables intégrales des lois conditionnelles comme le mélange `bind ν`. Aucune mesure ou représentation n'est postulée.

## Domaine réellement optimisé

`GeneralCausalMeasurableMinimax.lean` déclare explicitement les univers `u` et `v`. Labels et actions sont dans `Type u`, et l'état caché de la machine dans `Type v`. Chaque `MeasurableSeedCase T L A` contient :

- un type de graine arbitraire `Seed : Type u` ;
- sa tribu `seedSpace`, sa mesure `seedMeasure` et la preuve de probabilité ;
- les décisions contingentes mesurables du `MeasurableTester` de root ;
- une loi de préparation `Distribution L` indépendante de la graine.

Tous les espaces de probabilité sur un type de `Type u` sont donc dans le domaine, avec toutes les décisions contingentes mesurables et préparations. Aucune cardinalité finie, forme atomique ou hypothèse standard borélienne n'est imposée à ces graines. Les actions sont finies, avec un espace mesurable et des singletons mesurables ; aucun espace mesurable n'est requis sur les labels. Les décisions n'ont ni label ni état caché comme argument, et aucun noyau de machine ne lit la graine.

`measurableSeedWorstCaseError response M` est littéralement le `sSup` du `Set.range` de l'erreur de tous ces cas après fixation de `M`. L'erreur est la TV des vraies lois conditionnelles intégrées par le module de root. `measurableSeedMinimaxError response` est littéralement le `sInf` du `Set.range` de ces supremums sur toutes les machines du type d'état prescrit. Le domaine mesurable n'est pas remplacé dans ces définitions par une classe finie.

## Inclusions et résultats compilés

Dans le sens mesurable vers comportemental, la même politique `measurableSeedPolicy μ τ a0` de root réalise simultanément les vraies lois des deux machines. Dans le sens comportemental vers mesurable, `behavioralMeasurableSeedCase π ρ` prend pour espace de graine l'ensemble fini des tables, pour mesure `distributionMeasure (tableProductDistribution π)`, et pour décision l'identité. La mesurabilité des coordonnées est prouvée par les applications d'évaluation du produit. La représentation de toutes les préparations utilise `preparationLaw_eq_tableProductMixture` de Task B ; ce sens ne se contente pas d'un témoin déterministe.

`measurable_seed_error_values_eq_behavioral` prouve l'égalité complète des ensembles de valeurs d'erreur, à machine fixée. Cela donne `measurable_seed_worst_case_eq_preparation response M a0` sans hypothèse de label non vide. Avec un label explicite `i0`, `measurable_seed_worst_case_eq_point response M a0 i0` identifie aussi le vrai supremum ponctuel G041. Les bornes entre zéro et un sont transportées.

Les vrais infimums sont égaux par `measurable_seed_minimax_eq_preparation` et `measurable_seed_minimax_eq_point`. Sous les hypothèses G041 exactement conservées (`m>0`, `T≥2`, labels non vides, cardinal `m*q+r`, réponse neutre `response i a0=i`), `measurable_seed_minimax_spectral_formula` donne

```text
1 - 1 / (GeneralTensor.integerMinimum m T q r)^T.
```

`measurable_seed_minimax_attained` transporte une vraie machine commune atteignante avec état `Fin m`.

L'égalité de classes de valeurs couvre la graine initiale mesurable contingente. La représentation d'une mémoire privée mise à jour par fonctions ou noyaux, la formalisation de sa réduction à ce domaine, le problème spectral aux horizons zéro/un et l'audit d'antériorité restent séparés. Aucune identité de lois avec la graine révélée ni construction supplémentaire du joint graine/trajectoire n'est affirmée par ces deux modules.

## Compilation et reçus

- `FiniteDistributionMeasure.lean` : 1 définition, 1 instance, 4 théorèmes ; SHA-256 `7707faec6a97cd44976f69ee6aae0970f06e03a8aaad42984339f3dfa360badf`.
- `GeneralCausalMeasurableMinimax.lean` : 1 structure, 6 définitions, 11 théorèmes ; SHA-256 `51faa5de42358110c5c24f1ea78ed355503aa3ad6ff8fc3a4cfccd2caf3e53a7`.

Commandes, toujours sous le verrou partagé :

```sh
flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_private_tester_20261014/compile.py DegreeSix.FiniteDistributionMeasure --tag table_sol
flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_private_tester_20261014/compile.py DegreeSix.GeneralCausalMeasurableMinimax --tag table_sol
```

Deux essais pour le helper et trois pour le minimax sont archivés, chacun avec source, journal et paramètres. Toutes les preuves passaient dès leur premier essai respectif ; les premiers journaux contenaient un argument simp inutile pour le helper et quatre conseils de style `letI` pour le minimax. Ces avertissements sont retirés. Le dernier essai du minimax archive uniquement une clarification de commentaire, pour éviter un faux positif de recherche brute de mots interdits. Aucun timeout ni mutation de source pendant compilation.

Reçus finaux : `table_sol_attempt_1791942405518983804_DegreeSix_FiniteDistributionMeasure.json` (2,819 s) et `table_sol_attempt_1791942841764131414_DegreeSix_GeneralCausalMeasurableMinimax.json` (3,270 s). Les deux journaux sont vides, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Les nouvelles sources ne contiennent aucune occurrence brute de `sorry`, `admit`, `axiom`, `native_decide` ou `unsafe`.

La compilation est locale et l'audit global indépendant reste à l'orchestrateur. Aucun texte primaire nouveau n'a été audité et aucune priorité ou nouveauté n'est établie.
