"""Export only the two uniformly positive cases from the bounded pilot."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    output=HERE/'certificate.json';assert not output.exists()
    pilot_path=HERE/'cover_all_cells.json';pilot=json.loads(pilot_path.read_text())
    source_path=ROOT/'experiments/round69_construct/resultants.json'
    source=json.loads(source_path.read_text());cases=[]
    for index in(114,115):
        item=next(c for c in pilot['cases']if(c['index'],c['sign'])==(index,1))
        row=next(c for c in source['rows']if(c['index'],c['sign'])==(index,1))
        rational=[[r['powers'],str(F(r['coefficient']))]for r in sorted(row['quotient'],key=lambda r:r['powers'])]
        assert all(r['strict_physical_domain']for r in item['rows'])
        cases.append({'index':index,'sign':1,'context':[1,0,1],
          'profile_degree':10,'a_degree':4,'v_degree':0,'domain':item['domain'],
          'quotient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest(),
          'cells':[{'number':r['number'],'simplex':r['simplex'],'orientation':1}for r in item['rows']]})
    certificate={'status':'RATIONAL_RESULTANT_POSITIVITY_CERTIFICATE',
      'scope':'PL70: uniform114+/115+ hard10,t>1 exclusion;114-minus remains open',
      'context':[1,0,1],'a_interval':['1/2','1'],'a_upper_endpoint_excluded':True,
      'factor_identity':'E=36*C*(p+q)*Q','positive_factor_on_physical_domain':'36*C*(p+q)',
      'source_path':str(source_path.relative_to(ROOT)),'source_sha256':sha256(source_path.read_bytes()).hexdigest(),
      'discovery_source_path':str(pilot_path.relative_to(ROOT)),'discovery_source_sha256':sha256(pilot_path.read_bytes()).hexdigest(),
      'cases':cases}
    output.write_text(json.dumps(certificate,indent=2)+'\n')
    print(sha256(output.read_bytes()).hexdigest())
if __name__=='__main__':main()
