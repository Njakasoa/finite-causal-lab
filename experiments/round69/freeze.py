"""Freeze69 only after explicit favorable GEL from its three leaf owners."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BASE='c4871dd2b21220b7008a4121cf281432542c630c'
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','reports/claims.json','reproduce.py','experiments/round4/entropy_provenance.json'}


def entries(manifest):
    if'files_sha256'in manifest:
        return list(manifest['files_sha256'].items())+list(manifest['read_dependencies_sha256'].items())
    if'own_files_sha256'in manifest:
        return list(manifest['own_files_sha256'].items())+list(manifest['read_dependencies_sha256'].items())
    return [(row['path'],row['sha256'])for key in('owned_files','read_dependencies')for row in manifest[key]]


def main():
    assert not(HERE/'manifest.json').exists()
    # Root must receive explicit favorable GEL messages BEFORE invoking this.
    for folder in('round69_analytic','round69_construct','round69_certificate_review'):
        data=json.loads((ROOT/'experiments'/folder/'manifest.json').read_text())
        assert data['status'].startswith('FROZEN') and 'FAVORABLE'in data['status'],folder
        for name,digest in entries(data):assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    files={ROOT/name for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE],cwd=ROOT,text=True).splitlines()if name not in ALLOWED}
    for folder in('round69','round69_analytic','round69_construct','round69_certificate_review'):
        files.update(p for p in(ROOT/'experiments'/folder).rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc'and not(folder=='round69'and p.name in('manifest.json','reproduction.json')))
    files.update(ROOT/name for name in('proofs/pure_line_asymmetric_reduction.md','proofs/pure_line_asymmetric_reduction_final.md','reports/round69_review.md','reports/round69_next_steps.md'))
    out={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':BASE,
         'scope':'PL69:14contexts/290cells;115- marginal obstruction; all equal-size cases excluded; three asymmetric hard10,t>1 cases remain; no major breakthrough',
         'sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in sorted(files)}}
    (HERE/'manifest.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print('Frozen files:',len(files))
if __name__=='__main__':main()
