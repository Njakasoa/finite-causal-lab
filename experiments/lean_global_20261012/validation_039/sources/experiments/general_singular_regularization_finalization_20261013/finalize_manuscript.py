#!/usr/bin/env python3
"""Append the checked 0.15 manuscript record and synchronize current summaries."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
registry = REPO / 'reports/claims.json'
before = read(registry)
data = read(registry)
math = REPO / 'experiments/lean_global_20261012/validation_038/verification.json'
certificate = REPO / 'experiments/manuscript_general_singular_regularization_sync_20261013/verification.json'
m = read(certificate)
assert m['status'] == 'PASS_WSL_MANUSCRIPT_V0_15_GENERAL_SINGULAR_REGULARIZATION_SYNC'
assert m['lean_validation_sha256'] == sha(math)
assert m['goal_complete'] is False
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 40
assert not any(d['version'] == '0.15-local' for d in data['manuscript_drafts'])
for key, mapping in m.items():
    if key.endswith('artifacts_sha256'):
        for rel, digest in mapping.items():
            assert sha(REPO / rel) == digest, rel
assert len(m['audited_lean_identifiers']) == 139
for key in ('all_14_mathematical_statements_and_13_proofs_preserved',
            'all_15_bibliographic_entries_preserved', 'all_124_previous_lean_identifiers_preserved'):
    assert m[key] is True, key
assert (HERE / 'manuscript_independent_review.md').exists()
data['manuscript_drafts'].append(m['registry_draft'])
data['manuscript_outputs'].append(m['registry_output'])
for key in before:
    if key not in {'manuscript_drafts', 'manuscript_outputs'}:
        assert data[key] == before[key], key
old = ('Les 26 fichiers manuscrits 0.2–0.14 et 128 artefacts de vérification antérieurs sont préservés ; '
       'synchronisation 0.15 en cours.')
new = (f"Les 26 fichiers manuscrits 0.2–0.14 et 128 artefacts de vérification antérieurs sont préservés ; "
       f"manuscrit 0.15-local et PDF WSL de {m['pages']} pages synchronisés avec G038, 139 identifiants Lean audités, "
       '14 énoncés, 13 preuves et 15 références antérieurs préservés.')
targets = []
for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md'):
    path = REPO / name
    content = path.read_text()
    assert content.count(old) == 1, name
    targets.append((path, content.replace(old, new, 1)))
manu_readme = REPO / 'manuscripts/degree_six/README.md'
s = manu_readme.read_text()
heading = '## Version 0.15-local — régularisation et récupération orientée, 13 octobre 2026'
assert heading not in s
end = s.index('\n') + 1
note = f'''{heading}

[Source 0.15](main_v0_15.tex) et [PDF WSL](main_v0_15.pdf), {m['pages']} pages, synchronisent G038 : régularisation de l’énergie EReal, transport des orientations, période positive commune et récupération entière des cibles rationnelles depuis une vraie graine GH, avec profil exact et offset uniforme. Le contre-exemple singulier est relié au vrai noyau canonique. Densité rationnelle, cibles irrationnelles, limsup, limite entière complète et pont causal général restent ouverts. Les 26 fichiers manuscrits antérieurs, 14 énoncés, 13 preuves et 15 références sont préservés ; 139 identifiants Lean audités. Certificat : `experiments/manuscript_general_singular_regularization_sync_20261013/verification.json`. Tout local, non soumis.

'''
write(registry, data)
for path, content in targets:
    path.write_text(content)
manu_readme.write_text(s[:end] + '\n' + note + s[end:])
write(HERE / 'manuscript_integration.json', {
    'status': 'PASS_G038_LOCAL_MANUSCRIPT_INTEGRATION',
    'verification_sha256': sha(certificate), 'pages': m['pages'],
    'source_sha256': m['registry_draft']['source_sha256'],
    'pdf_sha256': m['registry_output']['sha256'],
    'registry_after_sha256': sha(registry), 'goal_complete': False,
})
print(json.dumps({'status': 'PASS_G038_LOCAL_MANUSCRIPT_INTEGRATION', 'pages': m['pages']}))
