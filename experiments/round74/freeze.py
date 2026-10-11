"""Freeze reviewed74 artifacts and preserve every historical nontracking file."""
from pathlib import Path
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}
def main():
    assert not(HERE/'manifest.json').exists()
    approvals=json.loads((HERE/'leaf_freezes.json').read_text());assert approvals['status']=='FAVORABLE_SCIENTIFIC_REVIEW_COMPLETE'
    for leaf in approvals['leaves']:
        assert sha256((ROOT/leaf['manifest_path']).read_bytes()).hexdigest()==leaf['manifest_sha256']
    hashes={name:digest for name,digest in json.loads((HERE/'baseline.json').read_text())['historical_sha256'].items() if name not in ALLOWED}
    for name,digest in hashes.items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    for folder in ('round74','round74_analytic','round74_construct','round74_review','round74_claude'):
        for path in (ROOT/'experiments'/folder).rglob('*'):
            if not path.is_file() or '__pycache__' in path.parts or path.suffix=='.pyc':continue
            if folder=='round74' and path.name in ('manifest.json','reproduction.json','session_terminal.md'):continue
            hashes[str(path.relative_to(ROOT))]=sha256(path.read_bytes()).hexdigest()
    for name in ('proofs/mixed_mass_obstructions.md','reports/round74_review.md'):
        hashes[name]=sha256((ROOT/name).read_bytes()).hexdigest()
    out={'status':'FROZEN_REVIEWED_MIXED_MASS_OBSTRUCTIONS','base_commit':json.loads((HERE/'baseline.json').read_text())['base_commit'],'fully_excluded_labels':[144,145],'sha256':dict(sorted(hashes.items()))}
    (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Frozen74 entries:',len(hashes))
if __name__=='__main__':main()
