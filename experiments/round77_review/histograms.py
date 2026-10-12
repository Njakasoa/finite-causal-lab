"""Count witnesses in the independently reconstructed final reports."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, json, signal, time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    paths = [Path(__file__)]
    rows = []
    all_witnesses = Counter()
    all_angles = Counter()
    for group in ('g48', 'g109', 'g162'):
        path = HERE / f'final_{group}/verification.json'
        paths.append(path)
        report = json.loads(path.read_text())
        assert report['status'] == 'PASS_INDEPENDENT_RATIONAL_REVIEW'
        for case in report['mass_obstructions']:
            counts = Counter((cell['source'], bool(F(cell['multipliers'][0]) or
                                                   F(cell['multipliers'][1])))
                             for cell in case['cells'])
            angles = Counter(cell['angle_map'] for cell in case['cells'])
            assert sum(counts.values()) == len(case['cells']) == case['geometry']['cells']
            all_witnesses.update(counts)
            all_angles.update(angles)
            rows.append(dict(group=group, index=case['index'], sign=case['sign'],
                             cells=len(case['cells']),
                             witnesses=[dict(source=source, has_added_gradients=gradients,
                                             cells=count)
                                        for (source, gradients), count in sorted(counts.items())],
                             angular_maps=dict(sorted(angles.items()))))
    assert len(rows) == 13 and sum(row['cells'] for row in rows) == 190
    direct_gradients = sum(count for (source, added), count in all_witnesses.items()
                           if source in ('Ga', 'Gb', '-Ga', '-Gb') and not added)
    direct_masses = sum(count for (source, added), count in all_witnesses.items()
                        if source.startswith(('1_', '2_')) and not added)
    combined_masses = sum(count for (source, added), count in all_witnesses.items()
                          if source.startswith(('1_', '2_')) and added)
    assert direct_gradients + direct_masses + combined_masses == 190
    output = dict(
        status='PASS_HISTOGRAMS_FROM_INDEPENDENT_REPORTS', cases=rows,
        witness_histogram=[dict(source=source, has_added_gradients=added, cells=count)
                           for (source, added), count in sorted(all_witnesses.items())],
        direct_gradient_cells=direct_gradients, direct_mass_cells=direct_masses,
        combined_mass_gradient_cells=combined_masses, angular_maps=dict(sorted(all_angles.items())),
        scope='Descriptive counts only; no new exclusion beyond the full exact checks.',
        elapsed_seconds=time.monotonic()-started,
        read_dependencies_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                  for p in paths})
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output/'witness_histograms.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output, sort_keys=True))


if __name__ == '__main__':
    main()
