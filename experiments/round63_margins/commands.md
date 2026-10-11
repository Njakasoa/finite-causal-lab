# Commandes et reproduction

Toutes les commandes ont été exécutées depuis la racine locale du dépôt,
avec `/bin/bash`, Python standard, option `-B` et sans appel externe.
Les programmes principaux ont une alarme de540s ; la limite globale de
quatre processus de calcul a été respectée.

Diagnostics exacts, distincts du certificat final :

```sh
python3 -B -m experiments.round63_margins.probe_closed --label Ga --ST --output experiments/round63_margins/Ga_ST_diagnostic.json
python3 -B -m experiments.round63_margins.audit_strict --output experiments/round63_margins/strong_diagnostic.json
```

Certificat final, sans écraser sa sortie archivée :

```sh
python3 -B experiments/round63_margins/check.py --output /tmp/round63_margins_replay.json
```

Le premier essai final avait échoué après les83contrôles scientifiques sur
une mutation de tuple ; voir errors.md. Après correction, le rejeu intégral
a donné PASS en28,460953s. Il reconstruit quatre matrices catégorielles, huit
annulations de directions de masse, les83simplexes, la totalité des664664
coefficients et leurs conversions inverses, les2573faces et quatre mutations.
La durée seule peut varier entre rejeux.

Contre-audit géométrique de la coupure78−, sans balayage de profils :

```sh
python3 -B - <<'PY'
import json
from fractions import Fraction as F
from pathlib import Path
from experiments.round63_margins.coverage import verify
from experiments.round63_gradient.cut_domain import domain
result = verify(domain(), extra_rows=[('r_ge_four',(F(1),F(0),F(0),F(0),F(-4)))])
result = {'status':'PASS', 'scope':'independent complete vertex and oriented boundary coverage of78-minus under r>=4', **result}
Path('/tmp/round63_cut_coverage_replay.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
PY
```

Résultat :16sommets,9facettes,17simplexes,87faces et158chaînes vérifiées.
La sortie originale est cut_coverage_review.json. L'interface extra_rows ne
permet que cette unique coupure, uniquement pour78,s=−1.

Root reproduit séparément les transformations exactes avec
`experiments.round63_review.check_transforms` et
`experiments.round63_review.check_negative78`, chacun avec `--output`.
Ces contre-audits ne sont pas importés par check.py de ce dossier.
