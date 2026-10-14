# Revue indépendante du workflow G044 — Luna Max

**Statut : `PASS_G044_INDEPENDENT_WORKFLOW_REVIEW`.** J’ai relu statiquement les trois scripts gelés `generate_audit.py`, `verify.py`, `integrate.py` et `prepare_scope.py` en complément. Cette revue précède le gel du scope. Aucun script, `--check`, replay, processus Lean ou commande de préparation n’a été lancé. À l’instant de la revue, `scope.json` et `validation_044/` n’existent pas.

## Génération et vérification

`generate_audit.py` importe le parseur de commentaires G041 après vérification de son empreinte contre le certificat G041. Il valide l’inventaire accepté, les empreintes des sources, l’ordre d’import et l’absence de marqueurs interdits (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`), puis produit les `#check` et `#print axioms` des sept théorèmes. Sa branche `--check` compare le texte attendu sans l’écrire; la branche sans argument, qui écrit le fichier d’audit, n’a pas été exécutée.

Dans `verify.py`, la branche `--check` est distincte de `replay()` : elle contrôle la chaîne de préservation, les entrées et artefacts puis retourne `PASS_G044_INDEPENDENT_OFFLINE_CHECK` sans lancer Lean ni écrire d’artefacts. La branche sans argument fait le rejeu et est la seule appelée par `main()` pour cette action; elle n’a pas été exécutée. La préservation vérifie les certificats et empreintes G043, les instantanés physiques, les sources, objets compilés, journaux de générations, les neuf dépendances épinglées et la révision de base. Pour la chaîne précédente, l’appel à l’assistant G043 utilise explicitement `preservation(check_registry=False)` : il ne lance pas l’ancien `--check` strict après mutation du registre.

Le registre cumulatif des scopes copie les 34 scopes préservés, ajoute le scope G043, contrôle les conflits et impose 35 entrées. Les comptes du futur rejeu G044 sont verrouillés par les assertions : 489 modules, 3144 déclarations auditées, 7 nouveaux théorèmes, 1 définition compilée, 2 modules nouvellement compilés et 51 contrôles de génération. Les preuves physiques et snapshots sont comparés à leurs empreintes avant acceptation. La revue n’exécute toutefois pas ces contrôles globaux; ils attendent le certificat et la contre-vérification distincte.

## Scope, exclusions et intégration

`POST_CERTIFICATE_EXCLUSIONS` est contrôlé à l’identique entre le scope et `verify.py`. `is_post_certificate_evidence` exclut aussi tout descendant d’un préfixe se terminant par `/`, notamment tout `integration_baseline/`. `prepare_scope.py` inclura dans les entrées gelées les fichiers G044 présents, l’audit Lean généré attendu, la source, les deux revues, le reçu et les essais, en appliquant ces exclusions avant de calculer les empreintes. La préparation n’a pas été appelée.

`integrate.py` exige d’abord le certificat G044 et la revue globale indépendante aux comptes exacts. Il impose ensuite une revue mathématique couvrant toutes les exigences originales, avec objectif identique au checkpoint, aucune exigence mathématique non vérifiée, `full_lab_solved=false` et `novelty_established=false`, avant toute mutation du registre. `final_check()` recontrôle l’intégration, les sauvegardes documentaires et la préservation, et garde le statut du goal actif avec mise à jour de l’outil explicitement en attente. Ces gardes rendent distincts l’audit scientifique, le certificat global et la vérification administrative finale.

Les trois scripts demandés sont immuables et leurs empreintes figurent dans le reçu JSON; `prepare_scope.py` est référencé séparément. Je n’ai identifié aucun défaut bloquant dans ce workflow statique. Les validations runtime, le scope et le certificat restent à produire par l’orchestration autorisée.
