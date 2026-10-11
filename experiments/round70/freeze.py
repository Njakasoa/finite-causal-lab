"""Freeze70 only after explicit favorable GEL from all three leaf owners."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE='657c7785cf8ebb4e18216c48b6b51a962b47fd7c'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}

def entries(manifest):
    keys=[key for key in('files_sha256','own_files_sha256','read_dependencies_sha256','dependencies_sha256','inputs_sha256')if key in manifest]
    if keys:return[(name,digest)for key in keys for name,digest in manifest[key].items()]
    return [(row['path'],row['sha256'])for key in('owned_files','read_dependencies')for row in manifest[key]]

def main():
    assert not(HERE/'manifest.json').exists()
    # Root must receive explicit favorable GEL messages BEFORE invoking this.
    for folder in('round70_analytic','round70_construct','round70_certificate_review'):
        data=json.loads((ROOT/'experiments'/folder/'manifest.json').read_text())
        assert data['status'].startswith(('FROZEN','GEL70_'))and'FAVORABLE'in data['status'],folder
        for name,digest in entries(data):assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    files={ROOT/name for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()if name not in ALLOWED}
    for folder in('round70','round70_analytic','round70_construct','round70_certificate_review'):
        files.update(p for p in(ROOT/'experiments'/folder).rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and not(folder=='round70'and p.name in('manifest.json','reproduction.json')))
    files.update(ROOT/name for name in('proofs/pure_line_positive_resultant_obstruction.md','reports/round70_review.md','reports/round70_next_steps.md'))
    output={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':BASE,
      'scope':'PL70:uniform114+/115+ exclusion, five cells;114-minus remains open; NR70 derivative lemma; all bounded diagnostics retained; no major breakthrough',
      'sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(files)}}
    (HERE/'manifest.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
    print('Frozen files:',len(files))
if __name__=='__main__':main()
