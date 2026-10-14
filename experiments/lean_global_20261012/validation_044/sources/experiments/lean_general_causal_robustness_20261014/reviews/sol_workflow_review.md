# Revue indépendante Sol du workflow G042 — 14 octobre 2026

**Conclusion : aucun constat bloquant restant pour les deux scripts dans les versions ci-dessous.** Revue statique et contrôles de fonctions pures seulement. Sol n’a exécuté ni main du générateur/vérificateur, ni rejeu, ni --check, et n’a modifié aucun des scripts. La contre-revue finale des trois scripts, dont integrate.py, ainsi que l’exécution appartiennent à Luna. Cette acceptation des deux scripts ne vaut pas certificat G042 compilé ni acceptation du script distinct d’intégration.

Versions finales examinées : generate_audit.py SHA256 aea6053805c87047ef536db4287682712f635b2027183762dca96f67d037310d ; verify.py SHA256 b1d7dddd84581bb5bee1e29c6d35b574adf443f693f199637207f2beb4420eed. Copies exactes dans sol_workflow_reviewed_* aux côtés du présent rapport. Les défauts initiaux restent conservés dans sol_workflow_review_preliminary.md. L’inventaire root examiné a SHA256 cf76a74f3260f9d6b5a1379b78f0d22809da5e76f150c947426e8bf3abf13688.

## Inventaire, parseurs et portée

La syntaxe AST des deux scripts est valide. Le parseur de commentaires G041 est épinglé par son empreinte dans le certificat précédent et son import n’exécute pas le main historique. La pile du générateur distingue namespaces et sections nommées ; seules les namespaces qualifient les noms. Les sept sources actuelles utilisent les formes de déclaration reconnues. Les70 directives #check et70 directives #print axioms de GeneralCausalRobustnessAudit correspondent exactement, dans le même ordre, à l’inventaire accepté. Les sept empreintes de sources correspondent et les modules nouveaux sont disjoints des470 anciens.

L’inventaire distingue70 théorèmes/lemmes audités,22 définitions/abréviations compilées et92 déclarations au total. Les nombres attendus sont478 modules,3066 théorèmes audités et8 modules frais (sept modules de preuves et un audit). La contribution des deux sources Sol est34 théorèmes et9 définitions/abréviations ; les anciens inventaires Sol sont conservés avec une annexe distincte de comptage.

Le contrôle pur de la fonction finale axiom_map, extraite seule de l’AST sans exécuter le module, restitue exactement les2996 listes du certificat G041 depuis ses470 journaux. Il reconnaît les listes vides et les listes réparties sur plusieurs lignes. Un journal synthétique comportant un même nom avec sorryAx puis une liste vide est effectivement rejeté. Les archives G041 comptent2996 entrées et2996 noms distincts, donc les refus de doublons internes et entre journaux sont compatibles avec elles. Tous les48 générateurs hérités utilisent --check.

## Préservation et gel avant rejeu

Le baseline est épinglé par son SHA ; le certificat G041, son intégrité finale, les1881 inputs, les archives, les4976 fichiers historiques, les anciens journaux/olean, les dépendances et le commit sont revérifiés avant et après le rejeu. La disjonction des nouveaux modules et de l’audit avec les anciens est exigée avant toute compilation. Le jeu réel des sources Lean doit égaler exactement les anciens modules plus les sept nouveaux et l’audit.

Le scope doit contenir les sources acceptées, scripts generate/verify/compile/integrate, inventaire, JSON et textes des revues, rapports propres avec leurs snapshots et journaux, et manifeste des essais. Le manifeste doit égaler le glob réel des traces json/log/lean ; ses comptes sont recalculés, la présence de trois fichiers par essai est imposée et les paramètres540s/j2/immutabilité de source sont contrôlés. Chaque fichier d’essai doit ensuite figurer dans les inputs gelés. Un essai tardif omis fait échouer cette précondition.

La fonction expected_inputs construit l’union exacte du précédent certificat et du scope courant, refuse tout écrasement d’une ancienne empreinte, puis ajoute baseline, scope, JSON de revue et nouvel audit. Cette même union sert au snapshot avant exécution et doit égaler exactement source_sha256 dans check_artifacts/--check. Le contrôle final compare aussi chaque fichier courant et chaque copie archivée à son empreinte.

Les écritures directes sont limitées aux nouveaux répertoires de validation, aux nouveaux journaux/JSON et aux nouveaux olean. Les470 anciens compilés et journaux sont copiés, pas recompilés. Aucune écriture de registre, STATE, manuscrit ou archive antérieure n’est présente dans ces deux scripts. Les répertoires d’essais échoués restent conservés ; validation_042 doit être absent avant promotion du nouveau répertoire réussi. Le générateur écrit exclusivement le nouveau module d’audit et refuse d’écraser une source déjà existante.

## Exactitude du rapport et borne d’exécution

check_artifacts reconstruit les axiomes à partir de tous les journaux, refuse les doublons internes et entre journaux, puis exige l’égalité avec la map du rapport. Les noms sont exactement les2996 historiques plus les70 nouveaux ; seuls propext, Classical.choice et Quot.sound sont admis, et les anciennes listes restent identiques. Les hashes des anciens builds et de leurs copies restent fixés. Les49 clés et commandes de génération sont comparées exactement aux48 historiques plus le nouveau --check.

Le rapport courant remplace comptes, obligations, claims et replay_batches ; les anciens scopes passent sous preserved_prior_scopes. Tous les claims de tête, reviewed_new_claims et remaining_obligations sont comparés au scope courant. Les flags goal/FCL073 intégral/FCL075 intégral/graines générales/nouveauté/publication restent faux ; padding, rationalisation causale et graine initiale finie doivent être explicitement documentés. Ce workflow ne transforme pas le modèle de graine initiale finie en théorème sur toute mémoire privée mise à jour.

Une échéance globale SIGALRM à590s commence avant les préconditions. Chaque commande est séquentielle et reçoit au plus540s et au plus le budget global restant ; son groupe est tué en cas d’expiration, avec attente finale bornée. Les Lean sont lancés avec j2. Le rejeu doit être appelé sous le verrou partagé /tmp/finite_causal_lab_lean.lock.

La branche --check est en lecture seule : pas de génération ni compilation, seulement contrôle des artefacts, empreintes et axiomes. Elle exige délibérément le registre avant intégration. Le futur reçu indépendant de Luna et la mutation du registre relèvent d’integrate.py, hors de cette acceptation des deux scripts.

## Préconditions finales et limites de cette revue

Lors du constat final, scope.json, development_attempt_manifest.json et independent_workflow_review.json étaient encore à préparer. Leur absence fait échouer le workflow ; aucun PASS exécuté n’est donc affirmé. Leur contenu final, la revue complète d’integrate.py, le rejeu sous verrou puis l’unique --check restent à Luna et à l’orchestrateur. Le présent rapport et ses versions de scripts doivent être épinglés avant ces opérations.

Les deux sources Lean Sol sont restées gelées. Aucun goal partagé, ancien module, registre, état ni manuscrit n’a été modifié par Sol. Aucun commit, push, publication ou contact.
