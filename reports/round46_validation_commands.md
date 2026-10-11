# Validation ciblée46

Le noyau `src/` et les tests existants restent inchangés. Les415 tests
réussis au jalon45 (48,984s) sont une preuve historique conservée ; ils
ne sont pas annoncés comme exécutés de nouveau au tour46.

- `python3 -B -m experiments.round46.reproduce --baseline --report experiments/round46/reproduction.json` : archive les empreintes du lot gelé.
- `python3 /tmp/finite-causal-round46-validation.py` : vérifie la conservation des203 anciennes affirmations et des fichiers scientifiques historiques, puis extrait par AST et exécute le nouveau raccord réel du lanceur global.
- `python3 -B -m experiments.round46.reproduce` : commande autonome équivalente ; quatre contrôles réellement exécutés vers un répertoire temporaire, comparés hors durées aux rapports archivés.
- `git diff --check` : contrôle local du diff.

Les quatre contrôles sont MS46 (81060 coefficients), MR46 (6325), les48
identités de projection/pivots et la couverture, puis T0 de Claude
(328 identités exactes). Trente mutations scientifiques, quatre de
couverture et une de manifeste sont rejetées. Les grandes expériences
exploratoires et les anciens lots ne sont pas rejoués.
