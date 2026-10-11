"""Reconstruct common transport duals and all missing-column slacks.

The only input is SC51/64 data. Both order triangles and their diagonal
are audited by exact polynomial conversion; no old dual is imported.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import argparse,hashlib,json,signal,time
from .model import Poly,variable,data,physical_card,incidence,raw_from_categories,reduce_rows,equal,dot

HERE=Path(__file__).resolve().parent
ALL=tuple(('cube',c) for c in product((0,1),repeat=3))+tuple(('line',c) for c in product(range(3),(0,1)))


def rectangular_bernstein(poly):
    assert all(not any(k[:4]) for k in poly.terms)
    degrees=tuple(max((k[i] for k in poly.terms),default=0) for i in (4,5))
    coefficients={}
    for u,v in product(range(degrees[0]+1),range(degrees[1]+1)):
        value=F(0)
        for powers,c in poly.terms.items():
            i,j=powers[4:]
            if i<=u and j<=v:
                value+=c*F(comb(u,i),comb(degrees[0],i))*F(comb(v,j),comb(degrees[1],j))
        if value:coefficients[(u,v)]=value
    return coefficients


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE);args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();source,inventory=data();rows=[]
    args.output.mkdir(parents=True,exist_ok=True)
    margin=json.loads((HERE.parent/'round74_analytic/margin_certificate.json').read_text())
    indices=sorted({r['index'] for r in margin['certificates']}|{144,145})
    for index in indices:
        card=physical_card(index);eh,lh,order=card['context'];j,k=card['fiber'];e,l=card['pair'];a,b=variable(4),variable(5)
        t=(2*lh-1)*(j-eh+a*b-e*a-l*b);y=eh+lh*t-a*b;V=(Poly(1),y,a,b,t)
        actual_order=-1 if max(t.evaluate((F(0),)*4+(F(x),F(z))) for x,z in product((0,1),repeat=2))<=1 else 1
        legal={raw[3] for raw in inventory[index]['contexts_after_t1_second_pair_filter']
               if raw[:2]==[eh,lh] and raw[2]==actual_order}
        assert legal
        for layer,cells in ((1,card['hard']),(2,card['cells'])):
            eqs=[list(incidence(layer,kind,cell))+[dot(raw_from_categories(layer,kind,cell),V)**2] for kind,cell in cells]
            table,pivots=reduce_rows(eqs,8);assert len(pivots)==6
            for row in table[6:]:equal(row[-1],0)
            dual=[Poly(0)]*8
            for n,pivot in enumerate(pivots):dual[pivot]=table[n][-1]
            slacks={cell:dot(raw_from_categories(layer,*cell),V)**2-dot(incidence(layer,*cell),dual) for cell in ALL}
            for cell in cells:equal(slacks[cell],0)
            for ab_order in sorted(legal):
                replacements=[variable(i) for i in range(6)]
                if ab_order<0:replacements[5]=a+(1-a)*b
                elif ab_order>0:replacements[4]=b+(1-b)*a
                else:replacements[5]=a
                extras=[];strict=0
                for cell,slack in slacks.items():
                    if cell in cells:continue
                    transformed=slack.substitute(replacements)
                    if not transformed.terms:
                        extras.append(cell)
                        assert ab_order==0 and layer==2 and cell[0]=='line'
                    else:
                        coefficients=rectangular_bernstein(transformed)
                        assert coefficients and all(c>=0 for c in coefficients.values()),(index,layer,ab_order,cell)
                        strict+=1
                if extras:
                    union=set(cells)|set(extras)
                    double,=[i for i,r in enumerate(source['supports']) if {(kind,tuple(cell)) for kind,cell in r['cells']}==union]
                    assert double in (58,59,116,117,167,196,197)
                else:double=None
                rows.append(dict(index=index,layer=layer,ab_order=ab_order,strict_missing_columns=strict,
                                 zero_missing_columns=extras,double_link_union=double))
    output=dict(status='PASS_INDEPENDENT_DUAL_CONTENT_RECONSTRUCTION',rows=rows,
                checked_domains=len(rows),checked_missing_columns=sum(r['strict_missing_columns']+len(r['zero_missing_columns']) for r in rows),
                angular_diagonal_allowed=True,elapsed_seconds=time.monotonic()-started)
    (args.output/'exposure_verification.json').write_text(json.dumps(output,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'},sort_keys=True))


if __name__=='__main__':main()
