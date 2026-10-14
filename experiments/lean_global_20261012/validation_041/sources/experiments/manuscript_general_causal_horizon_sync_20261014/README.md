# Manuscrit 0.18 — pont causal à horizon fini

Ce pipeline part de `manuscripts/degree_six/main_v0_17.tex` et de son PDF acceptés, immuables. Les 32 fichiers manuscrits et 254 artefacts antérieurs sont épinglés dans `frozen_baseline.json`. Les 14 énoncés, 13 preuves, 15 références et 172 identifiants Lean précédents doivent rester littéralement conservés.

La préparation actuelle concerne seulement le brouillon `main_v0_18_draft.tex`, les scripts et leur préflight. Aucun PDF ni certificat final ne doit être généré avant l'acceptation de G041 et la libération root. Les scripts sont importables sans exécution et ont tous une garde `main`.

Depuis la racine du dépôt, les vérifications préalables sont :

```sh
python3 experiments/manuscript_general_causal_horizon_sync_20261014/create_draft.py
python3 experiments/manuscript_general_causal_horizon_sync_20261014/prepare.py --draft-check
python3 experiments/manuscript_general_causal_horizon_sync_20261014/prepare.py --record-draft-check
```

`create_draft.py` refuse d'écraser un brouillon différent. Les révisions de revue sont archivées dans le dossier avant leur remplacement. `--draft-check` est en lecture seule. `--record-draft-check` archive le brouillon et son contrôle, puis écrit `draft_preflight.json`; il ne prépare aucune source finale. Ce préflight doit être enregistré après stabilisation de tous les scripts et documents de ce dossier. G041 doit geler le brouillon, ce préflight et tous les chemins de `pipeline_inputs_sha256`, en excluant `root_release.json`, qui contient les portes d'action mutables. Aucun de ces inputs ne sera modifié après le gel.

Root ouvre les portes uniquement après revue et acceptation de `experiments/lean_global_20261012/validation_041/verification.json`. Dans `root_release.json`, root renseigne `status=ROOT_RELEASE_G041`, `accepted_global_validation=true`, le statut exact du certificat, son empreinte et les empreintes du brouillon et du préflight revus. Root active ensuite `allow_final_preparation` et `allow_candidate_render`. Les portes de vérification finale et d'installation restent fermées jusqu'aux revues visuelles. Les identités mathématiques épinglées restent constantes lorsque ces portes sont ouvertes par étapes; chaque préparation et rendu archive la version exacte de la libération utilisée.

Les commandes après libération sont :

```sh
python3 experiments/manuscript_general_causal_horizon_sync_20261014/prepare.py validation_041
python3 experiments/manuscript_general_causal_horizon_sync_20261014/compile_wsl.py validation_041
python3 experiments/manuscript_general_causal_horizon_sync_20261014/verify.py validation_041 --candidate-check
python3 experiments/manuscript_general_causal_horizon_sync_20261014/review_pages.py validation_041
```

Le rendu candidat emploie seulement `/tmp/finite-causal-tex-wsl/tectonic`, épinglé par SHA-256 et le manifeste antérieur, sous WSL, avec `--untrusted --only-cached`, les caches existants dans `/tmp` et un timeout de 540 secondes. Aucun téléchargement ni installation de dépendance n'est implémenté. Sources, commandes, journaux, PDFs éventuels et métadonnées de chaque rendu sont archivés, échecs et expirations inclus. Un rendu sans métadonnées finales est considéré vivant et ne peut être relancé automatiquement.

`review_pages.py` prépare les images des pages de la nouvelle section et leurs voisines, plus la première et la dernière page. L'option `--pages 1,41,42` permet un choix explicite. Ce script ne valide aucune revue visuelle. `verify.py --candidate-check` contrôle les noms Lean, la résolution des références, les caractères, la géométrie des pages et l'absence de nouveau débordement par rapport au PDF 0.17.

Après les revues root et Luna, `internal_review.md` doit contenir les empreintes exactes de la source, du PDF candidat et de G041, puis les marqueurs `REVUE_FINALE_G041_MANUSCRIT_ACHEVEE`, `REVUE_VISUELLE_ROOT_G041_MANUSCRIT_ACHEVEE` et `REVUE_VISUELLE_LUNA_G041_MANUSCRIT_ACHEVEE`. Ce fichier est un résultat de revue postérieur au gel, pas un input manuscrit initial. Root peut alors ouvrir `allow_final_verification` et `allow_installation`, puis exécuter :

```sh
python3 experiments/manuscript_general_causal_horizon_sync_20261014/verify.py validation_041
```

Cette dernière commande seule peut installer le PDF 0.18 et créer `verification.json`. Elle ne modifie ni registre, ni état, ni goal, ni manuscrit ou certificat antérieur. L'installation et le certificat final sont immuables une fois produits. Aucune soumission ou publication n'est implémentée.
