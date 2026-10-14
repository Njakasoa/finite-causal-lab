# Revue de l’invocation Claude — 13 octobre 2026

## Portée

Cette revue porte sur l’autorisation et la configuration enregistrées dans `authorization.md`, `prompt.txt`, `run.py`, `command.json` et `run.json`, ainsi que sur la frontière des affirmations FCL-071/072 dans les documents d’état. Elle ne valide aucune preuve mathématique et ne constitue pas un audit de priorité historique.

## Autorisation et contenu transmis

`authorization.md` consigne la demande explicite de Claude via WSL, avec Opus 5.5 et effort élevé, pour les tâches complexes du laboratoire. Il borne cette consultation au seul prompt mathématique et exclut l’accès fourni au dépôt, aux annexes, aux outils, à MCP, ainsi que toute publication, contact, paiement ou nouvelle licence. Le document dit aussi que les propositions restent non validées jusqu’au contrôle Lean.

Le prompt est circonscrit à un théorème tensoriel et à des hypothèses mathématiques données. Il demande une stratégie de preuve et des lemmes explicites, exclut les expériences numériques, ne revendique aucune nouveauté et demande de ne pas utiliser d’outils ni le dépôt. `run.py` lit les octets de `prompt.txt` puis les envoie comme entrée standard à un unique processus; `command.json` indique `transmitted_documents: ["prompt.txt"]`. Aucun autre document du dépôt n’est joint au contenu transmis.

La commande fixe `/home/njakasoa/.local/bin/claude`, `--model claude-opus-5-5` et `--effort high`, conformément à Opus 5.5 High. Elle fixe `cwd=/tmp`, `--tools ""`, `--strict-mcp-config`, `--safe-mode` et `--no-session-persistence`. Ces artefacts établissent qu’aucun fichier du dépôt n’est fourni au prompt et que la commande demande une exécution sans outils/MCP. Ils ne démontrent pas une isolation du système de fichiers au niveau du système d’exploitation : le processus hérite de `os.environ` et `cwd=/tmp` n’est pas à lui seul une barrière d’accès absolue. La vérification confirme donc l’absence d’accès fourni par le protocole documenté, pas une impossibilité OS indépendante.

## Borne d’exécution et archivage

`run.py` fixe un délai de 540 secondes, soit neuf minutes, puis termine le groupe de processus à l’expiration; la fenêtre de grâce avant SIGKILL est de dix secondes, ce qui reste sous dix minutes au total. Le script vérifie que `run.json` n’existe pas avant de lancer, ne crée qu’un `Popen` et n’a aucune branche de relance automatique.

L’empreinte recalculée de `prompt.txt` est `d39c225854d852393ae1ad0ffbd08bbd017da2b3a561ad085d1198f0b7a60645`. Elle correspond aux valeurs de `command.json` et du `run.json` terminal. Celui-ci indique `TERMINAL_TIMEOUT`, `timed_out: true`, `returncode: 143`, `launched_once: true`, et 540,566 secondes écoulées pour un délai configuré de 540 secondes. Le PID consigné pendant l’exécution était 107729. `result.json` et `stderr.log` contiennent chacun zéro octet; leurs empreintes recalculées correspondent aux valeurs archivées, `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. L’empreinte terminale du prompt correspond aussi au manifeste.

**Aucune réponse ni proposition Claude n’a été reçue.** L’appel s’est terminé au délai fixé et n’a pas été relancé; aucun résultat n’a donc été validé ou considéré comme preuve. L’empreinte vide des deux journaux est compatible avec cette absence de sortie.

## Statut des affirmations de recherche

Les entrées G032 en tête de `README.md`, `STATE.md` et `RESEARCH_QUESTION.md` gardent FCL-071/072 parmi les objectifs ouverts; elles limitent explicitement les résultats compilés à D6 et disent que la construction en (O(q^{-3})) et la structure de tous les minimiseurs hors D6 restent ouvertes. `formal/degree_six/README.md` et `FORMALIZATION_PLAN.md` répètent cette frontière.

Les modules `GeneralTensorEventualConstruction.lean`, `GeneralTensorGlobalCurvature.lean`, `GeneralTensorNearStationarity.lean` et `GeneralTensorQuantitativeChord.lean` existent dans l’arborescence. Leur présence ne change pas le statut documentaire : les fichiers actuels n’annoncent pas FCL-071/072 comme entièrement clos. Aucune réponse Claude n’a été reçue; aucune nouveauté ni preuve n’est validée par cette consultation. Aucune compilation de ces modules ni validation de théorème n’est incluse dans cette revue.
