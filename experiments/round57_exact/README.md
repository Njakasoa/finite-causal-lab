# SO57 — certificat exact

build.py utilise les supports numériques comme indices puis résout les
marges et stationnarités en Fraction. certificate.json est ensuite traité
comme donnée non fiable par check.py : toutes les cellules étiquetées,
le dual complet et cinq mutations sont contrôlés. La contre-reconstruction
indépendante se trouve dans round57_review/check_scalar.py.

Commande : python3 -B experiments/round57_exact/check.py --output /tmp/so57.json
La preuve analytique et le raccord IG/PB sont dans proofs/four_round_scalar_optimum.md.
