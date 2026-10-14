# Audit indépendant Luna du correctif d’installation PDF

**Verdict : PASS_INSTALLATION_WORKFLOW_FIX_LUNA.** Le diff de `verify_pdf.py` par rapport à la copie conservée lors de l’échec est limité à deux corrections ciblées, réparties sur trois hunk du diff. Je n’ai identifié aucun affaiblissement d’un autre contrôle.

## Fichiers et portée

La version archivée `experiments/lab_scientific_review_20261014/history/installation_failure001/verify_pdf.py` a le SHA-256 `a5df185a52573b11b1790b5092abcc46f2008eac302370cce71becf29ad8f59d`. La version courante `experiments/lab_scientific_review_20261014/verify_pdf.py` a le SHA-256 `083bed8b1c0dc1c76c7e3f8a61b924dd9c3126d0c3c75b81d80d7d3cbeb1d981`. La métadonnée de l’échec préservé est `history/installation_failure001/failure.json` (SHA-256 `818329560ae131324ae3b4394dd38c338568d6dd20175dbad1fa53ec48e8404d`); elle confirme que l’échec précédent s’est produit avant l’écriture du certificat et sans changement du registre.

Le diff ne touche que `_certificate_artifacts` et l’ordre d’appel dans `install`. J’ai également lu les helpers de chemins de `common.py` (SHA-256 `7229c03def8a0a655b46553944746762ca41564154dae88af39424bf583cc7de`) et `latest_attempt` dans `compile_wsl.py` : `SESSION` est résolu en chemin absolu, `file()` résout les entrées d’évidence dans le dépôt, et le répertoire de tentative est construit sous `SESSION`. L’égalité avec `SESSION / "verification.json"` cible donc bien le fichier du certificat final, tandis que les reçus historiques ont des chemins propres distincts.

## Analyse des deux changements

1. L’ancien contrôle excluait tout fichier nommé `verification.json`, quelle que soit sa provenance. C’était trop large : les manifestes historiques G044 et 0.19, nécessaires comme pièces de preuve, ont ce nom. Le nouveau contrôle exclut uniquement `SESSION / "verification.json"`, c’est-à-dire le certificat en cours dont le hash ne peut pas figurer dans sa propre liste d’artefacts. Les autres `verification.json` restent collectés et hachés. La protection contre un fichier `render.lock` reste inchangée et continue de s’appliquer par nom partout dans la fermeture d’artefacts.
2. Le calcul de la fermeture et de ses empreintes est déplacé avant la copie de l’un ou l’autre PDF installé. Ainsi, une erreur de préflight ne laisse pas de copies de PDF sans certificat. Les destinations sont toujours contrôlées toutes deux avant copie, les copies existantes ne sont acceptées que si leur SHA correspond au candidat, les SHA source/PDF sont vérifiés après copie et le reçu final reste écrit par `write_once`.

Le reste du fichier est identique à la version archivée. Aucun contrôle de compilation, anonymat, nombre de pages, glyphes, texte hors page, tags, identifiants Lean, références/citations, avis visuels, hashes des sources, release ou destination n’a été modifié.

## Préflight et limite de cet avis

Root m’a indiqué qu’un préflight concret du nouveau calcul de fermeture passe avec 294 artefacts, qu’il comprend les reçus G044 et 0.19 et qu’il exclut le certificat lui-même. Je n’ai pas relancé l’installation ni le préflight; cet avis porte sur le diff et les règles de chemin, pas sur l’exécution de la tentative attempt003. Il ne certifie donc ni la copie ni le scellement final, et ne rend aucun des anciens PDF non certifiés valides. Les sources, scripts, PDF et registre n’ont pas été modifiés par cette revue.
