"""Independent Fraction checker; no factorizer, solver or constructor imports."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json,sys,copy,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.verify_closures import rank


def rational_square(x):
    if x<0:return False
    a=isqrt(x.numerator);b=isqrt(x.denominator)
    return a*a==x.numerator and b*b==x.denominator


def nonsplitting(M):
    r=rank(M)
    if r>=3:return dict(reason='rank_at_least_three',rank=r)
    assert r==2,'a quadratic of rank zero or one must split'
    for i in range(len(M)):
        for j in range(i+1,len(M)):
            D=M[i][j]**2-M[i][i]*M[j][j]
            if D:
                assert not rational_square(D),'rational binary quadratic split exists'
                return dict(reason='nonsquare_binary_discriminant',rank=2,indices=[i,j],discriminant=str(D))
    raise AssertionError('rank two without nonsingular principal minor')


def restrict(M,N):
    return [[sum(a*M[p][t]*b for p,a in enumerate(u)for t,b in enumerate(v))for v in N]for u in N]


def check_case(case):
    d=case['instance'];ids=case['support_ids'];n=len(d['K']);k=d['T']*d['r']//d['m'];layers=[k]+([k+1]if d['T']*d['r']%d['m']else[])
    A=[[F(o['counts'][i])if o['layer']==j else F(0)for o in d['orbits']]for j in layers for i in range(n)];assert A==[list(map(F,row))for row in d['A']];AJ=[[row[j]for j in ids]for row in A]
    ref=list(map(F,case['reference_weights']));assert min(ref)>=0 and all(ref[j]>0 for j in ids)and all(not x for j,x in enumerate(ref)if j not in ids)
    assert all(sum(x*y for x,y in zip(row,ref))==F(b)for row,b in zip(A,d['b']))
    basis=[list(map(F,z))for z in case['basis']];assert len(basis)==rank(basis)==len(ids)-rank(AJ)==case['face_dimension']==8
    assert all(len(z)==len(ids)and all(sum(x*y for x,y in zip(row,z))==0 for row in AJ)for z in basis)
    assert case['parallelogram_rank']==7 and rank(basis[:7])==7
    assert all(sum(x for x in z if x>0)==2 and sum(x for x in z if x<0)==-2 and all(x.denominator==1 for x in z)for z in basis[:7])
    matrices=[[[sum(a*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t])for a,j in zip(z,ids))for t in range(n)]for p in range(n)]for z in basis]
    statistics=dict(nodes=0,linear_leaves=0,irreducible_leaves=0,budget_leaves=0);blocked=[]
    def walk(node,parent,path):
        C=[list(map(F,r))for r in node['constraints']];N=[list(map(F,r))for r in node['nullspace']];statistics['nodes']+=1
        assert all(len(r)==n for r in C+N)
        assert rank(C)==rank(parent)==rank(C+parent),'child subspace differs from selected branch'
        assert len(N)==rank(N)==n-rank(C)and all(sum(x*y for x,y in zip(c,v))==0 for c in C for v in N)
        projected=[restrict(M,N)for M in matrices];active=[j for j,P in enumerate(projected)if any(any(x for x in row)for row in P)]
        status=node['status']
        if status=='linear_leaf':assert not active;statistics['linear_leaves']+=1;return
        if status=='budget_leaf':assert active==node['active_circuits'];statistics['budget_leaves']+=1;return
        if status=='irreducible_leaf':
            assert [r['circuit']for r in node['restrictions']]==active;proof=[]
            for record,j in zip(node['restrictions'],active):
                P=projected[j];assert P==[list(map(F,row))for row in record['matrix']]and rank(P)==record['rank'];proof.append(dict(circuit=j,**nonsplitting(P)))
            blocked.append(dict(path=path,dimension=len(N),restrictions=proof));statistics['irreducible_leaves']+=1;return
        assert status=='split';j=node['circuit'];assert j in active;u=list(map(F,node['u']));v=list(map(F,node['v']));s=F(node['scale']);lu=list(map(F,node['lift_u']));lv=list(map(F,node['lift_v']))
        assert len(u)==len(v)==len(N)and len(lu)==len(lv)==n and s and any(u)and any(v)
        assert all(projected[j][p][t]==s*(u[p]*v[t]+v[p]*u[t])/2 for p in range(len(N))for t in range(len(N)))
        assert all(sum(a*b for a,b in zip(row,lu))==x for row,x in zip(N,u))and all(sum(a*b for a,b in zip(row,lv))==x for row,x in zip(N,v))
        assert len(node['children'])==2;walk(node['children'][0],C+[lu],path+'0');walk(node['children'][1],C+[lv],path+'1')
    walk(case['tree'],[list(map(F,row))for row in d['gauges']],'')
    assert statistics==case['statistics'];return dict(parameters=case['parameters'],statistics=statistics,complete_rational_tree=not(statistics['irreducible_leaves']or statistics['budget_leaves']),blocked=blocked,optimality='not_certified')


def check(doc):
    assert doc['schema']=='finite-causal-lab/round23-followup-factor-trees/v1'and len(doc['cases'])==2
    return [check_case(c)for c in doc['cases']]


def main(path):
    doc=json.loads(path.read_text());result=check(doc);rejected=[]
    for label in ('factor','false_leaf','layer'):
        d=copy.deepcopy(doc)
        if label=='factor':d['cases'][0]['tree']['u'][0]='17'
        elif label=='false_leaf':d['cases'][0]['tree']['status']='linear_leaf'
        else:d['cases'][0]['instance']['A'][0][0]='17'
        try:check(d)
        except (AssertionError,ValueError,IndexError,KeyError):rejected.append(label)
        else:raise AssertionError('accepted corruption '+label)
    print(json.dumps(dict(verified=result,corruptions_rejected=rejected),sort_keys=True,indent=2))

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('480 seconds')));signal.alarm(480);main(Path(sys.argv[1]))
