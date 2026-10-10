"""A rational population mixture returning to a noncommensurate original class."""
from pathlib import Path
import json,sys,signal

def build():
 return dict(schema='finite-causal/population-balancing-v1',source_certificate='experiments/round28/replication_certificate.json',mix=[dict(weight='1/2',permutation=[0,1,2]),dict(weight='1/2',permutation=[1,0,2])],dilation=2,steps=[dict(mode=0,vertices=[5,0],theta='1/2'),dict(mode=1,vertices=[5,0],theta='1/2')],final_integers=[[0,0,0,1,0],[0,0,0,1,0],[1,0,0,0,0]],canonical_high_counts=[1,1,0])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
