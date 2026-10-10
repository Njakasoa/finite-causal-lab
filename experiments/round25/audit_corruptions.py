"""Reject independent corruptions of spectrum, scalar marginals and integer seeds."""
from copy import deepcopy
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_controls import check

def run():
 source=json.loads(Path(__file__).with_name('controls.json').read_text());check(source)
 def seed_count(d):d['scalar'][0]['seed']['cells'][0][1]+=1
 mutations=[('energy',lambda d:d['radius'][0].__setitem__('E0','0')),('weight',lambda d:d['radius'][0]['cells'][0].__setitem__(1,'1')),('potential',lambda d:d['radius'][0]['potential'][0].__setitem__(0,'7')),('spectrum',lambda d:d['radius'][0].__setitem__('alpha','0')),('category',lambda d:d['scalar'][0]['sizes'].__setitem__(0,9)),('coefficient',lambda d:d['scalar'][0].__setitem__('coefficient','1')),('seed',seed_count),('layer_mass',lambda d:d['scalar'][0]['cells'][0].__setitem__(1,'3'))]
 rejected=[]
 for label,mutate in mutations:
  bad=deepcopy(source);mutate(bad)
  try:check(bad)
  except (AssertionError,ValueError,IndexError,ZeroDivisionError):rejected.append(label)
  else:raise AssertionError('accepted '+label)
 return dict(rejected=rejected,status='PASS')
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
