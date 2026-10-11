"""Replay both exact reconstructions and the independent 66-cell certificate."""
from pathlib import Path
from hashlib import sha256
import json, signal, subprocess, sys, tempfile, time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def stable(doc):
    return {key: value for key, value in doc.items() if key != 'elapsed_seconds'}

def check_manifest():
    manifest = json.loads((HERE / 'manifest.json').read_text())
    assert manifest['status'] == 'FROZEN_FAVORABLE_EXACT_REVIEW'
    for name, digest in manifest['sha256'].items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    return manifest['sha256']

def main():
    signal.alarm(540)
    started = time.monotonic()
    before = check_manifest()
    specs = [('experiments.round68.check', 'experiments/round68/verification.json'),
             ('experiments.round68_review.check', 'experiments/round68_review/verification.json'),
             ('experiments.round68_certificate_review.check', 'experiments/round68_certificate_review/verification.json')]
    results = []
    with tempfile.TemporaryDirectory(prefix='finite-causal-round68-') as folder:
        for number, (module, expected) in enumerate(specs):
            output = Path(folder) / f'check{number}.json'
            subprocess.run([sys.executable, '-B', '-m', module, '--output', str(output)],
                           cwd=ROOT, check=True, capture_output=True, text=True, timeout=180)
            result = json.loads(output.read_text())
            assert stable(result) == stable(json.loads((ROOT / expected).read_text())), module
            assert result['status'].startswith('PASS')
            results.append(result)
    root, models, independent = results
    for key in ('cells', 'coefficient_slots', 'positive_coefficients', 'excluded_faces'):
        assert root[key] == independent[key], key
    assert (root['cells'], root['coefficient_slots'], root['positive_coefficients'], root['excluded_faces']) == (66, 217800, 174063, 268)
    assert models['cases_count'] == 22 and models['explicit_mass_formulas_count'] == 308
    assert len(root['rejected_mutations']) == 4 and independent['arithmetic_exception_faces'] == 0
    assert independent['inverse_basis_identities'] == 66
    flattened = [(case['index'], case['sign'], row) for case in root['cases'] for row in case['cells']]
    assert len(flattened) == len(independent['rows']) == 66
    for (index, sign, left), right in zip(flattened, independent['rows']):
        assert (index, sign) == (right['index'], right['sign'])
        for key in ('number', 'simplex', 'orientation', 'c', 'd', 'coefficient_slots',
                    'positive_coefficients', 'rational_coefficient_sha256'):
            assert left[key] == right[key], (index, sign, key)
        for lf, rf in zip(left['excluded_faces_by_v_endpoint'], right['excluded_faces_by_v_endpoint']):
            assert [row['face'] for row in lf] == [row['face'] for row in rf]
    assert check_manifest() == before
    assert not (ROOT / 'experiments/round68_claude/run.json').exists()
    result = dict(status='PASS', uniform_cards=[54, 55], signed_cases=4,
                  independently_reconstructed_signed_contexts=22, explicit_mass_formulas=308,
                  profile_cells=66, coefficient_slots=217800, positive_coefficients=174063,
                  excluded_faces=268, arithmetic_exceptional_faces=0,
                  mass_inequalities=14, stored_nonnegative_inequalities=21,
                  only_mass_constraints_have_nonzero_multipliers=True,
                  scientific_replays=3, rejected_mutations=4, independent_inverse_basis_identities=66,
                  zero_masses_admitted=True, singular_matrices_admitted=True,
                  remaining_pure_line_indices=[114, 115], universal_alignment_proved=False,
                  universal_degree_bound=32, major_breakthrough_established=False,
                  claude68_launched_at_freeze=False, claude_timeout_seconds=3600,
                  claude_specific_payload_approval_pending_at_freeze=True,
                  sha256=before, elapsed_seconds=time.monotonic()-started)
    print(json.dumps(result, indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
