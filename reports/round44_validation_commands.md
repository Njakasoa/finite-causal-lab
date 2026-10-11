# Validation44 ciblée

Base :0b2d8519187868e36be000923d1fc6938fccecad.

1. Les contrôles scientifiques44 ont été exécutés séparément ; chacun est
   borné sous600s. Les résultats sont dans experiments/round44.
2. Premier lancement de tests sans PYTHONPATH : erreurs d'import conservées.
3. `PYTHONPATH=src python3 -B -m unittest discover -s tests -v` :415tests PASS.
4. Génération de l'inventaire avec le mode `--baseline --report` du lanceur44.
5. Exécution réelle de l'affectation `round_forty_four` extraite de l'AST
   du lanceur global par `/tmp/finite-causal-round44-validation.py`.
   Le mode par défaut reproduit les cinq contrôles nouveaux vers des
   fichiers temporaires et compare tous les champs, sauf les durées.
6. Contrôle des201 affirmations historiques, du périmètre des six fichiers
   de suivi modifiables et du seul nouveau SHA du lanceur dans la provenance4.

Les anciens lots scientifiques ne sont pas rejoués. Aucun simple contrôle
d'empreinte n'est présenté comme un nouveau contrôle mathématique.
