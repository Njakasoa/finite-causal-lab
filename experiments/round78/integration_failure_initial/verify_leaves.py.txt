"""Read-only audit of reviewed leaf inventories and exact round78 totals."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import signal
import time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json',
         'reproduce.py','experiments/round4/entropy_provenance.json'}
CLOSED=[16,17,18,19,33,34,39,40,45,46,69,70,71,73,83,149,150,151]


def read(name):return json.loads((ROOT/name).read_text())


def check():
    start=time.monotonic();config=read('experiments/round78/freeze_config.json')
    baseline=read('experiments/round78/baseline.json');inventories=[]
    assert config['status']=='ALL_SCIENTIFIC_LEAVES_REVIEWED_AND_TERMINAL'
    for name,expected in config['leaf_manifest_sha256'].items():
        path=ROOT/name;assert sha256(path.read_bytes()).hexdigest()==expected,name
        data=json.loads(path.read_text());count=0
        if 'round78_aligned' in name:
            groups=[(str(path.parent.relative_to(ROOT))+'/',data['files']),
                    ('',data['historical_source_sha256']),('',data['bounded_history_source_sha256'])]
            assert data['status']=='FROZEN_REVIEWED_D6_113_BRIDGE'
        elif 'round78_review' in name:
            groups=[('',data['files']),('',data['read_dependencies'])]
            assert data['status'].startswith('FROZEN'),(name,data['status'])
        else:
            groups=[('',data['sha256'])]
            assert data['status'].startswith('FROZEN'),(name,data['status'])
        for prefix,hashes in groups:
            for relative,digest in hashes.items():
                full=prefix+relative
                if full in ALLOWED:
                    assert baseline['historical_sha256'][full]==digest,full
                else:assert sha256((ROOT/full).read_bytes()).hexdigest()==digest,full
                count+=1
        inventories.append(dict(manifest=name,status=data['status'],files=count))
    d=read('experiments/round78_aligned/verification.json')
    assert d['status']=='PASS_EXACT_D6_SC51_113_BRIDGE'
    assert d['catalogue_index']==113 and d['energy_degree']==d['ED_squared_distance_degree']==d['common_saddle_field_degree']==6
    assert d['layer_category_margins']==16 and d['rational_stationarity_equations']==8
    assert d['all_declared_equalities']==d['strict_other_slacks']==14
    assert d['positive_labeled_cells']==2136 and d['labeled_connected_vertices']==48
    b=read('experiments/round78_boundary/verification.json')
    assert b['presence_pattern_count']==80 and b['nontrivial_unoriented_cuts']==1840
    assert b['boundary_physical_dimension']=='N-3, not a fixed five'
    s=read('experiments/round78_independent/finite_stationarity.json')['summary']
    assert s['fully_excluded_supports']==CLOSED
    assert s['fully_excluded_rank_counts']=={'6':11,'5':7}
    assert s['profile_pencils_checked']==159
    assert s['profile_status_counts']=={'EXCLUDED_NO_INTERIOR_ROOT':61,'EXCLUDED_INTERIOR_NECESSARY_SIGN':55,'EXCLUDED_SINGLETON':43}
    assert s['record_status_counts']=={'NO_FINITE_MARGIN_BOUND':450,'EXCLUDED_BY_MARGIN_FARKAS':163,'EXCLUDED_BY_FINITE_CP_REDUCTION':26,'EXCLUDED_BY_FINITE_STATIONARITY':25}
    for source,destination in (('experiments/round78_aligned/proof.md','proofs/degree_six_catalogue_bridge.md'),
         ('experiments/round78_boundary/proof.md','proofs/population_boundary_connectivity.md'),
         ('experiments/round78_independent/derivation.md','proofs/independent_profile_obstructions_78.md')):
        assert (ROOT/source).read_bytes()==(ROOT/destination).read_bytes(),destination
    remaining=read('experiments/round78/remaining_after.json')
    assert remaining['independent_labels_remaining']==136
    assert remaining['known_realized_optimal_mixed_signed_obligations']==[[113,1]]
    for task in ('geometry','arithmetic'):
        run=read('experiments/round78_claude_'+task+'/run.json')
        assert run['status']=='TERMINAL' and run['returncode']==0 and not run['timed_out']
        assert run['timeout_seconds']==3600 and run['launched_once']
    return dict(status='PASS_REVIEWED_LEAVES_AND_SCIENTIFIC_TOTALS',inventories=inventories,
       independent_summary=s,remaining=remaining,
       D6_bridge=dict(index=113,sign=1,degree=6,margins=16,stationarity=8,equalities=14,strict_slacks=14),
       boundary=dict(presence_patterns=80,cuts=1840,physical_dimension='N-3'),
       source_sha256={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in
                      ('experiments/round78/verify_leaves.py','experiments/round78/freeze_config.json')},
       elapsed_seconds=time.monotonic()-start)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();signal.alarm(540);document=check()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(document,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:document[k] for k in ('status','inventories','elapsed_seconds')},indent=2))


if __name__=='__main__':main()
