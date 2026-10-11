"""Exact symbolic descriptions of the unresolved upper extreme supports."""
from pathlib import Path
from fractions import Fraction
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from symbolic_reduction import cleared,inverse_reduction,strip_monomial,divide_linear

def packed(poly):
    if not poly:return {'zero':True}
    reduced,monomial=strip_monomial(poly);linear=[]
    while True:
        q,r=divide_linear(reduced,2,3)
        if r:break
        reduced=q;linear.append('p+q')
    return dict(monomial=monomial,linear_factors=linear,terms=[dict(exponents=k,coefficient=str(v)) for k,v in sorted(reduced.items())])

def main():
    signal.alarm(550);start=time.monotonic();table=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases'];records=[]
    for event in ('p11','twoA'):
        phase=next(r for r in table if r['motif']=='1000' and r['ordering']=='A<B' and r['triangle']=='high' and r['phase']==2*r['events'].index(event))
        for s in (-1,1):
            d=inverse_reduction(cleared('1000','A<B','high',phase['phase'],s))
            records.append(dict(event=event,s=s,phase=phase['phase'],K=[[packed(p) for p in row] for row in d['K']],d=[packed(p) for p in d['d']],critical=packed(d['critical'])))
    result=dict(scope='Symbolic models only; no sign or stationarity claim',variable_order=['alpha','rho','p','q','lambda'],records=records,elapsed_seconds=time.monotonic()-start)
    (ROOT/'experiments/round40/extreme_models.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps([dict(event=r['event'],s=r['s'],critical_terms=len(r['critical'].get('terms',[])),critical_monomial=r['critical'].get('monomial'),linear=r['critical'].get('linear_factors')) for r in records],indent=2))
if __name__=='__main__':main()
