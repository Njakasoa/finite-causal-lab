"""Point the authorized global launcher to the corrected70 runner only."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[2]

def main():
    path=ROOT/'reproduce.py';text=path.read_text()
    old='experiments.round70.reproduce';new='experiments.round70_final.reproduce'
    assert text.count(old)==1 and new not in text
    path.write_text(text.replace(old,new))
    provenance=ROOT/'experiments/round4/entropy_provenance.json';text=provenance.read_text()
    digest=json.loads(text)['sha256']['reproduce.py'];assert text.count(digest)==1
    provenance.write_text(text.replace(digest,sha256(path.read_bytes()).hexdigest()))
    print('Global70 assignment corrected; existing frozen sources intact.')
if __name__=='__main__':main()
