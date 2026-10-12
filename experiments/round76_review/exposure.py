"""Reconstruct common transport duals and all missing-column slacks.

The only input is SC51/64 data. Both order triangles and their diagonal
are audited by exact polynomial conversion; no old dual is imported.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import argparse,hashlib,json,signal,time
from .model import ROOT,Poly,variable,data,physical_card,incidence,raw_from_categories,reduce_rows,equal,dot

HERE=Path(__file__).resolve().parent
TARGETS=tuple(range(188,194))+tuple(range(206,210))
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
    inverse=Poly(0)
    a,b=variable(4),variable(5)
    for (u,v),coefficient in coefficients.items():
        inverse+=coefficient*comb(degrees[0],u)*comb(degrees[1],v)*a**u*(1-a)**(degrees[0]-u)*b**v*(1-b)**(degrees[1]-v)
    equal(inverse,poly)
    return coefficients


def check_exposure(indices=TARGETS):
    source,inventory=data();rows=[]
    full_ranks={}
    for layer in (1,2):
        _,pivots=reduce_rows([list(incidence(layer,*cell)) for cell in ALL],8)
        full_ranks[layer]=len(pivots)
        assert full_ranks[layer]==6
    for index in indices:
        card=physical_card(index);eh,lh,order=card['context'];j,k=card['fiber'];e,l=card['pair'];a,b=variable(4),variable(5)
        t=(2*lh-1)*(j-eh+a*b-e*a-l*b);y=eh+lh*t-a*b;V=(Poly(1),y,a,b,t)
        actual_order=-1 if max(t.evaluate((F(0),)*4+(F(x),F(z))) for x,z in product((0,1),repeat=2))<=1 else 1
        legal={raw[3] for raw in inventory[index]['contexts_after_t1_second_pair_filter']
               if raw[:2]==[eh,lh] and raw[2]==actual_order}
        assert legal
        if card['pair'] in ((1,0),(0,1)):legal.add(0)
        for layer,cells in ((1,card['hard']),(2,card['cells'])):
            eqs=[list(incidence(layer,kind,cell))+[dot(raw_from_categories(layer,kind,cell),V)**2] for kind,cell in cells]
            table,pivots=reduce_rows(eqs,8);assert len(pivots)==full_ranks[layer]==6
            for row in table[6:]:equal(row[-1],0)
            dual=[Poly(0)]*8
            for n,pivot in enumerate(pivots):dual[pivot]=table[n][-1]
            slacks={cell:dot(raw_from_categories(layer,*cell),V)**2-dot(incidence(layer,*cell),dual) for cell in ALL}
            for cell in cells:equal(slacks[cell],0)
            if len(legal-{0})==1 and layer==2:
                # Derive the physical order from dual feasibility itself.
                # On the opposite order triangle, an omitted column has
                # strictly negative slack throughout; seven tight columns
                # therefore cannot belong to a feasible common dual there.
                outside=[variable(i) for i in range(6)]
                valid_order,=legal-{0}
                if valid_order>0:outside[5]=a+(1-a)*b
                else:outside[4]=b+(1-b)*a
                order_witnesses=[]
                for cell,slack in slacks.items():
                    if cell in cells:continue
                    negative=-slack.substitute(outside)
                    if not negative.terms:continue
                    coefficients=rectangular_bernstein(negative)
                    if coefficients and all(c>=0 for c in coefficients.values()):
                        order_witnesses.append(dict(cell=cell,negative_slack_coefficients=[[list(k),str(v)] for k,v in sorted(coefficients.items())]))
                assert order_witnesses
            else:order_witnesses=[]
            for ab_order in sorted(legal):
                replacements=[variable(i) for i in range(6)]
                if ab_order<0:replacements[5]=a+(1-a)*b
                elif ab_order>0:replacements[4]=b+(1-b)*a
                else:replacements[5]=a
                extras=[];strict=0;details=[]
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
                        details.append(dict(cell=cell,polynomial=[[list(k),str(v)] for k,v in sorted(transformed.terms.items())],
                                            coefficients=[[list(k),str(v)] for k,v in sorted(coefficients.items())],
                                            minimum_positive=str(min(v for v in coefficients.values() if v>0)),
                                            angular_inverse_exact=True))
                if extras:
                    union=set(cells)|set(extras)
                    double,=[i for i,r in enumerate(source['supports']) if {(kind,tuple(cell)) for kind,cell in r['cells']}==union]
                    assert double in (58,59,116,117,167,196,197)
                else:double=None
                if card['pair'] in ((0,0),(1,1)):
                    assert not extras
                rows.append(dict(index=index,layer=layer,ab_order=ab_order,strict_missing_columns=strict,
                                 all_column_incidence_rank=full_ranks[layer],tight_column_incidence_rank=len(pivots),
                                 missing_slacks_independent_of_dual_gauge=True,
                                 zero_missing_columns=extras,double_link_union=double,strict_slack_certificates=details,
                                 DL65_required=bool(extras),opposite_order_negative_slack_witnesses=order_witnesses))
    return rows


def validate_exposure(rows,indices):
    """Audit domain coverage and explicit treatment of extra diagonal mass."""
    source,inventory=data();expected=set();legal_by_index={}
    for index in indices:
        card=physical_card(index);eh,lh,order=card['context'];j,k=card['fiber'];e,l=card['pair'];a,b=variable(4),variable(5)
        t=(2*lh-1)*(j-eh+a*b-e*a-l*b)
        actual_order=-1 if max(t.evaluate((F(0),)*4+(F(x),F(z))) for x,z in product((0,1),repeat=2))<=1 else 1
        legal={raw[3] for raw in inventory[index]['contexts_after_t1_second_pair_filter'] if raw[:2]==[eh,lh] and raw[2]==actual_order}
        if card['pair'] in ((1,0),(0,1)):legal.add(0)
        legal_by_index[index]=legal
        expected|={(index,layer,ab_order) for layer in (1,2) for ab_order in legal}
    assert len(rows)==len(expected)
    assert {(r['index'],r['layer'],r['ab_order']) for r in rows}==expected
    for row in rows:
        index,layer,ab_order=row['index'],row['layer'],row['ab_order']
        assert row['all_column_incidence_rank']==row['tight_column_incidence_rank']==6
        assert row['missing_slacks_independent_of_dual_gauge'] is True
        card=physical_card(index);cells=card['hard'] if layer==1 else card['cells']
        missing=set(ALL)-set(cells)
        extra={tuple((kind,tuple(cell))) for kind,cell in row['zero_missing_columns']}
        strict={tuple((item['cell'][0],tuple(item['cell'][1]))) for item in row['strict_slack_certificates']}
        assert len(strict)==row['strict_missing_columns']==len(row['strict_slack_certificates'])
        assert len(extra)==len(row['zero_missing_columns'])
        assert not (strict&extra) and strict|extra==missing
        assert row['strict_missing_columns']+len(extra)==7
        if len(legal_by_index[index]-{0})==1 and layer==2:
            assert row['opposite_order_negative_slack_witnesses']
        if layer==2 and ab_order==0 and card['pair'] in ((1,0),(0,1)):
            assert len(extra)==1 and next(iter(extra))[0]=='line'
            union=set(cells)|extra
            double,=[i for i,r in enumerate(source['supports']) if {(kind,tuple(cell)) for kind,cell in r['cells']}==union]
            assert double==row['double_link_union'] and double in (58,59,116,117,167,196,197)
            assert row['DL65_required'] is True
        else:
            assert not extra and row['double_link_union'] is None and not row['DL65_required']


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE)
    ap.add_argument('--index',type=int,action='append');args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();args.output.mkdir(parents=True,exist_ok=True)
    indices=tuple(args.index) if args.index else TARGETS
    rows=check_exposure(indices);validate_exposure(rows,indices)
    output=dict(status='PASS_INDEPENDENT_DUAL_CONTENT_RECONSTRUCTION',rows=rows,
                indices=sorted(indices),
                checked_domains=len(rows),checked_missing_columns=sum(r['strict_missing_columns']+len(r['zero_missing_columns']) for r in rows),
                strict_missing_columns=sum(r['strict_missing_columns'] for r in rows),
                extra_diagonal_columns=sum(len(r['zero_missing_columns']) for r in rows),
                angular_diagonal_allowed=True,no_additional_diagonal_column=all(not r['zero_missing_columns'] for r in rows),
                exact_angular_inverses=True,elapsed_seconds=time.monotonic()-started)
    paths=[Path(__file__),HERE/'model.py',ROOT/'experiments/round62_pure_cube/universal_polynomial.py',
           ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json',
           ROOT/'proofs/mixed_full_stationarity_reconstruction.md',ROOT/'proofs/double_link_integer_obstruction.md']
    output['read_dependencies_sha256']={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (args.output/'exposure_verification.json').write_text(json.dumps(output,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='rows'},sort_keys=True))


if __name__=='__main__':main()
