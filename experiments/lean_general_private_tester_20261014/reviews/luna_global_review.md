# Revue indépendante globale de compilation et de préservation — G043

Statut : `PASS_G043_INDEPENDENT_GLOBAL_REVIEW`  
Relectrice : Luna Max  
Date : 14 octobre 2026

## Contre-vérification unique

J’ai exécuté une seule fois, depuis la racine du dépôt, la commande `python3 -B experiments/lean_general_private_tester_20261014/verify.py --check`, limitée à 540 secondes. Elle a terminé en 3,583164 secondes avec le code retour 0, stdout `PASS_G043_INDEPENDENT_OFFLINE_CHECK` et stderr vide. Ces quatre éléments, la commande, le SHA du certificat et l’état du registre observé avant le contrôle sont archivés dans `independent_check.json` (SHA-256 `853c8a2a5be6e8304bbf210ce484ea11a799b58e3b4eab3dd803d501ea491af9`). Le certificat vérifié est `experiments/lean_global_20261012/validation_043/verification.json`, SHA-256 `f5325d9193a055f2aae879ae0ab45268dea98044f88cd6e46c447c21fe6633c9`.

## Certificat, sources et builds

Le certificat porte le statut `PASS_LEAN_GENERAL_PRIVATE_TESTER_REDUCTION` et le type `PRESERVED_G042_AND_FRESH_PRIVATE_TESTER_REDUCTION`. Les valeurs lues dans les champs réels sont 487 entrées de build, 3137 déclarations auditées, 71 nouvelles déclarations, 9 modules fraîchement recompilés et 50 contrôles de génération. Le décompte des builds est 478 conservés depuis G042 et 9 nouveaux : les 8 modules ci-dessous, plus `DegreeSix.GeneralPrivateTesterAudit`.

| Source Lean | SHA-256 vérifié |
|---|---|
| `GeneralCausalPolicyFactorization.lean` | `f4cf395e935d02b7845f7c02bf3fd5c01f504bd015291ddd849e77f9876d6294` |
| `GeneralCausalTableRealization.lean` | `5a165f10a70a6733a254245cc3cee5e20b2c949a9d2c14aa984bd34d169d5f62` |
| `GeneralCausalTableProduct.lean` | `6d91d28eb43c6973b8899ac265b1a705fdde02494264ff14e83d474e227d47b9` |
| `FiniteMeasureDistribution.lean` | `232417a40c025dcb8f143179ee8d3b0abd5864f9330761c989623aeb6138a396` |
| `FiniteDistributionMeasure.lean` | `7707faec6a97cd44976f69ee6aae0970f06e03a8aaad42984339f3dfa360badf` |
| `GeneralCausalMeasurableTester.lean` | `3b5466c1302cbce934e212ae4313672c908b719643f46ecb53359e769b2e3805` |
| `GeneralCausalMeasurableMinimax.lean` | `51faa5de42358110c5c24f1ea78ed355503aa3ad6ff8fc3a4cfccd2caf3e53a7` |
| `GeneralCausalRobustTerminal.lean` | `a837f4a9a820dfea0387eb1e272f1f576bc3043e68441b3c8e685b9d7e9511d5` |

Pour les huit sources, les empreintes de l’inventaire, des fichiers vivants, du snapshot `validation_043/sources/` et du certificat concordent. L’inventaire compte 9, 19, 10, 4, 4, 9, 11 et 5 théorèmes/lemmes, soit 71, ainsi que 36 déclarations compilées non théorèmes. Le scope gelé couvre 138 entrées pré-certificat. Le certificat réunit 2117 entrées source hachées et le contrôle hors ligne vérifie chaque snapshot correspondant.

Les neuf builds frais ont le code retour 0 et respectent chacun le plafond de 540 secondes. J’ai recalculé les empreintes des neuf journaux et des neuf snapshots `.olean` : elles correspondent toutes aux champs du certificat. Les 50 journaux de génération ont également l’empreinte certifiée et les 50 retours sont nuls. Le contrôle hors ligne vérifie en outre la préservation des 478 builds et de leurs journaux depuis G042.

Le certificat reprend exactement le reçu G042 `559898e8ddbf0cb70623566ce58970d1a28dc382118defaa7f4e444d8bcc862f` et le reçu final de robustesse `377c935522448cc5ba0a835eb0ca090774b62326f31fa374f27f9b001dcd8807`. Il indique 1986 entrées de jalons antérieurs, 4976 fichiers historiques préservés et les neuf dépendances identiques à G042 : mathlib, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries et Cli. Les artefacts de manuscrit et de validation précédents restent dans cette chaîne de préservation.

## Journaux et axiomes

Le contrôle `--check` compare la carte d’axiomes stockée à celle reconstruite depuis les journaux de compilation et vérifie l’ensemble des 3137 déclarations, ainsi que la conservation des entrées G042 et l’inclusion dans `allowed_logical_axioms`. J’ai relu et parsé le journal de l’audit G043 : il contient exactement les 71 entrées de l’inventaire, chacune identique à son entrée certifiée. Les axiomes des 71 nouvelles déclarations sont : 66 occurrences de `{Classical.choice, Quot.sound, propext}`, 3 de `{Quot.sound, propext}` et 2 sans axiome. Aucun axiome hors de la liste permise n’apparaît.

## État du registre, du but et portée

Avant le contrôle, le registre `reports/claims.json` avait SHA-256 `b78b42089697f18f22db674cefd1da5c8b87a404d0766e49ce733548e82e0952`, avec 262 affirmations et 44 vérifications formelles; son empreinte et ses comptes étaient inchangés à ma dernière lecture après le contrôle. `STATE.md` et `RESEARCH_QUESTION.md` maintiennent explicitement l’objectif intégral actif. Le certificat et le scope gardent `goal_complete`, `novelty_established` et `external_publication` à `false`.

La portée G043 établit la factorisation causale, les deux directions de réduction entre tables comportementales et politiques, les intégrales de vraies lois causales conditionnelles à une graine privée indépendante, les extrema mesurables et le terminal rationnel sur l’union des budgets `k ≤ m`. La revue scientifique indépendante précédente porte sur les huit mêmes sources. Elle rappelle que les lois revendiquées sont les lois observables et les lois conjointes histoire/état après intégration de la graine.

Je ne conclus pas à la clôture de FCL-073/075, à la nouveauté ou à la priorité historique. Le scope laisse explicitement ouvertes la représentation générale d’une mémoire privée mise à jour, la construction d’une mesure complète sur `Ω × paths`, les correspondances précises des constantes D6/générales et l’audit des sources primaires. Les variantes T=0/1 et interfaces étendues restent hors de la portée revendiquée. Ces limites sont cohérentes avec les booléens prudents et les obligations ouvertes du certificat.

Aucun blocage ne ressort de la contre-vérification globale demandée. Cette conclusion valide le certificat de préservation et le rejeu G043 dans sa portée déclarée; elle ne modifie ni le registre ni les documents, et ne remplace pas les obligations de recherche laissées ouvertes.
