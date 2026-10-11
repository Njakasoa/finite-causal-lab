"""Freeze only the delegated round39 inventory and its proof."""
from hashlib import sha256
from pathlib import Path
import json
from reproduce import HERE,ROOT,inventory


def main():
    files=inventory();proof=ROOT/'proofs/central_two_pair_general.md';files[str(proof.relative_to(ROOT))]=proof
    doc={'schema':'finite-causal-lab/round39-central-manifest/v1',
         'scope':'classification; finite diagnostics; universal exclusion for soft couplings contained in the cube-price support, including adjacent phases, zero masses and D=0',
         'files':[{'path':name,'sha256':sha256(path.read_bytes()).hexdigest()} for name,path in sorted(files.items())],
         'replay_parts':['--baseline','--s -1 --triangle low','--s -1 --triangle high','--s 1 --triangle low','--s 1 --triangle high'],
         'per_experiment_alarm_seconds':570}
    (HERE/'manifest.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'MANIFEST_WRITTEN','file_count':len(files)}))


if __name__=='__main__':main()
