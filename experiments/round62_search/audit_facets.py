"""Exact finite comparison of proposed facets and direct mass intervals."""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, signal, time
from experiments.round52_cube.model import parameters,matrix
from experiments.round62_search.check_finite import mass_interval
HERE=Path(__file__).resolve().parent


def faceted(key,index):
    l,r,a,b,s=key;al=F(a,l);rh=F(b,r);p=F(1,l);q=F(1,r)
    base=([al-2*p,1-al-p,rh-q,1-rh-2*q] if s==1 else [al-p,1-al-2*p,rh-2*q,1-rh-q])+[p,q,2*p-q,2*q-p]
    if index in (78,79):
        v=[3*al+rh-s*p-1,3-6*al-rh+2*s*p-s*q,3-4*al-3*rh-s*q,rh-F(1,2)]
        v+=[1-al-rh-s*q] if index==78 else [al+rh+s*q-1]
    else:
        v=[4*al+rh+s*q-2,6*al+3*rh-2*s*p+s*q-4,2-3*al+s*p,2-2*al-rh,F(1,2)-rh]
        v+=([1-al-rh-s*q,al+3*rh+s*q-1] if index==218 else [al+rh+s*q-1,2-al-3*rh-s*q])
    return all(x>=0 for x in base+v),base+v


def main():
    signal.alarm(540);start=time.monotonic();rows=[];count=0
    parser=argparse.ArgumentParser();parser.add_argument('--corrected',action='store_true');parser.add_argument('--output',type=Path);args=parser.parse_args()
    source=json.loads((HERE/'projected.json').read_text())['records']
    for row in source:
        key=row['parameters'];i=row['index'];pa=parameters(*key);base=matrix(pa,i)[2]
        th=mass_interval(base,matrix(pa,i,theta=F(1))[2],1)
        ph=mass_interval(base,matrix(pa,i,phi=F(1))[2],2)
        actual=th is not None and ph is not None
        proposed,v=faceted(key,i)
        if args.corrected:
            l,r,a,b,s=key;al=F(a,l);rh=F(b,r);sq=F(s,r)
            if i==78:v.append(al+3*rh+sq-2)
            if i==79:v.append(3-al-3*rh-sq)
            proposed=all(x>=0 for x in v)
        if actual:count+=1
        if actual!=proposed:rows.append({'parameters':key,'index':i,'actual':actual,'proposed':proposed,'theta':th,'phi':ph,'facets':v})
    out={'status':'PASS_FINITE_FACET_COMPARISON' if not rows else 'MISMATCH','cards':len(source),'margin_feasible':count,'mismatches':rows,'uniform_equivalence_proved':False,'elapsed_seconds':time.monotonic()-start}
    (args.output or HERE/('facet_corrected_verification.json' if args.corrected else 'facet_verification.json')).write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps(out,default=str))
if __name__=='__main__':main()
