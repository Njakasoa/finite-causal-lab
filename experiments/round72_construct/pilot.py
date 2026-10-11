"""Bounded exact gradient-sign probe; never a universal absence argument."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from pathlib import Path
import argparse,json,signal,time

from .model import ALIGNED,Poly,catalogue,digest,dot,projected_rows,reconstruct,variable

HERE = Path(__file__).resolve().parent
COEFFICIENTS = tuple(map(F,(0,1,-1,2,-2)))+(F(1,2),F(-1,2),F(3),F(-3),F(5),F(-5),F(10),F(-10))


def cp_class(l,r,A0,B0,sign):
    c = 2*l-r
    first_mod,first_rhs = 3*l,2*r+3*A0-sign
    g = gcd(2*c,first_mod)
    if first_rhs%g:return None
    step = first_mod//g
    residue = (first_rhs//g*pow(2*c//g,-1,step))%step
    second_mod,second_rhs = 3*r,r+3*B0+sign-c*residue
    g = gcd(c*step,second_mod)
    if second_rhs%g:return None
    reduced = second_mod//g
    j = (second_rhs//g*pow(c*step//g,-1,reduced))%reduced
    period = step*reduced
    residue = (residue+step*j)%period
    assert period==lcm(3*l//gcd(2*c,3*l),3*r//gcd(c,3*r))
    assert (2*c*residue-first_rhs)%(3*l)==0
    assert (c*residue-r-3*B0-sign)%(3*r)==0
    return {'q_residue':residue,'q_period':period}


def profile_candidates(sign,bound=10):
    for l in range(3,bound+1):
        for r in range(3,bound+1):
            if 2*l<=r or 2*r<=l:continue
            for A0 in range(2 if sign==1 else 1,l if sign==1 else l-1):
                for B0 in range(1 if sign==1 else 2,r-1 if sign==1 else r):
                    cp = cp_class(l,r,A0,B0,sign)
                    if cp is not None:
                        yield (F(A0,l),F(B0,r),F(1,l),F(1,r)),[l,r,A0,B0,sign],cp


def collapsed(poly,point):
    out = {}
    for key,value in poly.terms.items():
        for x,power in zip(point,key[:4]):value *= x**power
        pair = key[4:]
        out[pair] = out.get(pair,F(0))+value
    return {key:value for key,value in out.items() if value}


def evaluate(poly,a,b):
    return sum((value*a**i*b**j for (i,j),value in poly.items()),F(0))


def weak_exposure(data,a,b):
    point = (F(0),)*4+(a,b)
    t,y = data['t'].evaluate(point),data['y'].evaluate(point)
    if t<=0:return False
    eh,lh,order = data['context']
    if order and order*(t-1)<=0:return False
    J,K,e,L = data['circuit']
    phase = J+K*t
    for kind,cell in data['soft_cells']:
        if kind=='cube':
            I,j,k = cell
            if (1-2*I)*(j+k*t-phase)<0:return False
        else:
            n,mark = cell
            low,high = y+mark*b,y+a+mark*b
            if n==0 and phase>low:return False
            if n==1 and not low<=phase<=high:return False
            if n==2 and phase<high:return False
    return True


def free_interval(base,direction,point):
    values = [m.evaluate(point+(F(0),F(0))) for m in base]
    if any(value<0 for value,d in zip(values,direction) if d==0):return None
    low = max(-value/d for value,d in zip(values,direction) if d>0)
    high = min(-value/d for value,d in zip(values,direction) if d<0)
    if low>high:return None
    mass = (low+high)/2
    return {'lower':str(low),'upper':str(high),'choice':str(mass),
            'masses':[str(value+mass*d) for value,d in zip(values,direction)]}


def divide(poly,factor):
    """Single-divisor sparse lex division, with exact multiplication back."""
    remainder = dict(poly.terms)
    quotient = {}
    lead = max(factor.terms)
    value = factor.terms[lead]
    while remainder:
        key = max(remainder)
        if not all(x>=y for x,y in zip(key,lead)):return None
        shift = tuple(x-y for x,y in zip(key,lead))
        coefficient = remainder[key]/value
        quotient[shift] = quotient.get(shift,F(0))+coefficient
        for fk,fv in factor.terms.items():
            target = tuple(x+y for x,y in zip(shift,fk))
            updated = remainder.get(target,F(0))-coefficient*fv
            if updated:remainder[target] = updated
            else:remainder.pop(target,None)
    out = Poly(quotient)
    assert (out*factor).terms==poly.terms
    return out


def common_factors(data):
    alpha,rho,p,q,a,b = map(variable,range(6))
    factors = [('p',p),('q',q),('p+q',p+q),('2p-q',2*p-q),('2q-p',2*q-p),
               ('a',a),('b',b),('1-a',1-a),('1-b',1-b),('a-b',a-b)]
    out = {}
    for name in ('Ga','Gb'):
        current = data[name]
        records = []
        for label,factor in factors:
            power = 0
            while True:
                reduced = divide(current,factor)
                if reduced is None:break
                current = reduced
                power += 1
                assert power<12
            if power:records.append([label,power])
        out[name] = {'factors':records,'reduced_sha256':digest(current),
                     'reduced_terms':len(current.terms)}
    return out


def run(bound=10,profiles_per_case=3,denominator=8):
    started = time.monotonic()
    candidates = {s:list(profile_candidates(s,bound)) for s in (-1,1)}
    rows = []
    total = Counter()
    for index,card in catalogue().items():
        if index in ALIGNED:continue
        for sign in (-1,1):
            for context in card['contexts']:
                data = reconstruct(index,sign,*context)
                margins = projected_rows(data,sign)
                profiles = []
                for point,label,cp in candidates[sign]:
                    if all(row[0]+sum(x*y for x,y in zip(row[1:],point))>=0 for row in margins):
                        profiles.append((point,label,cp))
                    if len(profiles)==profiles_per_case:break
                witness = {}
                patterns = Counter()
                surviving = {(orientation,c) for orientation in (-1,1) for c in COEFFICIENTS}
                angle_count = 0
                for point,label,cp in profiles:
                    polys = {name:collapsed(data[name],point) for name in ('A','B','Ga','Gb')}
                    hard = free_interval(data['hard_base'],data['hard_direction'],point)
                    soft = free_interval(data['soft_base'],data['soft_direction'],point)
                    assert hard is not None and soft is not None
                    for i,j in product(range(1,denominator),repeat=2):
                        a,b = F(i,denominator),F(j,denominator)
                        if not weak_exposure(data,a,b):continue
                        values = {name:evaluate(poly,a,b) for name,poly in polys.items()}
                        if values['A']<=0 or values['B']<=0:continue
                        ga,gb = values['Ga'],values['Gb']
                        pattern = (int(ga>0)-int(ga<0),int(gb>0)-int(gb<0))
                        patterns[pattern] += 1
                        angle_count += 1
                        surviving = {(o,c) for o,c in surviving if o*(ga+c*gb)>0}
                        record = {'l_r_A0_B0_sign':label,'profile':list(map(str,point)),
                                  'CP_class':cp,'a':str(a),'b':str(b),
                                  't':str(data['t'].evaluate(point+(a,b))),
                                  'y_over_x':str(data['y'].evaluate(point+(a,b))),
                                  'values':{k:str(v) for k,v in values.items()},
                                  'hard_margin_interval':hard,'soft_margin_interval':soft,
                                  'stationarity_established':False,'global_saddle_established':False}
                        for name,value in (('Ga',ga),('Gb',gb),('Ga+Gb',ga+gb),('Ga-Gb',ga-gb)):
                            suffix = '+' if value>0 else '-' if value<0 else '0'
                            witness.setdefault(name+suffix,record)
                row = {'index':index,'sign':sign,'context':context,'circuit':data['circuit'],
                       'polynomial_sha256':{name:digest(data[name]) for name in ('A','B','Ga','Gb','t','y')},
                       'polynomial_terms':{name:len(data[name].terms) for name in ('A','B','Ga','Gb')},
                       'exact_divisions':common_factors(data),
                       'sampled_CP_profiles':[{'profile':label,'CP_class':cp} for _,label,cp in profiles],
                       'angles_with_positive_A_B_and_weak_exposure':angle_count,
                       'gradient_sign_patterns':[[list(key),count] for key,count in sorted(patterns.items())],
                       'surviving_constant_separators':[[o,str(c)] for o,c in sorted(surviving)] if angle_count else [],
                       'sign_witnesses':witness}
                rows.append(row)
                total['model_cases'] += 1
                total['sampled_CP_profile_cases'] += len(profiles)
                total['angle_cases'] += angle_count
                total['cases_with_sign_samples'] += bool(angle_count)
                total['cases_with_both_Ga_signs'] += 'Ga+' in witness and 'Ga-' in witness
                total['cases_with_both_Gb_signs'] += 'Gb+' in witness and 'Gb-' in witness
                total['cases_with_no_tested_constant_separator'] += bool(angle_count) and not surviving
        print(json.dumps({'event':'card_complete','index':index,'model_cases':total['model_cases']}),flush=True)
    return {'status':'BOUNDED_EXACT_MIXED_TWO_ANGLE_SIGN_PILOT',
            'parameters':{'integer_profile_size_bound':bound,'first_feasible_CP_profiles_per_case':profiles_per_case,
                          'angular_denominator':denominator,'constant_coefficients':list(map(str,COEFFICIENTS))},
            'counters':dict(total),'rows':rows,'elapsed_seconds':time.monotonic()-started,
            'scope':'Only listed CP marginal profiles and rational angles; weak soft exposure, A>0 and B>0 are checked. The free masses chosen satisfy margins only, not full stationarity. No bounded absence, sampled sign, CP profile, or weak exposure is a global saddle or uniform exclusion.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'pilot.json')
    parser.add_argument('--bound',type=int,default=10)
    parser.add_argument('--profiles-per-case',type=int,default=3)
    parser.add_argument('--denominator',type=int,default=8)
    args = parser.parse_args()
    signal.alarm(540)
    out = run(args.bound,args.profiles_per_case,args.denominator)
    args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'counters':out['counters'],'elapsed_seconds':out['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
