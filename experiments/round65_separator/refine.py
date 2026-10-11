"""Bounded exact edge subdivision search for remaining one-mark cells."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse,json,signal,time
from experiments.round64_double.model import moments
from experiments.round64_double.hard_mass import numerator
from experiments.round64_double.strict_probe import faces
from experiments.round63_gradient.probe import separator
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent

def main():
    signal.alarm(540);start=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=3);args=ap.parse_args()
    source=json.loads((HERE/'one_depth2.json').read_text());vertices=[[F(x) for x in v] for v in source['domain']['vertices']];raw=(moments(196,-1)['G'],numerator());polycache={};cache={};attempts=0
    def test(vv,lo,hi):
        nonlocal attempts
        key=(tuple(map(tuple,vv)),lo,hi)
        if key in cache:return cache[key]
        attempts+=1
        if (lo,hi) not in polycache:
            transform=[variable(i) if i!=4 else lo+(hi-lo)*variable(4) for i in range(6)];polycache[lo,hi]=[p.substitute(transform).terms for p in raw]
        padded=vv+[vv[0]];values=[]
        for P in polycache[lo,hi]:
            trans,scale=affine_integer(P,padded,7);co,extra=bernstein(trans,7,(4,0));values.append({k:F(v,scale*extra) for k,v in co.items()})
        result=separator(*values);upper=min(result['upper'],F(0)) if result['upper'] is not None else F(0);lower=result['lower']
        if result['feasible'] and (lower is None or lower<=upper):
            c=(lower+upper)/2 if lower is not None else upper-1;co={k:values[0].get(k,F(0))+c*values[1].get(k,F(0)) for k in values[0].keys()|values[1].keys()};assert all(v>=0 for v in co.values());zeros,bad=faces(co,padded,7)
            result={'feasible':not bad,'c':c,'positive':sum(v>0 for v in co.values()),'zero_faces':zeros,'bad_faces':bad}
        else:result={'feasible':False,'lower':lower,'upper':upper,'zero_failures':result.get('zero_failures',0)}
        cache[key]=result;return result
    def score(result):
        if result['feasible']:return F(0)
        if result.get('zero_failures') or 'bad_faces' in result:return F(10**9)
        return 1+max(F(0),(result['lower'] or F(0))-(result['upper'] or F(0)))
    def visit(vv,lo,hi,depth):
        result=test(vv,lo,hi);node={'vertices':vv,'interval':[lo,hi],'test':result,'depth':depth}
        if result['feasible'] or depth==args.depth:return node
        options=[]
        for i,j in combinations(range(4),2):
            mid=tuple((x+y)/2 for x,y in zip(vv[i],vv[j]));children=[]
            for replaced in (i,j):
                child=list(vv);child[replaced]=mid;children.append(child)
            scores=[score(test(child,lo,hi)) for child in children];options.append((max(scores),sum(scores),i,j,children))
        _,_,i,j,children=min(options,key=lambda x:x[:4]);node['edge']=[i,j];node['children']=[visit(child,lo,hi,depth+1) for child in children];return node
    trees=[]
    for row in source['unresolved']:
        vv=[vertices[i] for i in row['parent']];lo,hi=map(F,row['interval']);tree=visit(vv,lo,hi,0);trees.append({'parent':row['parent'],'tree':tree});print('parent',row['parent'],'attempts',attempts,flush=True)
    def leaves(node):
        if 'children' not in node:return [node]
        return sum((leaves(c) for c in node['children']),[])
    final=sum((leaves(t['tree']) for t in trees),[])
    out={'status':'EXACT_SUBDIVISION_DISCOVERY_ONLY','source':'one_depth2.json','depth':args.depth,'attempts':attempts,'successful_leaves':sum(n['test']['feasible'] for n in final),'unresolved':sum(not n['test']['feasible'] for n in final),'trees':trees,'elapsed_seconds':time.monotonic()-start}
    (HERE/f'refine_depth{args.depth}.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='trees'}),flush=True)
if __name__=='__main__':main()
