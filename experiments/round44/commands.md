# Commandes44

Chaque expérience Python impose une alarme≤550s ; le lanceur global garde
un plafond600s par enfant. Aucun calcul historique lourd n'est rejoué.

## Production et diagnostic

- `python3 experiments/round44_middle/inspect_low_degree.py`
- `python3 experiments/round44_middle/circuit_and_physical.py`
- `python3 experiments/round44_middle/mass_obstruction_probe.py`
- `python3 experiments/round44_middle/conditional_mass_probe.py`
- `python3 experiments/round44_middle/joint_mass_order_precheck.py`
- `python3 experiments/round44/candidate_diagnostic.py`
- `python3 experiments/round44/inspect_critical.py --sign 1 --triangle low`
- `python3 experiments/round44/inspect_critical.py --sign 1 --triangle low --half 0`
- `python3 experiments/round44/inspect_critical.py --sign 1 --triangle low --half 1`
- `python3 experiments/round44/energy_comparison.py`

Les essais de masses, correcteurs, C et comparaison énergétique sont des
échecs de certificat, préservés. Aucun signe négatif de Bernstein n'est
interprété comme un contre-exemple physique.

## Vérification

- `python3 experiments/round44/check_domains.py`
- `python3 experiments/round44/check_determinant.py --sign -1`
- `python3 experiments/round44/check_determinant.py --sign 1`
- `python3 experiments/round44/check_physical_model.py`
- `python3 experiments/round44/check_claude_example.py`
- `PYTHONPATH=src python3 -B -m unittest discover -s tests -v`
- `python3 -B -m experiments.round44.reproduce`

Le mode `--baseline` contrôle la provenance et les résultats archivés ;
le mode par défaut exécute réellement les cinq contrôles nouveaux vers
un répertoire temporaire. Le premier lancement de tests sans PYTHONPATH
est conservé séparément, suivi du lancement corrigé de415tests PASS.

## Claude

Un seul appel CLI Opus5.5High avec délai1800s, terminé en810,477s.
Commande structurée, prompt original, résultat, stderr et empreintes sont
dans experiments/round44_claude. Aucune relance après attente. Le prompt
mal transcrit est conservé ; son erreur et l'évaluation sont explicites.
