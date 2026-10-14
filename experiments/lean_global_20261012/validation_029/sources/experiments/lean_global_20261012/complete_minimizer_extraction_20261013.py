#!/usr/bin/env python3
"""Finalize the frozen October 12 replay after local midnight on October 13."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import json
import runpy

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
completed = datetime.now(timezone.utc)
local_date = completed.astimezone(timezone(timedelta(hours=3))).date().isoformat()
assert local_date == '2026-10-13'
runpy.run_path(str(SESSION / 'finalize_minimizer_extraction.py'), run_name='__main__')
registry_path = REPO / 'reports/claims.json'
registry = json.loads(registry_path.read_text())
entry = registry['formal_verifications'][-1]
assert entry['id'] == 'LEAN-MINIMIZER-EXTRACTION-GLOBAL-ASYMPTOTIC-LOWER-20261012'
entry['started_date'] = entry['date']
entry['date'] = local_date
entry['verified_at_utc'] = completed.isoformat()
registry_path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n')
old_title = 'Lean : extraction des minimiseurs et minoration asymptotique globale — 12 octobre 2026'
new_title = old_title.replace('12 octobre', '13 octobre')
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md',
             'reports/lab_status_20261012.md', 'manuscripts/degree_six/README.md']:
    p = REPO / name
    t = p.read_text()
    assert t.count(old_title) == 1
    p.write_text(t.replace(old_title, new_title, 1))
p = REPO / 'formal/degree_six/FORMALIZATION_PLAN.md'
t = p.read_text()
old = '| Compacité, sous-suites et identification des marges limites | Ouvert |'
assert old in t
t = t.replace(old, '| Compacité, sous-suites et identification des marges limites | Compilé et audité : CentralLayerCompactness, IntegerMinimizerExtraction, LayerLimitFeasibility ; couches et gap réels extraits conjointement, profil constant et marges limites exactes |')
t = t.replace('| Limite globale sur toute la classe de congruence | Union finie compilée ; limites de chaque classe ouvertes |',
              '| Limite globale sur toute la classe de congruence | Minoration globale compilée ; majoration/récupération et limite complète ouvertes, union finie disponible |')
p.write_text(t)
p = SESSION / 'tensor_limit_obligations.md'
t = p.read_text()
first, rest = t.split('\n', 1)
p.write_text(first + '\n\n## Frontière après le rejeu validation_015 — 13 octobre 2026\n\n'
             'L’extraction depuis les vrais minimiseurs, le profil exactement constant, '
             'la compacité conjointe des couches et du gap, la faisabilité limite et '
             'les conditions CP des profils entiers sont compilées et auditées. Pour '
             'tout ε>0, finalement sur toute la classe q≡7mod45, '
             'q³(M_q−λ_q)>γE_*−ε. Restent majoration à limite positive, récupération '
             'entière au profil exact et limite complète, puis raccord causal et '
             'rattrapage historique. Les sections antérieures sont conservées comme historique.\n\n' + rest.lstrip('\n'))
p = SESSION / 'session.md'
p.write_text(p.read_text() + '\nValidation engagée le 12 octobre et achevée le 13 octobre 2026 '
             '(Indian/Antananarivo). Horodatage UTC : ' + completed.isoformat() + '. '
             'Le finaliseur gelé conserve son identifiant de session 20261012 ; '
             'le script `complete_minimizer_extraction_20261013.py` enregistre la date '
             'd’achèvement et actualise les lignes de compacité et de limite du plan. '
             'Les sources Lean, scripts gelés et rapports précédents ne changent pas.\n')
integrity_path = SESSION / 'minimizer_extraction_final_integrity.json'
integrity = json.loads(integrity_path.read_text())
integrity['registry_sha256'] = sha(registry_path)
integrity['completed_at_utc'] = completed.isoformat()
integrity['completed_local_date'] = local_date
for name in list(integrity['source_sha256']):
    integrity['source_sha256'][name] = sha(REPO / name)
for p in [Path(__file__), SESSION / 'tensor_limit_obligations.md',
          SESSION / 'minimizer_extraction_construction_review.md',
          SESSION / 'minimizer_extraction_next_steps.md']:
    integrity['source_sha256'][str(p.relative_to(REPO))] = sha(p)
report = json.loads((REPO / integrity['verification']).read_text())
assert all(sha(REPO / p) == h for p, h in report['source_sha256'].items())
integrity_path.write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'completed_local_date': local_date, 'verification': integrity['verification'],
                  'goal_complete': False, 'registry_sha256': integrity['registry_sha256']}))
