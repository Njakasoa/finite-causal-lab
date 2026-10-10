"""Build exact hull boundedness witnesses; discovery is kept separately."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram

def build():
    docs=json.loads((Path(__file__).with_name('facets.json')).read_text())
    for doc in docs:
        normals=[x['normal'] for x in doc['facets']]
        A=list(map(list,zip(*normals)))
        x,_,_=LinearProgram(A,[-sum(row) for row in A]).maximize([F(0)]*len(normals))
        doc['positive_zero_weights']=[str(1+v) for v in x]
    return docs

if __name__=='__main__':
    signal.alarm(470)
    dest=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('hulls.json')
    dest.write_text(json.dumps(build(),indent=2)+'\n')
