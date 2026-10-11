"""Curate the complete all-mass multiplier witnesses for independent replay."""
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent

def main():
 cases=[]
 for index,sign in((56,-1),(56,1),(57,1)):
  data=json.loads((HERE/f'allmass{index}_{sign}.json').read_text())
  assert data['completed']==data['cells'],(index,sign,data['completed'],data['cells'])
  cells=[]
  for row in data['rows']:
   # The three 56+ witnesses have nonnegative coefficients but a zero at
   # one nonphysical profile. The verifier checks those exceptions exactly.
   answer=next(a for a in row['attempts']if 'd' in a and 'bad_faces' in a)
   cells.append({'simplex':row['simplex'],**{key:answer[key]for key in('orientation','c','d')}})
  cases.append({key:data[key]for key in('index','sign','domain','profile_degree','a_degree','v_degree','nonnegative_polynomials')}|{'cells':cells})
 out={'status':'CANDIDATE_EXACT_FULL_MASS_CERTIFICATE',
      'equations':['angular','radial'],'combination':'orientation*angular+c*radial-sum(d_i*N_i)',
      'multipliers_nonnegative':True,'contrast_interval':['1/2','1'],'upper_endpoint_excluded':True,
      't_interval':['1/2','(2*a*(p+q)+2*q-p)/(3*q)'],
      'positive_denominator_cleared':'6*q','parameter_interval':['0','1'],'cases':cases}
 out['exceptional_profile_policy']='56+ only: singleton noninteger profile or CP obstruction, verified from coordinates'
 (HERE/'certificate.json').write_text(json.dumps(out,indent=2)+'\n');print('Packaged cases:',len(cases),'cells:',sum(len(c['cells'])for c in cases))
if __name__=='__main__':main()
