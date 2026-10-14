# Revue indépendante des scripts de workflow G040

Date : 14 octobre 2026  
Relectrice : Luna Max  
Portée : inspection statique des trois scripts actuels. Je n’ai exécuté aucun des trois scripts et n’ai lancé ni compilation, ni gel, ni rejeu, ni consultation Claude.

## Versions relues

| Script | SHA-256 |
|---|---|
| generate_audit.py | 633bbc2c37e109cd0ce11492e50808f7092e77f7640972eef4cee41a4b965dc4 |
| verify.py | 234bd933a8e2817c1df604c43c12e441e206c511e89b78babff65185afddec00 |
| prepare_scope.py | 24c7bf8c9008a915c85ae02287abadb81fc6e2b852b78c27dd934440f2860902 |

Le root a explicitement ouvert la seule porte de génération : GENERATION_AUTHORIZED vaut true. La génération locale a réussi et créé GeneralClassPositivityKernelAudit.lean, hash aecbf3bc23419945674e638eaa9a631f02abb751f6598d6888d9fe2077fc3213. Sa compilation est en cours selon le root. Les portes SCOPE_FREEZE_AUTHORIZED, FREEZE_AUTHORIZED, REPLAY_AUTHORIZED et FINAL_SCOPE_CLAIMS_CONFIRMED restent false.

## Inventaire, G039 et draft

generate_audit.py annonce les 11 modules finaux et 69 théorèmes, vérifie que les sources existent, que leurs imports sont topologiques, que les noms publics sont uniques et que le nombre de déclarations correspond à l’inventaire. L’import du script n’appelle pas main ; aucune génération implicite ne se produit. La porte a été ouverte séparément par le root pour l’unique génération observée.

prepare_scope.py exige les cinq revues, les 11 modules, 69 noms et les succès compilés des modules de preuve ainsi que de l’audit. Il compare, avant le gel, l’ensemble complet des sources Lean présentes avec le baseline G039, les 11 nouvelles sources et le module d’audit. Il conserve les JSON, snapshots et journaux de toutes les tentatives ; il vérifie les empreintes, le snapshot référencé, le délai, les threads et l’absence de warnings/errors sur les succès requis. Le manifeste garde les échecs avec les succès.

La préservation antérieure est substantielle. prepare_scope vérifie le hash du rapport précédent, toutes les empreintes des entrées précédentes et l’identité octet pour octet du registre. verify.py revalide le rapport et l’intégrité G039, les 1407 entrées antérieures, les 434 modules, les 2761 déclarations, les dépendances, les fichiers historiques protégés et les comptes du registre (262 affirmations, 41 vérifications). Le rejeu conserve les artefacts compilés et compare ensuite l’ensemble des sources et compilations au contenu figé.

Le draft 0.17 est comparé à l’empreinte du préflight archivé et à la constante correspondante dans prepare_scope.py : 6ee19f1c239f101a921db58f11b6cf9f058745c1aceeed58437f8e1e4c5921be. Il est inclus dans les sources relues et le contenu figé. Le préflight le distingue explicitement de la version 0.16 préservée.

L’inventaire des métadonnées évite de ramasser reviewed_inventory.json dans le glob avant de l’ajouter explicitement. Les notes mutables session.md et inverse_power_notes.md restent hors du contenu figé. Les huit artefacts de consultation sont collectés ; verify.py vérifie les sept noms obligatoires, l’artefact Luna et l’égalité exacte avec le contenu du dossier.

## Portes, rejeu et revendications

prepare_scope.py n’appelle aucun sous-processus, ne lance ni Lean ni Claude, et n’écrit le manifeste, l’inventaire et scope.json qu’après ouverture de sa porte. verify.py ne lance le rejeu que si REPLAY_AUTHORIZED est ouvert ; ce rejeu compile Lean et vérifie les générateurs antérieurs, mais ne relance pas Claude. Une lecture des commandes de génération antérieures ne révèle aucune commande Claude ou Anthropic. Rien de cela n’a été exécuté par cette revue.

verify.py exige les dix revendications positives et les neuf négatives prévues par prepare_scope.py. Le rapport final remonte chaque valeur de scope au niveau supérieur, puis le contrôle exige leur présence et leur valeur attendue. Les identifiants STATUS, SCOPE_KEY et verification_kind conservent l’intitulé général du lot et sont cohérents entre les scripts ; les revendications explicites distinguent les résultats formalisés des limites laissées ouvertes.

Les commandes de rejeu restent sous le verrou documenté flock. Les effets de bord sont localisés dans le chemin autorisé de rejeu : copie des entrées, contrôles des générateurs, compilations et écriture de validation_040. Le rejeu n’est pas autorisé actuellement.

## Avis

Les contrôles de préservation G039, d’inventaire source, d’empreinte du draft 0.17, d’essais compilés et de revendications sont cohérents dans les versions inspectées. La génération de l’audit a été explicitement autorisée par le root ; aucun gel ni rejeu implicite n’est possible. Aucun défaut bloquant de contrôle de flux ou de traçabilité n’a été trouvé. Le root pourra ouvrir séparément le gel après compilation réussie de l’audit et lecture des garde-fous.

