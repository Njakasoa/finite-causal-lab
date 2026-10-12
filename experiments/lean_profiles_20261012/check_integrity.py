#!/usr/bin/env python3
"""Conservation of all historical scientific files and registry entries."""
from pathlib import Path
import hashlib
import json
import subprocess

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
BASELINE = json.loads((SESSION/'baseline_sha256.json').read_text())
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
           'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


changes = [p for p, digest in BASELINE['files'].items() if sha(REPO/p) != digest]
assert set(changes) <= ALLOWED, changes
old = json.loads(subprocess.check_output(['git', 'show', BASELINE['base_commit']+':reports/claims.json'],
                                       cwd=REPO, text=True))
new = json.loads((REPO/'reports/claims.json').read_text())
for key, value in old.items():
    if key != 'formal_verifications':
        assert new[key] == value, key
assert new['formal_verifications'][:-1] == old['formal_verifications']
assert new['formal_verifications'][-1]['id'] == 'LEAN-D6-PROFILES-PARTIAL-20261012'
report = json.loads((SESSION/'validation_001/verification.json').read_text())
assert report['status'] == 'PASS_LEAN_CANONICAL_CP_PB_COMPONENTS_CONDITIONAL_ASYMPTOTIC_BRIDGE'
for path, digest in report['source_sha256'].items():
    assert sha(REPO/path) == digest, path
for i in range(3):
    entry = new['formal_verifications'][i]
    assert sha(REPO/entry['verification']) == entry['verification_sha256']
result = {'status': 'PASS_HISTORICAL_CONSERVATION', 'base_commit': BASELINE['base_commit'],
          'historical_files': len(BASELINE['files']), 'unchanged_files': len(BASELINE['files'])-len(changes),
          'modified_documentation_only': sorted(changes), 'claims_preserved': len(old['claims']),
          'previous_formal_verifications_preserved': len(old['formal_verifications']),
          'current_formal_verifications': len(new['formal_verifications']),
          'new_verification_sha256': sha(SESSION/'validation_001/verification.json'),
          'manuscript_sha256': sha(REPO/'manuscripts/degree_six/main.tex'),
          'pdf_sha256': sha(REPO/'manuscripts/degree_six/main.pdf')}
(SESSION/'final_integrity.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
