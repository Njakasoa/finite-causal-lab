# Revue de workflow Sol — constats initiaux conservés

Revue statique en lecture seule des scripts initiaux, sans exécution de leur main ni de --check. Version initiale generate_audit.py SHA256 82599f89bb5e581790bb436bce68bb473001071638f0ed8c5bfcef71f23f8c2d ; verify.py SHA256 be7360672873fc16a834b8b4125258fec4b3d4962a1d62484777d3854118f984. Les corrections appartiennent à root ; Luna gardera la contre-revue finale et l’exécution.

Constats transmis à root : gel non imposé des sources nouvelles et de tous rapports/snapshots/journaux/revues/scripts ; absence de reconstruction de la map d’axiomes en --check ; absence de garde de disjonction des nouveaux modules avec G041 avant les écritures ; scopes hérités non explicitement historiques ; claims top-level et liste des obligations non comparés au scope courant ; liste/commandes de génération contrôlées seulement par leur nombre ; borne globale de590s testée seulement après toute l’exécution. La gestion des sections nommées dans le parseur était également à corriger et root l’a déjà fait.

Contrôles purs effectués : AST Python valide sans exécution des scripts ; tous48 générateurs G041 sont en mode --check ; runner historique impose540s à chaque sous-processus et tue son groupe sur expiration ; import du parseur G041 sans action de main ; toutes écritures directes du nouveau workflow sont destinées à un nouveau répertoire de validation ou à de nouveaux olean (sous réserve de disjonction des modules).

Le parsing de tous les470 journaux G041 reproduit exactement la map des2996 noms du certificat, tous avec axiomes logiques admis seulement. Il y a2996 entrées et2996 noms distincts, aucun doublon ; un refus strict de doublons convient aux archives actuelles. Les diagnostics Lean du nouveau lot seront audités après le rejeu indépendant.

Cette note conserve les constats avant corrections et ne vaut pas acceptation finale. Les scripts corrigés feront l’objet de reviews/sol_workflow_review.md après notification de root.
