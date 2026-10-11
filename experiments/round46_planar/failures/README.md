# Audit T0 initial non admissible

La source `claude_t0_float_source.py.txt` utilisait `1 / 2`, `s / 3`
et `-s / 3` en Python. Ces expressions donnent des flottants. Bien que
les 328 comparaisons initiales aient affiché PASS, cette sortie ne satisfait
pas le contrat de vérification rationnelle exacte et n'est pas acceptée.
La sortie originale reste dans `claude_t0_float_report.json`.

Correction : `Fraction(1,2)`, `Fraction(s,3)`, `Fraction(-s,3)` et contrôle
explicite du type de tous les coefficients attendus. Le nouvel audit
rationnel donne PASS sur 328 identités ; seul le rapport définitif
`../claude_t0_audit.json` compte comme validation.
