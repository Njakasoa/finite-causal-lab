"""Manifest-checked TG43 replay, temporary report, one JSON stdout object."""
from copy import deepcopy
from pathlib import Path
import argparse, json, os, signal, subprocess, sys, tempfile, time
from freeze import HERE, ROOT, verify


def manifest_mutations(document):
    cases = []
    changed = deepcopy(document)
    changed['version'] = 2
    cases.append(changed)
    changed = deepcopy(document)
    changed['sha256'][changed['owned_files'][0]] = '0'*64
    cases.append(changed)
    changed = deepcopy(document)
    path = changed['owned_files'].pop()
    changed['sha256'].pop(path)
    cases.append(changed)
    for changed in cases:
        try:
            verify(changed)
        except ValueError:
            pass
        else:
            raise AssertionError('accepted manifest mutation')
    return len(cases)


def main():
    signal.alarm(525)
    parser = argparse.ArgumentParser()
    parser.add_argument('--baseline',action='store_true')
    parser.add_argument('--all',action='store_true')
    parser.add_argument('--report',type=Path)
    args = parser.parse_args()
    if args.baseline and args.all:
        raise ValueError('exclusive baseline and all selectors')
    started = time.monotonic()
    document = json.loads((HERE/'manifest.json').read_text())
    verify(document)
    if args.baseline:
        result = {'status':'PASS','kind':'baseline','mutations_rejected':0,
                  'scope':'complete terminal inventory and frozen dependencies; no mathematical replay'}
    else:
        with tempfile.TemporaryDirectory(prefix='fcl43-terminal-') as folder:
            report = Path(folder)/'verification.json'
            environment = dict(os.environ)
            environment['PYTHONDONTWRITEBYTECODE'] = '1'
            process = subprocess.run([sys.executable,str(HERE/'check.py'),'--report',str(report)],
                                     cwd=ROOT,env=environment,capture_output=True,text=True,timeout=520)
            if process.returncode:
                raise RuntimeError(process.stdout+'\n'+process.stderr)
            result = json.loads(process.stdout)
            if result!=json.loads(report.read_text()):
                raise ValueError('stdout/report identity')
            result['kind'] = 'all_domains'
    verify(document)
    result['manifest_mutations_rejected'] = manifest_mutations(document)
    result['mutations_rejected'] += result['manifest_mutations_rejected']
    result['elapsed_seconds'] = time.monotonic()-started
    if args.report:
        args.report.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    main()
