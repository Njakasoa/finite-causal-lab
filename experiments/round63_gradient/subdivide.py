"""Exact adaptive separator discovery for card78 positive sign."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,signal,time
from experiments.round62_pure_cube.universal_polynomial import moments
from experiments.round62_pure_cube.profile_domain import domain
from .probe import coefficients,separator
HERE=Path(__file__).resolve().parent


def classify(vertices,polys,degree):
    left,right=[coefficients(poly,vertices,degree) for poly in polys]
    result=separator(left,right)
    if not result['feasible']:return result
    c=result['c'];lo,hi=result['lower'],result['upper']
    for denominator in range(1,33):
        choices=[F(i,denominator) for i in range(-4*denominator,4*denominator+1)
                 if (lo is None or F(i,denominator)>lo) and (hi is None or F(i,denominator)<hi)]
        if choices:c=min(choices,key=abs);break
    vals={key:left.get(key,F(0))+c*right.get(key,F(0)) for key in left.keys()|right.keys()}
    assert min(vals.values())>=0
    supports={frozenset(i for i,power in enumerate((degree-sum(key[:4]),)+key[:4]) if power)
              for key,value in vals.items() if value>0}
    zero_faces=[];bad_faces=[]
    for mask in range(1,32):
        active=frozenset(i for i in range(5) if mask>>i&1)
        if any(support<=active for support in supports):continue
        physical=all(any(test(vertices[i])>0 for i in active) for test in
                     (lambda v:v[2],lambda v:v[3],lambda v:2*v[2]-v[3],lambda v:2*v[3]-v[2]))
        zero_faces.append(sorted(active))
        if physical:bad_faces.append(sorted(active))
    result.update(c=c,zero_faces=zero_faces,bad_zero_faces=bad_faces,
                  strict_for_physical_profiles=not bad_faces,
                  stored_positive=sum(v>0 for v in vals.values()))
    return result


def main():
    signal.alarm(540);start=time.monotonic();data=domain(78,1);m=moments(78,1)
    polys=[m[name].terms for name in ('Ga','Gb')];degree=max(sum(k[:4]) for poly in polys for k in poly)
    leaves=[];failed=[];attempts=[]
    for simplex in data['simplices']:
        vertices=[data['vertices'][i] for i in simplex];result=classify(vertices,polys,degree)
        if result['feasible'] and result['strict_for_physical_profiles']:
            leaves.append({'parent':simplex,'vertices':vertices,'certificate':result});continue
        solutions=[]
        for i,j in combinations(range(5),2):
            mid=tuple((a+b)/2 for a,b in zip(vertices[i],vertices[j]))
            children=[]
            for replaced in (i,j):
                child=list(vertices);child[replaced]=mid;test=classify(child,polys,degree)
                children.append({'vertices':child,'certificate':test})
            success=all(c['certificate']['feasible'] and c['certificate']['strict_for_physical_profiles'] for c in children)
            attempts.append({'parent':simplex,'edge':[i,j],'success':success,'results':[c['certificate'] for c in children]})
            if success:solutions.append((i,j,children))
        if solutions:
            i,j,children=solutions[0]
            for child in children:leaves.append({'parent':simplex,'bisected_edge':[i,j],**child})
        else:failed.append({'parent':simplex,'certificate':result})
    out={'status':'EXACT_SEPARATOR_DISCOVERY_NEEDS_INDEPENDENT_REVIEW','index':78,'sign':1,'degree':degree,
         'initial_simplices':len(data['simplices']),'covered_leaves':len(leaves),'unresolved':failed,
         'leaves':leaves,'attempts':attempts,'elapsed_seconds':time.monotonic()-start}
    (HERE/'subdivision.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('leaves','attempts')},default=str));print([(r['parent'],str(r['certificate']['c'])) for r in leaves])
if __name__=='__main__':main()
