"""Fast exact round39 audit and provenance; universal domains run separately.

No discovery scans or model calls are rerun. The four heavy domain replays
are separate bounded commands in the repository's top-level orchestrator.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
FOLDERS=('round39','round39_central','round39_claude')

def read(name):return json.loads((ROOT/name).read_text())
def inventory():
    paths=[]
    for name in FOLDERS:
        paths.extend(p for p in (ROOT/'experiments'/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not(name=='round39' and p.name=='reproduction.json'))
    paths.extend(ROOT/p for p in ('proofs/central_two_pair_general.md','reports/round39_review.md'))
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}
def command(argv):
    return subprocess.run([sys.executable,'-B',*argv],cwd=ROOT,text=True,capture_output=True,check=True,timeout=550).stdout

def run(report=None):
    start=time.monotonic();before=inventory()
    if report is None:assert before==read('experiments/round39/reproduction.json')['sha256'],'provenance changed'
    results={}
    with tempfile.TemporaryDirectory(prefix='finite-causal-round39-') as folder:
        dest=Path(folder)
        jobs=[
          ('soft_cube_faces.py',[],'soft_cube_faces.json'),
          ('check_phase_tables.py',['experiments/round39_central/phase_tables.json'],'phase_table_audit.json'),
          ('compare_reductions.py',[],'reduction_cross_checks.json'),
          ('check_reconstruction.py',[],'reconstruction_audit.json'),
          ('check_affine_feasibility.py',['experiments/round39/affine_phase_feasibility.json','experiments/round39_central/phase_tables.json'],'affine_feasibility_audit.json'),
          ('audit_piA_coverage.py',[],'piA_coverage_audit.json'),
          ('check_polytope_cover.py',['experiments/round39_central/piA_domains.json'],'piA_polytope_cover_audit.json'),
          ('check_gap_witness.py',['experiments/round39/gap_falsification.json'],'gap_witness_audit.json'),
          ('line_kappa_diagnostic.py',[],'line_kappa_diagnostic.json'),
        ]
        for script,args,name in jobs:
            path=dest/name;command(['experiments/round39/'+script,*args,str(path)])
            fresh=json.loads(path.read_text());assert fresh==read('experiments/round39/'+name),name
            results[name]=fresh
    meta=read('experiments/round39_claude/metadata.json')
    for name,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round39_claude'/name).read_bytes()).hexdigest()==digest,name
    assert meta['requested_model']=='claude-opus-5-5' and meta['requested_effort']=='high'
    assert meta['served_models']==['claude-opus-5-5'] and meta['timeout_seconds']==1800
    assert meta['status']=='success' and not meta['timed_out'] and meta['returncode']==0
    snapshot=read('experiments/round39_claude/input_snapshot.json');invocation=read('experiments/round39_claude/command.json')
    assert sorted(snapshot)==['RESEARCH_QUESTION.md','proofs/integer_gap_limit.md']
    for doc in invocation['authorized_documents']:assert sha256(snapshot[doc['path']].encode()).hexdigest()==doc['sha256']
    assert inventory()==before,'sources changed during verification'
    mutations=len(results['phase_table_audit.json']['mutations_rejected'])+len(results['piA_polytope_cover_audit.json']['mutations_rejected'])
    result={'status':'PASS','part':'fast_root_audit_universal_domains_are_separate','soft_phases':120,'affine_cases_excluded':100,'affine_relaxation_points':140,'reference_comparisons':50,'complement_comparisons':99,'reconstruction_checks':342,'domain_implications':70,'covered_simplexes':81,'mutations_rejected':mutations,'claude_status':meta['status'],'sha256':before,'max_simultaneous_local_computations':1,'local_process_limit_seconds':590,'elapsed_seconds':time.monotonic()-start}
    if report:report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();signal.alarm(590);print(json.dumps(run(args.report),indent=2,sort_keys=True))
