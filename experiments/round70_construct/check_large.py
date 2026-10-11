"""Independent exact audit of the preserved large-profile roots.

No imports of the round70 discovery modules, root68 model/inequalities,
historical root isolator, or root70 certificates.  The category-matrix
model is frozen68_review; rational Sturm and algebraic signs are local.
Only the named finite bands and pilots are checked. No global exclusion.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import hashlib
import json
import signal
import sys
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68_review.full_stationarity import mass_polynomials, closed_layers
from experiments.round68_review.conditional_co import high_bounds, a_low_bound
from experiments.round70_construct.check import (
    HERE, ROOT, encode, trim, add, scale, multiply, evaluate, remainder,
    primitive, fixed, physical, margins,
)


def derivative(poly):
    return trim([F(i)*poly[i] for i in range(1,len(poly))] or [F(0)])


def sturm(poly):
    sequence=[primitive(poly),primitive(derivative(poly))]
    if not any(sequence[-1]):return sequence[:1]
    while any(rest:=remainder(sequence[-2],sequence[-1])):
        sequence.append(primitive(scale(rest,-1)))
    return sequence


def variations(sequence,point):
    signs=[(value>0)-(value<0) for row in sequence if (value:=evaluate(row,point))]
    return sum(left!=right for left,right in zip(signs,signs[1:]))


def count_roots(sequence,low,high):
    assert evaluate(sequence[0],low) and evaluate(sequence[0],high)
    return variations(sequence,low)-variations(sequence,high)


def interval(poly,low,high):
    lower=upper=F(0)
    for coefficient in reversed(poly):
        corners=(lower*low,lower*high,upper*low,upper*high)
        lower,upper=min(corners)+coefficient,max(corners)+coefficient
    return lower,upper


class AlgebraicRoot:
    """A validated simple root; signs use exact remainders and intervals."""
    def __init__(self,poly,low,high):
        self.poly=poly;self.low=low;self.high=high
        self.sequence=sturm(poly)
        assert len(self.sequence[-1])==1 # square-free polynomial
        assert F(1,2)<=low<high<=1
        assert count_roots(self.sequence,low,high)==1

    def refine(self):
        middle=(self.low+self.high)/2
        value=evaluate(self.poly,middle)
        if not value:self.low=self.high=middle;return
        if self.low==self.high:return
        if count_roots(self.sequence,self.low,middle):self.high=middle
        else:self.low=middle

    def sign(self,poly):
        reduced=remainder(poly,self.poly)
        if not any(reduced):return 0
        for _ in range(256):
            if self.low==self.high:
                value=evaluate(reduced,self.low);return (value>0)-(value<0)
            lower,upper=interval(reduced,self.low,self.high)
            if lower>0:return 1
            if upper<0:return -1
            self.refine()
        raise ArithmeticError('Nonzero sign not separated after256 refinements')


def cp_class(l,r,a0,b0,sign):
    """Solve the first congruence, then its progression in the second."""
    c=2*l-r;first_mod=3*l;first_rhs=2*r+3*a0-sign
    divisor=gcd(2*c,first_mod)
    if first_rhs%divisor:return None
    step=first_mod//divisor
    residue=(first_rhs//divisor*pow(2*c//divisor,-1,step))%step
    second_mod=3*r;second_rhs=r+3*b0+sign-c*residue
    divisor=gcd(c*step,second_mod)
    if second_rhs%divisor:return None
    reduced_mod=second_mod//divisor
    j=(second_rhs//divisor*pow(c*step//divisor,-1,reduced_mod))%reduced_mod
    period=step*reduced_mod;residue=(residue+step*j)%period
    assert period==lcm(3*l//gcd(2*c,3*l),3*r//gcd(c,3*r))
    assert (2*c*residue-first_rhs)%(3*l)==0
    assert (c*residue-r-3*b0-sign)%(3*r)==0
    return {'q_residue':residue,'q_period':period}


def metadata(point):
    alpha,rho,p,q=point;l,r=1/p,1/q;a0,b0=alpha/p,rho/q
    populations=(l-a0,a0,r-b0,b0,l-a0-1,a0+1,r-b0+1,b0-1)
    integer=all(value.denominator==1 for value in (l,r,a0,b0))
    cp=cp_class(*map(int,(l,r,a0,b0)),-1) if integer else None
    return {'point':list(map(str,point)),'l_r_a0_b0':list(map(str,(l,r,a0,b0))),
            'populations':list(map(str,populations)),'integer_profile':integer,
            'CP_class':cp,'index':114,'sign':-1,'context':[1,0,1]}


def fixed2(poly,point):
    result={}
    for key,value in poly.terms.items():
        for x,power in zip(point,key[:4]):value*=x**power
        pair=key[4:];result[pair]=result.get(pair,F(0))+value
    return {key:value for key,value in result.items() if value}


def substitute_t(poly,numerator,denominator):
    degree=max((t for _,t in poly),default=0)
    npowers=[[F(1)]];dpowers=[[F(1)]]
    for _ in range(degree):
        npowers.append(multiply(npowers[-1],numerator))
        dpowers.append(multiply(dpowers[-1],denominator))
    result=[F(0)]
    for (a,t),value in poly.items():
        term=scale(multiply(npowers[t],dpowers[degree-t]),value)
        result=add(result,[F(0)]*a+term)
    return result


def necessary_polynomials(model):
    alpha,rho,p,q,a,t=map(variable,range(6));S=p+q
    C,R=model['c_scale'],model['r_scale']
    rows=[(f"mass{row['layer']}:{row['kind']}{row['cell']}",row['reduced_numerator'],False)
          for row in model['mass_numerators']]
    rows.extend((('R',R,True),('X<=1/2',model['scale_bounds']['X'],False),
                 ('w<=1/2',model['scale_bounds']['w'],False)))
    rows.extend((('CO_S_low',S*C*(4*a*S+2*(2*q-p))-q*R,False),
                 ('CO_S_high',S*C*(6*p*t+2*S)-p*R,False),
                 ('weak_exposure_t<=1+d',1+a-a*a-t,False)))
    high=high_bounds(model);low=a_low_bound(model)
    rows.extend((('CO_S_high_exact_soft_lower',high['lower'],False),
                 ('CO_S_high_exact_soft_upper',high['upper'],False),
                 ('CO_A_low_exact_soft_upper',low['upper'],False)))
    return rows


def inverse(matrix):
    n=len(matrix);table=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(matrix)]
    for col in range(n):
        pivot=next((row for row in range(col,n) if table[row][col]),None)
        if pivot is None:return None
        table[pivot],table[col]=table[col],table[pivot]
        value=table[col][col];table[col]=[x/value for x in table[col]]
        for row in range(n):
            if row==col:continue
            value=table[row][col]
            table[row]=[x-value*y for x,y in zip(table[row],table[col])]
    return [row[n:] for row in table]


def dual_polynomials(model,layer):
    """All14 squared-cost slacks, independently solved from explicit columns."""
    active=model['hard_cells' if layer==1 else 'soft_cells'];V=model['V']
    def column(cell):
        kind,indices=cell
        if kind=='cube':
            i,j,k=indices
            return (1,0,i,j,0,k) if layer==1 else (1,0,j,k,0,i)
        n,L=indices
        return (0,1,n,0,L,0) if layer==1 else (0,1,0,0,L,n)
    def cost(cell):
        kind,indices=cell
        if kind=='cube':
            i,j,k=indices;raw=(i,1,j,k,0) if layer==1 else (j,1,i,0,k)
        else:
            n,L=indices;raw=(n,0,0,0,L) if layer==1 else (0,2,n,L,0)
        value=sum((x*y for x,y in zip(raw,V)),Poly(0))
        return value*value
    for ids in combinations(range(7),6):
        inv=inverse([column(active[i]) for i in ids])
        if inv is not None:break
    else:raise ArithmeticError('Active margin columns do not span rank6')
    rhs=[cost(active[i]) for i in ids]
    dual=[sum((x*y for x,y in zip(row,rhs)),Poly(0)) for row in inv]
    cells=[('cube',cell) for cell in product((0,1),repeat=3)]
    cells +=[('line',cell) for cell in product(range(3),range(2))]
    rows=[]
    for cell in cells:
        slack=cost(cell)-sum((x*y for x,y in zip(column(cell),dual)),Poly(0))
        if cell in active:assert not slack.terms
        rows.append((f'dual{layer}:{cell}',slack))
    return rows


def validate_root(record,point,angular,radial,P,model,necessary,mass_signs):
    assert all(record[key]==value for key,value in metadata(point).items())
    assert record['status']=='STATIONARY_ROOT_NECESSARY_REJECTED'
    assert record['global_optimality_established'] is False
    assert list(map(F,record['resultant']))==P
    assert list(map(F,record['root']['polynomial']))==P
    low,high=map(F,record['root']['isolating_interval']);root=AlgebraicRoot(P,low,high)
    N,D=map(lambda key:list(map(F,record[key])),('t_numerator','t_denominator'))
    # Every recorded root uses the angular pivot; independently certify it.
    assert root.sign(angular[1])!=0
    expectedN,expectedD=scale(angular[0],-1),angular[1]
    if root.sign(expectedD)<0:expectedN,expectedD=scale(expectedN,-1),scale(expectedD,-1)
    assert N==expectedN and D==expectedD and root.sign(D)>0
    for pair in (angular,radial):
        assert root.sign(add(multiply(pair[0],D),multiply(pair[1],N)))==0
    assert root.sign(add(N,scale(D,-1)))==1
    exposure=add(multiply([F(1),F(1),F(-1)],D),scale(N,-1))
    assert root.sign(exposure)==-1
    assert record['checked_signs']==[['t>1',1],['weak_exposure',-1]]
    assert record['rejection']=={'constraint':'weak_exposure','sign':-1,'polynomial':list(map(str,exposure))}
    signs=[]
    for name,poly,strict in necessary:
        value=root.sign(substitute_t(fixed2(poly,point),N,D))
        if name.startswith('mass'):mass_signs[name+':'+str(value)]+=1
        if name=='R':assert value>0
        signs.append({'name':name,'sign':value,'strict':strict})
    return root,N,D,signs


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification_large.json');args=parser.parse_args()
    data={name:json.loads((HERE/name).read_text()) for name in ('large_band.json','large_pilot.json','large_pilot_v2.json')}
    model=mass_polynomials(114,-1,1,0,1);layers=closed_layers(114,-1,1,0,1)
    necessary=necessary_polynomials(model);duals=sum((dual_polynomials(model,layer) for layer in (1,2)),[])
    reports=[];certificate_ledger=hashlib.sha256();negative_examples=[]
    for filename,source in data.items():
        assert source['status']=='BOUNDED_LARGE_PROFILE_SEARCH_COMPLETE'
        assert not source['stopped_at_time_budget'] and not source['degeneracies']
        root_map=defaultdict(list)
        for row in source['stationary_roots']:root_map[tuple(map(F,row['point']))].append(row)
        counters=Counter();ledger=hashlib.sha256();negative=[];mass_signs=Counter();root_counts=Counter();checked_details=[]
        def process(l,r,k,label):
            point=(1/l,1-F(k)/r,1/l,1/r);counters['profiles']+=1
            assert physical(point,-1)
            angular=fixed(model['angular'],point);radial=fixed(model['radial'],point)
            E=add(multiply(angular[0],radial[1]),scale(multiply(angular[1],radial[0]),-1))
            assert any(E);P=primitive(E);sequence=sturm(P)
            assert len(sequence[-1])==1
            number=count_roots(sequence,F(1,2),F(1));records=root_map.pop(point,[])
            assert number==len(records) and number in (0,1)
            counters['isolated_roots']+=number if number else 0
            if not number and 'isolated_roots' not in source['counters']:counters.pop('isolated_roots',None)
            root_counts[str(k)]+=number
            C=model['c_scale'].evaluate(point+(F(0),F(0)));factor=36*C*(point[2]+point[3]);assert factor>0
            Q=scale(E,1/factor)
            sample=min(((a,evaluate(Q,a)) for a in (F(1,2),F(5,8),F(3,4),F(7,8),F(1))),key=lambda row:row[1])
            result={'resultant_degree':len(P)-1,'root_count':number,'minimum_Q_sample':list(map(str,sample)),
                    'profile':metadata(point),'Q_polynomial':list(map(str,Q))}
            if sample[1]<0:negative.append({'k':k,'label':label,**result})
            for record in records:
                assert record['k']==k and record['label']==label
                root,N,D,signs=validate_root(record,point,angular,radial,P,model,necessary,mass_signs)
                counters['reject:weak_exposure']+=1
                certificate_ledger.update(encode([filename,point,P,root.low,root.high,N,D,signs]).encode())
                detail=next((row for row in source['detailed_roots'] if row['profile']==metadata(point)['l_r_a0_b0']),None)
                if detail:
                    assert detail['k']==k and detail['label']==label and detail['CP_class']==metadata(point)['CP_class']
                    assert list(map(F,detail['a']['polynomial']))==P
                    detailed_root=AlgebraicRoot(P,*map(F,detail['a']['isolating_interval']))
                    expected=[{'name':'t>1','sign':1,'strict':True},{'name':'weak_exposure','sign':-1,'strict':False}]+signs
                    assert detail['all_necessary_signs']==expected
                    dual_signs=[{'name':name,'sign':detailed_root.sign(substitute_t(fixed2(poly,point),N,D))} for name,poly in duals]
                    assert dual_signs==detail['layer_dual_signs']
                    assert detail['negative_necessary']==[row['name'] for row in expected if row['sign']<0 or (row['strict'] and not row['sign'])]
                    assert detail['negative_layer_duals']==[row['name'] for row in dual_signs if row['sign']<0]
                    # Check the archived t interval directly on its original a interval.
                    dlo,dhi=interval(D,*map(F,detail['a']['isolating_interval']));nlo,nhi=interval(N,*map(F,detail['a']['isolating_interval']))
                    assert dlo>0
                    ratios=(nlo/dlo,nlo/dhi,nhi/dlo,nhi/dhi)
                    assert list(map(F,detail['t_interval']))==[min(ratios),max(ratios)]
                    checked_details.append({'k':k,'profile':metadata(point),'negative_masses':[row['name'] for row in signs if row['name'].startswith('mass') and row['sign']<0],
                                            'negative_layer_duals':detail['negative_layer_duals']})
                    if filename=='large_band.json':
                        a=F(1023,1024) if k==2 else F(1048575,1048576)
                        value=evaluate(Q,a);assert value<0
                        negative_examples.append({'k':k,'profile':metadata(point),'a':str(a),'Q_value':str(value),'Q_polynomial':list(map(str,Q)),
                                                  'U':str(8*point[2]-(3*k+1)*point[3]),'marginally_feasible':margins(layers,point)})
            ledger.update(encode([l,r,k,label,result,records]).encode())
        if filename=='large_band.json':
            assert source['parameters']=={'mode':'band','min_l':100,'max_l':1000,'radius':2,'max_seconds':480,'output':'experiments/round70_construct/large_band.json','strict_positive_U_band':True}
            for l in range(100,1001):
                for k,ratio in ((2,F(7,8)),(3,F(5,4))):
                    center=(ratio*l).numerator//(ratio*l).denominator
                    for r in range(center-2,center+3):
                        counters['integer_profiles_proposed']+=1
                        if 8*r-(3*k+1)*l<=0:counters['outside_strict_positive_U']+=1;continue
                        if cp_class(l,r,1,r-k,-1) is None:counters['nonCP_profiles']+=1;continue
                        counters['CP_profiles']+=1
                        point=(F(1,l),1-F(k,r),F(1,l),F(1,r))
                        if not margins(layers,point):counters['marginally_empty_CP_profiles']+=1;continue
                        counters['marginally_feasible_CP_profiles']+=1
                        process(F(l),F(r),k,f'band_k{k}')
        else:
            points=[(F(800,7),F(100),2,'root_relaxed_k2'),(F(2432,5),F(608),3,'root_relaxed_k3'),
                    (F(100),F(87),2,'integer_k2_100_87'),(F(101),F(126),3,'integer_k3_101_126')]
            if filename=='large_pilot_v2.json':points +=[(F(113),F(99),2,'CP_strict_U_k2_113_99'),(F(103),F(129),3,'CP_strict_U_k3_103_129')]
            for parameters in points:process(*parameters)
        assert not root_map
        assert dict(counters)==source['counters'],(filename,counters,source['counters'])
        assert negative==source['negative_Q_profiles']
        assert ledger.hexdigest()==source['ledger_sha256'],filename
        assert len(checked_details)==len(source['detailed_roots'])
        for name,digest in source['dependencies_sha256'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
        reports.append({'data':filename,'counters':dict(counters),'roots_by_k':dict(root_counts),'mass_sign_counts':dict(mass_signs),
                        'detailed_roots':checked_details,'discovery_ledger_sha256':ledger.hexdigest(),'verified':True})
    dependencies={'proofs/pure_line_positive_resultant_obstruction.md','experiments/round51/soft_orders.json'}
    for source in data.values():dependencies.update(source['dependencies_sha256'])
    for module in tuple(sys.modules.values()):
        filename=getattr(module,'__file__',None)
        if filename:
            path=Path(filename).resolve()
            if path.suffix=='.py' and path.is_relative_to(ROOT/'experiments'):dependencies.add(str(path.relative_to(ROOT)))
    out={'status':'PASS_EXACT_LARGE_PROFILE_ROOT_AUDIT','band_profiles':1900,'band_stationary_roots':1479,'band_exposure_rejections':1479,
         'pilot_counts_separate':True,'searches':reports,'negative_Q_interior_examples':negative_examples,
         'certificate_ledger_sha256':certificate_ledger.hexdigest(),
         'scope':'Only the specified finite band and preserved pilots. Angular/radial roots with negative masses or failed exposure are not feasible stationary candidates or global saddles. No uniform114- exclusion.',
         'data_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in data},
         'read_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(dependencies)},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key:out[key] for key in ('status','band_profiles','band_stationary_roots','band_exposure_rejections','certificate_ledger_sha256','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
