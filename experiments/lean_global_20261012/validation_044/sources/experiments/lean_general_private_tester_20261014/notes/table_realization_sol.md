# Réalisation commune des tables privées — Sol

Date : 14 octobre 2026. Tâche A de la consultation privée abstraite, reconstruite dans le vrai modèle causal général. Écritures commencées seulement après le signal `BASELINE_READY` du parent. Aucun fichier préexistant, goal, registre, état ou manuscrit modifié par ce sous-agent ; aucun commit, push ou contact extérieur.

## Portée et interfaces

Les deux nouveaux modules importent le modèle déjà compilé via `GeneralCausalControlledCalendar` et utilisent exactement `History A O k := Fin k → A × O`, `Policy T A O`, `DeterministicPolicy T A O`, `Machine`, `prefixLaw`, `transcriptLaw` et `preparationLaw`. Aucun modèle en listes ni état auxiliaire de machine n'est substitué.

La machine conserve pour toute mémoire persistante le type `S`. L'action est tirée depuis l'histoire publique complète, puis le noyau original tire conjointement observation et nouvel état. Le poids `environmentWeight M i k hk h s` force les actions enregistrées ; ce n'est pas un conditionnement sur l'histoire. La graine de table est choisie une fois, indépendamment du label et des tirages de la machine, et n'apparaît dans aucun noyau de `M`.

`realizationWeight π k hk h` multiplie les probabilités des actions enregistrées. `prefixLaw_factorization` prouve exactement

```text
prefixLaw M π i k hk (h,s)
  = realizationWeight π k hk h * environmentWeight M i k hk h s.
```

Les facteurs de transcript et préparation sont aussi définis et raccordés aux vraies lois.

`historyPrefix h j` retient toutes les actions et observations strictement antérieures à `j`. `tableCompatible d k hk h` signifie explicitement que, pour tout `j : Fin k`, la table lit ce préfixe et choisit l'action enregistrée. `compatibleWeight μ k hk h` est la somme des masses des tables compatibles. `compatibleActionWeight μ t h a` affine directement cette somme par l'action au nœud courant, sans choisir d'observation.

La loi `μ : Distribution (DeterministicPolicy T A O)` contient non-négativité et normalisation. Pour une action explicite `a0 : A`, `policyFromTables μ a0` normalise `V/W` si `W>0`, sinon joue `pure a0`. Elle ne dépend d'aucune machine, label, préparation ou type d'état caché. La preuve `compatibleWeight_mul_policyFromTables` établit `W·π=V`, aussi lorsque `W=0`, sans division dans l'énoncé. L'induction `realizationWeight_policyFromTables` donne `Rπ=W` ; `realizationWeight_deterministic_eq_indicator` donne l'indicatrice de compatibilité pour une table.

Les vraies lois mélangées `mixedPrefixLaw`, `mixedTranscriptLaw` et `mixedPreparationLaw` sont des `Distribution`, construites par `bind μ` sur les lois causales déterministes existantes. Les théorèmes `prefixLaw_policyFromTables`, `transcriptLaw_policyFromTables` et `preparationLaw_policyFromTables` donnent leurs égalités distributionnelles avec la politique commune. Les facteurs de chaque mélange sont également prouvés.

Les quantificateurs couvrent tout horizon naturel `T`, tout `k≤T`, toutes machines `M`, labels `i`, histoires, états, et toutes préparations `ρ`. Seule l'action `a0` impose la non-vacuité de `A` ; aucune hypothèse `Nonempty O`, `Nonempty S`, positivité stricte de `μ`, ou positivité des histoires n'est ajoutée. L'horizon nul est couvert. L'extension mesurable, le produit des tables de Task B, la mémoire privée mise à jour et le minimax terminal ne sont pas des prémisses de cette preuve.

## Sources et compilation

- `GeneralCausalPolicyFactorization.lean` : 4 définitions et 9 théorèmes ; SHA-256 `f4cf395e935d02b7845f7c02bf3fd5c01f504bd015291ddd849e77f9876d6294`.
- `GeneralCausalTableRealization.lean` : 8 définitions et 19 théorèmes ; SHA-256 `5a165f10a70a6733a254245cc3cee5e20b2c949a9d2c14aa984bd34d169d5f62`.

Commande de chaque essai, avec le module approprié :

```sh
flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_private_tester_20261014/compile.py DegreeSix.GeneralCausalPolicyFactorization --tag table_sol
flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_private_tester_20261014/compile.py DegreeSix.GeneralCausalTableRealization --tag table_sol
```

Le wrapper utilise `lean -j2 -T4000000`, timeout 540 s, archives `.lean/.log/.json`, et vérifie l'absence d'édition pendant compilation. Huit essais sont conservés : six échecs techniques puis deux succès finaux. Les échecs portent sur la généralisation de l'état dans l'induction, l'association des produits et sommes, l'élaboration de `Fin.snoc` à codomaine dépendant et une dépréciation retirée. Aucun timeout ; durée maximale 8,579 s. Toutes les sources sont restées inchangées pendant leur compilation.

Reçus finaux :

- `table_sol_attempt_1791941579579013483_DegreeSix_GeneralCausalPolicyFactorization.json` : succès, 2,969 s.
- `table_sol_attempt_1791941921974525441_DegreeSix_GeneralCausalTableRealization.json` : succès, 8,228 s.

Les deux journaux finaux sont vides, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Aucun `sorry`, `admit`, `axiom`, `native_decide` ou `unsafe` dans les nouvelles sources. L'audit global indépendant et la promotion du jalon restent à l'orchestrateur.

Cette formalisation valide la construction interne. Aucun audit nouveau des textes primaires n'a été effectué ; aucune conclusion de priorité ou de nouveauté n'est établie.
