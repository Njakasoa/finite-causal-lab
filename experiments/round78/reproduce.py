"""Replay only the newly reviewed offline round78 checks in one bounded job."""
from hashlib import sha256
from pathlib import Path
import json
import signal
import shutil
import subprocess
import sys
import tempfile
import time
from .verify_leaves import ROOT,HERE


def stable(value):
    if isinstance(value,dict):return {k:stable(v) for k,v in value.items() if k!='elapsed_seconds'}
    if isinstance(value,list):return [stable(v) for v in value]
    return value


def main():
    signal.alarm(540);start=time.monotonic()
    manifest_path=HERE/'manifest.json'
    manifest_hash=sha256(manifest_path.read_bytes()).hexdigest()
    manifest=json.loads(manifest_path.read_text())
    assert manifest['status']=='FROZEN_REVIEWED_ROUND78'
    for p,digest in manifest['sha256'].items():assert sha256((ROOT/p).read_bytes()).hexdigest()==digest,p
    checks=[]
    with tempfile.TemporaryDirectory(prefix='fcl78_replay_') as tmp:
        folder=Path(tmp)
        try:
            for item in manifest['checks']:
                target=folder/item['output_name']
                extra=[str(folder/value[1:]) if value.startswith('@') else value for value in item.get('extra',[])]
                entry=[str(ROOT/item['script'])] if item.get('script') else ['-m',item['module']]
                result=subprocess.run([sys.executable,'-B',*entry,*extra,'--output',str(target)],
                                      cwd=ROOT,check=True,capture_output=True,text=True,timeout=540)
                actual=json.loads(target.read_text())
                assert actual['status'].startswith('PASS'),(item['module'],actual['status'])
                if item.get('kind')=='independent_stages':
                    assert actual['final_summary']==json.loads((ROOT/'experiments/round78_independent/finite_stationarity.json').read_text())['summary']
                    assert len(actual['phases'])==4 and all(p['records']==664 and p['status']=='PASS_CANONICAL_SCIENTIFIC_EQUALITY' for p in actual['phases'])
                    assert actual['parameters']['max_seconds']==540 and actual['parameters']['one_compute_process']
                    assert actual['manifest']['sha256']==manifest['leaf_manifest_sha256']['experiments/round78_independent/manifest.json']
                    record=dict(module=item['module'],status=actual['status'],sequential_exact_stages=4,
                                final_summary=actual['final_summary'],elapsed_seconds=actual['elapsed_seconds'])
                else:
                    expected=json.loads((ROOT/item['expected']).read_text())
                    assert stable(actual)==stable(expected),item['module']
                    record=dict(module=item['module'],status=actual['status'],elapsed_seconds=actual.get('elapsed_seconds'))
                checks.append(record)
            for p,digest in manifest['sha256'].items():
                assert sha256((ROOT/p).read_bytes()).hexdigest()==digest,('post-replay mutation',p)
            assert sha256(manifest_path.read_bytes()).hexdigest()==manifest_hash,'root manifest changed during replay'
        except BaseException as error:
            archive=HERE/('replay_failure_'+str(time.time_ns()))
            shutil.copytree(folder,archive)
            details=dict(error_type=type(error).__name__,message=str(error),
                         stdout=getattr(error,'stdout',None),stderr=getattr(error,'stderr',None))
            (archive/'error.json').write_text(json.dumps(details,indent=2)+'\n')
            raise
    out=dict(status='PASS',part='round78',actual_checks_replayed=len(checks),checks=checks,
             root_manifest_sha256=manifest_hash,independent_substages_replayed=4,scientific_summary=manifest['scientific_summary'],
             sha256=manifest['sha256'],claude_relaunched=False,historical_tests_relaunched=False,
             elapsed_seconds=time.monotonic()-start)
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':main()
