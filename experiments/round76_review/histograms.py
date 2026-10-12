"""Describe witnesses from the independently reconstructed final reports."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    paths=[Path(__file__)];rows=[]
    for group in ('g188','g190','g206'):
        path=HERE/f'final_{group}/verification.json';paths.append(path)
        report=json.loads(path.read_text());assert report['status']=='PASS_INDEPENDENT_RATIONAL_REVIEW'
        for case in report['mass_obstructions']:
            counts=Counter((cell['source'],bool(F(cell['multipliers'][0]) or F(cell['multipliers'][1]))) for cell in case['cells'])
            angles=Counter(cell['angle_map'] for cell in case['cells'])
            assert sum(counts.values())==len(case['cells'])==case['geometry']['cells']
            rows.append(dict(group=group,index=case['index'],sign=case['sign'],cells=len(case['cells']),
                             witnesses=[dict(source=source,has_added_gradients=gradients,cells=count) for (source,gradients),count in sorted(counts.items())],
                             angular_maps=dict(sorted(angles.items()))))
    assert len(rows)==15 and sum(row['cells'] for row in rows)==232
    output=dict(status='PASS_HISTOGRAMS_FROM_INDEPENDENT_REPORTS',cases=rows,
                scope='Descriptive witness counts only; no new exclusion beyond the full exact checks.',
                elapsed_seconds=time.monotonic()-started,
                read_dependencies_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'witness_histograms.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':main()
