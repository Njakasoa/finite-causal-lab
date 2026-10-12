"""Local provenance writer, with candidate status unless explicitly instructed."""
from pathlib import Path
import argparse,hashlib,json,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
HISTORICAL=(
    'experiments/round75/remaining_after.json','experiments/round75_construct/provenance.json',
    'experiments/round75_construct/curate.py','experiments/round75_construct/check.py','experiments/round75_construct/probe.py',
    'experiments/round75_construct/triangle_retry.py','experiments/round75_construct/family_curate.py',
    'experiments/round74_construct/model.py','experiments/round74_construct/mass_probe.py',
    'experiments/round74_construct/separator_probe.py','experiments/round74_construct/curate.py','experiments/round74_construct/check.py',
    'experiments/round65_separator/domain.py','experiments/round62_pure_cube/universal_polynomial.py',
    'experiments/round62_pure_cube/profile_domain.py','experiments/round62_pure_cube/probe_universal.py',
    'experiments/round72/full_stationarity.py','experiments/round64_double/model.py',
    'experiments/round51/soft_orders.json','experiments/round64_review/inventory.json',
    'proofs/mixed_full_stationarity_reconstruction.md','proofs/double_link_integer_obstruction.md',
    'proofs/mixed_mass_obstructions.md','proofs/mixed_mass_obstructions_75.md',
    'experiments/round75_construct/mass_obstruction_216_217.md','experiments/round75_construct/mass_obstruction_126_129.md',
)

def record(path):
    data=path.read_bytes();return {'path':str(path.relative_to(ROOT)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}

def run(output,frozen):
    previous=json.loads((ROOT/'experiments/round75_construct/provenance.json').read_text())
    for old in previous['owned_files']:
        assert record(ROOT/old['path'])['sha256']==old['sha256'],('frozen75 modified',old['path'])
    owned=[record(p) for p in sorted(HERE.rglob('*')) if p.is_file() and p.resolve()!=output.resolve() and '__pycache__' not in p.parts]
    review_root=ROOT/'experiments/round76_review'
    reviewed=[record(p) for p in sorted(review_root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts
              and p.suffix in ('.py','.json') and p.name not in ('provenance.json','manifest.json')]
    return {'status':'FROZEN_AFTER_EXPLICIT_ROOT_INSTRUCTION_AND_FAVOURABLE_INDEPENDENT_REVIEW' if frozen else 'CANDIDATE_AWAITING_FINAL_REVIEW_AND_EXPLICIT_FREEZE',
            'base_head_observed':'72bed7d5beaabcfae5b375fb989515d2f3c3d9b6',
            'owned_files':owned,'historical_read_dependencies':[record(ROOT/p) for p in HISTORICAL],
            'independent_review_read_dependencies':reviewed,'all_frozen75_owned_files_unchanged':True,
            'scope':'Ten labels/fifteen open signed obligations under MX72/DL65 contract; no global or external novelty assertion.'}

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--frozen-after-root-instruction',action='store_true');a=p.parse_args();out=run(a.output,a.frozen_after_root_instruction);a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'owned_files':len(out['owned_files']),'sha256':hashlib.sha256(a.output.read_bytes()).hexdigest()}))
if __name__=='__main__':main()
