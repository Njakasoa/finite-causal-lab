#!/usr/bin/env python3
"""Append the checked 0.16 manuscript record and synchronize current summaries."""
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
math = REPO / 'experiments/lean_global_20261012/validation_039/verification.json'
certificate = REPO / 'experiments/manuscript_general_class_limit_sync_20261014/verification.json'
m = read(certificate)
assert m['status'] == 'PASS_WSL_MANUSCRIPT_V0_16_GENERAL_CLASS_LIMIT_SYNC'
assert m['lean_validation_sha256'] == sha(math)
assert m['goal_complete'] is False
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 41
assert not any(d['version'] == '0.16-local' for d in data['manuscript_drafts'])
for key, mapping in m.items():
    if key.endswith('artifacts_sha256'):
        for rel, digest in mapping.items():
            assert sha(REPO / rel) == digest, rel
assert len(m['audited_lean_identifiers']) == 154
for key in ('all_14_mathematical_statements_and_13_proofs_preserved',
            'all_15_bibliographic_entries_preserved', 'all_139_previous_lean_identifiers_preserved'):
    assert m[key] is True, key
assert (HERE / 'manuscript_independent_review.md').exists()
data['manuscript_drafts'].append(m['registry_draft'])
data['manuscript_outputs'].append(m['registry_output'])
for key in before:
    if key not in {'manuscript_drafts', 'manuscript_outputs'}:
        assert data[key] == before[key], key
old = ('Les 28 fichiers manuscrits 0.2–0.15 et 155 artefacts de vérification antérieurs sont préservés ; '
       'synchronisation 0.16 en cours.')
new = (f"Les 28 fichiers manuscrits 0.2–0.15 et 155 artefacts de vérification antérieurs sont préservés ; "
       f"manuscrit 0.16-local et PDF WSL de {m['pages']} pages synchronisés avec G039, 154 identifiants Lean audités, "
       '14 énoncés, 13 preuves et 15 références antérieurs préservés.')
targets = []
for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md'):
    path = REPO / name
    content = path.read_text()
    assert content.count(old) == 1, name
    targets.append((path, content.replace(old, new, 1)))
manu_readme = REPO / 'manuscripts/degree_six/README.md'
s = manu_readme.read_text()
heading = '## Version 0.16-local — limite entière par classe, 14 octobre 2026'
assert heading not in s
end = s.index('\n') + 1
note = f'''{heading}

[Source 0.16](main_v0_16.tex) et [PDF WSL](main_v0_16.pdf), {m['pages']} pages, synchronisent G039 : densité rationnelle exacte et énergétique, approximation positive, majoration de la vraie norme bords inclus et limite entière par classe vers le minimum variationnel effectivement ensemencé, fini et atteint. D et une période suffisante P>0 sont choisis avant toutes les classes ; toute suite divergente restant dans une classe est couverte. Le cas matriciel exceptionnel donne une constante nulle. Aucune graine n’est postulée minimisante, aucune minimalité de période ni égalité entre constantes des résidus n’est affirmée. Critère complet du noyau, positivité des classes obstructives, déficits inverse-puissance, conséquences D6/générales/opérationnelles, causal général et antériorité restent ouverts. Les 28 fichiers manuscrits antérieurs, 14 énoncés, 13 preuves et 15 références sont préservés ; 154 identifiants Lean audités. Certificat : `experiments/manuscript_general_class_limit_sync_20261014/verification.json`. Tout local, non soumis.

'''
write(registry, data)
for path, content in targets:
    path.write_text(content)
manu_readme.write_text(s[:end] + '\n' + note + s[end:])
write(HERE / 'manuscript_integration.json', {
    'status': 'PASS_G039_LOCAL_MANUSCRIPT_INTEGRATION',
    'verification_sha256': sha(certificate), 'pages': m['pages'],
    'source_sha256': m['registry_draft']['source_sha256'],
    'pdf_sha256': m['registry_output']['sha256'],
    'registry_after_sha256': sha(registry), 'goal_complete': False,
})
print(json.dumps({'status': 'PASS_G039_LOCAL_MANUSCRIPT_INTEGRATION', 'pages': m['pages']}))
