"""Bounded exact midpoint refinement of the three unresolved profile cells."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from math import comb
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round70.integer_probe import branches
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--max-depth',type=int,default=4)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();assert not args.output.exists()
    source=ROOT/'experiments/round69_construct/resultants.json'
    row=next(r for r in json.loads(source.read_text())['rows']if(r['index'],r['sign'])==(114,-1))
    Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in row['quotient']})
    P=Q.substitute([variable(i)if i!=4 else(1+variable(4))*F(1,2)for i in range(6)])
    degree=max(sum(k[:4])for k in P.terms);adegree=max(k[4]for k in P.terms)
    trees=[];counts={'tested_nodes':0,'strict_leaves':0,'unresolved_leaves':0}
    def save():
        args.output.write_text(json.dumps({'status':'EXACT_BOUNDED_MIDPOINT_REFINEMENT_DIAGNOSTIC',
            'index':114,'sign':-1,'context':[1,0,1],'max_depth':args.max_depth,
            'profile_degree':degree,'a_degree':adegree,'trees':trees,'counts':counts,
            'source_sha256':sha256(source.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-started},indent=2,default=str)+'\n')
    def visit(vertices,node,depth):
        transformed,scale=affine_integer(P.terms,vertices,degree)
        co,extra=bernstein(transformed,degree,(adegree,0))
        negatives=[(k,v)for k,v in co.items()if v<0]
        zeros=[];bad=[]
        if not negatives:zeros,bad=faces(co,vertices,degree)
        counts['tested_nodes']+=1
        node.update(depth=depth,vertices=vertices,coefficient_slots=comb(degree+4,4)*(adegree+1),
            negative_coefficients=len(negatives),positive_coefficients=sum(v>0 for v in co.values()),
            minimum_coefficient=str(F(min(co.values()),scale*extra)),zero_faces=zeros,bad_faces=bad,
            negative_details=[{'powers':list(k),'value':str(F(v,scale*extra))}for k,v in negatives])
        if not negatives and not bad:
            node['status']='STRICT_LEAF';counts['strict_leaves']+=1;save();return
        if depth>=args.max_depth:
            node['status']='UNRESOLVED_LEAF';counts['unresolved_leaves']+=1;save();return
        active=set()
        for k,v in negatives:
            bary=(degree-sum(k[:4]),)+k[:4]
            active.update(combinations([i for i,n in enumerate(bary)if n],2))
        if not active:active=set(combinations(range(5),2))
        def length(pair):
            i,j=pair;return sum((a-b)**2 for a,b in zip(vertices[i],vertices[j]))
        i,j=max(sorted(active),key=length)
        midpoint=tuple((a+b)*F(1,2)for a,b in zip(vertices[i],vertices[j]))
        node.update(status='SPLIT_NODE',edge=[i,j],children=[{},{}]);save()
        for side,replaced in enumerate((i,j)):
            vv=list(vertices);vv[replaced]=midpoint
            visit(vv,node['children'][side],depth+1)
    for branch,data in branches():
        if branch not in('a0_ge2','a0_eq1_k2','a0_eq1_k3'):continue
        number=0;simplex=data['simplices'][number]
        vertices=[data['vertices'][i]for i in simplex];vertices += [vertices[0]]*(5-len(vertices))
        tree={'branch':branch,'domain':data,'number':number,'simplex':simplex,'root':{}};trees.append(tree)
        visit(vertices,tree['root'],0)
        print(branch,number,'counts',counts,flush=True)
    save();print(json.dumps(counts),flush=True)
if __name__=='__main__':main()
