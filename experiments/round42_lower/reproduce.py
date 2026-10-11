"""Manifest-checked LP42 replay, complete or selected domain, JSON stdout."""
from copy import deepcopy
from pathlib import Path
import argparse, json, os, signal, subprocess, sys, tempfile, time
from freeze import HERE, ROOT, verify


def manifest_mutations(doc):
    cases = []
    bad = deepcopy(doc)
    bad['version'] = 2
    cases.append(bad)
    bad = deepcopy(doc)
    bad['sha256'][bad['owned_files'][0]] = '0'*64
    cases.append(bad)
    bad = deepcopy(doc)
    path = bad['owned_files'].pop()
    bad['sha256'].pop(path)
    cases.append(bad)
    for bad in cases:
        try:
            verify(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('accepted manifest mutation')
    return len(cases)


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--s',type=int,choices=(-1,1))
    parser.add_argument('--event',choices=('zero','p00'))
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--baseline',action='store_true')
    parser.add_argument('--report',type=Path)
    args = parser.parse_args()
    if args.baseline or args.all:
        if args.s is not None or args.event is not None or args.baseline and args.all:
            raise ValueError('exclusive selectors')
    elif (args.s is None) != (args.event is None):
        raise ValueError('select s and event together')
    started = time.monotonic()
    manifest = json.loads((HERE/'manifest.json').read_text())
    verify(manifest)
    if args.baseline:
        result = {'status':'PASS','kind':'baseline','mutations_rejected':0,
                  'scope':'complete local inventory and frozen dependencies; mathematical support contract checked separately by root42'}
    else:
        selectors = ['--all'] if args.s is None else ['--s',str(args.s),'--event',args.event]
        with tempfile.TemporaryDirectory(prefix='fcl42-lower-') as folder:
            report = Path(folder)/'verification.json'
            env = dict(os.environ)
            env['PYTHONDONTWRITEBYTECODE'] = '1'
            process = subprocess.run([sys.executable,str(HERE/'check.py')]+selectors+['--report',str(report)],
                                     cwd=ROOT,env=env,capture_output=True,text=True,timeout=530)
            if process.returncode:
                raise RuntimeError(process.stdout+'\n'+process.stderr)
            result = json.loads(process.stdout)
            if result != json.loads(report.read_text()):
                raise ValueError('stdout/report identity')
            result['kind'] = 'all_domains' if args.s is None else 'domain'
    verify(manifest)
    result['manifest_mutations_rejected'] = manifest_mutations(manifest)
    result['mutations_rejected'] += result['manifest_mutations_rejected']
    result['elapsed_seconds'] = time.monotonic()-started
    if args.report:
        args.report.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__ == '__main__':
    main()
