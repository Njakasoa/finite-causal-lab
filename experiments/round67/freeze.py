"""Freeze reviewed full-mass science and preserve the historical state."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE='01e02a4d57ce9a957dff02913143dced58bddca7'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def main():
 # Invoke only after the independent reviewer has explicitly announced GEL.
 manifest=json.loads((ROOT/'experiments/round67_review/manifest.json').read_text())
 assert manifest['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
 for entry in manifest['owned_files']+manifest['read_dependencies']:
  assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 files={ROOT/name for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()if name not in ALLOWED}
 for folder in('round67','round67_co','round67_review','round67_claude'):
  for p in(ROOT/'experiments'/folder).rglob('*'):
   if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and not(folder=='round67'and p.name in('manifest.json','reproduction.json')):files.add(p)
 files.update(ROOT/name for name in('proofs/pure_line_full_mass_obstruction.md','reports/round67_review.md','reports/round67_next_steps.md'))
 out={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':BASE,
      'scope':'PL67:56/57 both signs;14mass inequalities;80cells;no general alignment;Claude67 terminal with no imported conclusion',
      'sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(files)}}
 (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Frozen files:',len(files))
if __name__=='__main__':main()
