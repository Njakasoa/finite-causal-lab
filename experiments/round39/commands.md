# Commandes du travail root39

Python standard et Fraction ; aucun solveur flottant. Depuis la racine du
dépôt. Chaque script de calcul pose son alarme interne (470s au maximum
pour les diagnostics,590s pour le replay rapide). Les reproductions des
quatre domaines universels sont séparées et bornées à570s chacune.

## Audits exacts

```bash
python3 -B experiments/round39/check_phase_tables.py experiments/round39_central/phase_tables.json experiments/round39/phase_table_audit.json
python3 -B experiments/round39/compare_reductions.py experiments/round39/reduction_cross_checks.json
python3 -B experiments/round39/check_reconstruction.py experiments/round39/reconstruction_audit.json
python3 -B experiments/round39/affine_phase_feasibility.py experiments/round39/affine_phase_feasibility.json
python3 -B experiments/round39/check_affine_feasibility.py experiments/round39/affine_phase_feasibility.json experiments/round39_central/phase_tables.json experiments/round39/affine_feasibility_audit.json
python3 -B experiments/round39/audit_piA_coverage.py experiments/round39/piA_coverage_audit.json
python3 -B experiments/round39/check_polytope_cover.py experiments/round39_central/piA_domains.json experiments/round39/piA_polytope_cover_audit.json
python3 -B experiments/round39/check_gap_witness.py experiments/round39/gap_falsification.json experiments/round39/gap_witness_audit.json
```

La première version du programme d'élimination affine est conservée dans
`affine_phase_feasibility_initial.py.txt`, avec commande et SHA256 dans
`affine_feasibility_initial_run.json`. Elle atteint470s, code142, sans
conclusion. La version améliorée élimine les demi-espaces parallèles
plus faibles par multiplication positive ; elle conserve les certificats
de Farkas et termine en5,269s. Ce n'est pas une relance identique.

## Diagnostics bornés et tentatives de certificat

```bash
python3 -B experiments/round39_central/analyze_profiles.py --profile 100 100 60 2 1 --output experiments/round39/asymmetric_rare_profile.json
python3 -B experiments/round39/joint_stationarity_diagnostic.py experiments/round39/joint_stationarity_diagnostic.json
python3 -B experiments/round39/line_kappa_diagnostic.py experiments/round39/line_kappa_diagnostic.json
python3 -B experiments/round39/line_domains.py experiments/round39/line_domains.json
python3 -B experiments/round39/line_bernstein_attempt.py --s -1 --triangle low --ordering 'A>B' --event p10
python3 -B experiments/round39/line_bernstein_attempt.py --s -1 --triangle high --ordering 'A<B' --event p10
python3 -B experiments/round39/line_multi_multiplier.py 0
python3 -B experiments/round39/line_mc_multiplier.py 0
```

Le diagnosticκ permet jusqu'à8 subdivisions dyadiques ; les douze profils
traités passent sans subdivision. Les essais paramétriques conservés
emploient les cartes exactes de line_domains.json. Les recherches de
multiplicateurs utilisent une permutation déterministe de graine39 et
au plus100 itérations rationnelles. Un échec concerne ces formes de
certificat ; il ne prouve ni existence de racine admissible ni impossibilité
d'une autre preuve. Les temps présents dans les journaux sont descriptifs.

## Reproduction partitionnée après gel

```bash
python3 -B -m experiments.round39.reproduce
python3 -B experiments/round39_central/reproduce.py --baseline
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle low
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle high
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle low
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle high
```

Le lanceur global reproduce.py appelle ces commandes séparément, avec
600s maximum par sous-processus et un seul calcul enfant à la fois.
Le temps total de la reproduction agrégée peut dépasser dix minutes ;
aucune expérience individuelle n'est autorisée à les dépasser. Aucun
appel Claude, aucune recherche de nouvelles racines et aucune découverte
numérique ne sont relancés par ces commandes de validation.
