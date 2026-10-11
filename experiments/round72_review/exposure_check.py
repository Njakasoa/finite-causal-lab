"""All fourteen transport slacks and exact extra-column audit on a=b.

The rank-six dual is solved from locally rebuilt columns. Each nonzero slack
has nonnegative tensor Bernstein coefficients after the exact ordered-square
map, hence is strict in the open physical domain. A zero slack is retained.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import argparse,json,signal,time
from .inventory import rebuild,canonical
from .model import ALL_CELLS,column,eliminate
from .energy import dot,raw_row
from experiments.round62_pure_cube.universal_polynomial import Poly,variable

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def dual_slacks(layer,cells,V):
    n=len(cells)
    table,pivots=eliminate([list(column(layer,kind,ix))+[int(j==k) for k in range(n)]
                           for j,(kind,ix) in enumerate(cells)],6)
    assert len(pivots)==6
    costs=[dot(raw_row(layer,kind,ix),V)**2 for kind,ix in cells]
    for row in table[6:]:assert not dot(row[6:],costs).terms
    dual=[Poly(0) for _ in range(6)]
    for i,j in enumerate(pivots):dual[j]=dot(table[i][6:],costs)
    slacks=[dot(raw_row(layer,kind,ix),V)**2-dot(column(layer,kind,ix),dual)
            for kind,ix in ALL_CELLS]
    assert all(not slacks[ALL_CELLS.index(cell)].terms for cell in cells)
    return slacks


def bernstein(p):
    assert all(not any(key[:4]) for key in p.terms)
    d,e=(max((key[axis] for key in p.terms),default=0) for axis in (4,5))
    coefficients={}
    for i,j in product(range(d+1),range(e+1)):
        coefficients[i,j]=sum((value*F(comb(i,key[4]),comb(d,key[4]))*F(comb(j,key[5]),comb(e,key[5]))
                              for key,value in p.terms.items() if key[4]<=i and key[5]<=j),F(0))
    recovered={}
    for m,n in product(range(d+1),range(e+1)):
        value=comb(d,m)*comb(e,n)*sum(((-1)**(m+n-i-j)*comb(m,i)*comb(n,j)*coefficients[i,j]
                     for i in range(m+1) for j in range(n+1)),F(0))
        if value:recovered[(0,0,0,0,m,n)]=value
    assert recovered==p.terms
    return coefficients,(d,e)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'exposure_verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    rows=rebuild();source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports']
    source_indices={canonical(row['cells']):i for i,row in enumerate(source)}
    u,v=variable(4),variable(5);parameters=list(map(variable,range(6)))
    results=[];slots=positive=zero_polys=0
    for row in rows:
        physical=[r for r in row['contexts'] if r['circuit_t_order_consistent']]
        cases={tuple(r['context']):r for r in physical}
        for r in physical:
            eh,lh,to,ao=r['context']
            key=(eh,lh,to,0)
            if key not in cases:cases[key]=dict(r,context=key)
        j,k=row['fiber'];epsilon,mark=row['pair']
        for context,cr in sorted(cases.items()):
            eh,lh,to,ao=context
            t=(2*lh-1)*(j-eh+u*v-epsilon*u-mark*v)
            y=eh+lh*t-u*v;V=(Poly(1),y,u,v,t)
            replacement=list(parameters)
            replacement[4:]=(u,u+(1-u)*v) if ao<0 else ((u+(1-u)*v,u) if ao>0 else (u,u))
            layer_rows=[];extra=[]
            for layer,cells in ((1,cr['hard_cells']),(2,row['cells'])):
                slacks=dual_slacks(layer,cells,V)
                off=[]
                for cell,p in zip(ALL_CELLS,slacks):
                    if cell in cells:continue
                    mapped=p.substitute(replacement)
                    coeff,degrees=bernstein(mapped)
                    assert min(coeff.values())>=0,(row['index'],context,layer,cell,'negative',min(coeff.values()))
                    if not mapped.terms:
                        assert layer==2 and ao==0
                        extra.append(cell);zero_polys+=1
                        status='IDENTICALLY_ZERO_ADDITIONAL_TIGHT_COLUMN'
                    else:
                        assert max(coeff.values())>0
                        status='STRICT_ON_OPEN_ORDERED_DOMAIN'
                    flat=[str(coeff[key]) for key in sorted(coeff)]
                    slots+=len(flat);positive+=sum(value>0 for value in coeff.values())
                    off.append({'cell':cell,'status':status,'degrees':degrees,
                                'coefficients':flat,'sha256':sha256(json.dumps(flat,separators=(',',':')).encode()).hexdigest()})
                layer_rows.append({'layer':layer,'off_support_slacks':off})
            union=canonical(set(row['cells'])|set(extra))
            if extra:
                assert len(extra)==1 and len(union)==8
                assert source_indices[union] in (58,59,116,117,167,196,197)
            results.append({'index':row['index'],'context':context,'source_raw_context':context in {tuple(r['context']) for r in physical},
                            'additional_soft_tight_cells':extra,'double_link_union_index':source_indices[union] if extra else None,
                            'layers':layer_rows})
    deps=['experiments/round72_review/exposure_check.py','experiments/round72_review/model.py',
          'experiments/round72_review/inventory.py','experiments/round72_review/energy.py',
          'experiments/round51/soft_orders.json','experiments/round62_pure_cube/universal_polynomial.py',
          'proofs/single_pair_soft_catalogue.md','proofs/double_link_integer_obstruction.md']
    out={'status':'PASS_EXACT_ALL_SLACKS_AND_DIAGONAL_DOUBLE_LINK_SCOPE',
         'cards':42,'ordered_domains_including_added_diagonals':len(results),
         'off_support_slack_polynomials':14*len(results),'coefficient_slots':slots,
         'positive_coefficients':positive,'identically_zero_additional_slacks':zero_polys,
         'strict_slack_claim':'All off-support slacks strict for a!=b on every actual raw context; at a=b only the recorded extra line is possible',
         'support_containment_conclusion':'All optimal transports are contained in7 when no extra column; otherwise in the recorded8-column DL65 support. Zero cell masses remain admitted.',
         'stationary_mixed_diagonal_extra_branch':'Excluded by historical DL65 under its stated contract, not by subset inclusion alone',
         'new_global_exclusion_established':False,'compiled_formalization':False,
         'rows':results,'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','dependencies_sha256')},ensure_ascii=False))


if __name__=='__main__':main()
