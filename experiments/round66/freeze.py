"""Freeze new reviewed science and preserve all historical files outside six."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='f8b9fd332a6f4d6d12283d83ca5c0229bbf3a550'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def main():
 # This leaf manifest is read only after the reviewer explicitly reports GEL.
 p=ROOT/'experiments/round66_review/manifest.json';manifest=json.loads(p.read_text())
 assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:
  assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 files={ROOT/name for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()if name not in ALLOWED}
 for folder in ('round66','round66_line','round66_review'):
  for p in(ROOT/'experiments'/folder).rglob('*'):
   if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and not(folder=='round66'and p.name in('manifest.json','reproduction.json')):files.add(p)
 files.update(ROOT/name for name in('proofs/pure_line_halfline_obstruction.md','reports/round66_review.md','reports/round66_next_steps.md'))
 out={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':BASE,
      'scope':'PL66:166/194/195 both signs;57- empty margins;CO66;no general alignment',
      'sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(files)}}
 (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Frozen files:',len(files))
if __name__=='__main__':main()
