"""Hash local artifacts and every frozen source used by their construction."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
DEPENDENCIES=[
 'experiments/round19/analyze_obstruction.py','experiments/round19/explore_attainment.py',
 'experiments/round21_escape/search.py','experiments/round21_escape/scan_actual.py','experiments/round21_escape/build_profiles.py',
 'experiments/round21_escape/ternary_new.jsonl','experiments/round21_escape/higher_new.jsonl',
 'experiments/round22_minimal/factor_circuits.py',
 'experiments/round23_algebraic/close_supports.py','experiments/round23_algebraic/analyze_failures.py','experiments/round23_algebraic/archive_io.py',
 'experiments/round23_algebraic/support_closures.json.gz','experiments/round23_algebraic/boundary_case.json','experiments/round23_algebraic/all_old_faces.json.gz',
 'experiments/round24_asymmetric/balanced_transfer.py','experiments/round24_asymmetric/discover.py',
 'proofs/integer_gap_limit.md','proofs/variance_escape.md','proofs/algebraic_profile_obstruction.md','proofs/invariant_profile_rationality.md']

def item(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def main():
 paths=sorted(p for p in HERE.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name not in('manifest.json','reproduce.log','reproduce.stderr'))+[ROOT/'proofs/balanced_profile_obstruction.md']
 doc=dict(schema='finite-causal-lab/balanced-round25-manifest/v1',base='1525138',files=[item(p)for p in paths],dependencies=[item(ROOT/p)for p in DEPENDENCIES]);(HERE/'manifest.json').write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
