"""Extend the intact first70 inventory after favorable adapter review."""
from pathlib import Path
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    assert not(HERE/'manifest.json').exists()
    previous=ROOT/'experiments/round70/manifest.json';old=json.loads(previous.read_text())
    assert old['status']=='FROZEN_FAVORABLE_EXACT_REVIEW'
    for name,digest in old['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    hashes=dict(old['sha256']);hashes[str(previous.relative_to(ROOT))]=sha256(previous.read_bytes()).hexdigest()
    for path in HERE.iterdir():
        if path.is_file()and path.name not in('manifest.json','reproduction.json'):
            hashes[str(path.relative_to(ROOT))]=sha256(path.read_bytes()).hexdigest()
    result={'status':'FROZEN_FAVORABLE_EXACT_REVIEW','base_commit':old['base_commit'],
      'scope':'PL70 unchanged; preserve initial failed output-path integration; redirect only archived point output and replay all13 checks',
      'previous_inventory_sha256':sha256(previous.read_bytes()).hexdigest(),'sha256':dict(sorted(hashes.items()))}
    (HERE/'manifest.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('Final inventory entries:',len(hashes))
if __name__=='__main__':main()
