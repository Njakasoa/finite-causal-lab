# Commandes46

Chaque expérience Python est bornée à550s au plus. Les résultats exploratoires
et les paramètres sont archivés ; aucune grille ancienne répétée.

- `python3 -B experiments/round46/residual_probe.py`
- `python3 -B experiments/round46/mass_pair_probe.py`
- `python3 -B experiments/round46/radial_probe.py`
- `python3 -B experiments/round46/reverse_projection.py`
- `python3 -B experiments/round46/reverse_low_plus.py`
- `python3 -B experiments/round46/reverse_certificate.py`
- `python3 -B experiments/round46/check_reverse.py`
- `python3 -B experiments/round46/check_contract.py --write-coverage`
- `python3 -B experiments/round46_planar/probe_boundaries.py`
- `python3 -B experiments/round46_planar/build_certificate.py`
- `python3 -B experiments/round46_planar/check_certificate.py`

Les contrôleurs indépendants admettent `--output` pour rejouer dans un
répertoire temporaire. Le lanceur nouveau46 les exécute effectivement,
compare les rapports hors durées et vérifie les empreintes gelées.
Les tests historiques415 sont ceux du jalon45 (48,984s), sans modification
du noyau ni des tests ; ils ne sont pas annoncés comme réexécutés au tour46.

Claude : commande et paramètres exacts dans round46_claude/command.json ;
un seul appel Opus5.5High, délai1800s, durée646,613s. Aucun document joint.

- `python3 -B experiments/round46/dual_bound_probe.py` : quatre bornes
  d'énergie sur le seul simplexe1 bas/s+, aucune exclusion.
- `python3 -B experiments/round46_planar/audit_claude.py` : audit T0 exact
  après correction des divisions flottantes, premier essai conservé.
