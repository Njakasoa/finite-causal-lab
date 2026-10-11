"""Manifest-checked p01 replay, all four domains or one selected domain."""
from copy import deepcopy
from pathlib import Path
import argparse, json, os, signal, subprocess, sys, tempfile, time
from freeze import HERE, ROOT, verify


def manifest_mutations(doc):
    cases=[]
    bad=deepcopy(doc);bad['version']=2;cases.append(bad)
    bad=deepcopy(doc);path=bad['owned_files'][0];bad['sha256'][path]='0'*64;cases.append(bad)
    bad=deepcopy(doc);path=bad['owned_files'].pop();bad['sha256'].pop(path);cases.append(bad)
    for bad in cases:
        try:verify(bad)
        except ValueError:pass
        else:raise AssertionError('manifest mutation accepted')
    return len(cases)


def run(command,report):
    env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
    result=subprocess.run(command+['--report',str(report)],cwd=ROOT,env=env,capture_output=True,text=True,timeout=530)
    if result.returncode:raise RuntimeError(result.stdout+'\n'+result.stderr)
    parsed=json.loads(result.stdout);stored=json.loads(report.read_text())
    if parsed!=stored:raise ValueError('stdout/report identity')
    return stored


def main():
    signal.alarm(540);parser=argparse.ArgumentParser()
    parser.add_argument('--s',type=int,choices=(-1,1));parser.add_argument('--triangle',choices=('low','high'))
    parser.add_argument('--all',action='store_true');parser.add_argument('--baseline',action='store_true')
    parser.add_argument('--report',type=Path);args=parser.parse_args();started=time.monotonic()
    if args.baseline or args.all:
        if args.s is not None or args.triangle is not None or args.baseline and args.all:raise ValueError('exclusive selectors')
    elif (args.s is None)!=(args.triangle is None):raise ValueError('s and triangle together')
    manifest=json.loads((HERE/'manifest.json').read_text());verify(manifest)
    with tempfile.TemporaryDirectory(prefix='fcl41-central-') as folder:
        folder=Path(folder)
        contract=run([sys.executable,str(HERE/'check_contract.py')],folder/'contract.json')
        if args.baseline:
            result={'status':'PASS','kind':'baseline','contract':contract,'mutations_rejected':0}
        else:
            selectors=['--all'] if args.s is None else ['--s',str(args.s),'--triangle',args.triangle]
            checked=run([sys.executable,str(HERE/'check.py')]+selectors,folder/'verification.json')
            result={k:v for k,v in checked.items() if k!='elapsed_seconds'}
            result.update(kind='all_domains' if args.s is None else 'domain',contract=contract)
    verify(manifest)
    result['manifest_mutations_rejected']=manifest_mutations(manifest)
    result['mutations_rejected']+=result['manifest_mutations_rejected']
    result['elapsed_seconds']=time.monotonic()-started
    if args.report:args.report.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
