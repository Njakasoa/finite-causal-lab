"""Bookkeeping of proven exclusions; not a feasibility or saddle solver."""
from pathlib import Path
import collections,json
ROOT=Path(__file__).resolve().parents[2]
def build():
 rows=json.loads((ROOT/'experiments/round39/affine_phase_feasibility.json').read_text())['records'];phases=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases'];keys={tuple(r[k] for k in ('motif','ordering','triangle','phase')):r for r in phases};records=[];counts=collections.Counter()
 for r in rows:
  t=keys[tuple(r[k] for k in ('motif','ordering','triangle','phase'))];phase=r['phase'];events=t['events'];label=events[phase//2] if phase%2==0 else ('below_zero' if phase==-1 else 'above_twoA' if phase==13 else events[phase//2]+'..'+events[phase//2+1])
  status='excluded_by_affine_margins' if r['status']=='INFEASIBLE_EXACT' else 'excluded_by_TP39' if abs(phase-2*events.index('A'))<=1 else 'unresolved'
  record={k:r[k] for k in ('motif','ordering','triangle','phase','s')};record.update(event_or_interval=label,status=status);records.append(record)
  if status=='unresolved' and r['motif']=='1000':counts[(label,r['triangle'])]+=1
 return dict(scope='Bookkeeping only: affine relaxation feasible does not imply physical saddle; u=z active-line collisions not catalogued',records=records,status_counts=dict(collections.Counter(r['status'] for r in records)),unresolved_1000_counts=[dict(event=k[0],triangle=k[1],count=v) for k,v in sorted(counts.items())])
if __name__=='__main__':
 p=ROOT/'experiments/round40/remaining_phases.json';result=build();assert result==json.loads(p.read_text());print(json.dumps(result['status_counts'],sort_keys=True))
