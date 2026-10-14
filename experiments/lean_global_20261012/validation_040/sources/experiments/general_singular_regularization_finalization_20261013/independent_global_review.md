# Contre-vérification globale indépendante G038

Le contrôle indépendant en lecture seule a réussi avec le code retour 0. Une seule invocation de contrôle a été lancée :

```text
python3 -B experiments/lean_general_singular_regularization_20261013/verify.py --check validation_038
```

Le certificat [validation_038/verification.json](/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/experiments/lean_global_20261012/validation_038/verification.json) a le SHA-256 `9fcb601bd4b8bc1e5aed52b297c2e6ca810fa922935d76eee9ba5d0480a20c6a` et annonce le statut `PASS_LEAN_GENERAL_SINGULAR_REGULARIZATION_AND_ORIENTED_RECOVERY`. Les compteurs concordent : 421 modules compilés, 2681 déclarations auditées dont 105 nouvelles, 10 modules de preuve et 11 modules fraîchement recompilés. Les 45 contrôles de génération et 9 dépendances épinglées sont présents.

La préservation de G037 est confirmée : 905 entrées, 410 modules et 2576 déclarations antérieurs. Le contrôle confirme aussi la conservation de 26 artefacts manuscrits, 128 artefacts de vérification et 63 artefacts scratch. Le prototype de contre-exemple singulier est conservé sous `experiments/general_singular_kernel_counterexample_20261013/ExceptionalKernelCounterexample.lean` avec SHA-256 `1a7db09b8e4b87fcaa68a5ed096e77e1c3ce53bed1db1406f84c9a54338b1b78`.

Les drapeaux de portée restent correctement ouverts : `goal_complete`, FCL-073 intégral, FCL-075 intégral, densité rationnelle, récupération des cibles irrationnelles, identification d’un témoin structurel comme minimiseur énergétique, limsup/récupération complète et nouveauté sont tous `false`. La portée positive du lot reste la régularisation EReal, le transport exact par permutations indépendantes et la récupération rationnelle conditionnelle à une graine GH structurée fournie.

J’ai relu sans exécuter les trois scripts de finalisation. Leur syntaxe Python passe l’analyse AST et leurs empreintes sont enregistrées dans le JSON joint. Leurs préconditions correspondent à l’ordre `finalize_registry.py`, puis `update_state.py`, puis `finalize_manuscript.py` lorsque le certificat manuscrit et la contre-revue sont disponibles. Ils écrivent uniquement dans le registre, les fichiers d’état/README et le registre/manuscrit local ; aucune publication externe n’est déclenchée. Les scripts n’ont pas été exécutés par cette contre-revue.

Cette vérification contrôle les certificats, empreintes, compilations, comptes et drapeaux globaux. La contre-revue mathématique des interfaces orientation/récupération figure dans `experiments/lean_general_singular_regularization_20261013/orientation_recovery_independent_review.md`. Le manuscrit 0.15 reste à vérifier séparément lorsqu’il sera prêt.
