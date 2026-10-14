# Manuscrit 0.13-local : hypothèses du noyau G036

Ce lot produit uniquement `manuscripts/degree_six/main_v0_13.tex` et son PDF à partir du manuscrit 0.12-local gelé. Le certificat Lean G036 accepté reste `experiments/lean_global_20261012/validation_036/verification.json` (SHA-256 `081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9`). Aucune preuve Lean, conclusion scientifique ou revendication de nouveauté n'est ajoutée.

Les deux clarifications sont : la condition $q\to\infty$ dans la ligne G036 du tableau et dans son paragraphe ; les définitions génériques $p=r/m$, $\beta=Tr/m-\lfloor Tr/m\rfloor$, $g=Tp(1-p)$ et $V=T^2p(1-p)-\beta(1-\beta)>0$ avant $c=g/V$. Les 14 énoncés, 13 preuves, 15 références et 114 identifiants Lean de 0.12 restent identiques.

Commandes locales exécutées, sans accès réseau ni publication :

```text
python3 -B experiments/manuscript_general_singular_liminf_scope_sync_20261013/prepare.py validation_036
python3 -B experiments/manuscript_general_singular_liminf_scope_sync_20261013/compile_wsl.py validation_036
python3 -B experiments/manuscript_general_singular_liminf_scope_sync_20261013/verify.py validation_036
```

La compilation utilise Tectonic WSL2 `0.17.0`, SHA-256 `a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da`, avec `--untrusted --only-cached` et une limite de 540 secondes. Chaque essai conserve sa source, son journal, sa commande et son résultat. Le PDF comporte 32 pages ; les quatre avertissements typographiques distincts sont les mêmes que dans le PDF 0.12 (aucun nouveau). Les pages 1, 18, 25, 27 et 28 ont été rendues en PNG dans `/tmp/finite_causal_lab_v013_review/` pour revue visuelle.

Le certificat final `verification.json` contient les mappings de registre prêts à intégrer par le responsable du projet ; ce lot n'écrit ni `reports/claims.json`, ni `STATE.md`, ni les anciens manuscrits.
