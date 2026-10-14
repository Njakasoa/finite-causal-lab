# Revue indépendante de l’invocation — contre-expertise globale du laboratoire

Date : 13 octobre 2026. Cette revue porte sur l’autorisation, la commande locale, le paquet transmis et l’archivage terminal. L’appel est terminé ; les détails et empreintes du résultat figurent plus bas. Je n’ai ni interrogé ni arrêté le processus pendant qu’il tournait.

## Autorisation et paramètres

`authorization.md` consigne une demande humaine explicite d’avis complet sur le laboratoire, après la consultation antérieure sur FCL-071/072. Elle autorise Claude Opus 5.5, effort High, avec le plafond persistant de `128000` tokens de sortie et `2700` secondes. Le dossier est présenté comme un paquet de recherche sélectionné ; l’avis est une contre-expertise, pas un théorème ni une validation Lean.

Le `run.py` gelé lance une seule fois `/home/njakasoa/.local/bin/claude` avec `-p`, `--model claude-opus-5-5`, `--effort high`, `--safe-mode`, `--tools ""`, `--strict-mcp-config`, `--no-session-persistence`, `--permission-mode dontAsk` et `--output-format json`. Le script ajoute `CLAUDE_CODE_MAX_OUTPUT_TOKENS=128000` à l’environnement du processus, fixe `cwd=/tmp`, transmet les octets de `prompt.txt` à l’entrée standard, puis archive stdout et stderr séparément. Il n’y a pas de boucle de relance. La limite de 2700 secondes est appliquée par le lanceur ; en cas de dépassement, celui-ci envoie SIGTERM, puis SIGKILL seulement si le processus ne termine pas dans les dix secondes suivantes.

Les paramètres enregistrés dans `command.json` concordent avec le lanceur. L’état terminal, le modèle/usage réellement enregistrés, le code retour, la durée finale et les empreintes sont vérifiés dans la section terminale ci-dessous.

## Paquet et empreintes transmis

Le processus ne reçoit que `prompt.txt` sur stdin ; le répertoire courant est `/tmp`, aucun chemin du dépôt n’est passé comme argument et les outils/MCP sont désactivés dans la commande. Le manifeste sélectionne 37 documents, et indique explicitement que le dépôt entier n’est pas transmis. Le paquet rassemble notamment les trois en-têtes d’état courant, les 262 affirmations avec hypothèses/statuts/éléments d’audit, les périmètres G032 et des modules Lean récents, les preuves centrales, le manuscrit 0.8 et ses documents d’audit. Les sélections partielles des trois fichiers d’état omettent leurs journaux historiques. Le manifeste indique aussi que le dossier ne contient pas les textes primaires eux-mêmes et interdit de prétendre les avoir lus.

J’ai recalculé, sans imprimer les corps documentaires, le SHA-256 de `prompt.txt` :

```text
bd2793deabfd2817b6c6ee81f22c5830fe32033a751b1b17141311b7e3265908
```

Il concorde avec `command.json`, `run.json` et `packet_manifest.json`. Le SHA du manifeste local est `7203665be4e90c07773d3f22a8f847d7d5a4b7e57020474613eb6d3abefc5a86`. Vérification automatisée locale : les 37 segments délimités dans le prompt correspondent tous aux empreintes `transmitted_sha256` du manifeste, sans segment manquant ou dupliqué ; les 37 sources locales correspondent aussi aux `original_source_sha256` consignés. Le paquet totalise 717353 caractères, dont 710089 caractères pour le contenu des documents et le reste pour les instructions et séparateurs du prompt.

Le manifeste ne sélectionne aucun fichier d’authentification ou de configuration secrète, et le prompt est la seule entrée applicative déclarée. Un scan ciblé du prompt pour des formats connus de clés/tokens (Anthropic, OpenAI, GitHub, AWS, Slack et blocs PEM) n’a trouvé aucun candidat ; ce contrôle ne peut pas prouver l’absence d’une chaîne secrète arbitraire. Je n’ai consulté ni affiché les variables d’environnement ou des valeurs d’identifiants. Le lanceur hérite de l’environnement nécessaire au client Claude ; cette revue ne certifie donc pas le mécanisme d’authentification externe ni le contenu de cet environnement. Aucune valeur d’authentification n’est enregistrée dans les métadonnées locales de commande.

## Résultat terminal et empreintes

La vérification après fin de l’appel trouve `run.json` à l’état `TERMINAL`, retour `0`, `timed_out=false`, durée `614.36476584 s` pour une limite de `2700 s`. `result.json` n’indique pas d’erreur et son `modelUsage` identifie `claude-opus-5-5`, avec `62210` tokens de sortie, dont `43711` de réflexion, sous le plafond demandé de `128000`. Le stop reason archivé est `end_turn`.

Empreintes SHA-256 recalculées localement : `result.json` — `b05127abb7552760ca981700aee828fcd30ab606a2db0222e413e5897498fc56`, conforme à `run.json` ; `response.md` — `a71d13ee1f4ddb6bad2e563e820b1750378a8e66dee95a53830c00bc407788d1` ; `stderr.log` vide — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Les archives contiennent donc un avis textuel non vide. La fin réussie du client et ces empreintes attestent l’archivage de l’appel, pas la correction des arguments de Claude.

## Limites

L’invocation respecte l’autorisation enregistrée : appel global borné, paquet sélectionné et empreinté, outils coupés, aucune session persistante, aucune relance automatique dans le script. L’avis de Claude reste une proposition à auditer indépendamment ; il ne constitue ni preuve mathématique, ni vérification exacte, ni compilation Lean. Toute avancée retenue doit être démontrée dans les sources formelles gelées et vérifiée séparément.
