"""Focused test of Claude46 comparison bounds on the remaining low-plus simplex."""
from reverse_projection import *
from itertools import permutations

def determinant(matrix):
    terms=[]
    for order in permutations(range(len(matrix))):
        inversions=sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))
        terms.append(scaled(times(*(matrix[i][j] for i,j in enumerate(order))),(-1)**inversions))
    return plus(*terms)

def quadratic_numerator(matrix,b):
    n=len(b);terms=[]
    for i in range(n):
        for j in range(n):
            minor=[[matrix[a][c] for c in range(n) if c!=i] for a in range(n) if a!=j]
            terms.append(scaled(times(b[i],b[j],determinant(minor)),(-1)**(i+j)))
    return plus(*terms)

def at_zero(poly):return {k:v for k,v in poly.items() if k[4]==0}

def main():
    signal.alarm(550);start=time.monotonic();m=full_model(1,'low','A<B','p10');d=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B');vs=[tuple(map(F,d['vertices'][j])) for j in d['simplices'][1]]
    al,r,p,q,_=[variable(i) for i in range(5)];B=plus(times(q,plus(scaled(al,3),scaled(p,-1)),plus(constant(3),scaled(al,-3),p)),times(p,plus(scaled(r,3),q),plus(constant(3),scaled(r,-3),scaled(q,-1))));total=plus(p,q)
    blocks={'lambda_zero':([[at_zero(v) for v in row] for row in m['K']],[at_zero(v) for v in m['d']])}
    for name,ids in [('lambda_infinity',[1,2]),('S1',[1,3,4]),('S2',[1,2,4])]:blocks[name]=([[m['M'][i][j] for j in ids] for i in ids],[m['b'][i] for i in ids])
    rows=[]
    for name,(mat,b) in blocks.items():
        D=determinant(mat);N=quadratic_numerator(mat,b);comparison=plus(scaled(times(total,N),6),scaled(times(B,D),-1));results={}
        for part,raw in [('determinant',D),('comparison',comparison)]:
            minimum=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minimum[i] for i in range(5)):v for k,v in raw.items()};poly,factors=strip_positive_size(poly);c=chart_certificate(poly,vs,F(0),F(1),False);results[part]=dict(positive_monomial=minimum,positive_size_factors=factors,**c)
        rows.append(dict(test=name,results=results));print(json.dumps(dict(test=name,determinant_strict=results['determinant']['strict_for_positive_sizes_and_strict_ratio'],comparison_strict=results['comparison']['strict_for_positive_sizes_and_strict_ratio'],comparison_positive=results['comparison']['positive_count'],comparison_negative=results['comparison']['negative_count'])),flush=True)
        Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploration, low-plus simplex1 only. Physical energy = (p+q)/(pq) N/D; Bsharp=B/(6pq); comparison=6(p+q)N-BD. Exclusion needs D>0 and comparison>=0 with independent verification. No inference from mixed coefficients.',records=rows,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
