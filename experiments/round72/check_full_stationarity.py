"""Audit root scalar model against the separately reconstructed category model."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from .full_stationarity import reconstruct,catalogue,dot

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def digest(poly):
    return sha256(json.dumps([[list(k),str(v)]for k,v in sorted(poly.terms.items())],separators=(',',':')).encode()).hexdigest()


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'full_stationarity_verification.json');args=parser.parse_args()
    signal.alarm(540);start=time.monotonic();rows=[];count=0;physical=0
    from experiments.round72_construct.model import reconstruct as independent
    for index,item in catalogue().items():
        for eh,lh,order in item['contexts']:
            for sign in (-1,1):
                data=reconstruct(index,sign,eh,lh,order);other=independent(index,sign,eh,lh,order)
                for name in ('A','B','Ga','Gb','t','y'):
                    assert not (data[name]-other[name]).terms,(index,sign,name)
                    count+=1
                assert all(not (a-b).terms for a,b in zip(data['charge'],other['charge']))
                count+=5
                # Check every margin after the reconstructed mass substitutions,
                # without ever dividing by A, B or an energy determinant.
                from experiments.round64_review.check import column
                alpha,rho,p,q,a,b=map(variable,range(6));als,rhs=alpha-sign*p,rho+sign*q
                for layer,target in ((1,(Poly(2),Poly(1),4*alpha,2*rho,rhs,2*als)),
                                     (2,(Poly(2),Poly(1),2*alpha,2*rhs,als,4*rho))):
                    masses=[m for m in data['masses']if m['layer']==layer];den=masses[0]['denominator']
                    cols=[column(layer,m['kind'],m['cell']) for m in masses]
                    for j in range(6):
                        got=sum((c[j]*m['numerator']for c,m in zip(cols,masses)),Poly(0))
                        assert not (got-den*target[j]).terms,(index,sign,layer,j)
                        count+=1
                assert len(data['masses'])==14
                corners=[data['t'].evaluate((0,0,0,0,u,v))for u in (0,1)for v in (0,1)]
                assert min(corners)>=0 and max(corners)>0
                differences=[value-1 for value in corners]
                if min(differences)>=0 and max(differences)>0:physical_order=1
                else:
                    assert max(differences)<=0 and min(differences)<0
                    physical_order=-1
                possible=order==0 or order==physical_order
                physical+=int(possible)
                rows.append(dict(index=index,sign=sign,context=[eh,lh,order],
                    context_has_physical_t_order=possible,physical_t_order=physical_order,
                    polynomial_hashes={name:digest(data[name])for name in ('A','B','Ga','Gb','Nh','Ns')},
                    mass_numerator_hashes=[digest(m['numerator'])for m in data['masses']]))
    # Reject a shifted hard numerator and a sign reversal of the soft normal.
    sample=reconstruct(48,-1,0,0,0);a=variable(4);b=variable(5)
    altered=tuple(2*(v-(sample['Nh']+1)*h+sample['Ns']*s)
                  for v,h,s in zip(sample['residual'],sample['nh'],sample['ns']))
    target=(-a*sample['Ga']-b*sample['Gb'],Poly(0),sample['Ga'],sample['Gb'],Poly(0))
    assert any((x-y).terms for x,y in zip(altered,target))
    assert any((x+y).terms for x,y in zip(sample['changes'][1],(-a*sample['J']*s for s in sample['ns'])))
    deps=['experiments/round72/full_stationarity.py','experiments/round72/check_full_stationarity.py',
          'experiments/round72_construct/model.py','experiments/round51/soft_orders.json',
          'experiments/round64_review/inventory.json','experiments/round64_review/check.py',
          'experiments/round62_pure_cube/universal_polynomial.py','experiments/round64_double/model.py']
    assert len(rows)==96 and physical==84
    out=dict(status='PASS_EXACT_MIXED_FULL_STATIONARITY',labels=42,contexts=48,signed_contexts=len(rows),
        physical_signed_contexts=physical,impossible_signed_t_order_contexts=len(rows)-physical,
        explicitly_compared_identities=count,mass_numerators=14*len(rows),rows=rows,
        rejected_mutations=['shifted_hard_numerator','reversed_soft_normal'],
        zero_masses_admitted=True,singular_energy_matrices_admitted=True,
        exclusion_established=False,compiled_formalization=False,
        sha256={name:sha256((ROOT/name).read_bytes()).hexdigest()for name in deps},elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k not in ('rows','sha256')},indent=2))


if __name__=='__main__':main()
