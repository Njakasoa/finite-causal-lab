"""Freeze the two completed Luna reports, public Claude record and source provenance."""
from pathlib import Path
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def main():
    assert not(HERE/'manifest.json').exists()
    review=json.loads((ROOT/'experiments/round73_claude/final_review.json').read_text())
    assert review['terminal'] is True and review['private_lab_content_transmitted'] is False
    baseline=json.loads((HERE/'baseline.json').read_text())
    hashes={name:digest for name,digest in baseline['historical_sha256'].items() if name not in ALLOWED}
    for name,digest in hashes.items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    for folder in ('round73','round73_memory','round73_transport','round73_claude','round73_sources'):
        for path in (ROOT/'experiments'/folder).rglob('*'):
            if not path.is_file() or '__pycache__' in path.parts or 'openai-math' in path.parts or path.suffix=='.pyc':continue
            if folder=='round73_sources' and path.name=='upstream_tree.txt':continue
            if folder=='round73' and path.name in ('manifest.json','reproduction.json','session_terminal.md'):continue
            hashes[str(path.relative_to(ROOT))]=sha256(path.read_bytes()).hexdigest()
    name='reports/round73_openai_math_audit.md';hashes[name]=sha256((ROOT/name).read_bytes()).hexdigest()
    out={'status':'FROZEN_TARGETED_SOURCE_AUDIT_NO_GLOBAL_THEOREM_IMPORT','base_commit':baseline['base_commit'],
         'scope':'Public source extraction and finite classical transfer counterexamples; no new mixed-card exclusion or external theorem certified',
         'sha256':dict(sorted(hashes.items()))}
    (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print('Frozen targeted audit entries:',len(hashes))
if __name__=='__main__':main()
