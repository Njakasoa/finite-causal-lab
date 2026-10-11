# Tour37 — faisabilité universelle rare/rare

Les scripts utilisent la bibliothèque standard et Fraction. Chaque calcul
est borné à470s, les reproductions à590s, exécutés séquentiellement.

- `residual_polynomials.py [output_directory]` construit16 polynômes génériques
  puis48 régions paramétrées. Les84840 coefficients de Bernstein/pouvoirs
  sont non négatifs. C'est un argument polynomial sur tout le domaine,
  distinct des contrôles finis qui suivent.
- `residual_identity.py [output_json]` contrôle109 normalisations EY/Ry.
- `check_corner_samples.py [output_json]` contrôle384 évaluations exactes.
- `build_optimal_witness.py [output_json]` construit quatre témoins complets.
- `check_optimal_witness.py input_json` reconstruit marges, stationnarité et
  toutes les inégalités de transport ;14 mutations sont rejetées.

La reconstruction indépendante du certificat universel est dans
`../round37_feasibility/`. La preuve de construction et de localisation
est `proofs/rare_optimal_construction.md`. Les cas numériques ne servent
pas de preuve universelle. Le contrôle de bord l5r4 n'est pas annoncé
comme une classe CP. Aucune rationalité pour les régimes centraux ni
nouveauté historique ou portée majeure n'est déduite de ces fichiers.
