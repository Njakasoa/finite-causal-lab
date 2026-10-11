"""Independent rational verification of stationarity intervals along a ray.
No optimizer, builder, or historical checker is imported.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib,json,signal
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def dot(a,b):
    assert len(a)==len(b)
    return sum((x*y for x,y in zip(a,b)), F(0))

def verify(data):
    source=ROOT/'experiments/round29_canonical/certificate.json'
    old=json.loads(source.read_text())['obstruction']
    h=list(map(F,data['potential']))
    assert h==[F(v)/8 for v in old['projected_potential']]
    n=[4,1,1,3,3,2,2,2];K=[v*(2 if i<4 else 1) for i,v in enumerate(n)]
    assert all(dot(n[g:g+4],h[g:g+4])==0 for g in (0,4))
    assert sum(K[i]*h[i]*(-4 if i%4<2 else 5) for i in range(8))==0
    # Check the historical CP arithmetic explicitly for a seed and increment.
    for q in (96,106):
        a=6*q-4
        assert F(2*a,15)%1==F(4,15) and F(a,12)%1==F(2,3)
        for off in (0,4):
            degrees=[int(F(2*a,15)),int(F(2*a,15))+1,int(F(a,12)),int(F(a,12))+1]
            assert dot(n[off:off+4],degrees)==a
            assert 0<=degrees[0]<=degrees[1]<=q and 0<=degrees[2]<=degrees[3]<=q+1
    totals=[[F(0),F(0)] for _ in range(4)];layer_reports=[]
    assert [d['layer'] for d in data['layers']]==[1,2]
    for d in data['layers']:
        j=d['layer'];cols=[tuple(c) for c in d['columns']]
        expected={a+b for a in product(range(3),repeat=4) if sum(a)==2
                  for b in product(range(2),repeat=4) if sum(b)==1
                  and a[2]+a[3]+b[2]+b[3]==j}
        assert len(cols)==len(expected)==14 and set(cols)==expected
        margins=[F(K[i])*(u if j==1 else 1-u)
                 for i in range(8) for u in [F(4,5) if i%4<2 else F(1,2)]]
        assert list(map(F,d['margins']))==margins
        dual=list(map(F,d['dual']));costs=[dot(c,h)**2 for c in cols]
        slacks=[v-dot(c,dual) for c,v in zip(cols,costs)]
        assert min(slacks)>=0 and slacks==list(map(F,d['slacks']))
        tight=[i for i,s in enumerate(slacks) if not s]
        assert tight==d['tight']
        weights=list(map(F,d['optimal_weights']));assert len(weights)==14 and min(weights)>=0
        assert all(sum(w*c[i] for w,c in zip(weights,cols))==margins[i] for i in range(8))
        assert dot(weights,costs)==dot(margins,dual)
        assert [b['contrast_category'] for b in d['bound_certificates']]==[0,2,4,6]
        for index,b in enumerate(d['bound_certificates']):
            i=b['contrast_category']
            coefficients=[F(c[i+1],K[i+1])*(dot(c,h)-h[i+1])
                          -F(c[i],K[i])*(dot(c,h)-h[i]) for c in cols]
            assert coefficients==list(map(F,b['coefficients']))
            assert [e['sign'] for e in b['extrema']]==[1,-1]
            values=[]
            for e in b['extrema']:
                sign=e['sign'];ww=list(map(F,e['weights']));dd=list(map(F,e['dual']))
                assert len(ww)==len(tight) and min(ww)>=0
                assert all(sum(w*cols[t][a] for w,t in zip(ww,tight))==margins[a] for a in range(8))
                objective=[sign*coefficients[t] for t in tight]
                assert all(dot(cols[t],dd)>=sign*coefficients[t] for t in tight)
                optimum=dot(ww,objective)
                assert optimum==dot(margins,dd)==F(e['maximum_signed'])
                values.append(optimum)
            lo,hi=-values[1],values[0]
            assert [lo,hi]==list(map(F,d['extrema'][index])) and lo<=hi
            totals[index][0]+=lo;totals[index][1]+=hi
        layer_reports.append({'layer':j,'orbits':14,'tight_orbits':len(tight),'extremum_certificates':8})
    intervals=[]
    for i,(lo,hi) in zip((0,2,4,6),totals):
        contrast=h[i+1]-h[i]
        amin,amax=2*contrast-hi,2*contrast-lo
        assert 0<amin<=amax
        intervals.append([1/amax,1/amin])
    expected=[[F(640,837),F(640,831)],[F(30,17),F(15,8)],
              [F(8,5),F(5,3)],[F(80,89),F(80,81)]]
    assert intervals==expected==[list(map(F,p)) for p in data['scale_intervals']]
    assert intervals[0][1]<intervals[1][0]
    contrast_response_gap=1/intervals[0][1]-1/intervals[1][0]
    assert contrast_response_gap==F(281,384)
    assert data['empty_intersection'] is True
    return {'status':'PASS_EXACT_POSITIVE_RAY_EXCLUSION',
            'scope':'All positive scales of the fixed projected CT29 direction; no universal alignment conclusion',
            'layers':layer_reports,'rational_extremum_certificates':16,
            'scale_intervals':[[str(v) for v in p] for p in intervals],
            'AL_AH_separation':str(intervals[1][0]-intervals[0][1]),
            'contrast_response_gap':str(contrast_response_gap),
            'excluded_scales':'all s>0','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}

def main():
    signal.alarm(540);parser=ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    args=parser.parse_args();out=verify(json.loads((HERE/'discovery.json').read_text()))
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
