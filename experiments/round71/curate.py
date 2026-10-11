"""Export exact26-cell integer-profile certificate for card114-minus."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    output=HERE/'certificate.json';assert not output.exists()
    paths=[HERE/'a0_partition.json',ROOT/'experiments/round70/integer_partition_pilot.json']
    current,prior=[json.loads(p.read_text()) for p in paths]
    selected=current['cases']+[c for c in prior['cases']if c['branch']in('a0_eq1_k1','a0_eq1_k4')]
    source=ROOT/'experiments/round69_construct/resultants.json'
    record=next(c for c in json.loads(source.read_text())['rows']if(c['index'],c['sign'])==(114,-1))
    rational=[[r['powers'],str(F(r['coefficient']))]for r in sorted(record['quotient'],key=lambda r:r['powers'])]
    cases=[]
    for c in selected:
        assert all(r['strict_physical_domain']for r in c['rows'])
        cases.append({'index':114,'sign':-1,'context':[1,0,1],'branch':c['branch'],'profile_degree':10,'a_degree':4,'v_degree':0,'domain':c['domain'],
            'cells':[{'number':r['number'],'simplex':r['simplex'],'orientation':1}for r in c['rows']]})
    assert len(cases)==11 and sum(len(c['cells'])for c in cases)==26
    certificate={'status':'RATIONAL_INTEGER_PROFILE_RESULTANT_CERTIFICATE','context':[1,0,1],
        'index':114,'sign':-1,'a_interval':['1/2','1'],'a_upper_endpoint_excluded':True,
        'factor_identity':'E=36*C*(p+q)*Q','positive_factor_on_physical_domain':'36*C*(p+q)',
        'scope':'Exclude a0>=2 and a0=1,k=1 or4; only a0=1,k=2 or3 remain in114-minus',
        'integer_disjunction':'a0>=3 or a0=2,k in1..8 or a0=1,k in1..4',
        'source_path':str(source.relative_to(ROOT)),'source_sha256':sha256(source.read_bytes()).hexdigest(),
        'quotient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest(),
        'discovery_sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest()for p in paths},'cases':cases}
    output.write_text(json.dumps(certificate,indent=2,ensure_ascii=False)+'\n')
    print('Certificate26cells:',sha256(output.read_bytes()).hexdigest())
if __name__=='__main__':main()
