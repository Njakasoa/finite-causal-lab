"""Exact signed support inclusion after MP45, not a stationary-point solver."""
from pathlib import Path
from collections import Counter
import argparse,json
ROOT=Path(__file__).resolve().parents[2]
def cells(row):return {(c['kind'],tuple(c['indices'])) for c in row['cells']}
def complement(support):return {(kind,tuple(1-v for v in idx) if kind=='cube' else (2-idx[0],1-idx[1])) for kind,idx in support}
def build():
    old=json.loads((ROOT/'experiments/round43/coverage_after.json').read_text())
    tables=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases']
    mapping={tuple(t[k] for k in ('motif','ordering','triangle','phase')):t for t in tables}
    ref=next(t for t in tables if t['motif']=='1000' and t['ordering']=='A<B' and t['triangle']=='high' and t['phase']==2*t['events'].index('p10'))
    target=next(t for t in tables if t['motif']=='1110' and t['ordering']=='A<B' and t['triangle']=='low' and t['phase']==2*t['events'].index('p01'))
    assert complement(cells(ref))==cells(target)
    rows=[];new=[]
    for source in old['records']:
        row=dict(source);key=tuple(row[k] for k in ('motif','ordering','triangle','phase'));table=mapping[key]
        direct=row['motif']=='1000' and row['s']==-1 and row['triangle']=='high'
        reflected=row['motif']=='1110' and row['s']==1 and row['triangle']=='low'
        if row['status']=='unresolved' and row['ordering']=='A<B' and (direct or reflected):
            support=cells(ref) if direct else cells(target)
            if cells(table)<=support:
                row['status']='excluded_by_MP45';row['MP45_containing_event']='p10' if direct else 'p01';new.append({k:row[k] for k in ('motif','ordering','triangle','phase','s')})
        rows.append(row)
    return dict(scope='240 signed off-collision phase cases; MP45 high-minus p10/A<B and exact low-plus p01 complement, including contained supports only.',records=rows,status_counts=dict(Counter(r['status'] for r in rows)),newly_excluded=new,unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in rows))
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args();doc=build()
    if args.output:args.output.write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n')
    else:assert doc==json.loads(Path(__file__).with_name('coverage_after.json').read_text())
    print(json.dumps({k:v for k,v in doc.items() if k!='records'},sort_keys=True))
if __name__=='__main__':main()
