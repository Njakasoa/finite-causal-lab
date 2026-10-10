"""Hash only this exclusive lot and its frozen analytic/code dependencies."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
DEPENDENCIES=[
 'experiments/round19/analyze_obstruction.py',
 'experiments/round19/explore_attainment.py',
 'experiments/round21_escape/search.py',
 'proofs/population_balancing_global.md',
 'proofs/uniform_dimension_global_algorithm.md',
 'proofs/invariant_profile_rationality.md',
 'proofs/exchangeable_profile_rationality.md',
 'proofs/variance_escape.md',
 'proofs/integer_gap_limit.md',
 'proofs/uniform_profile_radius.md']


def build():
    own=[p.relative_to(ROOT).as_posix()for p in HERE.iterdir()if p.is_file()and p.name!='manifest.json']
    own.append('proofs/canonical_two_group_rationality.md')
    files=[]
    for rel in sorted(set(own+DEPENDENCIES)):
        data=(ROOT/rel).read_bytes()
        files.append(dict(path=rel,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),
                          role='owned'if rel in own else 'frozen_dependency'))
    return dict(schema='finite-causal/canonical-two-group-manifest-v1',base='202e357',
       files=files,not_frozen_here=['proofs/constant_support_global_optimizer.md',
          'proofs/sparse_marking_rationality.md','experiments/round29_claude/review.md'])

if __name__=='__main__':
    (HERE/'manifest.json').write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
