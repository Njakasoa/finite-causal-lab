"""Universal rational identities checked by a degree bound and exact evaluations.

No generator or symbolic algebra module is imported. Denominator positivity is
proved by translating coefficients to r-4. Clearing a common denominator gives
polynomials of bounded degree; more distinct exact zeros than that degree prove
identities for every real r>=4. This is not a numerical grid argument.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json,sys,signal


def require(value,message):
    if not value:raise ValueError(message)


def coefficients(values):
    p=tuple(map(F,values))
    require(not p or p[-1]!=0,'noncanonical polynomial')
    return p


def translated(p):
    return tuple(sum(p[j]*comb(j,k)*4**(j-k) for j in range(k,len(p))) for k in range(len(p)))


def polynomial(p,r):
    # Direct powers are deliberately distinct from the generator's Horner code.
    return sum(a*r**i for i,a in enumerate(p))


def fraction_data(doc):
    p=coefficients(doc['numerator']);q=coefficients(doc['denominator'])
    require(bool(q),'zero denominator')
    shift=translated(q)
    require(shift[0]>0 and all(x>=0 for x in shift),'denominator positivity on r>=4')
    return p,q


def at(pair,r):return polynomial(pair[0],r)/polynomial(pair[1],r)


def verify(doc):
    require(doc['schema']==1 and doc['parameter']=='r>=4','scope')
    lists={name:[fraction_data(x) for x in doc[name]] for name in ('delta','K','weights','h','potentials')}
    require([len(lists[k]) for k in ('delta','K','weights','h','potentials')]==[6,6,13,6,12],'dimensions')
    scalars={name:fraction_data(doc[name]) for name in ('value','constant','ray_bound','next_profile_bound','face_parameter')}
    sign_data={name:fraction_data(value['value']) for name,value in doc['positivity'].items()}
    expected_names={f'weight_{i}' for i in range(13)}|{f'slack_{i}' for i in range(13)}|{'strict_ray_gap','other_profile_exclusion','marked_h_difference'}
    require(set(sign_data)==expected_names,'positivity coverage')
    for name,pair in sign_data.items():
        entry=doc['positivity'][name];p,q=pair
        require(tuple(map(F,entry['numerator_at_four']))==translated(p),'translated numerator')
        require(tuple(map(F,entry['denominator_at_four']))==translated(q),'translated denominator')
        require(all(x>=0 for x in translated(p)),'nonnegative polynomial on r>=4')
        require(entry['nonnegative'] is True,'positive status')
        strict=bool(p) and translated(p)[0]>0
        require(entry['strictly_positive']==strict,'strict status')
        if name in ('strict_ray_gap','other_profile_exclusion','marked_h_difference'):
            require(strict,'strict separation')
    orbits=doc['orbits'];counts=[tuple(o['counts']) for o in orbits]
    expected=set()
    for a in range(3):
        for b in range(3):
            for c in range(b,3):
                row=tuple(int(i==a) for i in range(3))+tuple(int(i==b)+int(i==c) for i in range(3))
                if row[2]+row[4]+row[5] in (1,2):expected.add(row)
    require(len(counts)==len(set(counts)) and set(counts)==expected,'complete central orbit coverage')
    for o,row in zip(orbits,counts):
        require(o['layer']==row[2]+row[4]+row[5],'layer')
        require(o['face']==(row[1]+row[5]<=1),'adjacent marked count')
    # Include every elementary rational function used below in the common Q.
    # Their denominators, plus all archived denominators, divide their product.
    elementary=[((F(0),F(1)),(F(1),)),((F(1),F(1)),(F(1),)),
                ((F(1),F(2)),(F(1),)),((F(1),),(F(0),F(3))),
                ((F(1),),(F(3),F(3))),
                ((F(-4),F(4),F(9)),(F(0),F(3),F(3))),
                (tuple(map(F,(8,-12,-36,13,27))),tuple(map(F,(0,0,9,18,9)))),
                ((F(0),F(3),F(3)),(F(2),F(8),F(8)))]
    all_pairs=[pair for group in lists.values() for pair in group]+list(scalars.values())+list(sign_data.values())+elementary
    denominators={tuple(x/q[-1] for x in q) for _,q in all_pairs}
    common_degree=sum(len(q)-1 for q in denominators)
    lifted_degree=max(common_degree+len(p)-len(q) for p,q in all_pairs if p)
    # Each tested identity is a sum of terms of <=4 rational factors.
    # Explicit polynomial coefficients have degree <=1, covered by +4.
    degree_bound=4*lifted_degree+4
    require(degree_bound<=600,'bounded symbolic certificate size')
    identity_checks=0
    for r in range(4,degree_bound+5):
        l=r+1;m=2*r+1
        values={name:[at(pair,r) for pair in group] for name,group in lists.items()}
        delta=values['delta'];K=values['K'];weights=values['weights'];h=values['h'];p=values['potentials']
        require(K==[r,1,r,2*l,2*(r-1),2],'category multiplicities')
        require(delta==[-F(1,3*l),1-F(1,3*l),-F(2,3*r),-F(1,3*l),-F(2,3*r),1-F(2,3*r)],'profile')
        uL=F(2*(r+2),3*l);uH=F(r+2,3*r);lower=[K[i]*(uH if i in (2,4,5) else uL) for i in range(6)]
        degrees=[[sum(w*row[i] for w,row,o in zip(weights,counts,orbits) if o['layer']==j) for i in range(6)] for j in (1,2)]
        require(degrees==[lower,[k-v for k,v in zip(K,lower)]],'degree identities')
        require(r*h[0]+h[1]+r*h[2]==0 and l*h[3]+(r-1)*h[4]+h[5]==0,'tangent inverse')
        action=[sum(w*row[i]*(3*h[i]-sum(n*v for n,v in zip(row,h))) for w,row in zip(weights,counts)) for i in range(6)]
        require(action==[k*d for k,d in zip(K,delta)],'inverse identities')
        require(h[0]+h[4]-h[2]-h[3]==0,'critical identity')
        slacks=[]
        for row,o,w in zip(counts,orbits,weights):
            cost=3*sum(n*x*x for n,x in zip(row,h))-sum(n*x for n,x in zip(row,h))**2
            dual=sum(n*p[(o['layer']-1)*6+i] for i,n in enumerate(row));slack=dual-cost;slacks.append(slack)
            require(w*slack==0,'complementary slackness identity')
            require(o['face'] or w==0,'variance face support')
        value=sum(k*d*v for k,d,v in zip(K,delta,h))
        require(value==sum(degrees[j][i]*p[6*j+i] for j in range(2) for i in range(6)),'primal dual value')
        N=F(9*r*r+4*r-4,3*r*l)
        require(sum(k*d*d for k,d in zip(K,delta))==N,'norm identity')
        o1=F(4*r+2,3*r*l);o2=F(5*r+4,3*r*l)
        D=F(27*r**4+13*r**3-36*r*r-12*r+8,9*r*r*l*l)
        require((r+2)*o1*(1-o1)+(r-1)*o2*(1-o2)==D,'variance floor identity')
        c=F(3*r*l,2*m*m)
        require(sum(w*sum(n*d for n,d in zip(row,delta))**2 for w,row in zip(weights,counts))==D,'minimum variance')
        scalar={name:at(pair,r) for name,pair in scalars.items()}
        require(scalar['value']==value,'value identity')
        require(2*m*scalar['constant']==c*c*value,'constant identity')
        require(2*m*(3*N-D)*scalar['ray_bound']==c*c*N*N,'ray identity')
        require(2*m*(3*(N+2)-D)*scalar['next_profile_bound']==c*c*(N+2)**2,'next profile identity')
        # Closed formula checked after clearing its explicit polynomial factors.
        P=12*r**4+13*r**3-12*r*r-18*r-4
        A=108*r**4+5*r**3-160*r*r-28*r+48
        require(6*P*value==A,'closed energy identity')
        # This last identity has polynomial coefficients of degree4, and two
        # rational factors at most; it is still inside the stated degree bound.
        comparison={f'weight_{i}':w for i,w in enumerate(weights)}|{f'slack_{i}':s for i,s in enumerate(slacks)}
        comparison.update(strict_ray_gap=scalar['constant']-scalar['ray_bound'],other_profile_exclusion=scalar['next_profile_bound']-scalar['constant'],marked_h_difference=h[5]-h[4])
        require(all(at(sign_data[name],r)==v for name,v in comparison.items()),'positivity identity link')
        require(scalar['face_parameter']==weights[10],'face parameter')
        identity_checks+=1
    return dict(verified=True,scope='all real r>=4 for rational identities and signs; operational family requires even integers',
                central_orbits=len(orbits),degree_bound=degree_bound,distinct_exact_identity_points=identity_checks,
                positive_denominators=len(denominators),positivity_certificates=len(sign_data),
                compiled_formalization=False)


if __name__=='__main__':
    signal.alarm(590)
    print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
