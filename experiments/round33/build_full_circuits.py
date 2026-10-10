"""Discover all full-layer circuits with an archived exact row reducer."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT));signal.alarm(470)
from experiments.round30_central.check import columns,kernel,primitive,moment_matrix,rank


def build(layer):
    cols=columns(layer);A=list(map(list,zip(*cols)));out=[]
    for size in range(2,8):
        for support in combinations(range(len(cols)),size):
            null=kernel([[row[j]for j in support]for row in A])
            if len(null)!=1 or not all(null[0]):continue
            direction=[0]*len(cols)
            for j,x in zip(support,primitive(null[0])):direction[j]=x
            matrix=moment_matrix(cols,direction)
            cube=sum(cols[j][4]+cols[j][5]for j in support)if layer==1 else sum(cols[j][6]+cols[j][7]for j in support)
            family='cube'if cube==size else 'line'if cube==0 else 'mixed_edge'if cube==2 else 'mixed_tetrahedron'
            out.append(dict(support=list(support),direction=direction,matrix=matrix,rank=rank(matrix),family=family))
    return dict(layer=layer,columns=list(map(list,cols)),circuits=out,
                family_counts=dict(Counter(c['family']for c in out)),rank_counts=dict(Counter(c['rank']for c in out)))

if __name__=='__main__':
    doc=dict(schema='finite-causal-lab/full-three-round-circuits/v1',layers=[build(1),build(2)])
    p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('full_circuits.json')
    p.write_text(json.dumps(doc,default=str,indent=2)+'\n')
    print(json.dumps([dict(layer=x['layer'],circuits=len(x['circuits']),families=x['family_counts'],ranks=x['rank_counts'])for x in doc['layers']]))
