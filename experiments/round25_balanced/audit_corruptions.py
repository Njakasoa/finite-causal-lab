"""Negative checks for claims that would materially change the certificate."""
from copy import deepcopy
from pathlib import Path
import importlib.util,json,signal,sys,time
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('round25_independent',HERE/'verify_certificates.py');verifier=importlib.util.module_from_spec(spec);spec.loader.exec_module(verifier)

def mutate(doc,index):
 if index==0:doc['closures'][1]['certificate']['energy']='2'
 elif index==1:doc['closures'][1]['certificate']['weights'][1]='0'
 elif index==2:doc['closures'][1]['certificate']['global_dual'][0]='0'
 elif index==3:doc['closures'][1]['certificate']['circuits'][0]['scale']='1'
 elif index==4:doc['closures'][1]['structure']['cp']['realizations'][0]['cells'][0][1]+=1
 elif index==5:doc['closures'][1]['structure']['joint_rank']+=1
 elif index==6:doc['closures'][1]['structure']['optimal_families'][0]['interval'][1]='1'
 elif index==7:doc['scalar_attainers'][0]['potential'][0]='0'
 elif index==8:doc['global_exclusions'][0]['eigen_farkas']['dual_value']='0'
 elif index==9:doc['global_minima'][0]['other_variance']['variance']='0'
 elif index==10:doc['global_minima'][0]['all_minimal_high_counts'].pop()
 elif index==11:doc['global_minima'][0]['nonminimal_norm_bound']='3'
 elif index==12:doc['global_minima'][0]['ig_coefficient']='0'
 elif index==13:doc['mirrors'][1]['certificate']['source_category_permutation'][0]=0
 else:raise ValueError(index)

def main():
 start=time.monotonic();source=json.loads((HERE/'certificates.json').read_text());verifier.check(source);checks=[]
 for i in range(14):
  changed=deepcopy(source);mutate(changed,i)
  try:verifier.check(changed)
  except(AssertionError,ValueError,IndexError,KeyError,ZeroDivisionError)as exc:checks.append(dict(index=i,rejected=True,error=type(exc).__name__))
  else:raise AssertionError('corruption accepted '+str(i))
 print(json.dumps(dict(schema='finite-causal-lab/balanced-corruption-audit/v1',checks=checks,seconds=time.monotonic()-start),sort_keys=True,indent=2))
if __name__=='__main__':signal.alarm(470);main()
