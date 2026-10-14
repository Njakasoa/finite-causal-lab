# Manuscrit 0.14-local — extraction des minimiseurs et liminf G037

Ce lot crée uniquement des artefacts nouveaux. La source 0.13 et son PDF restent figés. Le brouillon `draft_main_v0_14.tex` reste non certifié ; seule la source préparée après acceptation du certificat G037 sert au rendu final. Le certificat Lean G037 accepté porte le SHA-256 `700daebe2146c5973f22f79c24a1a485460bfa29acb5639a509b857487ee4882`.

La préparation et le rendu ont été exécutés dans l’ordre :

```text
python3 -B experiments/manuscript_general_minimizer_extraction_sync_20261013/prepare.py validation_037
python3 -B experiments/manuscript_general_minimizer_extraction_sync_20261013/compile_wsl.py validation_037
```

Le rendu `attempt001` a produit un PDF de 33 pages, SHA-256 `829e654eac5744652d7cb6c409ed45055d8cfcae84b48805e3266a5a82237cea`. Il utilise Tectonic 0.17.0 épinglé sous WSL2, `--untrusted --only-cached`, sans téléchargement, shell escape, téléversement ni publication, avec timeout de 540 secondes. Chaque essai garde instantané, journaux, PDF éventuel et JSON. Les revues visuelles et documentaire sont consignées dans `internal_review.md` et dans le dossier de finalisation. `verify.py validation_037` contrôle ces pièces avant l'installation locale du PDF et du certificat ; `verification.json` fait foi pour le statut final.

La préparation vérifie la conservation des 24 fichiers manuscrits antérieurs (0.2–0.13), des 17 artefacts 0.13 et des 35/25/33 artefacts de vérification historiques. Elle préserve littéralement 14 énoncés, 13 preuves, 15 références et 114 anciens identifiants Lean, puis audite 10 identifiants G037 supplémentaires.
