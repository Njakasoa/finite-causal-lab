"""Package successful local separators for independent replay."""
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent

def main():
 cases=[]
 for index in (166,194,195):
  for case in json.loads((HERE/f'initial{index}.json').read_text())['cases']:
   assert case['passed']==case['cells']
   if index==195 and case['sign']==-1:continue
   cases.append({key:case[key]for key in ('index','sign','hard','order','domain','degree','a_degree')}
                |{'t_lower':'1/2'if index==166 else'1+a-a^2',
                  'cells':[{'simplex':r['simplex'],'c':r['c']}for r in case['rows']]})
 out={'status':'CANDIDATE_EXACT_PURE_LINE_SEPARATORS',
      'contrast_interval':['1/2','1'],'upper_endpoint_excluded':True,
      'unbounded_parameter':'v=t-t_lower >= 0','cases':cases}
 (HERE/'certificate.json').write_text(json.dumps(out,indent=2)+'\n')
 print('packaged',len(cases),'signed cases',sum(len(c['cells'])for c in cases),'cells')
if __name__=='__main__':main()
