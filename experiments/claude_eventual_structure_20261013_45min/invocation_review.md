# Revue de l’invocation Claude — délai de 45 minutes

## Autorisation et périmètre

`authorization.md` consigne la demande explicite de l’utilisateur : « mettre la limite Claude en 45 minutes ». `AGENTS.md` porte la même exception, limitée aux consultations Claude avec `timeout=2700` secondes; la limite ordinaire de dix minutes reste applicable aux autres expériences. Le nouveau dossier est distinct de l’appel de neuf minutes expiré, qui demeure préservé.

Le prompt demande une analyse mathématique circonscrite, avec hypothèses et quantificateurs explicités. `run.py` ne lit que `prompt.txt` et le transmet sur l’entrée standard; `command.json` indique que ce seul document est transmis. Aucun source Lean ou autre fichier du dépôt n’est joint. Les outils sont désactivés dans la configuration enregistrée (`--tools ""`, `--strict-mcp-config`, `--safe-mode`), et le répertoire de travail est `/tmp`.

L’autorisation et le prompt précisent que toute proposition restera non validée jusqu’à une vérification indépendante et une compilation Lean; la réponse Claude ne sera pas comptée comme preuve compilée.

Cette vérification établit l’absence de fichiers du dépôt fournis à la consultation et les réglages sans outils/MCP consignés. Elle ne démontre pas une isolation du système de fichiers au niveau du système d’exploitation : `run.py` hérite de `os.environ`, et `cwd=/tmp` ne constitue pas à lui seul une barrière d’accès absolue. Aucun secret n’a été lu.

## Paramètres et empreinte

La commande consigne le binaire WSL `/home/njakasoa/.local/bin/claude`, le modèle `claude-opus-5-5`, l’effort `high`, la sortie JSON, un plafond de 16 000 tokens et un délai de 2 700 secondes. L’empreinte recalculée de `prompt.txt` est `ed70a10ba7af4378e2e4074ca3a8d5387ec57f7887ec5878b444afbd43516bed`; elle correspond à `command.json` et au `run.json` courant. L’état lu est `RUNNING`, PID 110736, timeout 2700 secondes.

Le script refuse de repartir si `run.json` existe, démarre un seul processus et ne comporte pas de tentative automatique. Aucun processus n’a été relancé ou arrêté pendant cette vérification.

Après notification du parent, l’état terminal a été vérifié une fois : `TERMINAL`, `returncode: 1`, `timed_out: false`, 582,748 secondes écoulées, `timeout_seconds: 2700`, `launched_once: true`. L’appel s’est arrêté avant la limite de 45 minutes. `result.json` contient `is_error: true` et rapporte exactement : `API Error: Claude's response exceeded the 16000 output token maximum.` L’usage consigné identifie `claude-opus-5-5`, quatre tours, 64 000 tokens de sortie dont 63 999 tokens de réflexion. La limite configurée était de 16 000 tokens de sortie. `result.json` fait 1 942 octets et son SHA-256 recalculé, `e4910cb78a2260f45d54c890ae6813e0881edb4e9a378ee8c0f3d2c0455d55c6`, correspond à `run.json`. `stderr.log` est vide; son empreinte recalculée est `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, également conforme. L’empreinte terminale du prompt concorde avec les deux manifestes.

**Aucune réponse ni proposition mathématique exploitable n’a été reçue ou validée.** Le résultat est une erreur de plafond de sortie, pas une preuve, une formalisation ou un dépassement du délai de 45 minutes. Aucun nouvel appel n’est lancé dans cette revue.

## Intégrité du baseline G032

`baseline.json` consigne 576 entrées de source, 345 objets compilés et 2 181 déclarations auditées. Le certificat `validation_032/verification.json` contient exactement 576 entrées `source_sha256`; les 576 fichiers courants ont tous la même empreinte que le certificat. Le SHA du certificat correspond à `baseline.json`, tout comme le SHA du registre `reports/claims.json` et celui du manifeste d’intégrité final. Le certificat distingue 340 modules conservés et 5 fraîchement recompilés, soit 345 au total; il déclare 2 181 déclarations auditées, dont 19 nouvelles. Son compteur distinct `previous_milestone_inputs_preserved` vaut 554; il n’est pas confondu ici avec les 576 entrées du manifeste de sources.

Le manifeste G032 énumère 14 artefacts de manuscrit; leurs 14 empreintes courantes correspondent toutes au manifeste. Le certificat déclare aussi `manuscript_versions_0_2_through_0_7_preserved: true`, et le baseline inclut les artefacts 0.8. Dans l’arborescence courante, les 14 chemins de ce manifeste couvrent les fichiers non versionnés `main.tex`/`main.pdf` et les fichiers versionnés 0.3 à 0.8; le manifeste ne contient pas de chemin nommé `v0_2`. Je confirme donc les 14 artefacts hashés et le champ de préservation versionné du certificat sans attribuer aux deux fichiers non versionnés une version qui n’est pas indiquée dans leurs chemins.

Les modules de travail `GeneralTensorEventualConstruction`, `GeneralTensorGlobalCurvature`, `GeneralTensorNearStationarity` et `GeneralTensorQuantitativeChord` ne figurent pas dans l’inventaire source du certificat G032. La vérification confirme l’intégrité du baseline; elle n’ajoute aucun résultat mathématique ni aucune clôture de FCL-071/072.
