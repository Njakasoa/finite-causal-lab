# Revue indépendante de la politique CLI Claude

Date : 2026-10-13

La politique locale correspond au choix enregistré : Claude Code CLI, modèle claude-opus-5-5, effort high, une seule passe agentique, plafond de sortie de 128 000 tokens et arrêt à 2 700 secondes. Le lot exclut l’API Batch et désactive les outils (--tools "", --strict-mcp-config), la persistance de session et les demandes d’autorisation interactives. Le répertoire de travail est /tmp. Les exécutables /usr/bin/env et /home/njakasoa/.local/bin/claude sont présents et exécutables sur cet hôte.

L’examen statique a révélé trois défauts matériels dans le helper initial : le kill pouvait échouer si le processus terminait juste avant l’échéance, le nettoyage attendait ensuite sans borne, et une erreur de Popen laissait run.json bloqué à STARTING. Le helper corrigé dans run.py traite la course ProcessLookupError, borne le nettoyage et archive les sorties partielles, distingue les erreurs de lancement, d’exécution, de réponse et de délai, et refuse de relancer un dossier contenant déjà run.json ou des résultats. Aucun chemin ne relance automatiquement l’appel. Le résultat et stderr sont créés sans écrasement; le statut terminal est écrit dans run.json. Pour que le calcul et le nettoyage tiennent dans les 2 700 secondes, le helper réserve quatre secondes (deux délais de nettoyage de deux secondes) et limite le temps de calcul à environ 2 696 secondes au plus. Cette réserve est consignée dans les métadonnées.

Le plafond de tokens est maintenant ajouté à la commande par /usr/bin/env CLAUDE_CODE_MAX_OUTPUT_TOKENS=128000; le helper Python ne copie, n’énumère, ne journalise ni n’affiche les valeurs de l’environnement. L’environnement du processus est hérité par le CLI, qui peut consommer les identifiants configurés pour son authentification. Le manifeste consigne les arguments et les empreintes, jamais le contenu de l’environnement.

Le préflight archivé reste intact. Ses empreintes de politique (97b69d7eca5862d4d3557e39e82d2f7569ed02d8943d8937cb0b5ffbaefbd4e9) et de prompt (93ccc2fc4674d13cc6ec8e02c0a7911886d762d8f3960b0d6a884cd19aa09222) concordent encore. Son empreinte du runner (728912de35a7e5743fb247de67744e180f7b02fce042a4ce4fd8914c959b1573) est antérieure aux corrections; le runner actuel a l’empreinte cb664bd930c35190729e625a8f299e61acd577864979553b01dee28648dabdf4. Les paramètres d’appel n’ont pas changé, mais ce préflight est une archive historique, pas le manifeste du code corrigé. Le helper recalculera le manifeste du runner avant tout lancement futur. Aucun appel Claude ni aucune inférence n’a été lancé dans cette revue.

La validation locale a réussi avec compile() et deux essais à Popen simulé : l’erreur de lancement produit TERMINAL_LAUNCH_ERROR, et la course d’expiration où le groupe a déjà disparu produit TERMINAL_TIMEOUT. Aucun processus externe n’a été démarré par ces essais.

Le contrôle demandé de G034 a été exécuté une seule fois avec :

~~~
python3 -B experiments/lean_general_profiles_20261013/verify.py --check validation_034
~~~

Résultat : PASS_LEAN_GENERAL_CENTERED_LAYER_PROFILES, 373 modules, 2 414 déclarations auditées, empreinte de verification.json 729081af844c3f8e7b5862b1a5f56a2db8afb810573244e08e0bbc5b43d47e8d. Ce mode a relu les journaux, sources, certificats et empreintes existants; il n’a pas recompilé Lean. Il concorde avec l’empreinte annoncée pour le jalon G034.
