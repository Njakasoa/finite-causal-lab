"""Independent CRT/CP checks, with the previously independent SA matrix verifier."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm
import copy,json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round31.check_single_mode import control


def verify(doc):
    assert doc['schema']=='finite-causal-lab/odd-corner-classes/v1'
    results=[]
    assert len(doc['progression'])==8 and len(doc['small'])==2
    for in_progression,rows in ((True,doc['progression']),(False,doc['small'])):
        for d in rows:
            T,l,r,m,k,h=[d[x]for x in ('T','l','r','m','k','h')]
            assert T>=3 and T%2==1 and l%2==1 and l>T-1
            assert r==l+2 and m==l+r and divmod(T*r,m)==(k,h)
            assert k==(T-1)//2 and h==l+T+1 and 0<h<m
            c=m-h
            assert gcd(k,T*r)==gcd(k+1,T*l)==gcd(c,T*l*r)==1
            M=d['progression_modulus'];quot=2*T*(T*T-1)//M
            assert M*quot==2*T*(T*T-1) and M%3 and M%2==0
            while quot%3==0:quot//=3
            assert quot==1
            residue=1 if T%3==0 else 2
            assert d['progression_residue3']==residue
            if in_progression:assert l%M==1 and l%3==residue
            q=d['q_residue'];P=d['period'];a=c*q-k*r
            assert P==T*l*r and 0<=q<P
            assert 0<=d['a_residue']<P and a%P==d['a_residue']
            assert (k*a+1)%(T*r)==0 and ((k+1)*a-1)%(T*l)==0
            fL=F((T-k)*a,T*l)%1;fH=F(k*a,T*r)%1
            assert fL==F(1,T*l) and fH==1-F(1,T*r)
            assert lcm(F((T-k)*c,T*l).denominator,F(k*c,T*r).denominator)==P
            seed=d['seed_q'];assert seed>=2*m*T and (seed-q)%P==0
            sa=c*seed-k*r;dL=F((T-k)*sa,T*l);dH=F(k*sa,T*r)
            assert dL%1==fL and dH%1==fH
            low=int(dL);high=int(dH)
            assert 0<=low<low+1<=seed and 0<=high<high+1<=seed+1
            assert l*low+r*(high+1)==sa
            assert (l-1)*low+low+1+high+(r-1)*(high+1)==sa
            assert (T-1)*r*(high+1)+high+(r-1)*(high+1)==k*sa
            matrix=control(m,T,r,q)
            assert matrix['period']==P
            results.append(dict(T=T,m=m,q=q,period=P,seed_q=seed,energy=matrix['energy'],coefficient=matrix['coefficient']))
    return results


def negative(doc):
    output=[]
    for name,key in [('even_horizon','T'),('residue','q_residue'),('period','period'),('seed','seed_q'),('progression','progression_modulus'),('a_class','a_residue')]:
        d=copy.deepcopy(doc);d['progression'][0][key]+=1
        try:verify(d)
        except (AssertionError,ValueError,ZeroDivisionError):output.append(name)
        else:raise ValueError('accepted corruption '+name)
    return output

if __name__=='__main__':
    signal.alarm(470)
    path=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('odd_classes.json')
    doc=json.loads(path.read_text())
    print(json.dumps(dict(status='PASS',cases=verify(doc),rejected=negative(doc)),indent=2))
