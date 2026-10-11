# Validation ciblée 45

- `PYTHONPATH=src python3 -B -m unittest discover -s tests -v` : 415 tests PASS.
- `python3 -B -m experiments.round45.reproduce --baseline --report experiments/round45/reproduction.json` : archivage initial des empreintes.
- `python3 /tmp/finite-causal-round45-validation.py` : extrait par AST le raccord `round_forty_five` du lanceur global et l'exécute réellement ; quatre contrôles nouveaux PASS, sans rejouer les anciens lots.
- `python3 -B -m experiments.round45.reproduce` : commande autonome équivalente pour le lot nouveau ; ses contrôles comparent les JSON hors durées, les empreintes et la provenance Claude.
- `git diff --check` : contrôle du diff local.

Le contrôle ciblé vérifie aussi les 202 affirmations historiques, les six
seuls fichiers historiques modifiables et la seule mise à jour de l'empreinte
du lanceur dans la provenance du lot 4. Résultats et durées dans
round45_validation.json ; journal des tests dans round45_validation.log.
