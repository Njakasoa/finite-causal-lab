"""Exact exhaustive soft-phase supports, affine masses and consistency equations."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from time import monotonic
import argparse,json,signal
# Affine coefficients in (1, alpha, rho, alpha_s, rho_s).
RHS=[[F(2),0,0,0,0],[F(1),0,0,0,0],[0,F(2),0,0,0],[0,0,0,0,F(2)],[0,0,0,F(1),0],[0,0,F(4),0,0]]


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def supports(motif,ordering,triangle,phase):
 middle=['p10','p01'] if ordering=='A<B' else ['p01','p10']
 events=['zero','p00','A']+middle+['p11','twoA'] if motif=='1000' else ['zero','p00']+middle+['A','p11','twoA']
 threshold={name:2*i for i,name in enumerate(events)}
 jks=[(0,0),(1,0),(0,1)] if triangle=='low' else [(1,0),(0,1),(1,1)]
 cells=[]
 for J,K in jks:
  event=threshold[['zero','A','twoA'][J+K]]
  Is=[0,1] if phase==event else [int(phase>event)]
  cells += [('cube',(I,J,K)) for I in Is]
 for L in [0,1]:
  p0,p1=threshold['p0'+str(L)],threshold['p1'+str(L)]
  ns=[0] if phase<p0 else [0,1] if phase==p0 else [1] if phase<p1 else [1,2] if phase==p1 else [2]
  cells += [('line',(n,L)) for n in ns]
 return events,cells


def column(kind,indices):
 if kind=='cube':I,J,K=indices;return [1,0,J,K,0,I]
 n,L=indices;return [0,1,0,0,L,n]


def solve_affine(cells):
 count=len(cells);matrix=[[F(column(*cell)[row]) for cell in cells]+list(map(F,RHS[row])) for row in range(6)];pivots=[];rank=0
 for j in range(count):
  pivot=next((i for i in range(rank,6) if matrix[i][j]),None)
  if pivot is None:continue
  matrix[rank],matrix[pivot]=matrix[pivot],matrix[rank];scale=matrix[rank][j];matrix[rank]=[x/scale for x in matrix[rank]]
  for i in range(6):
   if i!=rank:
    scale=matrix[i][j]
    if scale:matrix[i]=[a-scale*b for a,b in zip(matrix[i],matrix[rank])]
  pivots.append(j);rank+=1
  if rank==6:break
 particular=[[F(0)]*5 for _ in cells]
 for i,j in enumerate(pivots):particular[j]=matrix[i][count:]
 residual=[matrix[i][count:] for i in range(rank,6) if any(matrix[i][count:])]
 free=[j for j in range(count) if j not in pivots];kernel=[]
 for j in free:
  v=[F(0)]*count;v[j]=F(1)
  for i,pivot in enumerate(pivots):v[pivot]=-matrix[i][j]
  kernel.append(v)
 # Structural checks are identities of the complete affine RHS.
 for row in range(6):
  result=[sum(F(column(*cells[j])[row])*particular[j][k] for j in range(count)) for k in range(5)]
  if rank==6:assert result==list(map(F,RHS[row]))
 for vector in kernel:
  assert all(sum(F(column(*cells[j])[row])*vector[j] for j in range(count))==0 for row in range(6))
 return rank,particular,kernel,residual


def phase_name(events,phase):
 if phase==-1:return '(-infinity,'+events[0]+')'
 if phase==13:return '('+events[-1]+',infinity)'
 if phase%2==0:return events[phase//2]
 return '('+events[phase//2]+','+events[phase//2+1]+')'


def build():
 rows=[]
 for motif in ['1000','1110']:
  for ordering in ['A<B','A>B']:
   for triangle in ['low','high']:
    for phase in range(-1,14):
     events,cells=supports(motif,ordering,triangle,phase);rank,particular,kernel,residual=solve_affine(cells)
     rows.append({'motif':motif,'ordering':ordering,'triangle':triangle,'phase':phase,'phase_name':phase_name(events,phase),'events':events,'cells':[{'kind':kind,'indices':list(indices)} for kind,indices in cells],'rank':rank,'particular':[[str(x) for x in row] for row in particular],'kernel':[[str(x) for x in row] for row in kernel],'consistency':[[str(x) for x in row] for row in residual]})
 return rows


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));args=parser.parse_args();start=monotonic();rows=build();doc={'status':'EXACT_AFFINE_CLASSIFICATION_PENDING_INDEPENDENT_REVIEW','parameter_order':['1','alpha','rho','alpha_s','rho_s'],'margin_order':['cube_total','line_total','cube_J','cube_K','line_L','total_I_or_n'],'phases':rows,'elapsed_seconds':monotonic()-start};args.output.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps({'phase_count':len(rows),'ranks':{str(r):sum(x['rank']==r for x in rows) for r in range(7)},'kernel_dimensions':{str(r):sum(len(x['kernel'])==r for x in rows) for r in range(3)},'elapsed_seconds':doc['elapsed_seconds']},indent=2))

if __name__=='__main__':main()
