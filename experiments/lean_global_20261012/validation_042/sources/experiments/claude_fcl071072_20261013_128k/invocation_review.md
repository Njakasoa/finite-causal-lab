# Revue de l’invocation Claude FCL-071/072 — plafond 128 000 tokens

## Autorisation et périmètre

`authorization.md` consigne la demande humaine explicite : « Augmente la limite de tokens de Claude et relance la consultation Opus5.5High avec les45minutes pour avancer sur FCL-071/072. » `AGENTS.md` porte une règle complémentaire spécifique à FCL-071/072 : plafond de sortie 128 000 tokens, effort High, délai 2 700 secondes et validation Lean indépendante de toute avancée retenue. La limite de 45 minutes est donc l’exception explicitement autorisée; le plafond de dix minutes reste applicable aux autres expériences.

L’appel est archivé dans un dossier distinct des deux consultations précédentes. Le prompt porte sur les difficultés de FCL-071/072, les hypothèses mathématiques sont circonscrites, et la réponse est demandée comme stratégie/propositions de preuve. `run.py` ne lit et transmet que les octets de `prompt.txt`; `command.json` énumère uniquement ce fichier dans `transmitted_documents`. Aucun code ou autre fichier du dépôt n’est joint.

La commande enregistre `--model claude-opus-5-5`, `--effort high`, `CLAUDE_CODE_MAX_OUTPUT_TOKENS=128000`, `timeout=2700`, `--tools ""`, `--strict-mcp-config`, `--safe-mode` et `cwd=/tmp`. Ces réglages consignent l’absence de fichiers du dépôt fournis et une exécution demandée sans outils/MCP. Ils ne prouvent pas une isolation du système de fichiers au niveau OS : le script hérite de `os.environ` et `cwd=/tmp` n’est pas à lui seul une barrière absolue. Aucun secret n’a été lu.

La consultation précise que l’inférence passe par le service Claude explicitement demandé et que tout résultat reste une proposition jusqu’à la validation indépendante et la compilation Lean. Les appels précédents, terminés et archivés séparément, ne sont pas réutilisés comme preuve.

## Paramètres et empreinte du prompt

Le SHA-256 recalculé de `prompt.txt` est `3319df6fc15dca1f6327269e5fdce432e25595af6314cd297482b2146495d9a3`. Il correspond à `command.json` et au `run.json` courant. Le manifeste enregistre Opus 5.5, effort High, plafond 128 000 tokens, délai 2 700 secondes, seul prompt transmis, outils désactivés et répertoire de travail `/tmp`.

`run.py` refuse de repartir si `run.json` existe, crée un seul processus et n’a pas de branche de relance automatique. Le contrôle terminal unique de `run.json` donne `TERMINAL`, code retour 0, `timed_out=false`, durée 716,066 s sur une limite de 2 700 s, et `launched_once=true`. Aucun processus n’a été relancé ou arrêté.

Le JSON brut de résultat indique `subtype=success`, `is_error=false`, `stop_reason=end_turn`, un tour et le modèle réellement utilisé `claude-opus-5-5`. `modelUsage` confirme 74 799 tokens de sortie, dont 65 028 tokens de réflexion, avec un plafond enregistré de 128 000. L’empreinte recalculée de `result.json` est `21a9c4e207d66fdf28a133418c7a45e0dd3c2ffeaf3af73218a6f695b3f5ad5c`; celle de `stderr.log`, vide, est `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. L’empreinte de `response.md` est `f31f96a7a3df1333dd57c07a34e58a1a651baa331fd1c448f727aec97291a087`; son contenu correspond à la chaîne `result` du JSON, avec un saut de ligne final.

La réponse reste une proposition mathématique textuelle. Cet appel n’a joint aucun artefact de compilation Lean; sa configuration archivée désactive les outils et le MCP. Aucune proposition de la réponse n’est donc considérée comme une preuve formalisée ou une validation de FCL-071/072. Toute avancée retenue doit être auditée indépendamment et compilée dans Lean.
