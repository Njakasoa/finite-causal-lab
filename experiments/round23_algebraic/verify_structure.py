"""Independent exact rank/factor checks; no constructor or optimizer imports."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,copy,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.archive_io import load_json
from experiments.round23_algebraic.verify_closures import rank

def incidence(d):
    k=d['T']*d['r']//d['m'];layers=[k]+([k+1]if d['T']*d['r']%d['m']else[])
    A=[[F(o['counts'][i])if o['layer']==j else F(0)for o in d['orbits']]for j in layers for i in range(len(d['K']))]
    assert A==[list(map(F,r))for r in d['A']]
    return A

def quadratic(d,ids,z):
    n=len(d['K']);return [[sum(a*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t])for a,j in zip(z,ids))for t in range(n)]for p in range(n)]

def restricted(M,N):
    return [[sum(a*M[p][t]*b for p,a in enumerate(u)for t,b in enumerate(v))for v in N]for u in N]

def verify_tree(doc):
    assert doc['schema']=='finite-causal-lab/recursive-rational-circuit-tree/v1';d=doc['instance'];ids=doc['support_ids'];n=len(d['K']);A=incidence(d);AJ=[[row[j]for j in ids]for row in A];basis=[list(map(F,z))for z in doc['basis']];ref=list(map(F,doc['reference_weights']))
    assert len(set(ids))==len(ids) and min(ref)>=0 and all(ref[j]>0 for j in ids)
    assert all(not x for j,x in enumerate(ref)if j not in ids)
    assert all(sum(x*y for x,y in zip(row,ref))==F(b)for row,b in zip(A,d['b']))
    assert len(basis)==rank(basis)==len(ids)-rank(AJ)
    assert all(len(z)==len(ids)and all(sum(x*y for x,y in zip(row,z))==0 for row in AJ)for z in basis)
    matrices=[quadratic(d,ids,z)for z in basis]
    nodes=leaves=0
    def walk(node,expected):
        nonlocal nodes,leaves
        nodes+=1;C=[list(map(F,r))for r in node['constraints']];N=[list(map(F,r))for r in node['nullspace']]
        assert C==expected and all(len(r)==n for r in C+N)
        assert len(N)==rank(N)==n-rank(C)
        assert all(sum(x*y for x,y in zip(c,v))==0 for c in C for v in N)
        projected=[restricted(M,N)for M in matrices]
        if node.get('leaf'):
            assert all(not any(any(x for x in row)for row in P)for P in projected);leaves+=1;return
        j=node['circuit'];assert 0<=j<len(basis);u=list(map(F,node['u']));v=list(map(F,node['v']));s=F(node['scale']);lu=list(map(F,node['lift_u']));lv=list(map(F,node['lift_v']))
        assert len(u)==len(v)==len(N)and len(lu)==len(lv)==n and s and any(u)and any(v)
        assert all(projected[j][p][t]==s*(u[p]*v[t]+v[p]*u[t])/2 for p in range(len(N))for t in range(len(N)))
        assert all(sum(a*b for a,b in zip(row,lu))==x for row,x in zip(N,u))
        assert all(sum(a*b for a,b in zip(row,lv))==x for row,x in zip(N,v))
        assert len(node['children'])==2
        walk(node['children'][0],C+[lu]);walk(node['children'][1],C+[lv])
    walk(doc['tree'],[list(map(F,r))for r in d['gauges']])
    return dict(nodes=nodes,leaves=leaves,dimension=len(basis),circuit_ranks=[rank(M)for M in matrices])

def verify_archive_bases():
    D=load_json(ROOT/'experiments/round23_algebraic/all_old_faces.json');B=load_json(ROOT/'experiments/round23_algebraic/all_failure_analysis.json');assert len(D['failures'])==len(B['rows'])==100
    for f,b in zip(D['failures'],B['rows']):
        assert f['summary']==b['summary'];d=f['row']['instance'];ids=f['row']['optimization']['face_ids'];A=incidence(d);AJ=[[row[j]for j in ids]for row in A];basis=[list(map(F,z))for z in b['basis']]
        assert len(basis)==rank(basis)==len(ids)-rank(AJ)==b['parallelogram_rank']
        for z in basis:
            assert len(z)==len(ids)and sum(x for x in z if x>0)==2 and sum(x for x in z if x<0)==-2
            assert all(x.denominator==1 for x in z)
            assert all(sum(x*y for x,y in zip(row,z))==0 for row in AJ)
    return 100

def main():
    d=load_json(ROOT/'experiments/round23_algebraic/recursive_factor_tree.json');result=verify_tree(d);corruptions=[]
    for name in ('factor','leaf','layer'):
        c=copy.deepcopy(d)
        if name=='factor':c['tree']['u'][0]='17'
        if name=='leaf':c['tree']={'constraints':c['tree']['constraints'],'nullspace':c['tree']['nullspace'],'leaf':True}
        if name=='layer':c['instance']['A'][0][0]='17'
        try:verify_tree(c)
        except (AssertionError,ValueError,IndexError,KeyError):corruptions.append(name)
        else:raise AssertionError('accepted tree corruption '+name)
    print(json.dumps(dict(parallelogram_faces_verified=verify_archive_bases(),tree=result,corruptions_rejected=corruptions),sort_keys=True,indent=2))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()
