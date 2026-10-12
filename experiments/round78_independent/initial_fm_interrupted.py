"""Exact payload of the interrupted first stdin discovery attempt.

Historical actual command was `python3 -B -`, this source was its stdin.
Do not rerun as part of verification: no final artifact was produced.
"""
import signal,time,json
from pathlib import Path
from experiments.round76_independent.check_inventory import verify
from experiments.round76_independent.linear import serialize
from experiments.round78_independent.margin_cones import margins, eliminate
signal.alarm(540); started=time.monotonic(); out=[]
for row in verify()['records']:
 if row['violates_eight_positive_categories']:continue
 contexts=sorted(set((eh,lh,0 if eh==lh else order) for eh,lh,order,ab in row['contexts']))
 for context in contexts:
  for sign in (-1,1):
   result=eliminate(margins(row['cells'],context,sign),100000)
   out.append(dict(index=row['source_index'],context=context,sign=sign,result=result))
   if result['status']!='NONEMPTY_REAL_MARGIN_CONE':print(row['source_index'],context,sign,result['status'],flush=True)
result={'elapsed_seconds':time.monotonic()-started,'records':out}
Path('experiments/round78_independent/margin_cones_pilot.json').write_text(json.dumps(serialize(result),indent=2)+'\n')
from collections import Counter
print(Counter(r['result']['status'] for r in out),'elapsed',result['elapsed_seconds'])
