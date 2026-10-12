"""Provenance writer; terminal freeze requires explicit root instruction.

All frozen constructor75/76 file hashes are checked before the sole output.
The independent reviewer must have stopped writing before terminal use.
"""
from pathlib import Path
import argparse,hashlib,json,signal

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
HISTORICAL=(
    'experiments/round76/remaining_after.json',
    'experiments/round75_construct/provenance.json','experiments/round76_construct/provenance.json',
    'experiments/round76_review/manifest.json',
    'experiments/round76_review/final_auxiliary/exposure_other/exposure_verification.json',
    'experiments/round76_review/initial_final_dual_agreement.json',
    'experiments/round75_construct/curate.py','experiments/round75_construct/check.py',
    'experiments/round74_construct/model.py','experiments/round74_construct/mass_probe.py',
    'experiments/round74_construct/separator_probe.py','experiments/round74_construct/curate.py','experiments/round74_construct/check.py',
    'experiments/round65_separator/domain.py','experiments/round62_pure_cube/universal_polynomial.py',
    'experiments/round62_pure_cube/profile_domain.py','experiments/round62_pure_cube/probe_universal.py',
    'experiments/round72/full_stationarity.py','experiments/round64_double/model.py',
    'experiments/round72_construct/pilot.py','experiments/round72_construct/newton_pilot.py',
    'experiments/round72_construct/mass_pilot.py','experiments/round72_construct/model.py','experiments/round72_construct/exact_roots.py',
    'experiments/round51/soft_orders.json','experiments/round64_review/inventory.json',
    'experiments/round76_review/model.py',
    'proofs/mixed_full_stationarity_reconstruction.md','proofs/double_link_integer_obstruction.md',
    'proofs/population_balancing_global.md','proofs/global_contrast_order.md',
    'experiments/round76_construct/mass_obstruction_76.md',
)

def record(path):
    data=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}

def run(output,frozen):
    preserved=[]
    for round_number,expected_sha in (
            (75,'04c20f407568cfb20239b5b2c18306b6defd67295bfeaa0b08199cc016f1392d'),
            (76,'7c8f5a5106a4239f7624a187d96c6c2a8335701838a320932f94771a054fe8b7')):
        path=ROOT/f'experiments/round{round_number}_construct/provenance.json'
        assert record(path)['sha256']==expected_sha,('frozen manifest modified',round_number)
        previous=json.loads(path.read_text())
        for old in previous['owned_files']:
            assert record(ROOT/old['path'])['sha256']==old['sha256'],('frozen file modified',old['path'])
        preserved.append({'round':round_number,'owned_files':len(previous['owned_files']),'all_owned_hashes_unchanged':True})
    owned=[record(path) for path in sorted(HERE.rglob('*'))
           if path.is_file() and path.resolve()!=output.resolve() and '__pycache__' not in path.parts]
    review_root=ROOT/'experiments/round77_review'
    reviewed=[record(path) for path in sorted(review_root.rglob('*'))
              if path.is_file() and '__pycache__' not in path.parts and path.suffix in ('.py','.json')
              and path.name not in ('provenance.json','manifest.json')]
    if frozen:assert (review_root/'manifest.json').is_file(),'terminal independent review leaf required'
    if (review_root/'manifest.json').exists():reviewed.append(record(review_root/'manifest.json'))
    return {'status':'FROZEN_AFTER_EXPLICIT_ROOT_INSTRUCTION_AND_FAVOURABLE_INDEPENDENT_REVIEW' if frozen else 'CANDIDATE_AWAITING_FINAL_REVIEW_AND_EXPLICIT_FREEZE',
            'base_head_observed':'5c80a903916bd8bd38d4e7d2902e0990c3d454dd',
            'owned_files':owned,'historical_read_dependencies':[record(ROOT/path) for path in HISTORICAL],
            'independent_review_read_dependencies':reviewed,'preserved_frozen_lots':preserved,
            'scope':'Eight remaining off-alignment mixed-circuit labels/thirteen signed obligations under MX72, complete-dual and DL65 contract. Neither global w<X lemma nor external novelty asserted.'}

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--frozen-after-root-instruction',action='store_true');a=ap.parse_args()
    out=run(a.output,a.frozen_after_root_instruction);a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'owned_files':len(out['owned_files']),
                      'sha256':hashlib.sha256(a.output.read_bytes()).hexdigest()}))
if __name__=='__main__':main()
