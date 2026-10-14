# Revue indépendante globale Luna — G042 — 14 octobre 2026

**Conclusion : PASS G042 indépendant avant intégration.** Le scope gelé et le certificat concordent avec les sept sources acceptées. L’unique contrôle pré-registre demandé a réussi en lecture seule, code retour 0. Aucun registre, document d’état, manuscrit ni input gelé n’a été modifié.

Le scope `experiments/lean_general_causal_robustness_20261014/scope.json` a le SHA-256 `eb763a15816404d78e2305e2161b3c3681c6d3c14be20f900e2dbc8d9c32554a`. Son inventaire des preuves est exactement celui du reçu de recherche Luna :

- `formal/degree_six/DegreeSix/GeneralCausalStateEmbedding.lean`
- `formal/degree_six/DegreeSix/GeneralCausalStateBudget.lean`
- `formal/degree_six/DegreeSix/GeneralCausalStability.lean`
- `formal/degree_six/DegreeSix/GeneralCausalRationalApproximation.lean`
- `formal/degree_six/DegreeSix/GeneralCausalRationalMinimax.lean`
- `formal/degree_six/DegreeSix/GeneralCausalFiniteSeed.lean`
- `formal/degree_six/DegreeSix/GeneralCausalFiniteSeedMinimax.lean`

Les sept SHA-256 des sources sont identiques entre `reviewed_inventory.json`, `independent_research_review.json` et le scope ; les fichiers présents concordent avec ces empreintes. L’inventaire et le scope donnent les comptes par module `19 + 15 + 14 + 3 + 6 + 6 + 7 = 70` théorèmes/lemmes. Les 22 définitions/abréviations compilées restent distinguées de ces 70 énoncés audités, soit 92 déclarations nouvelles compilées au total.

Le script d’assemblage gelé `prepare_scope.py` a le SHA-256 `1ce25c80463ca778112d560c222490f1b6936de51990c07859499011dc6c3147`; son empreinte figure dans les entrées du scope et du certificat. Je l’ai lu statiquement sans l’exécuter. Il contrôle les reçus indépendants, le checkpoint actif, les sources et le module d’audit avant d’assembler l’union des entrées. Le certificat G042 a le SHA-256 `559898e8ddbf0cb70623566ce58970d1a28dc382118defaa7f4e444d8bcc862f`, statut `PASS_LEAN_GENERAL_CAUSAL_ROBUSTNESS`, 478 modules, 3 066 déclarations auditées, 70 nouvelles, 8 modules fraîchement recompilés et 49 contrôles de génération.

## Contrôle indépendant pré-registre

J’ai exécuté une seule fois, avant toute mutation du registre, la commande :

```text
python3 -B experiments/lean_general_causal_robustness_20261014/verify.py --check
```

Elle a renvoyé `PASS_G042_INDEPENDENT_OFFLINE_CHECK` avec code retour `0`. La commande, le code retour et la sortie sont archivés dans `independent_check.json` (SHA-256 `8fa448eac5c378c65216fadfd63e5f64380436c42df3db426f675206512a85f2`). Aucun rejeu n’a été effectué par cette revue et le `--check` ne sera pas relancé après l’intégration future.

Ce contrôle valide le certificat contre le scope gelé : union exacte des entrées G041/G042, SHA des sources et des rapports propres, couverture des fichiers d’essais réellement présents, commandes de génération, reconstruction des axiomes depuis les journaux compilés, conservation des 470 anciens builds et conformité des compteurs. Le registre avant mutation conserve le SHA-256 `b8ae554bbbfdef0256acbd4a29b593f4e522c5a60ef119926fb6e20252548e31`; les cinq documents protégés conservent leurs empreintes G041. `performed_before_registry_mutation` est donc vrai.

Le périmètre scientifique reste borné comme dans les revues source : identité spectrale pour les budgets d’au plus m états sous les hypothèses indiquées, stabilité TV uniforme `α + Tβ`, normalisation rationnelle exacte avec zéros conservés, vrais extrema rationnels égaux aux valeurs réelles sans atteinte rationnelle affirmée, et graine initiale finie privée indépendante avec récursion jointe. La représentation générale des mémoires privées mises à jour et la réduction universelle en politique comportementale restent ouvertes, tout comme les obligations recensées dans le scope. L’objectif partagé reste actif ; aucune nouveauté externe ni publication n’est revendiquée.

Cette revue est l’unique reçu global pré-registre désigné. Elle ne constitue pas un nouvel audit de textes primaires ni une intégration. Aucun `--check` post-intégration n’est autorisé par cette revue.
