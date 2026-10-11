"""Classify every legitimate zero face of the new terminal gap certificate."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import constant,variable,plus,scaled,times
sys.path.insert(0,str(ROOT/'experiments/round42_lower'))
from endpoint_inspect import endpoint


def corner_substitution(poly,s):
    """alpha=(1+s p)/3,rho=(1-s q)/3; the other coordinates stay p,q."""
    one=constant(1);p,q=variable(2),variable(3)
    forms=[scaled(plus(one,scaled(p,s)),F(1,3)),
           scaled(plus(one,scaled(q,-s)),F(1,3)),p,q]
    powers=[]
    for axis,form in enumerate(forms):
        row=[one]
        for _ in range(max(k[axis] for k in poly)):
            row.append(times(row[-1],form))
        powers.append(row)
    return plus(*[scaled(times(*(powers[i][key[i]] for i in range(4))),value)
                  for key,value in poly.items()])


def main():
    signal.alarm(520);started=time.monotonic()
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    certificates=json.loads(Path(__file__).with_name('endpoint_gap.json').read_text())['records']
    rows=[]
    for record in certificates:
        s,event=record['s'],record['event']
        domain=next(d for d in domains if d['s']==s and d['event']==event)
        faces=[]
        for chart in record['charts']:
            for face in chart['interior_zero_faces']:
                if face['excluded_by_strict_size_or_ratio']:continue
                ids=[chart['vertex_indices'][j] for j in face['vertices']]
                vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
                margins=[]
                for alpha,rho,p,q in vertices:
                    margins.append((2*alpha+rho-F(2*s,3)*p+F(s,3)*q-1,
                                    1-alpha-2*rho+F(s,3)*p-F(2*s,3)*q))
                assert event=='p00' and all(a==b==0 for a,b in margins)
                faces.append({'simplex':chart['simplex'],'global_vertices':ids,
                              'mu1_minus_one_and_one_minus_mu2':margins})
        model=full_model(s,'low','A<B',event)
        identities={}
        if event=='p00':
            for name in ('critical','NX','NU'):
                identities[name]=corner_substitution(endpoint(model[name]),s)
            assert not identities['critical']
            assert identities['NX']==identities['NU']
        rows.append({'s':s,'event':event,'legitimate_zero_faces':faces,
                     'critical_corner_zero':event=='p00' and not identities['critical'],
                     'gap_corner_zero':event=='p00' and identities['NX']==identities['NU']})
    result={'status':'PASS','scope':'all unexcluded terminal G zero faces have mu1=mu2=1; C(1)=G(1)=0 there',
            'records':rows,'elapsed_seconds':time.monotonic()-started}
    Path(__file__).with_name('zero_classification.json').write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,default=str,sort_keys=True))


if __name__=='__main__':main()
