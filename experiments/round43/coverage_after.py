"""Support-inclusion bookkeeping after LB43; never a saddle solver."""
from pathlib import Path
import argparse,collections,json
ROOT=Path(__file__).resolve().parents[2]

def cells(row):return {(c['kind'],tuple(c['indices'])) for c in row['cells']}

def complement(support):return {(kind,tuple(1-v for v in idx) if kind=='cube' else (2-idx[0],1-idx[1])) for kind,idx in support}

def build():
    old=json.loads((ROOT/'experiments/round41/coverage_after.json').read_text())
    tables=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases']
    mapping={tuple(t[k] for k in ('motif','ordering','triangle','phase')):t for t in tables};rows=[]
    for source in old['records']:
        row=dict(source);key=tuple(row[k] for k in ('motif','ordering','triangle','phase'));table=mapping[key]
        if row['status']=='unresolved':
            for event in ('zero','p00'):
                ref=next(t for t in tables if t['motif']=='1000' and t['ordering']==row['ordering'] and t['triangle']=='low' and t['phase']==2*t['events'].index(event))
                support=cells(ref) if row['motif']=='1000' else complement(cells(ref))
                if cells(table)<=support:
                    row['status']='excluded_by_LB43';row['LB43_containing_event']=event;break
        rows.append(row)
    return dict(scope='240 signed off-collision phase cases; contained lower supports and exact complement only; full central rationality not asserted',records=rows,status_counts=dict(collections.Counter(r['status'] for r in rows)),unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in rows))

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path);a=p.parse_args();doc=build()
    if a.output:a.output.write_text(json.dumps(doc,sort_keys=True,indent=2)+'\n')
    else:assert doc==json.loads(Path(__file__).with_name('coverage_after.json').read_text())
    print(json.dumps(doc['status_counts'],sort_keys=True))
if __name__=='__main__':main()
