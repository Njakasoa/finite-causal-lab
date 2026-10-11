"""Support-inclusion bookkeeping after EG40 and CL40, not a saddle solver."""
from pathlib import Path
import argparse,collections,json
ROOT=Path(__file__).resolve().parents[2]

def cells(row):return {(c['kind'],tuple(c['indices'])) for c in row['cells']}
def complemented(support):
 return {(kind,tuple(1-x for x in values) if kind=='cube' else (2-values[0],1-values[1])) for kind,values in support}

def build():
 before=json.loads((ROOT/'experiments/round40/remaining_phases.json').read_text())
 tables=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases']
 mapping={tuple(t[k] for k in ('motif','ordering','triangle','phase')):t for t in tables};records=[]
 for old in before['records']:
  row=dict(old);key=tuple(row[k] for k in ('motif','ordering','triangle','phase'));table=mapping[key]
  if row['status']=='unresolved' and row['ordering']=='A>B':
   tri=row['triangle'] if row['motif']=='1000' else ('high' if row['triangle']=='low' else 'low')
   for event,label in [('twoA','excluded_by_EG40'),('p10','excluded_by_CL40')]:
    if event=='twoA' and tri!='high':continue
    ref=next(t for t in tables if t['motif']=='1000' and t['ordering']=='A>B' and t['triangle']==tri and t['phase']==2*t['events'].index(event))
    support=cells(ref) if row['motif']=='1000' else complemented(cells(ref))
    if cells(table)<=support:row['status']=label;break
  records.append(row)
 return dict(scope='240 signed off-collision phase cases; only support exclusions, not central rationality; active collision extra columns remain separate',records=records,status_counts=dict(collections.Counter(r['status'] for r in records)),unresolved_1000=sum(r['status']=='unresolved' and r['motif']=='1000' for r in records))

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args();result=build()
 if args.output:args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 else:assert result==json.loads((ROOT/'experiments/round40/coverage_after.json').read_text())
 print(json.dumps(result['status_counts'],sort_keys=True))
