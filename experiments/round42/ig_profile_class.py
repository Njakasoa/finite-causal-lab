"""Exact calendar-class reconstruction for a formal eight-category T3 profile."""
from fractions import Fraction as F
from math import gcd,lcm
import argparse,json,signal,time
from pathlib import Path

def merge(left,right):
    a,m=left;b,n=right;g=gcd(m,n)
    if (b-a)%g:return None
    modulus=n//g
    step=0 if modulus==1 else ((b-a)//g)*pow(m//g,-1,modulus)%modulus
    return ((a+m*step)%lcm(m,n),lcm(m,n))

def reconstruct(l,r,a,b,s):
    assert s in (-1,1) and min(l,r)>0
    c=2*l-r;assert c>0 and 2*r-l>0
    populations=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
    assert min(populations)>0
    d=gcd(2,3*l);rhs=3*a-s
    if rhs%d:return dict(status='INCOMPATIBLE',reason='parity of 2A congruence')
    modulus=3*l//d
    first=((rhs//d)*pow(2//d,-1,modulus)%modulus,modulus)
    congruences=[first,((3*b+s)%(3*r),3*r),((-r)%c,c)]
    combined=(0,1)
    for row in congruences:
        new=merge(combined,row)
        if new is None:return dict(status='INCOMPATIBLE',reason='generalized CRT mismatch',left=combined,right=row,congruences=congruences)
        combined=new
    residue,period=combined
    assert (residue+r)%c==0 and period%c==0
    qperiod=period//c;qresidue=((residue+r)//c)%qperiod
    sample=qresidue or qperiod;A=c*sample-r
    f=F(2*A,3*l)%1;g=F(A,3*r)%1
    assert f==F(3*a-s,3*l) and g==F(3*b+s,3*r)
    return dict(status='REALIZED_FRACTION_CLASS',calendar_residue=qresidue,calendar_period=qperiod,
                positive_representative=sample,f=str(f),g=str(g),congruences=congruences,
                scope='IG fraction/profile arithmetic only, not a stationary or optimal witness')

def verify():
    count=0;profiles=set()
    for l in range(3,13):
        for r in range(l//2+1,2*l):
            c=2*l-r
            period=lcm(3*l,3*r,c)//c
            for q in range(period):
                A=c*q-r;f=F(2*A,3*l)%1;g=F(A,3*r)%1
                J=3*r*g
                assert J.denominator==1
                if J%3==0:continue
                s=1 if J%3==1 else -1
                af=(3*l*f+s)/3;bf=(J-s)/3
                assert af.denominator==bf.denominator==1
                a=int(af);b=int(bf)
                if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
                result=reconstruct(l,r,a,b,s)
                assert result['status']=='REALIZED_FRACTION_CLASS'
                assert (q-result['calendar_residue'])%result['calendar_period']==0
                count+=1;profiles.add((l,r,a,b,s))
    return dict(status='PASS',calendar_cases=count,distinct_profiles=len(profiles),scope='Bounded independent direct-fraction enumeration, l=3..12 and l/2<r<2l')

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--profile',nargs=5,type=int);parser.add_argument('--verify',action='store_true');parser.add_argument('--output',type=Path,default=Path(__file__).with_name('ig_class_verification.json'));args=parser.parse_args()
    if args.profile:result=reconstruct(*args.profile)
    elif args.verify:
        result=verify();result['elapsed_seconds']=time.monotonic()-start
        args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    else:parser.error('choose --profile or --verify')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
