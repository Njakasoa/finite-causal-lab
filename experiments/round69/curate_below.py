"""Extract completed historical witnesses; sum the complementary cell6 pair."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    output=HERE/'certificate_below.json'
    assert not output.exists()
    cases=[];provenance=[];pairs=0
    for index in(114,115):
        source=ROOT/f'experiments/round68/cover{index}_below_exact.json'
        data=json.loads(source.read_text())
        assert data['exact_soft_conditional_means'] and data['family']=='exclude_above10'
        provenance.append({'path':str(source.relative_to(ROOT)),'sha256':sha256(source.read_bytes()).hexdigest()})
        for case in data['cases']:
            assert case['tested_cells']==case['total_cells']==len(case['rows'])
            assert(case['eh'],case['lh'],case['order'])!=(1,0,1)
            cells=[]
            for row in case['rows']:
                attempts=row['attempts']
                good=[a for a in attempts if a.get('strict_continuous_anchors')]
                if good:
                    selected=good[:1]
                else:
                    assert(index,case['sign'],case['eh'],case['lh'],case['order'],row['number'])==(114,-1,1,0,-1,6)
                    selected=[a for a in attempts if a['feasible']]
                    assert len(selected)==2 and {a['orientation']for a in selected}=={-1,1}
                    pairs+=1
                d=[sum((F(a['d'][i])for a in selected),F(0))for i in range(len(case['nonnegative_polynomials']))]
                cells.append({'number':row['number'],'simplex':row['simplex'],
                    'orientation':sum(a['orientation']for a in selected),
                    'c':str(sum((F(a['c'])for a in selected),F(0))),
                    'd':list(map(str,d)),'summed_witness_count':len(selected)})
            cases.append({key:case[key]for key in('index','sign','eh','lh','order','domain','profile_degree','a_degree','v_degree','nonnegative_polynomials')}|{'cells':cells})
    assert len(cases)==14 and sum(len(c['cells'])for c in cases)==290 and pairs==1
    output.write_text(json.dumps({'status':'RATIONAL_WITNESSES_FOR_EXACT_CHECK',
        'scope':'114/115, all contexts except hard10,t>1; all seven soft columns tight',
        'equations':['angular','radial'],
        'combination':'orientation*angular+c*radial-sum(d_i*N_i)',
        'exact_soft_conditional_means':True,'a_low_conditional_mean':False,
        'discovery_sources':provenance,'summed_pair_count':pairs,'cases':cases},indent=2)+'\n')
    print('Extracted290cells in14contexts, including one summed pair.')
if __name__=='__main__':main()
