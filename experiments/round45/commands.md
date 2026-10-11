# Commandes45

Tous les calculs Python sont bornés≤550s ; aucun ancien lot lourd rejoué.

## Construction et diagnostics

- `python3 experiments/round45_planar/build_forms.py`
- `python3 experiments/round45_planar/theta_edge_probe.py`
- `python3 experiments/round45_planar/high_minus_certificate.py`
- `python3 experiments/round45/eta_window_probe.py`
- `python3 experiments/round45/eta_window_probe.py --lower 1/3`
- `python3 experiments/round45/resultant_probe.py`
- `python3 experiments/round45/window_feasibility.py`

Les fenêtresη et le résultant restent mixtes ; les48 fenêtres sur profils
fixés sont vides. Aucun de ces diagnostics bornés ne prouve une exclusion
universelle. Les résultats et paramètres sont archivés.

## Vérification

- `python3 experiments/round45_planar/check_high_minus.py`
- `python3 experiments/round45/coverage_after.py --output experiments/round45/coverage_after.json`
- `python3 experiments/round45/check_contract.py`
- `python3 experiments/round45_planar/audit_claude.py`
- `python3 experiments/round45/check_claude_endpoint.py`
- `PYTHONPATH=src python3 -B -m unittest discover -s tests -v`
- `python3 -B -m experiments.round45.reproduce`

Le lanceur45 exécute les quatre nouveaux contrôles vers un dossier temporaire,
compare les résultats hors durées et vérifie la provenance. Son mode
`--baseline` vérifie seulement les résultats archivés et leurs empreintes.

## Claude

Commande structurée et paramètres dans round45_claude/command.json.
Opus5.5High, un appel autonome corrigé, plafond1800s, durée511,231s.
Aucun document joint, aucune relance. Les82 identités confirmées et la limite
F(1)<0 sont distinguées de l'exclusion MP45.
