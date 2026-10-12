"""Exact local rejection of the three bounded continuous discoveries.

Banach boxes certify actual roots of Ga,Gb for fixed rational profiles.
They are then rejected by a strictly negative hard cube011 numerator.
The check is local: no assertion of exhaustive root enumeration.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round72_construct.exact_roots import full_model,contraction,tight_interval,mass_name
from experiments.round72_construct.pilot import collapsed
from experiments.round74_construct.model import reconstruct
from .common import HERE,sha
from .check import CONTEXT

def run(source):
    began=time.monotonic();discovery=json.loads(source.read_text());rows=[]
    assert discovery['status']=='BOUNDED_CONTINUOUS_RELAXATION_FLOATING_DISCOVERY_NOT_PROOF'
    for candidate in discovery['roots']:
        index,sign=candidate['index'],candidate['sign'];profile=tuple(map(F,candidate['profile']))
        data=full_model(index,sign,*CONTEXT[index]);other=reconstruct(index,sign)
        for key in ('Ga','Gb','A','B'):
            assert data[key].terms==other[key].terms
        ga,gb=(collapsed(data[key],profile) for key in ('Ga','Gb'))
        center=F(str(candidate['a'])),F(str(candidate['b']));certificate=None
        for radius in (F(1,10**9),F(1,10**8),F(1,10**7),F(1,10**6),F(1,10**5)):
            certificate=contraction(ga,gb,center,radius)
            if certificate:break
        assert certificate is not None,'local root requires a successful exact contraction'
        box=tuple(tuple(map(F,pair)) for pair in certificate['box'])
        numerator=next(m['numerator'] for m in data['masses'] if mass_name(m)=='1_cube_011')
        signs={key:tight_interval(collapsed(poly,profile),box) for key,poly in
               {'B':data['B'],'A':data['A'],'hard_cube011_numerator':numerator}.items()}
        assert signs['B'][0]>0 and signs['A'][0]>0 and signs['hard_cube011_numerator'][1]<0
        alpha,rho,p,q=profile;assert p>0 and q>0 and 2*q-p>0 and 2*p-q>0
        rows.append({'index':index,'sign':sign,'profile':list(map(str,profile)),
                     'contraction_certificate':certificate,
                     'exact_interval_signs':{k:list(map(str,v)) for k,v in signs.items()},
                     'rejected_by_negative_hard_mass':True})
    return {'status':'PASS_EXACT_LOCAL_REJECTION_OF_CONTINUOUS_ROOTS','source':str(source.resolve()),
            'source_sha256':sha(source),'root_boxes':rows,'certified_roots':len(rows),
            'rejected_roots':len(rows),'elapsed_seconds':time.monotonic()-began,
            'scope':'Fixed rational profiles and explicit contraction boxes only; no completeness, no global exclusion, no physical counterexample. Historical72 local scalar model compared exactly with discovery74.'}

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,default=HERE/'continuous_pilot.json')
    ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();out=run(a.source)
    a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='root_boxes'}),flush=True)
if __name__=='__main__':main()
