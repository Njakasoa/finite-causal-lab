# Revue indépendante Luna du workflow G042 — 14 octobre 2026

**Conclusion : aucun constat bloquant dans les trois scripts finaux.** Cette revue porte sur le code statique et des fonctions pures uniquement. Elle ne certifie ni un rejeu G042 ni l’artefact de validation, qui restent à produire après gel du scope.

Scripts examinés :

- `generate_audit.py` — SHA-256 `aea6053805c87047ef536db4287682712f635b2027183762dca96f67d037310d`
- `verify.py` — SHA-256 `dd944fca89bbc2052f87f8f4bce6e4bce6f9c4b674c4364f22c9ecd5a200255`
- `integrate.py` — SHA-256 `4161ab3e4036e709733155e5d334a07a37c8248c218dfd048b24234e860365f0`

## Générateur et périmètre d’audit

Les trois fichiers passent `ast.parse`. Le générateur réutilise le parseur de commentaires G041 seulement après vérification de son empreinte contre le certificat gelé. Son parseur suit les ouvertures et fermetures de namespaces et sections nommées, qualifie les noms par les seules namespaces et extrait les déclarations `theorem`/`lemma`. L’exécution en mémoire des fonctions pures restitue exactement les 70 noms et les comptes de l’inventaire accepté ; les empreintes des sources sont vérifiées avant de produire le texte. La génération refuse d’écraser un module d’audit existant et `--check` compare sans écrire.

## Vérificateur, gel des entrées et limites d’exécution

Le vérificateur épingle le baseline G041, son registre avant intégration, son certificat et ses artefacts conservés. Il vérifie les 470 anciens builds et leurs copies, les 1 881 entrées historiques gelées, les dépendances, les journaux et les empreintes. Le jeu des nouveaux essais est dérivé du glob réel des fichiers JSON/log/Lean, comparé au manifeste et inclus en entier dans les entrées figées. Les sources acceptées, leurs instantanés et rapports de compilation propres sont contrôlés ; les modules frais sont disjoints des modules précédents avant compilation.

L’union `source_sha256` est reconstruite à partir du certificat précédent et des entrées de scope, en refusant tout remplacement d’ancienne empreinte. Les commandes G041 et la nouvelle commande `--check` sont comparées exactement. L’audit des axiomes est reconstruit depuis les vrais journaux, avec refus des doublons dans un journal et entre journaux. Le contrôle pur effectué sur les 470 journaux G041 a retrouvé exactement les 2 996 noms et listes du certificat ; un cas synthétique de doublon est rejeté.

Les appels Git et Lean de précontrôle passent tous par `checked_output`, borné à 20 secondes ; les autres commandes passent par `bounded_run`, limité à 540 secondes. Chaque sous-processus est lancé dans son propre groupe et celui-ci est tué sur expiration. Le rejeu séquentiel est borné par une échéance globale à 590 secondes, avec marge interne. La branche `--check` n’écrit pas et ne lance pas de commande de génération ou de compilation. Je n’ai exécuté ni `--check`, ni rejeu, ni intégration.

Le scope exige les reçus de revue, le registre avant intégration, le plan suivant et le checkpoint d’objectif. Les deux pièces de revue globale qui contiennent le SHA du certificat sont postérieures à celui-ci et restent donc hors de son union d’entrées ; ce choix évite un cycle de hachage. Le reçu consommé par `integrate.py` vérifie le SHA du certificat et celui de la note de revue. `final_integrity.json` épingle explicitement le JSON et la note de revue globaux, ainsi que les autres artefacts post-validation. Cette séparation pré/post-validation est cohérente.

## Intégration et conservation

`integrate.py` exige, au chemin fixe prévu, le reçu global indépendant de Luna avec statut, code retour, compteurs, SHA du certificat et SHA de la note correspondants, ainsi que le checkpoint actif et un plan non vide. Il vérifie que le registre courant correspond au snapshot avant de le modifier. Les copies de sauvegarde des quatre documents d’état et du README du manuscrit sont créées avant les écritures. Les mutations déclarées sont limitées aux deux claims FCL-073/FCL-075 (champs `status` et `evidence`), à l’ajout du jalon 44 et aux quatre sections documentaires. Le README du manuscrit 0.18 est contrôlé comme inchangé par le contrôle final.

Le contrôle final compare le registre au snapshot, vérifie la chaîne d’empreintes des documents et des sauvegardes, conserve explicitement les deux claims intégraux ouverts et fixe le statut du goal à actif. Les écritures de registre et de documents sont séquentielles ; en cas d’interruption du processus après une mutation, les sauvegardes permettent la restauration, mais le script ne fait pas de rollback automatique. C’est la principale limite opérationnelle du script d’intégration, sans constat bloquant pour l’exécution locale planifiée avec préconditions vérifiées.

## Contrôles réalisés et préconditions restantes

J’ai aussi comparé en lecture seule les empreintes courantes des cinq documents protégés aux empreintes G041 : toutes correspondent. Aucun source scientifique, registre, état, manuscrit, goal ou script n’a été modifié par cette revue ; seuls les deux présents artefacts de revue sont créés.

Avant le rejeu, l’orchestrateur doit geler le `scope.json` et le manifeste définitifs. L’appel de rejeu doit être enveloppé dans le verrou partagé externe `/tmp/finite_causal_lab_lean.lock` (`flock -w 45`), exigé par le labo mais non acquis à l’intérieur de `verify.py`. Le reçu global post-validation et l’intégration restent des étapes séparées ; aucune d’elles n’a été exécutée ici.
