# Revue indépendante du workflow final — G043

Statut : `PASS_G043_INDEPENDENT_WORKFLOW_REVIEW`  
Relectrice : Luna Max  
Date : 14 octobre 2026

## Périmètre et méthode

J’ai lu intégralement `generate_audit.py`, `verify.py`, `integrate.py` et `prepare_scope.py`, sans appeler leur point d’entrée, sans importer ces scripts et sans lancer Lean ni ancien `--check`. La syntaxe active des quatre fichiers passe `ast.parse`. Les empreintes des trois scripts du reçu et celle de `prepare_scope.py` sont liées dans `independent_workflow_review.json`.

L’inventaire G043 lu est `reviewed_inventory.json`, SHA-256 `6c91711f2d1fbd3f0a131c39965b34f974523a0d6cd5f3324c5eabd39ec36c47`: 8 modules, 71 théorèmes/lemmes et 36 déclarations compilées non théorèmes. La somme détaillée des 8 comptes non théorèmes vaut 36. La carte de sources est identique à celle du reçu indépendant de recherche. Le manifeste donne 28 essais, 11 succès, 17 échecs ou expirations et 84 fichiers de traces.

## Constats de workflow

`generate_audit.py` charge le parseur imbriqué G041 seulement après avoir épinglé son empreinte sur le certificat G041. À partir de l’inventaire accepté, il retire les commentaires, contrôle les noms qualifiés uniques, l’absence de marqueurs d’admission, les empreintes source et l’ordre des imports. Il génère un audit Lean avec `#check` et `#print axioms` pour chaque théorème. Le mode génération refuse d’écraser un audit déjà présent; le mode `--check` compare le texte attendu sans réécriture.

`verify.py` lie le rejeu au baseline immuable, au certificat et reçu final G042, au snapshot du registre avant intégration, aux historiques, sources, builds, logs et dépendances. Son helper historique est limité à `preservation(check_registry=False)`; il ne lance aucun ancien `--check`. Le scope et l’inventaire sont hachés, les anciennes entrées ne peuvent être remplacées par un hash différent, et le rejeu copie les sources puis les contrôle après compilation. Il ajoute les 8 modules acceptés et l’audit, reconstitue la carte d’axiomes à partir des logs et vérifie les 478 anciens objets comme artefacts préservés. Le rejeu est séquentiel, fixe `-j2`/`LEAN_NUM_THREADS=2`, borne chaque commande à 540 secondes et le lot à 590 secondes. Le mode par défaut est le rejeu avec écritures; le mode `--check` est en lecture seule et exige le registre pré-intégration.

`integrate.py` appelle d’abord les contrôles de préservation, d’inventaire et de certificat. Il exige la revue globale indépendante avant mutation du registre, relie ses cinq comptes à la fois aux champs du certificat et aux valeurs attendues (487 modules, 3137 déclarations auditées, 71 nouvelles, 9 recompilées, 50 générations), et vérifie les 36 déclarations non théorèmes de l’inventaire. Il contrôle le registre 262/44 avant l’intégration, crée les sauvegardes avant les écritures et limite le delta de claims à FCL-073 et FCL-075. Le contrôle final utilise `preservation(check_registry=False)`, vérifie le registre 262/45, les empreintes des documents et les sauvegardes, sans exécuter le `--check` pré-registre après mutation.

`prepare_scope.py` refuse d’écraser un scope existant. Il refait les contrôles de préservation, vérifie les comptes 8/71/36 et la somme non théorèmes, compare l’audit généré à la source présente, relie les deux revues aux empreintes des sources/scripts, puis gèle par SHA-256 tous les fichiers pré-certificat du nouveau lot, les huit sources, l’audit Lean, les pièces de consultation Claude et les traces d’essais. Les exclusions post-certificat sont explicites; la note de session finale est séparée et le reçu d’intégration la désigne dans le nouveau lot. Les prérequis de scope/inventaire et les hashes correspondants sont également contrôlés par le vérificateur.

## Corrections vérifiées

Les trois corrections de Sol sont présentes dans les scripts actifs : le reçu final désigne `experiments/lean_general_private_tester_20261014/notes/session.md`; la construction et le contrôle de `preserved_prior_scopes` fusionnent les scopes imbriqués historiques et les scopes de premier niveau, en refusant les conflits divergents; les comptes 8/71/36 sont verrouillés, et les comptes de la revue globale sont comparés aux nombres effectivement certifiés puis aux valeurs finales attendues.

J’ai aussi trouvé un défaut bloquant dans la version active initiale de `integrate.py` pendant cette revue : `evidence()` assignait `scope, inventory` puis lisait `inv["compiled_non_theorem_declarations"]`, ce qui aurait levé `NameError` avant l’intégration. Le parent l’a corrigé en `inventory[...]`. La version fautive exacte est conservée dans `reviews/luna_workflow_integrate_before_name_fix.py` (SHA-256 `6086c89cd1238d1fccd5b17c1b3e99c1cb892cd37c562449a6a3f3a1245cf863`) et le correctif est consigné dans `reviews/root_workflow_name_fix.json` (SHA-256 `82ad3883ae0327f7911b4bd89278ad8425e6b6890bb240821a9d79d1877e465a`). La version corrigée avant précision de portée, SHA-256 `669c55376e027719ae9a6f624ae3d80c559582e8b8f9433b36c84734d9b3f6fc`, est également archivée à `reviews/root_workflow_integrate_before_scope_refinement.py`.

Après cette correction, le parent a précisé les deux paragraphes de portée de `integrate.py` sans modifier la logique. J’ai relu la version finale, SHA-256 `e267d451cb14d2326f70204e6e1b8da7214085e66a69a48cd03af16827050531`. Elle situe les obligations originales dans le périmètre `m,T≥2` et `0<r<m`, présente les variantes `T=0/1`, les interfaces étendues et les mémoires privées mises à jour comme extensions distinctes, et garde explicitement ouvert le raccord des constantes D6/générales. La copie exacte pré-retouche est conservée sous l’empreinte indiquée ci-dessus. Aucun changement de contrôle, de compte ou de chemin n’a été introduit dans cette précision de portée.

## Réserves opérationnelles non bloquantes

Le verrou Lean partagé doit être acquis par la commande appelante : `verify.py` ne lance pas lui-même `flock`. Le rejeu doit donc être lancé sous le verrou convenu par le labo. Le vérificateur hors ligne contrôle les retours, empreintes des objets et des logs, mais ne compare pas chaque champ `command`, `timeout_seconds` et `lean_threads` enregistré dans les rapports de build. Le chemin de rejeu actif fixe ces commandes, fils et plafonds dans le code haché; le contrôle supplémentaire de ces métadonnées serait un renforcement utile, pas un défaut observé du rejeu préparé.

Au moment de cette revue, aucun `scope.json` n’a encore été gelé; c’est l’état attendu avant `prepare_scope.py`. Je n’ai exécuté ni préparation, ni rejeu, ni intégration. Aucun fichier antérieur n’a été modifié par cette revue.

## Conclusion

Pour les versions actives vérifiées, je ne relève aucun blocage restant. Les trois constats Sol sont corrigés et le défaut temporaire de portée de variable est réparé et archivé. Les chemins de préservation et les compteurs sont reliés aux entrées gelées et au certificat; la séparation entre rejeu, contrôle hors ligne et mutation finale est explicite. Le PASS porte sur la cohérence statique du workflow relu, sous réserve d’utiliser le verrou externe convenu lors du rejeu et de garder la revue globale pré-registre comme l’exige l’intégrateur.
