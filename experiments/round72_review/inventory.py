"""Rebuild the42 mixed cards from SC51 weak orders and category columns."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from .model import margin_family,hard_cells,forced_t,exposed_dual,sign

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCE=ROOT/'experiments/round51/soft_orders.json'
TRIANGLES=(((0,0),(1,0),(0,1)),((1,0),(0,1),(1,1)))


def canonical(cells):
    return tuple(sorted((kind,tuple(ix)) for kind,ix in cells))


def collect(source):
    contexts=defaultdict(set)
    counts=Counter()
    for row in source['orders']:
        context=tuple(row[k] for k in ('epsilon_h','L_h','t_order','ab_order'))
        for order in row['weak_orders']:
            positions={tuple(event):2*i for i,block in enumerate(order) for event in block}
            for phase in range(-1,2*len(order)):
                for triangle in TRIANGLES:
                    cells=[]
                    for j,k in triangle:
                        c=positions['c',j,k]
                        if phase<=c:cells.append(('cube',(0,j,k)))
                        if phase>=c:cells.append(('cube',(1,j,k)))
                    for mark in (0,1):
                        low,high=positions['l',0,mark],positions['l',1,mark]
                        if phase<=low:cells.append(('line',(0,mark)))
                        if low<=phase<=high:cells.append(('line',(1,mark)))
                        if phase>=high:cells.append(('line',(2,mark)))
                    cells=canonical(cells)
                    contexts[cells].add(context);counts[cells]+=1
    assert len(contexts)==222 and sum(counts.values())==7800
    return contexts,counts


def rebuild():
    source=json.loads(SOURCE.read_text())
    contexts,counts=collect(source)
    rows=[]
    for index,record in enumerate(source['supports']):
        cells=canonical(record['cells'])
        cube={ix for kind,ix in cells if kind=='cube'}
        line={ix for kind,ix in cells if kind=='line'}
        fibers=[(j,k) for j,k in product((0,1),repeat=2) if (0,j,k) in cube and (1,j,k) in cube]
        pairs=[(epsilon,mark) for epsilon,mark in product((0,1),repeat=2)
               if (epsilon,mark) in line and (epsilon+1,mark) in line]
        if len(cells)!=7 or len(fibers)!=1 or len(pairs)!=1:continue
        family=margin_family(2,cells)
        assert family['rank']==6
        j,k=fibers[0];epsilon,mark=pairs[0]
        circuit={('cube',(0,j,k)):F(-1),('cube',(1,j,k)):F(1),
                 ('line',(epsilon,mark)):F(1),('line',(epsilon+1,mark)):F(-1)}
        d=tuple(circuit.get(cell,F(0)) for cell in cells)
        scale=next(x/y for x,y in zip(family['direction'],d) if y)
        assert tuple(x*scale for x in d)==tuple(family['direction'])
        viable=sorted(c for c in contexts[cells]
                      if not(c[2]==0 and c[:2] in ((0,1),(1,0))))
        context_rows=[]
        for eh,lh,t_order,ab_order in viable:
            assert k==1-lh
            corner_t=[forced_t(F(a),F(b),eh,lh,j,k,epsilon,mark)[0]
                      for a,b in product((0,1),repeat=2)]
            assert min(corner_t)>=0 and max(corner_t)>0
            assert not(min(corner_t)<1<max(corner_t))
            implied_t_order=-1 if max(corner_t)==1 else 1
            hard=hard_cells(eh,lh,t_order)
            assert margin_family(1,hard)['rank']==6
            context_rows.append({'context':(eh,lh,t_order,ab_order),
                't_corner_coefficients':corner_t,'t_open_interval':(min(corner_t),max(corner_t)),
                'circuit_t_order_consistent':t_order==implied_t_order,
                'hard_cells':hard})
        alignment=('H0' if (j,k,epsilon,mark)==(0,0,0,0)
                   else 'H1' if (j,k,epsilon,mark)==(1,1,1,1) else None)
        rows.append({'index':index,'cells':cells,'fiber':(j,k),'pair':(epsilon,mark),
            'source_contexts':sorted(contexts[cells]),'contexts':context_rows,
            'phase_instances':counts[cells],'rank':6,'kernel_dimension':1,
            'margin_family':family,'circuit':d,'direct_alignment':alignment})
    assert len(rows)==42
    return rows


def exposure_samples(rows):
    grid=(F(1,6),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(5,6))
    results=[]
    for row in rows:
        j,k=row['fiber'];epsilon,mark=row['pair']
        for cr in row['contexts']:
            eh,lh,to,ao=cr['context']
            if not cr['circuit_t_order_consistent']:
                results.append({'index':row['index'],'context':cr['context'],
                    'grid_points_tested':0,'witness':None,
                    'status':'EXACT_CIRCUIT_T_ORDER_CONTRADICTION'})
                continue
            found=None;tested=0
            for a,b in product(grid,repeat=2):
                if sign(a-b)!=ao:continue
                t,y=forced_t(a,b,eh,lh,j,k,epsilon,mark)
                assert t>0 and sign(t-1)==to
                tested+=1
                hd=exposed_dual(1,cr['hard_cells'],a,b,t,y)
                sd=exposed_dual(2,row['cells'],a,b,t,y)
                if hd is not None and sd is not None:
                    found={'a':a,'b':b,'t':t,'y':y,'hard':hd,'soft':sd}
                    break
            results.append({'index':row['index'],'context':cr['context'],'grid_points_tested':tested,
                'witness':found,'status':'EXACT_EXPOSURE_WITNESS' if found else 'NO_WITNESS_ON_FINITE_GRID'})
    return results


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'inventory.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    rows=rebuild();samples=exposure_samples(rows)
    # Historical64 output is read only after our independent reconstruction.
    old=json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())
    historical={r['source_index']:r for r in old['supports'] if r['family']=='mixed'}
    assert set(historical)=={r['index'] for r in rows}
    for row in rows:
        previous=historical[row['index']]
        assert row['fiber']==tuple(previous['fibers'][0])
        assert row['pair']==tuple(previous['line_pairs'][0])
        assert [r['context'] for r in row['contexts']]==[tuple(v) for v in previous['contexts_after_t1_second_pair_filter']]
    aligned=[r['index'] for r in rows if historical[r['index']]['contained_in_alignment_template_plans']]
    assert aligned==[107,108,113,161,164,165]
    deps=['experiments/round72_review/model.py','experiments/round72_review/inventory.py',
          'experiments/round51/soft_orders.json','experiments/round64_review/inventory.json']
    out={'status':'PASS_INDEPENDENT_MIXED_CARD_INVENTORY_AND_BOUNDED_EXPOSURE_SAMPLES',
         'mixed_cards':len(rows),'contexts':len(samples),'orientation_identity':'K=1-Lh',
         'forced_t':'(J-eh+a*b-epsilon*a-L*b)/(2*Lh-1)',
         'a_equals_b_imposed':False,'alignment_compatible_indices':aligned,
         'outside_alignment_indices':[r['index'] for r in rows if r['index'] not in aligned],
         'direct_alignment_indices':[r['index'] for r in rows if r['direct_alignment']],
         'exposure_witnesses':sum(r['witness'] is not None for r in samples),
         'exact_t_order_contradictions':sum(r['status']=='EXACT_CIRCUIT_T_ORDER_CONTRADICTION' for r in samples),
         'grid_diagnostic_only':True,'uniform_exclusion_established':False,
         'rows':rows,'exposure_samples':samples,
         'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','exposure_samples','dependencies_sha256')},ensure_ascii=False))


if __name__=='__main__':main()
