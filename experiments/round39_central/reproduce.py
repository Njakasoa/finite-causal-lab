"""Partitioned exact replay: one margin domain or the finite baseline.

No invocation combines the four universal domains into one timed experiment.
"""
from hashlib import sha256
from pathlib import Path
from time import monotonic
import argparse,json,signal

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def inventory():
    return {str(p.relative_to(ROOT)):p for p in HERE.rglob('*') if p.is_file()
            and p.name!='manifest.json' and '__pycache__' not in p.parts and p.suffix!='.pyc'}


def check_manifest():
    manifest=json.loads((HERE/'manifest.json').read_text())
    if manifest['schema']!='finite-causal-lab/round39-central-manifest/v1':raise ValueError('manifest schema')
    files={row['path']:row['sha256'] for row in manifest['files']}
    expected=inventory();proof=ROOT/'proofs/central_two_pair_general.md';expected[str(proof.relative_to(ROOT))]=proof
    if set(files)!=set(expected):raise ValueError('complete manifest inventory')
    for name,path in expected.items():
        if sha256(path.read_bytes()).hexdigest()!=files[name]:raise ValueError('manifest file identity: '+name)
    return len(files)


def main():
    signal.alarm(570);parser=argparse.ArgumentParser()
    parser.add_argument('--s',type=int,choices=[-1,1]);parser.add_argument('--triangle',choices=['low','high'])
    parser.add_argument('--baseline',action='store_true');parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    if args.baseline==(args.s is not None or args.triangle is not None):parser.error('choose --baseline or both --s and --triangle')
    if not args.baseline and (args.s is None or args.triangle is None):parser.error('both --s and --triangle are required')
    if args.report and HERE in args.report.resolve().parents:parser.error('runtime reports must be outside the frozen inventory')
    start=monotonic();file_count=check_manifest()
    if args.baseline:
        from check_finite import verify
        report=verify();report['part']='baseline'
    else:
        from check_piA_domain import verify
        path=HERE/('piA_domain_s'+str(args.s)+'_'+args.triangle+'.json')
        report=verify(path,with_mutations=True);report['part']='piA_s'+str(args.s)+'_'+args.triangle
    report.update(manifest_files_checked=file_count,total_elapsed_seconds=monotonic()-start)
    if args.report:args.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':main()
