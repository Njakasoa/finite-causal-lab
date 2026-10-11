"""Freeze round68 science only after both independent reviews announce GEL."""
from pathlib import Path
from hashlib import sha256
import json, subprocess

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = 'bbcd97a5af2470184062a4ba95b036a8eebb8989'
ALLOWED = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json',
           'reproduce.py', 'experiments/round4/entropy_provenance.json'}

def main():
    # Human/root convention: call only after explicit favorable GEL messages.
    for folder in ('round68_review', 'round68_certificate_review'):
        manifest = json.loads((ROOT / 'experiments' / folder / 'manifest.json').read_text())
        expected = 'FROZEN_FAVORABLE_EXACT_CERTIFICATE_REVIEW' if folder == 'round68_certificate_review' else 'FROZEN_FAVORABLE_EXACT_REVIEW'
        assert manifest['status'] == expected
        if folder == 'round68_review':
            entries = [(entry['path'], entry['sha256']) for entry in manifest['owned_files'] + manifest['read_dependencies']]
        else:
            entries = list(manifest['own_files_sha256'].items()) + list(manifest['read_dependencies_sha256'].items())
        for name, digest in entries:
            assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    files = {ROOT / name for name in subprocess.check_output(
        ['git', 'ls-tree', '-r', '--name-only', BASE], cwd=ROOT, text=True).splitlines() if name not in ALLOWED}
    for folder in ('round68', 'round68_review', 'round68_certificate_review', 'round68_claude'):
        for p in (ROOT / 'experiments' / folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc' and not (
                    folder == 'round68' and p.name in ('manifest.json', 'reproduction.json')):
                files.add(p)
    files.update(ROOT / name for name in ('proofs/pure_line_54_55_obstruction.md',
                 'reports/round68_review.md', 'reports/round68_next_steps.md'))
    out = dict(status='FROZEN_FAVORABLE_EXACT_REVIEW', base_commit=BASE,
               scope='PL68:54/55 both signs;66cells;22context reconstruction;no general alignment;Claude68 not launched at freeze',
               sha256={str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in sorted(files)})
    (HERE / 'manifest.json').write_text(json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('Frozen files:', len(files))

if __name__ == '__main__':
    main()
