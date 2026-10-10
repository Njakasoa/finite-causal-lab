"""CRT construction for OH; exact integer arithmetic only."""
from pathlib import Path
from math import gcd
import json,sys,signal


def construct(T,l=None):
    assert T>=3 and T%2
    M=2*T*(T*T-1)
    while M%3==0:M//=3
    residue=1 if T%3==0 else 2
    if l is None:
        z=((residue-1)*pow(M,-1,3))%3
        l=1+M*z
        while l<=T-1:l+=3*M
    r=l+2;m=l+r;k=(T-1)//2;c=l-T+1
    assert gcd(k,T*r)==gcd(k+1,T*l)==gcd(c,T*l*r)==1
    aH=(-pow(k,-1,T*r))%(T*r)
    aL=pow(k+1,-1,T*l)
    assert (aL-aH)%T==0
    z=(((aL-aH)//T)*pow(r,-1,l))%l
    a=(aH+T*r*z)%(T*l*r)
    P=T*l*r;q=((a+k*r)*pow(c,-1,P))%P
    seed=q+max(0,(2*m*T-q+P-1)//P)*P
    return dict(T=T,l=l,r=r,m=m,k=k,h=l+T+1,progression_modulus=M,progression_residue3=residue,a_residue=a,q_residue=q,period=P,seed_q=seed)

if __name__=='__main__':
    signal.alarm(470)
    doc=dict(schema='finite-causal-lab/odd-corner-classes/v1',progression=[construct(T)for T in (3,5,7,9,15,25,99,101)],small=[construct(5,5),construct(7,11)])
    path=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('odd_classes.json')
    path.write_text(json.dumps(doc,indent=2)+'\n')
