"""Partitioned exact replay: one domain, or the symbolic baseline, per call."""
from copy import deepcopy
from pathlib import Path
import argparse,json,os,signal,subprocess,sys,tempfile,time
from freeze import HERE,ROOT,verify


def manifest_mutations(doc):
    tests=[]
    bad=deepcopy(doc);bad['version']=2;tests.append(bad)
    bad=deepcopy(doc);path=bad['owned_files'][0];bad['sha256'][path]='0'*64;tests.append(bad)
    bad=deepcopy(doc);path=bad['owned_files'].pop();bad['sha256'].pop(path);tests.append(bad)
    for bad in tests:
        try:verify(bad)
        except ValueError:pass
        else:raise AssertionError('manifest mutation accepted')
    return len(tests)


def main():
    signal.alarm(590);p=argparse.ArgumentParser();p.add_argument('--baseline',action='store_true');p.add_argument('--s',type=int,choices=[-1,1]);p.add_argument('--triangle',choices=['low','high']);p.add_argument('--report',type=Path);args=p.parse_args();start=time.monotonic()
    manifest=json.loads((HERE/'manifest.json').read_text());verify(manifest)
    if args.baseline:
        assert args.s is None and args.triangle is None,'baseline has no domain selector'
        command=[sys.executable,str(HERE/'check_model.py'),'--all']
    else:
        assert args.s is not None and args.triangle is not None,'select one domain or --baseline'
        command=[sys.executable,str(HERE/'check.py'),'--s',str(args.s),'--triangle',args.triangle]
    with tempfile.TemporaryDirectory(prefix='fcl40-central-') as folder:
        report=Path(folder)/'verification.json';env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
        process=subprocess.run(command+['--report',str(report)],cwd=ROOT,env=env,text=True,capture_output=True,timeout=580)
        if process.returncode:raise RuntimeError(process.stdout+'\n'+process.stderr)
        parsed=json.loads(process.stdout);detail=json.loads(report.read_text())
    verify(manifest)
    if args.baseline:
        result={'status':'PASS','kind':'baseline','identities':parsed['identities'],'rational_reconstructions':parsed['rational_reconstructions'],'cases':parsed['case_count'],'mutations_rejected':manifest_mutations(manifest)}
    else:
        result={k:v for k,v in detail.items() if k!='elapsed_seconds'};result['kind']='domain'
    result['elapsed_seconds']=time.monotonic()-start
    if args.report:args.report.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
