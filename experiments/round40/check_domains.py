"""Independent affine constraints, complete vertices and boundary chains."""
from pathlib import Path
from fractions import Fraction as F
import argparse,copy,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39'))
from check_affine_feasibility import constraints
from check_polytope_cover import verify

TABLES=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases']

def audit(domain):
 d=copy.deepcopy(domain);d['motif']='1000'
 table=next(t for t in TABLES if all(t[k]==d[k] for k in ('motif','ordering','triangle','phase')))
 initial=constraints(d,table);assert all(not row[5] for row,_ in initial)
 raw=[tuple(row[:5]) for row,_ in initial]
 rows=[tuple(map(F,row)) for _,row in d['inequalities']]
 def proportional(row,source):
  j=next((i for i,x in enumerate(source) if x),None)
  return j is not None and row[j]/source[j]>0 and all(a==row[j]/source[j]*b for a,b in zip(row,source))
 assert all(any(proportional(row,source) for source in raw) for row in rows),'stored inequality not an original necessary constraint'
 verts=[tuple(map(F,v)) for v in d['vertices']]
 assert all(row[0]+sum(x*y for x,y in zip(row[1:],v))>=0 for row in raw for v in verts),'original constraint violated'
 amin,amax,bmin,bmax=(2,1,1,2) if d['s']==1 else (1,2,2,1)
 named={'p':(0,0,0,1,0),'q':(0,0,0,0,1),'A1':(0,1,0,-amin,0),'A0':(1,-1,0,-amax,0),'H1':(0,0,1,0,-bmin),'H0':(1,0,-1,0,-bmax)}
 d['inequalities']=[(next((n for n,r in named.items() if tuple(r)==row),name),row) for (name,_),row in zip(d['inequalities'],rows)]
 result=verify(d)
 support={(c['kind'],tuple(c['indices'])) for c in table['cells']}
 contained=[t['phase'] for t in TABLES if all(t[k]==d[k] for k in ('motif','ordering','triangle')) and {(c['kind'],tuple(c['indices'])) for c in t['cells']}<=support]
 result.update(event=d['event'],ordering=d['ordering'],original_constraints=len(raw),stored_constraints=len(rows),contained_phases=contained)
 return result

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'experiments/round40/domain_verification.json');args=parser.parse_args();start=time.monotonic()
 extreme=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 lines=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
 selected=[d for d in extreme if d['event']=='twoA']+[d for d in lines if d['event']=='p10' and d['ordering']=='A>B' and d['status']=='CLOSED_RELAXATION']
 assert len(selected)==6
 results=[]
 for d in selected:results.append(audit(d));print(results[-1],flush=True)
 rejected=[]
 for name,mutate in [('shifted vertex',lambda d:d['vertices'][0].__setitem__(0,'1/997')),('missing simplex',lambda d:d['simplices'].pop()),('duplicate simplex',lambda d:d['simplices'].append(d['simplices'][0])),('false inequality',lambda d:d['inequalities'][0][1].__setitem__(0,'-1'))]:
  d=copy.deepcopy(selected[0]);mutate(d)
  try:audit(d)
  except (AssertionError,IndexError):rejected.append(name)
  else:raise AssertionError('mutation survived: '+name)
 result=dict(status='PASS',domains=results,mutations_rejected=rejected,scope='Closed necessary domains only; no stationarity or CP sufficiency asserted',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
