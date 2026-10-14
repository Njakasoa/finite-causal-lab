# Revue globale indépendante G041

J’ai lancé une seule fois, après le signal `G041_READY`, la commande archivée dans `luna_independent_check.json` : `python3 -B experiments/lean_general_causal_horizon_20261014/verify.py --check validation_041`. Elle s’est terminée avec le code 0 et le statut `PASS_LEAN_GENERAL_CAUSAL_HORIZON_MINIMAX`. Le certificat contrôlé est `experiments/lean_global_20261012/validation_041/verification.json`, SHA-256 `e79e85d73199d4cf75e258b8473d1820270d1797d3f5cbfcbbd97c1c11350685`.

Le contrôle a validé 470 modules, 2996 déclarations auditées, 166 nouvelles déclarations, 23 modules de preuve, 24 modules fraîchement recompilés et 48 contrôles de génération. Le certificat contient 1881 entrées gelées. Il vérifie aussi les liens avec G040, les sources, instantanés et objets compilés, journaux sans erreur ni avertissement, audit des axiomes, dépendances épinglées, HEAD et 4976 fichiers historiques protégés. Les 32 artefacts de manuscrit, 254 artefacts de vérification, 63 artefacts scratch et 16 artefacts de finalisation G040 sont préservés.

Au moment du contrôle, le registre correspondait encore exactement à la copie G040 : 262 affirmations et 42 jalons formels. Le contrôle précède toute mutation du registre et ne l’a pas modifié. Aucun rejeu, génération ou compilation supplémentaire n’a été lancé.
