"""Independent exact replay of the round70 bounded construction searches.

No imports of round70 discovery modules, root68 model or root Q checks.
The frozen independent category-matrix model reconstructs all resultants.
Every zero-root assertion is certified by a direct univariate Bernstein
identity, with an independent Sturm fallback if needed. No profile Bernstein.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from math import comb,gcd,lcm
from pathlib import Path
from random import Random
import hashlib
import json
import signal
import sys
import time

from experiments.round68_review.full_stationarity import mass_polynomials,closed_layers
from experiments.round66_review.model import reconstruct as margin_model,margin_rows
from experiments.round64_review.coverage import verify as verify_coverage

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
CONTEXTS=((114,-1),(114,1),(115,1))


def encode(value):return json.dumps(value,sort_keys=True,separators=(',',':'),default=str)


def trim(poly):
    poly=list(poly)
    while len(poly)>1 and not poly[-1]:poly.pop()
    return poly


def add(left,right):return trim([(left[i] if i<len(left) else F(0))+(right[i] if i<len(right) else F(0)) for i in range(max(len(left),len(right)))])


def scale(poly,value):return trim([value*x for x in poly])


def multiply(left,right):
    out=[F(0)]*(len(left)+len(right)-1)
    for i,x in enumerate(left):
        for j,y in enumerate(right):out[i+j]+=x*y
    return trim(out)


def evaluate(poly,x):
    value=F(0)
    for coefficient in reversed(poly):value=value*x+coefficient
    return value


def remainder(left,right):
    left=trim(left);right=trim(right)
    while len(left)>=len(right) and any(left):
        degree=len(left)-len(right);value=left[-1]/right[-1]
        for i,coefficient in enumerate(right):left[i+degree]-=value*coefficient
        left=trim(left)
    return left


def primitive(poly):
    denominator=lcm(*(x.denominator for x in poly));integers=[int(x*denominator) for x in poly];divisor=gcd(*integers)
    return trim([F(x//divisor) for x in integers]) if divisor else [F(0)]


def no_roots(poly):
    """Exact univariate Bernstein certificate; Sturm fallback includes .5."""
    n=len(poly)-1
    power=[sum((poly[k]*F(comb(k,j),2**k) for k in range(j,n+1)),F(0)) for j in range(n+1)]
    B=[sum((power[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)),F(0)) for i in range(n+1)]
    inverse=[sum((B[i]*comb(n,i)*comb(n-i,k-i)*(-1)**(k-i) for i in range(k+1)),F(0)) for k in range(n+1)]
    assert inverse==power
    if all(x>0 for x in B):return 'strict_univariate_bernstein',min(B)
    if all(x<0 for x in B):return 'strict_negative_univariate_bernstein',min(-x for x in B)
    assert evaluate(poly,F(1,2))!=0
    sequence=[poly,trim([F(i)*poly[i] for i in range(1,len(poly))])]
    if not any(sequence[-1]):return 'constant_nonzero',abs(poly[0])
    while any(rest:=remainder(sequence[-2],sequence[-1])):sequence.append(primitive(scale(rest,-1)))
    def variations(point):
        signs=[1 if x>0 else -1 for row in sequence if (x:=evaluate(row,point))]
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    # This fallback is deliberately stronger on the upper endpoint too.
    assert evaluate(poly,F(1))!=0 and variations(F(1,2))==variations(F(1))
    return 'independent_sturm',None


def fixed(poly,point):
    out={}
    for key,value in poly.terms.items():
        for x,power in zip(point,key[:4]):value*=x**power
        pair=key[4:];out[pair]=out.get(pair,F(0))+value
    degree=max((key[0] for key in out),default=0)
    return tuple(trim([out.get((a,t),F(0)) for a in range(degree+1)]) for t in (0,1))


@lru_cache(maxsize=128)
def cp_table(l,r,sign):
    """Enumerate Q mod lcm(3l,3r), deriving a0,b0 from the congruences."""
    period=lcm(3*l,3*r);c=2*l-r;classes={}
    for Q in range(period):
        first,second=2*c*Q-2*r+sign,c*Q-r-sign
        if first%3 or second%3:continue
        key=(first//3%l,second//3%r);classes.setdefault(key,[]).append(Q)
    answer={}
    for key,residues in classes.items():
        step=period//len(residues);assert residues==list(range(residues[0],period,step))
        answer[key]={'q_residue':residues[0],'q_period':step}
    return answer


def cp_class(l,r,a0,b0,sign):
    if max(l,r)<=30:return cp_table(l,r,sign).get((a0,b0))
    period=lcm(3*l,3*r);c=2*l-r
    first=[Q for Q in range(3*l) if (2*c*Q-2*r-3*a0+sign)%(3*l)==0]
    if not first:return None
    step=3*l//len(first);assert first==list(range(first[0],3*l,step))
    residues=[Q for Q in range(first[0],period,step) if (c*Q-r-3*b0-sign)%(3*r)==0]
    if not residues:return None
    step=period//len(residues);assert residues==list(range(residues[0],period,step))
    return {'q_residue':residues[0],'q_period':step}


def metadata(point,sign):
    alpha,rho,p,q=point;l,r=1/p,1/q;a0,b0=alpha/p,rho/q
    populations=(l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
    integer=all(x.denominator==1 for x in (l,r,a0,b0));cp=cp_class(*map(int,(l,r,a0,b0)),sign) if integer else None
    return {'point':list(map(str,point)),'l_r_a0_b0':list(map(str,(l,r,a0,b0))),'populations':list(map(str,populations)),'integer_profile':integer,'CP_class':cp}


def physical(point,sign):
    alpha,rho,p,q=point
    return min(p,q,2*p-q,2*q-p)>0 and min(alpha,1-alpha,rho,1-rho,alpha-sign*p,1-alpha+sign*p,rho+sign*q,1-rho-sign*q)>0


def margins(layers,point):
    for cells,base,direction,_ in layers:
        values=[mass.evaluate(point+(F(0),F(0))) for mass in base]
        if any(value<0 for value,d in zip(values,direction) if d==0):return False
        low=max(-value/d for value,d in zip(values,direction) if d>0);high=min(-value/d for value,d in zip(values,direction) if d<0)
        if low>high:return False
    return True


def rational_points(data,seed):
    vertices=[tuple(map(F,v)) for v in data['vertices']];out=set(vertices)
    center=tuple(sum(v[i] for v in vertices)/len(vertices) for i in range(4));out.add(center)
    out.update(tuple((x+y)/2 for x,y in zip(left,right)) for left,right in combinations(vertices,2))
    for vertex in vertices:
        for fraction in (F(1,2),F(1,8),F(1,64)):out.add(tuple(x+fraction*(y-x) for x,y in zip(vertex,center)))
    rng=Random(seed)
    for simplex in data['simplices']:
        face=[vertices[i] for i in simplex];out.add(tuple(sum(v[i] for v in face)/len(face) for i in range(4)))
        for _ in range(20):
            weights=[rng.randrange(1,18) for _ in face]
            out.add(tuple(sum(w*v[i] for w,v in zip(weights,face))/sum(weights) for i in range(4)))
    return sorted(out)


def targeted_points(data,number):
    vertices=[tuple(map(F,data['vertices'][i])) for i in data['simplices'][number]];out=set()
    for first in product(range(13),repeat=4):
        if sum(first)>12:continue
        weights=first+(12-sum(first),)
        out.add(tuple(sum(w*v[i] for w,v in zip(weights,vertices))/12 for i in range(4)))
    if number==0:out.add(tuple(sum(w*v[i] for w,v in zip((4,4,0,2,0),vertices))/10 for i in range(4)))
    return sorted(out)


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json');args=parser.parse_args()
    sources={name:json.loads((HERE/name).read_text()) for name in ('continuous.json','targeted12.json','cp30.json')}
    archive=json.loads((ROOT/'experiments/round69/pilot_integer_gaps_first_cells.json').read_text())
    models={key:mass_polynomials(*key,1,0,1) for key in CONTEXTS};layers={key:closed_layers(*key,1,0,1) for key in CONTEXTS}
    geometries={}
    for case in archive['cases']:
        key=case['index'],case['sign'];geometries[key]=verify_coverage(case['domain'],margin_rows(margin_model(*key,1,0,1),key[1]))
    certificates=Counter();certificate_ledger=hashlib.sha256();case_counts=Counter();reports=[]
    def classify(index,sign,point):
        angular=fixed(models[index,sign]['angular'],point);radial=fixed(models[index,sign]['radial'],point)
        E=add(multiply(angular[0],radial[1]),scale(multiply(angular[1],radial[0]),-1));assert any(E)
        P=primitive(E);kind,minimum=no_roots(P);certificates[kind]+=1;case_counts[f'{index}:{sign}']+=1
        certificate_ledger.update(encode([index,sign,point,P,kind,minimum]).encode())
        C=models[index,sign]['c_scale'].evaluate(point+(F(0),F(0)));factor=36*C*(point[2]+point[3]);assert factor>0
        Q=scale(E,1/factor);sample=min(((a,evaluate(Q,a)) for a in (F(1,2),F(5,8),F(3,4),F(7,8),F(1))),key=lambda x:x[1])
        assert sample[1]>0
        return {'resultant_degree':len(P)-1,'root_count':0,'minimum_Q_sample':[str(x) for x in sample],'profile':metadata(point,sign)|{'index':index,'sign':sign,'context':[1,0,1]},'Q_polynomial':list(map(str,Q))}
    for name,data in sources.items():
        assert 'COMPLETE' in data['status'] and not data['stopped_at_time_budget']
        assert not data['stationary_roots'] and not data['degeneracies'] and not data['nonpositive_Q_samples']
        counters=Counter();ledger=hashlib.sha256();blocks=[];minima={};seen=set()
        def process(index,sign,point,targeted=False):
            counters['profile_cases']+=1
            if not physical(point,sign):counters['nonphysical_samples']+=1;return None
            if not margins(layers[index,sign],point):
                assert not targeted;counters['marginally_empty_cases']+=1;ledger.update(encode([index,sign,point,'marginally_empty']).encode());return None
            counters['marginally_feasible_cases']+=1;result=classify(index,sign,point);counters['isolated_roots']+=0
            key=f'{index}:{sign}'
            if key not in minima or F(result['minimum_Q_sample'][1])<F(minima[key]['minimum_Q_sample'][1]):minima[key]=result
            ledger.update(encode([point,result,[]] if targeted else [index,sign,point,result,[]]).encode());return result
        if name=='continuous.json':
            for case in archive['cases']:
                key=case['index'],case['sign'];points=rational_points(case['domain'],7001+key[0]+key[1]);before=dict(counters)
                for point in points:process(*key,point)
                blocks.append({'index':key[0],'sign':key[1],'sample_points':len(points),'geometry':geometries[key],'before':before,'after':dict(counters)})
            assert minima==data['minimum_Q_samples']
        elif name=='targeted12.json':
            assert data['parameters']['degree']==12 and data['parameters']['simplex_numbers']==[0,3,4]
            domain=archive['cases'][0]['domain'];minimum_rows=[]
            for number in (0,3,4):
                points=targeted_points(domain,number);before=dict(counters);minimum=None
                for point in points:
                    if point in seen:continue
                    seen.add(point);result=process(114,-1,point,True)
                    if result is not None and (minimum is None or F(result['minimum_Q_sample'][1])<F(minimum['minimum_Q_sample'][1])):minimum=result
                if minimum:minimum_rows.append({'simplex_number':number,**minimum})
                blocks.append({'simplex_number':number,'simplex':domain['simplices'][number],'proposed_rationals':len(points),'before':before,'after':dict(counters)})
            assert minimum_rows==data['minimum_Q_samples'] and geometries[114,-1]==data['geometry']
        else:
            assert data['parameters']['mode']=='cp' and data['parameters']['max_size']==30
            for l,r in product(range(3,31),repeat=2):
                if 2*l<=r or 2*r<=l or l==r:continue
                before=dict(counters)
                for a0,b0,sign in product(range(1,l),range(1,r),(-1,1)):
                    populations=(l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
                    if min(populations)<=0:continue
                    counters['positive_integer_profiles']+=1
                    if cp_table(l,r,sign).get((a0,b0)) is None:continue
                    counters['CP_profiles']+=1;point=F(a0,l),F(b0,r),F(1,l),F(1,r)
                    for index in (114,115):
                        if (index,sign) in CONTEXTS:process(index,sign,point)
                blocks.append({'l':l,'r':r,'before':before,'after':dict(counters)})
            assert minima==data['minimum_Q_samples']
        assert dict(counters)==data['counters'] and blocks==data['blocks'] and ledger.hexdigest()==data['ledger_sha256'],name
        for filename,digest in data['dependencies_sha256'].items():assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()==digest
        reports.append({'data':name,'counters':dict(counters),'discovery_ledger_sha256':ledger.hexdigest(),'verified':True})
    dependencies={'experiments/round51/soft_orders.json','experiments/round69/pilot_integer_gaps_first_cells.json'}
    for source in sources.values():dependencies.update(source['dependencies_sha256'])
    for module in tuple(sys.modules.values()):
        filename=getattr(module,'__file__',None)
        if filename:
            path=Path(filename).resolve()
            if path.suffix=='.py' and path.is_relative_to(ROOT/'experiments'):dependencies.add(str(path.relative_to(ROOT)))
    out={'status':'PASS_EXACT_BOUNDED_CONSTRUCTION_SEARCHES','searches':reports,'resultant_certificates':dict(certificates),'certificate_ledger_sha256':certificate_ledger.hexdigest(),'feasible_cases_by_context':dict(case_counts),'geometry':[{'index':key[0],'sign':key[1],**value} for key,value in geometries.items()],'scope':'Only the7918 enumerated physical marginally feasible profile cases. No uniform exclusion, stationary candidate, CP counterexample or global saddle is established.','targeted_grid_definition':'barycentric weights k_i/12 with nonnegative integers summing12, plus one explicit denominator10 point; not every denominator<=12','data_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in sources},'read_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(dependencies)},'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key:out[key] for key in ('status','resultant_certificates','feasible_cases_by_context','certificate_ledger_sha256','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
