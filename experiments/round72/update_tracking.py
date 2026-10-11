"""Append PL71 without rewriting previous claims or external source audits."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = (ROOT / 'experiments/round72/milestone.md').read_text()


def main():
    records = json.loads((ROOT / 'experiments/round72/leaf_freezes.json').read_text())
    assert len(records['leaves']) == 3
    for row in records['leaves']:
        path = ROOT / row['manifest_path']
        assert sha256(path.read_bytes()).hexdigest() == row['manifest_sha256']
        manifest = json.loads(path.read_text())
        assert 'FAVORABLE' in manifest['status']
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        path = ROOT / name
        text = path.read_text()
        assert '## Jalon 72' not in text
        first, rest = text.split('\n', 1)
        path.write_text(first + '\n\n' + SUMMARY + rest.lstrip('\n'))
    claim = json.loads((ROOT / 'experiments/round72/claim.json').read_text())
    path = ROOT / 'reports/claims.json'
    text = path.read_text()
    assert len(json.loads(text)['claims']) == 245
    marker = '\n  ],\n  "external_source_audits"'
    assert text.count(marker) == 1
    position = text.index(marker)
    formatted = '\n'.join('    ' + line for line in json.dumps(claim, indent=2, ensure_ascii=False).splitlines())
    path.write_text(text[:position] + ',\n' + formatted + text[position:])
    path = ROOT / 'reproduce.py'
    text = path.read_text()
    old = '    round_seventy_one = json.loads(command(["-B", "-m", "experiments.round71.reproduce"], echo_output=False))\n'
    new = '    round_seventy_two = json.loads(command(["-B", "-m", "experiments.round72.reproduce"], echo_output=False))\n'
    assert text.count(old) == 1 and 'round_seventy_two' not in text
    text = text.replace(old, old + new)
    old = '                      "pure_line_last_card_obstruction": {k:v for k,v in round_seventy_one.items() if k not in ("sha256", "elapsed_seconds")},\n'
    new = '                      "mixed_co_obstructions": {k:v for k,v in round_seventy_two.items() if k not in ("sha256", "elapsed_seconds")},\n'
    assert text.count(old) == 1
    path.write_text(text.replace(old, old + new))
    provenance = ROOT / 'experiments/round4/entropy_provenance.json'
    text = provenance.read_text()
    old_hash = json.loads(text)['sha256']['reproduce.py']
    assert text.count(old_hash) == 1
    provenance.write_text(text.replace(old_hash, sha256(path.read_bytes()).hexdigest()))
    print('Tracking updated: FCL-246; six historical files only.')


if __name__ == '__main__':
    main()
