"""Freeze the reviewed science and the preserved historical files locally."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='f3b691662591777182911c535b2f8f33f99d7b92'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}
def main():
    for folder in ('round64_review','round65_analytic'):
        p=ROOT/'experiments'/folder/'manifest.json';manifest=json.loads(p.read_text())
        assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
        for entry in manifest['owned_files']+manifest['read_dependencies']:
            assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
    files={ROOT/name for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()if name not in ALLOWED}
    for folder in ('round64_double','round64_review','round65','round65_separator','round65_analytic','openai_math_audit'):
        for p in (ROOT/'experiments'/folder).rglob('*'):
            if p.is_file() and '__pycache__'not in p.parts and p.suffix!='.pyc' and not(folder=='round65'and p.name in ('manifest.json','reproduction.json')):files.add(p)
    files.update(ROOT/name for name in ('proofs/double_link_integer_obstruction.md','reports/round65_review.md','reports/round65_next_steps.md','reports/openai_math_audit.md'))
    out={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':BASE,'scope':'DL65: fourteen strict double-link signed cases; no general alignment claim','sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(files)}}
    (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Frozen files:',len(files))
if __name__=='__main__':main()
