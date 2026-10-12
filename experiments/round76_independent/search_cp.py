"""One bounded exact CP-profile diagnostic using the univariate reduction.

Each profile is checked by exact congruences. A bounded absence is never a
uniform exclusion. The search retains all isolated critical roots and the
first exact failed necessary inequality for each tested pencil.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import json
from math import gcd, lcm
from pathlib import Path
import signal
import time

from .linear import dot, primitive, serialize, solve
from .model import (margin_map, profile_rhs, pencil, at_parameter,
                    threshold_rows, exposed_dual)
from .check_inventory import verify as verify_inventory
from .pencil import reconstruct, line_numerator, refine_root
from . import polynomial as P

HERE=Path(__file__).resolve().parent


def cp_class(l,r,a0,b0,sign):
    c=2*l-r
    data=[]
    for coefficient,modulus,value in ((2*c,3*l,2*r+3*a0-sign),(c,3*r,r+3*b0+sign)):
        g=gcd(coefficient,modulus)
        if value%g:return None
        modulus//=g
        residue=((value//g)*pow(coefficient//g,-1,modulus))%modulus if modulus>1 else 0
        data.append((residue,modulus))
    (a,m),(b,n)=data
    g=gcd(m,n)
    if (b-a)%g:return None
    k=((b-a)//g*pow(m//g,-1,n//g))%(n//g) if n//g>1 else 0
    period=lcm(m,n);residue=(a+m*k)%period
    assert (2*c*residue-2*r-3*a0+sign)%(3*l)==0
    assert (c*residue-r-3*b0-sign)%(3*r)==0
    # Explicit large enough seed, followed by finite degree and balance checks.
    seed=residue+period*max(1,10*(l+r))
    total=c*seed-r
    low_star=F(2*total,3*l);high_star=F(total,3*r)
    low_floor=low_star.numerator//low_star.denominator
    high_floor=high_star.numerator//high_star.denominator
    assert low_star-low_floor==F(a0-sign*F(1,3),l)
    assert high_star-high_floor==F(b0+sign*F(1,3),r)
    assert 0<=low_floor and low_floor+1<=seed
    assert 0<=high_floor and high_floor+1<=seed+1
    for A,B in ((a0,b0),(a0-sign,b0+sign)):
        assert l*low_floor+A+r*high_floor+B==total
    assert 3*r*high_floor+3*b0+sign==total
    return dict(residue=residue,period=period,seed=seed,
                low_degrees=(low_floor,low_floor+1),high_degrees=(high_floor,high_floor+1),
                per_mode_total=total,verified_against_primary_fractions=True)


def profiles(max_size):
    out=[]
    for size in range(6,max_size+1):
        for l in range(3,size-2):
            r=size-l
            if not (2*l>r and 2*r>l):continue
            for sign in (-1,1):
                for a0 in range(1,l):
                    if not 0<a0-sign<l:continue
                    for b0 in range(1,r):
                        if not 0<b0+sign<r:continue
                        cp=cp_class(l,r,a0,b0,sign)
                        if cp is not None:out.append(((l,r,a0,b0,sign),cp))
    return out


def compatible(row,profile):
    if not row['profile_compatibility']:return True
    l,r,a0,b0,s=profile
    k0,ka,kr,kas,krs=row['profile_compatibility'][0]
    return k0*l*r+(ka+kas)*a0*r+(kr+krs)*b0*l-s*kas*r+s*krs*l==0


def isolated_root(certificate,interval):
    lo,hi=interval
    poly=certificate['critical_polynomial']
    if poly==(F(0),):return dict(status='FLAT')
    endpoint=[]
    reduced=poly
    for endpoint_value in (lo,hi):
        if P.evaluate(reduced,endpoint_value)==0:
            endpoint.append(endpoint_value)
            while len(reduced)>1 and not P.evaluate(reduced,endpoint_value):
                reduced=P.exact_divide(reduced,(-endpoint_value,F(1)))
    count=P.root_count(reduced,lo,hi) if len(reduced)>1 else 0
    assert count<=1,('strict convexity contradicted',count)
    if not count:return dict(status='NO_INTERIOR_ROOT',endpoint_polynomial_roots=endpoint)
    assert P.evaluate(reduced,lo)*P.evaluate(reduced,hi)<0
    interval=refine_root(reduced,lo,hi,28)
    return dict(status='RATIONAL_ROOT' if interval[0]==interval[1] else 'ISOLATED_ROOT',
                interval=interval,isolating_polynomial=reduced,
                root_count=1,endpoint_polynomial_roots=endpoint)


def sign_at_root(poly,root):
    if poly==(F(0),):return 0,dict(reason='identically_zero')
    lo,hi=root['interval']
    if lo==hi:
        value=P.evaluate(poly,lo)
        return (value>0)-(value<0),dict(reason='rational_evaluation',value=value)
    common=P.gcd(root['isolating_polynomial'],poly)
    if len(common)>1 and P.root_count(common,lo,hi):
        return 0,dict(reason='common_polynomial_factor',gcd=common)
    for precision in range(7):
        bounds=P.interval_evaluate(poly,(lo,hi))
        if bounds[0]>0:return 1,dict(reason='interval_positive',interval=(lo,hi),bounds=bounds)
        if bounds[1]<0:return -1,dict(reason='interval_negative',interval=(lo,hi),bounds=bounds)
        lo,hi=refine_root(root['isolating_polynomial'],lo,hi,16)
        if lo==hi:
            value=P.evaluate(poly,lo)
            return (value>0)-(value<0),dict(reason='rational_evaluation',value=value)
    return None,dict(reason='unresolved_interval',interval=(lo,hi),bounds=bounds)


def rational_root_obstruction(poly):
    integers=primitive(poly)
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43):
        if integers[-1]%p==0:continue
        residues=[sum(c*pow(x,i,p) for i,c in enumerate(integers))%p for x in range(p)]
        if all(residues):
            return dict(primitive_polynomial=integers,prime=p,residue_values=residues,
                        conclusion='No rational root: leading coefficient invertible modulo prime and no residue root')
    return None


def classify(data,certificate,root):
    rows=[('x>0',(1,0,0,0,0),True),('z>0',(0,0,1,0,0),True),
          ('u>0',(0,0,0,1,0),True),('w>0',(0,0,0,0,1),True),
          ('x-z>0',(1,0,-1,0,0),True),('x-u>0',(1,0,0,-1,0),True)]
    eh,lh,order=data['context']
    if eh!=lh:
        rows.append(('hard_t_order',(1,0,0,0,-1) if order<0 else (-1,0,0,0,1),True))
    lower,upper,inequalities=threshold_rows(data['soft_cells'])
    rows.extend(('soft_price_'+str(i),row,False) for i,row in enumerate(inequalities))
    checks=[]
    for name,row,strict in rows:
        numerator=line_numerator(row,certificate)
        sign,proof=sign_at_root(numerator,root)
        checks.append(dict(name=name,row=row,strict=strict,sign=sign,numerator=numerator,sign_proof=proof))
        if sign is None:
            return dict(status='UNRESOLVED_ROOT_SIGNS',checks=checks)
        if sign<0 or (strict and sign==0):
            return dict(status='EXACT_NECESSARY_CONDITION_FAILED',failed_condition=name,checks=checks)
    result=dict(status='ADMISSIBLE_INTERIOR_CANDIDATE',checks=checks,
                soft_price_lower_rows=lower,soft_price_upper_rows=upper)
    lo,hi=root['interval']
    if lo==hi:
        answer=solve(at_parameter(data,lo),data['rhs'])
        assert answer is not None and not answer[1]
        vector=answer[0]
        assert dot(vector,[dot(row,vector) for row in data['D']])==0
        hard=exposed_dual(1,data['hard_cells'],vector)
        soft=exposed_dual(2,data['soft_cells'],vector)
        assert hard is not None and soft is not None
        result.update(potential=vector,hard_dual=hard,soft_dual=soft,
                      hard_masses=[b+lo*d for b,d in zip(data['hard_base'],data['hard_direction'])],
                      soft_masses=data['soft_masses'])
    return result


def run(max_size,max_pencils):
    inventory=verify_inventory(); catalogue=inventory['records'];population_profiles=profiles(max_size)
    jobs_by_label=defaultdict(list);no_profile=[]
    for row in catalogue:
        if row['violates_eight_positive_categories']:continue
        contexts=sorted({(eh,lh,0 if eh==lh else order) for eh,lh,order,ab in row['contexts']})
        for profile,cp in population_profiles:
            if not compatible(row,profile):continue
            l,r,a0,b0,s=profile
            target=profile_rhs(2,F(a0,l),F(b0,r),F(1,l),F(1,r),s)
            mass_map,_,_=margin_map(2,row['cells'])
            if any(dot(row,target)<0 for row in mass_map):continue
            for context in contexts:
                data=pencil(*profile,row['cells'],*context)
                if data is not None and data['interval'][0]<data['interval'][1]:
                    jobs_by_label[row['source_index']].append((profile,cp,context,data))
            if jobs_by_label[row['source_index']]:break
        if not jobs_by_label[row['source_index']]:no_profile.append(row['source_index'])
    jobs=[]
    for position in range(6):
        for row in catalogue:
            options=jobs_by_label[row['source_index']]
            if position<len(options):jobs.append((row['source_index'],)+options[position])
    records=[];counts=Counter();candidates=[];irrational=[]
    for index,profile,cp,context,data in jobs[:max_pencils]:
        cert=reconstruct(data);root=isolated_root(cert,data['interval'])
        record=dict(source_index=index,profile=profile,CP_class=cp,context=context,
                    mass_interval=data['interval'],soft_masses=data['soft_masses'],
                    determinant=cert['determinant'],critical_polynomial=cert['critical_polynomial'],root=root)
        if root['status'] in ('ISOLATED_ROOT','RATIONAL_ROOT'):
            result=classify(data,cert,root);record['classification']=result
            if result['status']=='ADMISSIBLE_INTERIOR_CANDIDATE':candidates.append(len(records))
            obstruction=rational_root_obstruction(root['isolating_polynomial'])
            if obstruction is not None:
                record['no_rational_theta_proof']=obstruction;irrational.append(len(records))
            counts[result['status']]+=1
        else:
            counts[root['status']]+=1
        records.append(record)
    return dict(status='BOUNDED_EXACT_DIAGNOSTIC',parameters=dict(max_population_size=max_size,max_pencils=max_pencils,
                one_first_marginal_CP_profile_per_support=True,root_bisection_steps=28),
                summary=dict(CP_profiles_enumerated=len(population_profiles),support_labels_with_marginal_profile=sum(bool(v) for v in jobs_by_label.values()),
                             support_labels_without_profile_in_bound=no_profile,pencils_available=len(jobs),pencils_tested=len(records),
                             classifications=counts,admissible_candidate_record_indices=candidates,
                             irrational_stationarity_record_indices=irrational),records=records,
                scope='Only the listed finite CP profiles, hard contexts and interior roots. No general exclusion. Roots failing strict branch or dual inequalities are not causal saddles. Singular endpoints retained as unexamined obligations.')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--max-size',type=int,default=18)
    parser.add_argument('--max-pencils',type=int,default=360)
    parser.add_argument('--output',type=Path,default=HERE/'cp_search.json')
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    result=run(args.max_size,args.max_pencils);result['elapsed_seconds']=time.monotonic()-started
    result['code_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('*.py')}
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'cp_search.json'
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k!='records'}),indent=2))


if __name__=='__main__':main()
