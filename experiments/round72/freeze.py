"""Freeze72 only after all three explicit favorable scientific GEL messages."""
from pathlib import Path
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def entries(doc):
    for key in ('files_sha256','own_files_sha256','read_dependencies_sha256','dependencies_sha256','inputs_sha256'):
        if key in doc:
            yield from doc[key].items()
    for key in('owned_files','read_dependencies'):
        if key in doc:
            for row in doc[key]:yield row['path'],row['sha256']

def main():
    assert not(HERE/'manifest.json').exists()
    baseline=json.loads((HERE/'baseline.json').read_text());records=json.loads((HERE/'leaf_freezes.json').read_text())
    assert len(records['leaves'])==3
    for row in records['leaves']:
        path=ROOT/row['manifest_path'];assert sha256(path.read_bytes()).hexdigest()==row['manifest_sha256']
        doc=json.loads(path.read_text());assert'FAVORABLE'in doc['status']and doc['status'].startswith(('FROZEN','GEL72'))
        for name,digest in entries(doc):
            assert name not in ALLOWED
            assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    hashes={name:digest for name,digest in baseline['sha256'].items()if name not in ALLOWED}
    for name,digest in hashes.items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    for folder in('round72','round72_analytic','round72_construct','round72_review'):
        for path in(ROOT/'experiments'/folder).rglob('*'):
            if path.is_file()and'__pycache__'not in path.parts and path.suffix!='.pyc':
                if folder=='round72'and path.name in('manifest.json','reproduction.json','session_terminal.md'):continue
                hashes[str(path.relative_to(ROOT))]=sha256(path.read_bytes()).hexdigest()
    for name in('proofs/mixed_full_stationarity_reconstruction.md','proofs/mixed_co_obstructions.md','reports/round72_review.md','reports/round72_next_steps.md'):
        hashes[name]=sha256((ROOT/name).read_bytes()).hexdigest()
    out={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':baseline['base_commit'],
        'scope':'CO72: twelve mixed-card exclusions under joint seven-column dual tightness; full two-angle mass reconstruction and exact support completion; thirty mixed cards remain open',
        'sha256':dict(sorted(hashes.items()))}
    (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Frozen files:',len(hashes))
if __name__=='__main__':main()
